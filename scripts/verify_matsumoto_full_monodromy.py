#!/usr/bin/env python3
"""Independent stdlib six-strand Artin replay; no producer/project import.

The optional elementary-Hurwitz probe is a deterministic diagnostic,
not a saved standalone move certificate or an infinite geometry proof.
"""
import argparse
from functools import lru_cache
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
ARTIFACT=ROOT/'search/matsumoto_full_monodromy.json'
IDENTITY=tuple((i,) for i in range(1,7))


def red(word):
    out=[]
    for x in word:
        if out and out[-1]==-x:out.pop()
        else:out.append(x)
    return tuple(out)
def inv(word):return tuple(-x for x in word[::-1])
def conj(a,b):return red(a+b+inv(a))
def canonical(data):return json.dumps(data,indent=2,sort_keys=True,allow_nan=False)+'\n'


@lru_cache(maxsize=4096)
def artin(word):
    images=list(IDENTITY)
    for x in word:
        i=abs(x)-1;a,b=images[i:i+2]
        images[i:i+2]=[red(a+b+inv(a)),a] if x>0 else [b,red(inv(b)+a+b)]
    return tuple(images)


def sources():
    a=conj((1,2,3,4),(5,));b=conj((1,1,2,3),(4,));c=conj((2,1,1,2),(3,))
    f=(a,b,c,(2,1)*6)*2
    return f,f+tuple(conj((1,2),w) for w in f)


def expressions():
    x,y=(-4,1,4),(-5,2,5)
    h=red(y+x+x+y)
    return (x,y,red(inv(h)+(3,)+h),(5,3,-5),(4,2,-4))


def expand(word):
    lookup=expressions()
    return red(y for x in word for y in (lookup[x-1] if x>0 else inv(lookup[-x-1])))


@lru_cache(maxsize=1)
def _baseline():
    f,p=sources();z=(1,2,3,4,5)*6;positions=(0,1,2,8,9)
    if artin(sum(f,()))!=artin(z) or artin(sum(p,()))!=artin(z+z):
        raise ValueError('actual source central products fail')
    rows=[]
    def record(operation,before,after):
        rows.append(dict(position=len(rows),operation=operation,input=before,output=after,checker=True))
    record('source-blocks-and-central-products',dict(F=f,g=(1,2),P=p,basis_positions=positions),
           dict(F_product=z,P_product=z+z))
    basis=tuple(p[i] for i in positions)
    for i,w in enumerate(expressions(),1):
        value=red(y for x in w for y in (basis[x-1] if x>0 else inv(basis[-x-1])))
        if artin(value)!=artin((i,)):raise ValueError('literal raw generation identity failed')
        record('standard-artin-generator-from-monodromy',
               dict(generator=i,expression=w,expanded_raw=value),
               dict(standard_raw=(i,),raw_artin_images=artin(value)))
    return dict(schema='huang-hurwitz/matsumoto-full-monodromy/v1',
                relation_registry='source-artin-generation/v1',
                scope=dict(actual_group='B6',generation_checked_in_faithful_Artin=True,
                           geometric_stabilization_formalized=False,
                           new_elementary_Hurwitz_certificate=False,
                           arbitrary_gluing_classification=False),steps=rows)


def expected():return json.loads(canonical(_baseline()))
def verify(data):
    if canonical(data)!=canonical(_baseline()):raise ValueError('source generation replay mismatch')
    return len(data['steps'])


def transport(index,n,sign):
    rotation=[('inverse_hurwitz',i) for _ in range(index) for i in range(n-1)]
    sweep=[('forward_hurwitz',i) for i in range(n-1)]+[('forward_hurwitz',i) for i in range(n-2,-1,-1)]
    def backwards(plan):
        return [('inverse_hurwitz' if kind=='forward_hurwitz' else 'forward_hurwitz',i)
                for kind,i in reversed(plan)]
    plan=rotation+sweep+backwards(rotation)
    return plan if sign>0 else backwards(plan)


def plan(word,q_length=8,prefix_length=16):
    moves=[]
    for x in expand(word):
        index=(0,1,2,8,9)[abs(x)-1];sign=1 if x>0 else -1
        moves+=transport(index,prefix_length,sign)+transport(index,prefix_length+q_length,-sign)
    return tuple(moves)


def substitute(word,images):
    return red(y for x in word for y in (images[x-1] if x>0 else inv(images[-x-1])))
def compose(a,b):return tuple(substitute(w,a) for w in b)
def multiply(a,b):return compose(a[0],b[0]),compose(b[1],a[1])
def inverse(a):return a[1],a[0]
def conjugate(a,b):return multiply(multiply(a,b),inverse(a))
def value(word):return artin(word),artin(inv(word))
def product(factors):
    result=(IDENTITY,IDENTITY)
    for x in factors:result=multiply(result,x)
    return result


def probe(word):
    """Actual faithful-Artin move replay, checking EVERY ordered product."""
    if any(type(x) is not int or not 1<=abs(x)<=5 for x in word):raise ValueError('bad probe word')
    f,p=sources();target=tuple(value(w) for w in p+f)
    current=list(tuple(value(w) for w in p)+tuple(value(conj(tuple(word),w)) for w in f))
    total=product(current)
    if total!=product(target):raise ValueError('probe changes the initial central product')
    moves=plan(word)
    for kind,i in moves:
        if not 0<=i<len(current)-1:raise ValueError('invalid probe move position')
        a,b=current[i:i+2]
        after=(conjugate(a,b),a) if kind=='forward_hurwitz' else (b,conjugate(inverse(b),a))
        if multiply(a,b)!=multiply(*after):raise ValueError('local ordered product changed')
        current[i:i+2]=after
        if product(current)!=total:raise ValueError('whole ordered product changed')
    if tuple(current)!=target:raise ValueError('wrong raw absorption endpoint')
    return len(moves)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true');parser.add_argument('--probe',action='store_true')
    args=parser.parse_args()
    n=verify(json.loads(ARTIFACT.read_text()))
    print(f'PASS independent full raw B6 generation:{n} operations',flush=True)
    if args.probe:
        for w in ((1,),(-1,)):
            print(f'PASS actual raw Hurwitz diagnostic h={w}: {probe(w)} elementary moves',flush=True)
    print('Scope: generation replay and finite probes; ordinary stabilization proof is separate; no saved Hurwitz certificate.')


if __name__=='__main__':main()
