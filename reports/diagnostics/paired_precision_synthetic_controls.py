"""Exact small-model controls for the two-averaging precision proof.

These are SYNTHETIC lattices, not an actual Matsumoto mod81 witness.
The infinite-precision result is an ordinary proof, not proved by samples.
"""
from __future__ import annotations

from math import comb
import json

import sympy as S


assert S.__version__=='1.14.0'


def check_hypotheses(p,e,n,h,basis):
    if p==2 or not S.isprime(p):raise ValueError('odd prime required')
    if n<max(1,2*e):raise ValueError('below sufficient precision')
    if h.det()%p==0:raise ValueError('quotient is not unimodular')
    if basis.det()%p==0:raise ValueError('radical/complement basis is not primitive')


def model(e, family):
    if family == 'augmentation':
        # The regular augmentation extension has a nontrivial radical action.
        # Its quotient section has obstruction of exact order |G|.
        group = [(i,) for i in range(3)] if e == 1 else [(i,j) for i in range(3) for j in range(3)]
        m = len(group)
        change = S.zeros(m)
        for j in range(m-1):
            change[0,j] = -1; change[j+1,j] = 1
        change[0,m-1] = 1
        assert abs(change.det()) == 1
        source = []
        for g in group:
            permutation = S.zeros(m)
            for j,hg in enumerate(group):
                translated = tuple((x+y)%3 for x,y in zip(g,hg))
                permutation[group.index(translated),j] = 1
            source.append(change.inv()*permutation*change)
        h = S.eye(1); b = S.diag(S.zeros(m-1),h)
        reference = S.eye(m); reference[m-1,m-1] = -1
        for i in range(m-1): reference[i,m-1] = i%3-1
        assert all(g.T*b*g == b for g in source)
        assert abs(reference.det()) == 1 and reference.T*b*reference == b
        target = [reference*g*reference.inv() for g in source]
        return b,h,source,target,reference,m-1
    if family != 'trivial-radical': raise ValueError('unknown synthetic family')
    a=S.Matrix(((0,-1),(1,-1)))
    h4=S.zeros(4);h4[:2,2:]=S.eye(2);h4[2:,:2]=S.eye(2)
    g4=S.diag(a,a.inv().T)
    assert g4**3==S.eye(4) and g4.T*h4*g4==h4
    h=h4 if e==1 else S.diag(h4,h4)
    d=h.rows
    if e==1:qops=[g4]
    elif e==2:qops=[S.diag(g4,S.eye(4)),S.diag(S.eye(4),g4)]
    else:raise ValueError('synthetic controls support e1,e2 only')
    generators=[]
    for i,q in enumerate(qops):
        full=S.diag(1,q);full[0,1+4*i]=1
        assert full**3==S.eye(d+1)
        generators.append(full)
    if e==1:group=[generators[0]**i for i in range(3)]
    else:
        assert generators[0]*generators[1]==generators[1]*generators[0]
        group=[generators[0]**i*generators[1]**j for i in range(3) for j in range(3)]
    b=S.diag(0,h)
    assert all(g.T*b*g==b for g in group)
    # An integral boundary-fixed isometry changes the target action.
    reference=S.diag(1,h)
    for j in range(1,d+1):reference[0,j]=(2*j+1)%3-1
    assert abs(reference.det())==1 and reference.T*b*reference==b
    target=[reference*g*reference.inv() for g in group]
    return b,h,group,target,reference,1


def control(e,seed,working,family):
    p,n=3,2*e
    b,h,source,target,reference,radical=model(e,family)
    dim=b.rows;identity=S.eye(dim);m=len(source)
    check_hypotheses(p,e,n,h,identity)
    perturb=S.Matrix(dim,dim,lambda i,j:0 if j<radical else ((7*i+11*j+3*seed+i*j*seed)%5)-2)
    initial=reference+p**n*perturb
    assert initial[:,:radical]==identity[:,:radical]
    assert all((initial*x-y*initial).applyfunc(lambda z:z%p**n)==S.zeros(dim) for x,y in zip(source,target))
    assert (initial.T*b*initial-b).applyfunc(lambda z:z%p**n)==S.zeros(dim)
    numerator=sum((y.inv()*initial*x for x,y in zip(source,target)),S.zeros(dim))
    assert all(z%m==0 for z in numerator)
    averaged=numerator/m
    assert all(z.q==1 for z in averaged) and averaged[:,:radical]==identity[:,:radical]
    assert averaged.det()%3!=0
    assert all(averaged*x==y*averaged for x,y in zip(source,target))
    q=n-e
    assert (averaged-initial).applyfunc(lambda z:z%3**q)==S.zeros(dim)
    quotient=averaged[radical:,radical:]
    c=h.inv()*quotient.T*h*quotient
    difference=c-S.eye(h.rows)
    assert difference.applyfunc(lambda z:z%3**q)==S.zeros(h.rows)
    modulus=3**working
    power=S.eye(h.rows);root=power.copy()
    for j in range(1,working):
        power=(power*difference).applyfunc(lambda z:z%modulus)
        coefficient=(-1)**j*comb(2*j,j)*pow(pow(4,j,modulus),-1,modulus)%modulus
        root=(root+coefficient*power).applyfunc(lambda z:z%modulus)
    assert (root*root*c-S.eye(h.rows)).applyfunc(lambda z:z%modulus)==S.zeros(h.rows)
    assert (root-S.eye(h.rows)).applyfunc(lambda z:z%3**q)==S.zeros(h.rows)
    lift=S.diag(S.eye(radical),root)
    numerator=sum((g.inv()*lift*g for g in source),S.zeros(dim))
    assert all(z%m==0 for z in numerator)
    corrected=numerator/m
    assert all(z.q==1 for z in corrected)
    assert corrected[:,:radical]==identity[:,:radical] and corrected.det()%3!=0
    assert all(corrected*g==g*corrected for g in source)
    final=averaged*corrected
    checked=3**(working-e)
    assert all(final*x==y*final for x,y in zip(source,target))
    assert final[:,:radical]==identity[:,:radical] and final.det()%3!=0
    assert (final.T*b*final-b).applyfunc(lambda z:z%checked)==S.zeros(dim)
    return final,{'family':family,'radical_rank':radical,
                 'group_order':m,'coefficient_dimension':dim,'threshold_modulus':3**n,
                 'working_modulus':modulus,'paired_congruence_checked_modulus':checked,
                 'exact_deck_intertwining':True,'exact_radical_mark':True,
                 'both_averages_integral':True}


def main():
    outputs=[]
    for family in ('trivial-radical','augmentation'):
        for e in (1,2):
            for seed in range(6):
                lower,first=control(e,seed,7,family)
                upper,second=control(e,seed,8,family)
                assert (upper-lower).applyfunc(lambda z:z%3**(7-e))==S.zeros(lower.rows)
                outputs.append({'seed':seed,'precision_compatibility':True,'controls':[first,second]})
    good=S.eye(2)
    for p,e,n,h,basis in ((2,1,2,good,good),(3,2,3,good,good),
                          (3,1,2,S.diag(1,3),good),(3,1,2,good,S.diag(1,3))):
        try:check_hypotheses(p,e,n,h,basis)
        except ValueError:pass
        else:raise AssertionError('invalid proof hypothesis accepted')
    print(json.dumps({'schema':'paired-finite-precision-synthetic-controls/v1',
                      'claim_status':'exact_external: finite synthetic algebraic controls; theorem proof is ordinary',
                      'synthetic_cases':48,'negative_hypothesis_controls':4,'results':outputs,
                      'actual_Matsumoto_mod81_witness_produced':False,
                      'scope':'not an actual genus2 coefficient81 certificate or formal proof'},indent=2,sort_keys=True))


if __name__=='__main__':main()
