"""Exact F(b,c,d) canonical forms; finite checks are not the ambient proof.

Signed input letters 1,2,3 denote b,c,d. The auxiliary Nielsen basis is
b,z=bc,d, with the same numeric indices. Positive certificates live in
actual raw B6 and retain both labelled boundary components.
"""

from collections import defaultdict
from itertools import groupby,product

from .braid_sphere import DiskBraidSphereModel
from .certificate import CertificateBuilder
from .factorization import Factorization
from .free_group import reduce_letters
from .matsumoto_core import core_row
from .matsumoto_gluing import _factor_stabilizer_positions
from .matsumoto_graph import source_generators
from .matsumoto_nilpotent import magnus,encode_tensor
from .neighbors import matsumoto_factorization,CLOSED_GENUS_TWO_MODEL as CLOSED

MODEL=DiskBraidSphereModel(6)
ALPHABET=(-3,-2,-1,1,2,3)


def parsed(word):
    word=tuple(word)
    if any(type(x) is not int or not 1<=abs(x)<=3 for x in word):
        raise ValueError('b,c,d words use signed integer generators 1,2,3')
    return reduce_letters(word)


def inverse(word):
    return tuple(-a for a in reversed(word))


def split_outer_A(word):
    word=parsed(word)
    l,r=0,len(word)
    while l<r and abs(word[l])!=3:
        l+=1
    while r>l and abs(word[r-1])!=3:
        r-=1
    return word[:l],word[l:r],word[r:]


def in_nielsen_basis(word,*,reverse=False):
    table={1:(1,),2:((-1,2) if not reverse else (1,2)),3:(3,)}
    return reduce_letters(a for x in parsed(word) for a in
                          (table[x] if x>0 else inverse(table[-x])))


def alpha(word,power):
    if type(power) is not int:
        raise ValueError('normalizer power must be an integer')
    z=(1,2)*power if power>=0 else (-2,-1)*(-power)
    rows=[]
    for is_d,run in groupby(parsed(word),key=lambda x:abs(x)==3):
        w=tuple(run)
        rows.extend(w if is_d else inverse(z)+w+z)
    return reduce_letters(rows)


def anchor_normal_form(middle):
    middle=parsed(middle)
    nielsen=in_nielsen_basis(middle)
    power=0
    for is_d,run in groupby(nielsen,key=lambda x:abs(x)==3):
        w=tuple(run)
        if not is_d and any(abs(x)==1 for x in w):
            for x in w:
                if abs(x)!=2:
                    break
                power+=1 if x>0 else -1
            break
    return alpha(middle,power),power


def normalization_data(word):
    left,middle,right=split_outer_A(word)
    forward,k=anchor_normal_form(middle)
    backward,j=anchor_normal_form(inverse(middle))
    key,power,orientation=(backward,j,-1) if backward<forward else (forward,k,1)
    return {'left':list(left),'middle':list(middle),'right':list(right),
            'fingerprint':list(key),'alpha_power':power,'orientation':orientation}


def fingerprint(word):
    return tuple(normalization_data(word)['fingerprint'])


def reduced_ball(bound):
    if type(bound) is not int or bound<0:
        raise ValueError('bound must be a nonnegative integer')
    for n in range(bound+1):
        for w in product(ALPHABET,repeat=n):
            if all(x!=-y for x,y in zip(w,w[1:])):
                yield w


def classification_audit():
    classes=defaultdict(list)
    middles=set()
    types=defaultdict(int)
    for index,word in enumerate(reduced_ball(6)):
        middle=split_outer_A(word)[1]
        key=fingerprint(word)
        classes[key].append(index)
        middles.add(middle)
        types['empty' if not middle else 'pure' if all(abs(x)==3 for x in middle) else 'mixed']+=1
    normalizations=[{'input':list(w),**normalization_data(w)} for w in sorted(middles)]
    # Finite action falsification, not an enumeration of the whole normalizer.
    for w in middles:
        for q in range(-2,3):
            if fingerprint(alpha(w,q))!=fingerprint(w):
                raise AssertionError('simultaneous action changed fingerprint')
    return {'schema':'huang-hurwitz/matsumoto-three-classes/v1',
            'enumeration':{'alphabet':list(ALPHABET),'max_length':6,'input_count':sum(map(len,classes.values())),
                           'pruning':'only adjacent inverse exclusions','state_cap':None},
            'counts':{'classes':len(classes),'distinct_middles':len(middles),'input_types':dict(sorted(types.items()))},
            'normalizations':normalizations,
            'classes':[{'fingerprint':list(k),'members':classes[k]} for k in sorted(classes)],
            'action_checks':{'powers':[-2,-1,0,1,2],'cases':5*len(middles)},
            'claim_levels':{'finite_algebra':'exact_external','ambient_classification':'exact_external'},
            'proof_reference':'reports/MATSUMOTO_THREE_GENERATOR_CLASSIFICATION.md',
            'scope':'Finite canonical forms and actions; all-word proof and section interpretation are ordinary mathematics.'}


def core_audit():
    middles=sorted({split_outer_A(w)[1] for w in reduced_ball(6)})
    return {'schema':'huang-hurwitz/matsumoto-three-cores/v1',
            'rows':[core_row(w,w,d_index=3) for w in middles],
            'scope':'One finite two-path witness per distinct middle; not a Hurwitz certificate or proof by sampling.'}


def source_audit():
    _,b,c,d,_=source_generators()
    s=MODEL.word(3); z=b.multiply(c)
    rows=[]
    for name,x,y in [('s_on_b',b,z.inverse().multiply(b).multiply(z)),
                     ('s_on_c',c,z.inverse().multiply(c).multiply(z)),('s_fixes_d',d,d)]:
        left=s.multiply(x).multiply(s.inverse())
        if not MODEL.equal(left,y):
            raise AssertionError('raw normalizer action failed')
        rows.append({'name':name,'left':list(left.letters),'right':list(y.letters),'raw_equal':True})
    formal=(1,2,-1,-2) # c,d, not surface homology variables
    leading={k:v for k,v in magnus(formal,2).items() if len(k)==2}
    pure={k:v for k,v in leading.items() if all(a==1 for a in k)}
    mixed={k:v for k,v in leading.items() if 1 in k}
    comm=c.multiply(d).multiply(c.inverse()).multiply(d.inverse())
    if CLOSED.is_identity(comm) or not mixed or pure:
        raise AssertionError('mixed projection control failed')
    return {'schema':'huang-hurwitz/matsumoto-three-sources/v1',
            'registry':{'version':'matsumoto-three-raw-action/v1','relations':rows},
            'relative_tensor':{'formal_c_d':list(formal),'leading':encode_tensor(leading),
                               'all_d_projection':encode_tensor(pure),'at_least_one_d_projection':encode_tensor(mixed),
                               'actual_closed_commutator_nonidentity':True},
            'scope':'Fixed raw identities and degree-two illustration only; no enumeration of the free Torelli group.'}


def to_braid(word):
    _,b,c,d,_=source_generators()
    answer=MODEL.identity()
    for a in parsed(word):
        g=(b,c,d)[abs(a)-1]
        answer=answer.multiply(g if a>0 else g.inverse())
    return answer


def normalization_certificate(word):
    word=parsed(word); data=normalization_data(word)
    f=matsumoto_factorization()
    initial=Factorization(f.factors+f.global_conjugate(to_braid(word),MODEL).factors)
    builder=CertificateBuilder(initial,MODEL,title='Normalize a three-generator Matsumoto word',metadata={
        'source_word_bcd':list(word),'target_fingerprint_bcd':data['fingerprint'],
        'scope':'raw B6 generalized Hurwitz; specified two labelled boundary lifts; total Delta^4'})

    def moves(steps,offset=0,reverse=False):
        if reverse:
            steps=tuple(('inverse' if k=='forward' else 'forward',i) for k,i in reversed(steps))
        for kind,i in steps:
            (builder.forward_hurwitz if kind=='forward' else builder.inverse_hurwitz)(offset+i)

    def untwist_A(w,offset):
        for a in reversed(w):
            positions=_factor_stabilizer_positions(2 if abs(a)==1 else 3,8)
            moves(positions,offset,reverse=a>0)

    untwist_A(data['right'],8)
    if data['left']:
        left_inverse=inverse(data['left'])
        builder.global_conjugation(to_braid(left_inverse))
        untwist_A(left_inverse,0)
    if data['orientation']==-1:
        builder.global_conjugation(to_braid(data['middle']).inverse())
        moves(tuple(('forward',i) for j in range(8) for i in range(7+j,j-1,-1)))
    k=data['alpha_power']
    if k:
        builder.global_conjugation(MODEL.word(3).power(k))
        for _ in range(abs(k)):
            for offset in (0,8):
                moves((('inverse',6),('inverse',2),('inverse',2),('inverse',6)),offset,reverse=k>0)
    target=Factorization(f.factors+f.global_conjugate(to_braid(data['fingerprint']),MODEL).factors)
    if not builder.current.equal(target,MODEL):
        raise AssertionError('incorrect canonical endpoint')
    return builder.as_dict()


POSITIVE_EXAMPLES={
    'alpha_two':(3,)+alpha((1,),2)+(3,),
    'mixed_anchor':(-3,)+alpha((1,),1)+(3,)+alpha((2,),1)+(-3,),
    'relative_commutator':(2,3,-2,-3),
    'strip_c_edges':(2,-3,1,-3,-2),
}
