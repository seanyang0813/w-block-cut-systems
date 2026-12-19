#!/usr/bin/env python3
"""Independent tuple/coset and folded-free-group checks; no producer imports.

The whole graph-product embedding and the interval immersion are ordinary
proofs, not consequences of these finite checks. Actual closed and raw
controls use fresh flipper application code, sharing the external library.
"""

from collections import defaultdict
from itertools import product
import json
from pathlib import Path
import runpy

import flipper

ROOT=Path(__file__).resolve().parents[1]
GRAPH=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_graph.py'))
THREE=runpy.run_path(str(ROOT/'scripts/verify_matsumoto_three.py'))
same=THREE['same']
reduce_word,inverse,conj=(GRAPH[k] for k in ('reduce_word','inverse','conjugate'))
ALPHABET=(-5,-4,-3,-2,-1,1,2,3,4,5)


def normalized(word):
    # Independent plain-tuple implementation of L semidirect C2.
    rows=[]; parity=0
    for letter in word:
        index,sign=abs(letter),1 if letter>0 else -1
        if index==5:
            parity=1-parity
            continue
        kind='bc' if index in (2,3) else 'ad'
        power=sign if index==1 else 0
        w=(sign*(index-1),) if kind=='bc' else (sign*(parity+1),) if index==4 else ()
        if rows and rows[-1][0]==kind:
            _,old,free=rows.pop()
            power+=old
            w=reduce_word(free+w)
        if power or w:
            rows.append((kind,power,w))
    return parity,tuple(rows)


def encode(key):
    parity,rows=key
    return {'j_parity':parity,'syllables':[{'kind':k,'a_power':p,'word':list(w)} for k,p,w in rows]}


def transform(rows,swap,reverse):
    if reverse:
        rows=tuple((k,-p,inverse(w)) for k,p,w in reversed(rows))
    if swap:
        rows=tuple((k,p,tuple((1 if x>0 else -1)*(3-abs(x)) for x in w)) if k=='ad' else (k,p,w)
                   for k,p,w in rows)
    power=0
    for k,_,w in rows:
        if k=='bc':
            q=THREE['anchor_power'](w)
            if q is not None:
                power=q
                break
    z=(1,2)*power if power>=0 else (-2,-1)*(-power)
    result=tuple((k,p,conj(inverse(z),w) if k=='bc' else w) for k,p,w in rows)
    return (0,result),power


def verify_census(data):
    if data.get('schema')!='huang-hurwitz/matsumoto-full-classes/v1':
        raise ValueError('unknown full-S census')
    same(data.get('enumeration'),{'alphabet':list(ALPHABET),'max_length':5,'input_count':73811,
                                'pruning':'only adjacent free inverse exclusions; j aliases retained','state_cap':None})
    same(data.get('claim_levels'),{'finite_algebra':'exact_external','closed_classification':'exact_external'})
    same(data.get('proof_reference'),'reports/MATSUMOTO_FULL_CLOSED_CLASSIFICATION.md')
    same(data.get('not_checked'),['specified two-boundary Hurwitz classification',
                                 'section-preserving classification of these canonical lifts'])
    rows=data.get('rows')
    if not isinstance(rows,list) or len(rows)!=21960:
        raise ValueError('incorrect state count')
    keys=[]; classes=defaultdict(list)
    for i,row in enumerate(rows):
        w=GRAPH['decode'](row.get('word'),5)
        rep,key,_=GRAPH['normal_rep'](row.get('normal_form'),len(w))
        if normalized(w)!=key:
            raise ValueError('claimed graph normal form is incorrect')
        left=GRAPH['decode'](row.get('left_H'),5); right=GRAPH['decode'](row.get('right_H'),5)
        middle,mkey,_=GRAPH['normal_rep'](row.get('middle'),len(w))
        if any(k=='ad' and free for x in (left,right) for k,p,free in normalized(x)[1]):
            raise ValueError('a multiplier is outside H')
        if normalized(left+middle+right)!=key or mkey[0]:
            raise ValueError('incorrect closed double-coset decomposition')
        mr=mkey[1]
        if mr and (any(s[0]!='ad' or s[1] or not s[2] for s in (mr[0],mr[-1]))):
            raise ValueError('middle endpoints are not normalized')
        candidates=[]
        for swap in (False,True):
            for reverse in (False,True):
                target,power=transform(mr,swap,reverse)
                candidates.append((target,swap,reverse,power))
        target,swap,reverse,power=min(candidates)
        same(row.get('fingerprint'),encode(target))
        same(row.get('tau'),swap); same(row.get('inverse'),reverse); same(row.get('alpha_power'),power)
        same(row.get('K_type'),'H' if not mr else 'H *_<a> H' if len(mr)==1 else 'H * H')
        keys.append(key); classes[target].append(i)
    assignment=data.get('input_to_row')
    if not isinstance(assignment,list) or len(assignment)!=73811:
        raise ValueError('incorrect input coverage')
    seen={}; count=0
    for length in range(6):
        for w in product(ALPHABET,repeat=length):
            if any(a==-b for a,b in zip(w,w[1:])):
                continue
            key=normalized(w)
            fresh=key not in seen
            index=seen.setdefault(key,len(seen))
            same(assignment[count],index)
            if keys[index]!=key:
                raise ValueError('input mapped to the wrong exact state')
            if fresh and tuple(rows[index]['word'])!=w:
                raise ValueError('wrong first representative')
            count+=1
    if len(seen)!=len(rows) or len(set(keys))!=len(rows):
        raise ValueError('state duplicates or omissions')
    same(data.get('counts'),{'exact_group_states':21960,'classes':408})
    same(data.get('classes'),[{'fingerprint':encode(k),'members':classes[k]} for k in sorted(classes)])
    return count,len(rows),len(classes)


def folded(generators):
    parent=[0]; edges=[]
    def find(x):
        while parent[x]!=x:
            parent[x]=parent[parent[x]]
            x=parent[x]
        return x
    for w in generators:
        current=0
        for i,a in enumerate(w):
            if i==len(w)-1:
                other=0
            else:
                other=len(parent); parent.append(other)
            edges.extend(((current,a,other),(other,-a,current)))
            current=other
    changed=True
    while changed:
        changed=False; destinations={}
        for x,a,y in edges:
            k=(find(x),a); z=find(y)
            if k in destinations and find(destinations[k])!=z:
                p=find(destinations[k]); parent[max(p,z)]=min(p,z); changed=True
            else:
                destinations[k]=z
    graph={(find(x),a):find(y) for x,a,y in edges}
    vertices={find(x) for x in range(len(parent))}
    rank=len(graph)//2-len(vertices)+1
    def contains(w):
        x=find(0)
        for a in w:
            if (x,a) not in graph:
                return False
            x=graph[x,a]
        return x==find(0)
    return rank,contains


def verify_gates(data):
    if data.get('schema')!='huang-hurwitz/matsumoto-full-gates/v1':
        raise ValueError('unknown gate audit')
    expected=[]
    for n in range(5):
        for w in product((-3,-2,-1,1,2,3),repeat=n):
            if any(a==-b for a,b in zip(w,w[1:])):
                continue
            rank,member=folded(((1,),conj(w,(1,))))
            for parity in (0,1):
                if not parity and all(abs(a)==1 for a in w):
                    continue
                membership=not parity and member(w)
                if membership or rank!=(2 if any(abs(a) in (2,3) for a in w) else 1):
                    raise ValueError('local coset-injection lemma falsified')
                expected.append({'word_abc':list(w),'j_parity':parity,'edge_join_rank':rank,
                                 'h_membership_prediction':False})
    same(data.get('rows'),expected)
    samples=[]
    for turns in (((2,),),((2,1,-2),),((5,),(-5,)),((2,),(3,)),((1,5),)):
        r=sum(any(abs(a) in (2,3) for a in h) for h in turns)
        samples.append({'turns':[list(h) for h in turns],'free_gates':r,
                        'path_envelope_free_extra':max(0,r-1),'endpoint_K':'H * H' if r else 'H *_<a> H'})
    same(data.get('path_samples'),samples)
    def multiply(x,y):
        return x[0]*y[0],x[0]*y[1]+x[1]
    reflection0,reflection1=(-1,0),(-1,2)
    checks=[]
    for k in range(9):
        w=(1,2*k); wi=(1,-2*k)
        translation=multiply(reflection0,multiply(multiply(w,reflection1),wi))
        if translation[0]!=1 or translation[1]%2:
            raise ValueError('dihedral translation computation failed')
        checks.append({'k':k,'translation_index':abs(translation[1])//2})
    same(data.get('dihedral_alignment'),checks)
    return len(expected)


def verify_geometry(data):
    if data.get('schema')!='huang-hurwitz/matsumoto-full-geometry/v1':
        raise ValueError('unknown capping audit')
    f,(b,c,d)=THREE['source_words'](); a=f[0]; j=reduce_word(f[0]+f[1]+b+c)
    sources=(a,b,c,d,j)
    def expand(w):
        return reduce_word(t for x in w for t in (sources[x-1] if x>0 else inverse(sources[-x-1])))
    r=(5,3,-5,-3); u=(4,)+r+(-4,); rw=expand(r); uw=expand(u)
    explicit=(4,5)*6+inverse((2,1)*6)
    raw=THREE['braid_key']
    if raw(rw)!=raw(explicit) or raw(rw)==raw(()) or sum(1 if x>0 else -1 for x in rw):
        raise ValueError('noncentral raw identity control failed')
    surface=flipper.load('SB_6'); chain=tuple(surface.mapping_class(f's_{i}').inverse() for i in range(5))
    def closed(w):
        value=surface.triangulation.id_encoding()
        for x in w:
            g=chain[abs(x)-1]; value=value*(g if x>0 else g.inverse())
        return tuple(value.identify()),GRAPH['homology'](w)
    if closed(rw)!=closed(()) or closed(uw)!=closed(()) or raw(uw)==raw(()):
        raise ValueError('raw and capped groups were conflated')
    equal_raw=all(raw(conj(uw,x))==raw(x) for x in f)
    equal_closed=all(closed(conj(uw,x))==closed(x) for x in f)
    lost=(4,2,1,-2,-4); nf=normalized(lost)
    if all(k=='bc' or not w for k,p,w in nf[1]):
        raise ValueError('internal-a example collapsed')
    if closed(expand(lost+(5,)))==closed(expand((5,)+lost)):
        raise ValueError('internal-a control incorrectly centralizes j in actual G')
    expected={'schema':'huang-hurwitz/matsumoto-full-geometry/v1','relation_registry':'matsumoto-full-capping/v1',
              'kernel_word':list(r),'kernel_braid_word':list(rw),'explicit_braid_word':list(explicit),
              'kernel_nonidentity_raw':True,'kernel_identity_closed':True,'exponent_sum':0,
              'd_conjugate':list(u),'raw_tuple_equal':equal_raw,'closed_tuple_equal':equal_closed,
              'lost_projection_control':{'word':list(lost),'normal_form':encode(nf),'is_in_H':False},
              'not_checked':['two-boundary Hurwitz equivalence of the capped-equal tuples',
                             'existence or nonexistence of a section-preserving isomorphism'],
              'scope':'A noncentral Birman-kernel difference; unequal raw tuples do not prove marked Hurwitz inequivalence.'}
    same(data,expected)
    if equal_raw or not equal_closed:
        raise ValueError('negative tuple control failed')
    return True


def main():
    load=lambda n:json.loads((ROOT/f'search/matsumoto_full_{n}.json').read_text())
    counts=verify_census(load('classes')); gates=verify_gates(load('gates')); verify_geometry(load('geometry'))
    print(f'PASS {counts[0]} inputs, {counts[1]} closed states, {counts[2]} classes; {gates} folded local gates')
    print('Scope: finite algebra and capping controls, not a full-S sectioned classification or a Hurwitz replay.')


if __name__=='__main__':
    main()
