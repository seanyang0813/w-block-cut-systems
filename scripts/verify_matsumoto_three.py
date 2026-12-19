#!/usr/bin/env python3
"""Independent F(b,c,d) census and full-state replay, no producer imports.

Uses a direct (bc)-prefix rule, not the producer's Nielsen-basis rewriting.
Reuses the independent strict local-replay and graph-checking kernels.
Raw endpoints and closed controls share external flipper, not producer code.
"""

from collections import defaultdict
from itertools import groupby,product
import json
from pathlib import Path
import runpy

import flipper

ROOT=Path(__file__).resolve().parents[1]
KERNEL=runpy.run_path(str(ROOT/'scripts/replay_matsumoto_words.py'))
OLD=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_word_classes.py'))
CORES=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_core.py'))
reduce_word,inverse,conj,braid_key=(KERNEL[n] for n in ('reduce_word','inverse','conj','braid_key'))
same=OLD['same']
ALPHABET=(-3,-2,-1,1,2,3)


def word(value):
    if not isinstance(value,list) or any(type(a) is not int or not 1<=abs(a)<=3 for a in value):
        raise ValueError('invalid b,c,d input')
    result=tuple(value)
    if reduce_word(result)!=result:
        raise ValueError('input is not reduced')
    return result


def split(w):
    a,b=0,len(w)
    while a<b and abs(w[a])!=3:
        a+=1
    while b>a and abs(w[b-1])!=3:
        b-=1
    return w[:a],w[a:b],w[b:]


def z_power(n):
    return (1,2)*n if n>=0 else (-2,-1)*(-n)


def anchor_power(w):
    # In a reduced A word, strip literal z or z^-1 prefixes. A remaining
    # initial c^-1 equals z^-1 b and contributes the one extra negative z.
    # Entire powers of z are distinguished first and never select an anchor.
    n=len(w)
    if n%2==0 and (w==(1,2)*(n//2) or w==(-2,-1)*(n//2)):
        return None
    power=0
    while w[:2] in ((1,2),(-2,-1)):
        power+=1 if w[:2]==(1,2) else -1
        w=w[2:]
    if w and w[0]==-2:
        power-=1
    return power


def anchored(w):
    runs=[(is_d,tuple(run)) for is_d,run in groupby(w,key=lambda a:abs(a)==3)]
    power=0
    for is_d,run in runs:
        if not is_d:
            p=anchor_power(run)
            if p is not None:
                power=p
                break
    z=z_power(power)
    result=tuple(a for is_d,run in runs for a in (run if is_d else conj(inverse(z),run)))
    return reduce_word(result),power


def normalization(w):
    left,middle,right=split(w)
    forward,k=anchored(middle)
    backward,j=anchored(inverse(middle))
    key,power,orientation=(backward,j,-1) if backward<forward else (forward,k,1)
    return {'left':list(left),'middle':list(middle),'right':list(right),
            'fingerprint':list(key),'alpha_power':power,'orientation':orientation}


def words():
    return [w for n in range(7) for w in product(ALPHABET,repeat=n)
            if all(x!=-y for x,y in zip(w,w[1:]))]


def verify_classes(data):
    if data.get('schema')!='huang-hurwitz/matsumoto-three-classes/v1':
        raise ValueError('unknown census schema')
    inputs=words()
    same(data.get('enumeration'),{'alphabet':list(ALPHABET),'max_length':6,'input_count':23437,
                                 'pruning':'only adjacent inverse exclusions','state_cap':None})
    same(data.get('claim_levels'),{'finite_algebra':'exact_external','ambient_classification':'exact_external'})
    same(data.get('proof_reference'),'reports/MATSUMOTO_THREE_GENERATOR_CLASSIFICATION.md')
    classes=defaultdict(list); middles=set(); types=defaultdict(int)
    for i,w in enumerate(inputs):
        mid=split(w)[1]
        classes[tuple(normalization(w)['fingerprint'])].append(i)
        middles.add(mid)
        types['empty' if not mid else 'pure' if all(abs(a)==3 for a in mid) else 'mixed']+=1
    same(data.get('normalizations'),[{'input':list(w),**normalization(w)} for w in sorted(middles)])
    same(data.get('classes'),[{'fingerprint':list(k),'members':classes[k]} for k in sorted(classes)])
    same(data.get('counts'),{'classes':len(classes),'distinct_middles':len(middles),'input_types':dict(sorted(types.items()))})
    same(data.get('action_checks'),{'powers':[-2,-1,0,1,2],'cases':5*len(middles)})
    for w in middles:
        for k in (-2,-1,0,1,2):
            z=z_power(k)
            image=reduce_word(a for is_d,run in groupby(w,key=lambda x:abs(x)==3)
                              for a in (tuple(run) if is_d else conj(inverse(z),tuple(run))))
            if normalization(image)['fingerprint']!=normalization(w)['fingerprint']:
                raise ValueError('independent action falsified canonical form')
    return len(inputs),len(classes),middles


def verify_cores(data,middles):
    if data.get('schema')!='huang-hurwitz/matsumoto-three-cores/v1':
        raise ValueError('unknown core schema')
    rows=data.get('rows')
    if not isinstance(rows,list) or len(rows)!=len(middles):
        raise ValueError('incorrect core count')
    for row,w in zip(rows,sorted(middles)):
        CORES['check_row'](row,w,rank=3,d_index=3)
    return len(rows)


def source_words():
    a=conj((1,2,3,4),(5,)); b1=conj((1,1,2,3),(4,))
    b=conj((2,1,1,2),(3,)); c=(2,1)*6; d=(4,3)*6
    return (a,b1,b,c)*2,(b,c,d)


def verify_sources(data):
    if data.get('schema')!='huang-hurwitz/matsumoto-three-sources/v1':
        raise ValueError('unknown source schema')
    _,(b,c,d)=source_words(); z=reduce_word(b+c); s=(3,)
    expected=[]
    for name,x,y in [('s_on_b',b,conj(inverse(z),b)),('s_on_c',c,conj(inverse(z),c)),('s_fixes_d',d,d)]:
        left=conj(s,x)
        if braid_key(left)!=braid_key(y):
            raise ValueError('actual raw braid equality failed')
        expected.append({'name':name,'left':list(left),'right':list(y),'raw_equal':True})
    same(data.get('registry'),{'version':'matsumoto-three-raw-action/v1','relations':expected})
    leading=[{'indices':[0,1],'coefficient':1},{'indices':[1,0],'coefficient':-1}]
    same(data.get('relative_tensor'),{'formal_c_d':[1,2,-1,-2],'leading':leading,
                                    'all_d_projection':[],'at_least_one_d_projection':leading,
                                    'actual_closed_commutator_nonidentity':True})
    surface=flipper.load('SB_6'); value=surface.triangulation.id_encoding()
    comm=conj(c,d)+inverse(d)
    for letter in comm:
        g=surface.mapping_class(f's_{abs(letter)-1}').inverse()
        value=value*(g if letter>0 else g.inverse())
    if tuple(value.identify())==tuple(surface.triangulation.id_encoding().identify()):
        raise ValueError('closed commutator negative control failed')
    # Recheck the full four-move source certificate in actual raw Artin B6.
    OLD['verify_normalizer'](json.loads((ROOT/'search/matsumoto_word_normalizer.json').read_text()))
    return len(expected)


def endpoints(metadata):
    if not isinstance(metadata,dict):
        raise ValueError('missing metadata')
    u=word(metadata.get('source_word_bcd'))
    key=tuple(normalization(u)['fingerprint'])
    if word(metadata.get('target_fingerprint_bcd'))!=key:
        raise ValueError('wrong canonical target')
    f,letters=source_words()
    def expand(w):
        return reduce_word(a for x in w for a in (letters[x-1] if x>0 else inverse(letters[-x-1])))
    return f+tuple(conj(expand(u),x) for x in f),f+tuple(conj(expand(key),x) for x in f)


def replay(data):
    return KERNEL['replay'](data,endpoint_builder=endpoints)


def main():
    load=lambda name:json.loads((ROOT/f'search/matsumoto_three_{name}.json').read_text())
    inputs,classes,middles=verify_classes(load('classes'))
    cores=verify_cores(load('cores'),middles)
    relations=verify_sources(load('sources'))
    paths=sorted((ROOT/'certificates').glob('matsumoto_three_*.json'))
    if len(paths)!=4:
        raise ValueError('expected four full positive logs')
    for path in paths:
        n=replay(json.loads(path.read_text()))
        print(f'PASS {path.name}: {n} elementary/global operations')
    print(f'PASS {inputs} inputs, {classes} classes, {cores} cores, {relations} raw source equalities')
    print('Scope: finite verification; ambient/relative-tensor/geometry arguments are ordinary proofs.')


if __name__=='__main__':
    main()
