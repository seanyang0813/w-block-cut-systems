"""Closed full-S gluing normal forms and finite recognition audits.

Signed letters 1..5 mean a,b,c,d,j. This is a CLOSED normal form. It is
not a boundary-lift verifier; noncentral Birman-kernel words may disappear.
"""

from collections import defaultdict
from itertools import product

from .matsumoto_graph import GraphNormalForm,Syllable,normal_form,signed_word,swap_syllable,to_chain_word
from .matsumoto_three import alpha,in_nielsen_basis
from .neighbors import CLOSED_GENUS_TWO_MODEL as CLOSED,matsumoto_factorization
from .braid_sphere import DiskBraidSphereModel
from .factorization import Factorization

RAW=DiskBraidSphereModel(6)
ALPHABET=(-5,-4,-3,-2,-1,1,2,3,4,5)


def a_power(n):
    return (1 if n>0 else -1,)*abs(n)


def double_coset(value):
    """Return exact closed H multipliers L,R and a normalized middle."""
    if not isinstance(value,GraphNormalForm):
        raise ValueError('expected the exact closed graph normal form')
    positions=[i for i,s in enumerate(value.syllables) if s.kind=='ad' and s.word]
    if not positions:
        return value.to_word(),GraphNormalForm(),()
    first,last=positions[0],positions[-1]
    items=list(value.syllables[first:last+1])
    lp=items[0].a_power
    rp=items[-1].a_power if first!=last else 0
    left=GraphNormalForm(value.syllables[:first]).to_word()+a_power(lp)
    right=a_power(rp)+GraphNormalForm(value.syllables[last+1:],value.j_parity).to_word()
    items[0]=Syllable('ad',0,items[0].word)
    items[-1]=Syllable('ad',0,items[-1].word)
    middle=GraphNormalForm(tuple(items))
    if normal_form(left).multiply(middle).multiply(normal_form(right))!=value:
        raise AssertionError('double-coset decomposition failed')
    return left,middle,right


def tau(value):
    return GraphNormalForm(tuple(swap_syllable(s) for s in value.syllables),value.j_parity)


def alpha_normal_form(value,power):
    if type(power) is not int:
        raise ValueError('normalizer power must be an integer')
    return GraphNormalForm(tuple(Syllable('bc',0,alpha(s.word,power)) if s.kind=='bc' else s
                                 for s in value.syllables),value.j_parity)


def anchored(value):
    power=0
    for s in value.syllables:
        if s.kind!='bc':
            continue
        w=in_nielsen_basis(s.word)
        if not any(abs(a)==1 for a in w):
            continue
        for a in w:
            if abs(a)!=2:
                break
            power+=1 if a>0 else -1
        break
    return alpha_normal_form(value,power),power


def classification(value):
    left,middle,right=double_coset(value)
    candidates=[]
    for exchange in (False,True):
        for reverse in (False,True):
            image=middle.inverse() if reverse else middle
            image=tau(image) if exchange else image
            representative,k=anchored(image)
            candidates.append((representative.key(),exchange,reverse,k,representative))
    _,exchange,reverse,k,key=min(candidates,key=lambda row:row[:4])
    kind='H' if not middle.syllables else 'H *_<a> H' if len(middle.syllables)==1 else 'H * H'
    return {'left_H':list(left),'middle':middle.as_dict(),'right_H':list(right),
            'fingerprint':key.as_dict(),'tau':exchange,'inverse':reverse,'alpha_power':k,'K_type':kind}


def fingerprint(word):
    data=classification(normal_form(word))
    return GraphNormalForm.from_dict(data['fingerprint']).key()


def inputs(bound=5):
    if type(bound) is not int or bound<0:
        raise ValueError('bound must be a nonnegative integer')
    for n in range(bound+1):
        for w in product(ALPHABET,repeat=n):
            if all(a!=-b for a,b in zip(w,w[1:])):
                yield w


def census():
    groups={}; rows=[]; indices=[]; classes=defaultdict(list)
    for w in inputs():
        nf=normal_form(w); key=nf.key()
        if key not in groups:
            data=classification(nf)
            groups[key]=len(rows)
            rows.append({'word':list(w),'normal_form':nf.as_dict(),**data})
            classes[GraphNormalForm.from_dict(data['fingerprint']).key()].append(groups[key])
        indices.append(groups[key])
    return {'schema':'huang-hurwitz/matsumoto-full-classes/v1',
            'enumeration':{'alphabet':list(ALPHABET),'max_length':5,'input_count':len(indices),
                           'pruning':'only adjacent free inverse exclusions; j aliases retained','state_cap':None},
            'counts':{'exact_group_states':len(rows),'classes':len(classes)},
            'rows':rows,'input_to_row':indices,
            'classes':[{'fingerprint':rows[classes[k][0]]['fingerprint'],'members':classes[k]} for k in sorted(classes)],
            'claim_levels':{'finite_algebra':'exact_external','closed_classification':'exact_external'},
            'proof_reference':'reports/MATSUMOTO_FULL_CLOSED_CLASSIFICATION.md',
            'not_checked':['specified two-boundary Hurwitz classification',
                           'section-preserving classification of these canonical lifts'],
            'scope':'Closed full-S census and exact input witnesses, not a Hurwitz replay or a boundary classification.'}


def gate_audit():
    rows=[]
    for n in range(5):
        for w in product((-3,-2,-1,1,2,3),repeat=n):
            if any(a==-b for a,b in zip(w,w[1:])):
                continue
            for j in (0,1):
                if not j and all(abs(a)==1 for a in w):
                    continue
                rank=2 if any(abs(a) in (2,3) for a in w) else 1
                rows.append({'word_abc':list(w),'j_parity':j,'edge_join_rank':rank,
                             'h_membership_prediction':False})
    samples=[]
    for turns in (((2,),),((2,1,-2),),((5,),(-5,)),((2,),(3,)),((1,5),)):
        r=sum(any(abs(a) in (2,3) for a in h) for h in turns)
        samples.append({'turns':[list(h) for h in turns],'free_gates':r,
                        'path_envelope_free_extra':max(0,r-1),
                        'endpoint_K':'H * H' if r else 'H *_<a> H'})
    return {'schema':'huang-hurwitz/matsumoto-full-gates/v1','rows':rows,'path_samples':samples,
            'dihedral_alignment':[{'k':k,'translation_index':2*k+1} for k in range(9)],
            'scope':'Finite local coset noncollapse predictions; independent folded-graph checking is separate from the all-word immersion proof.'}


def geometry_audit():
    f=matsumoto_factorization()
    r=(5,3,-5,-3); u=(4,)+r+(-4,)
    rw,uw=to_chain_word(r),to_chain_word(u)
    explicit=RAW.word(4,5).power(6).multiply(RAW.word(2,1).power(-6))
    if not RAW.equal(rw,explicit) or RAW.equal(rw,RAW.identity()) or not CLOSED.is_identity(rw):
        raise AssertionError('raw/capped Birman control failed')
    if uw.exponent_sum or not CLOSED.is_identity(uw) or RAW.equal(uw,RAW.identity()):
        raise AssertionError('conjugated kernel control failed')
    moved=f.global_conjugate(uw,RAW)
    raw_equal=moved.equal(f,RAW)
    if not moved.equal(f,CLOSED):
        raise AssertionError('closed tuple equality failed')
    lost=(4,2,1,-2,-4)
    nf=normal_form(lost)
    lost_word=to_chain_word(lost); j=to_chain_word((5,))
    if nf.is_in_H() or CLOSED.equal(lost_word.multiply(j),j.multiply(lost_word)):
        raise AssertionError('lost-data control collapsed in S')
    return {'schema':'huang-hurwitz/matsumoto-full-geometry/v1',
            'relation_registry':'matsumoto-full-capping/v1',
            'kernel_word':list(r),'kernel_braid_word':list(rw.letters),'explicit_braid_word':list(explicit.letters),
            'kernel_nonidentity_raw':True,'kernel_identity_closed':True,'exponent_sum':0,
            'd_conjugate':list(u),'raw_tuple_equal':raw_equal,'closed_tuple_equal':True,
            'lost_projection_control':{'word':list(lost),'normal_form':nf.as_dict(),'is_in_H':False},
            'not_checked':['two-boundary Hurwitz equivalence of the capped-equal tuples',
                           'existence or nonexistence of a section-preserving isomorphism'],
            'scope':'A noncentral Birman-kernel difference; unequal raw tuples do not prove marked Hurwitz inequivalence.'}
