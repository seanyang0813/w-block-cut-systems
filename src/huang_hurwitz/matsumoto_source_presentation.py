"""Complete presentation and collection for the integral class-two SOURCE image.

Completeness is the ordinary matrix/ping-pong/central-unit proof in the
report. Relation checks alone are not advertised as a presentation proof.
"""
from copy import deepcopy
from dataclasses import dataclass
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

from .certificate import certificate_json
from .class_three_groupoid import GroupoidThree,fold as fold3,IDENTITY as ID3,GENERATORS
from .class_two_groupoid import IDENTITY,fold
from .class_two_outer import inverse,multiply,serialized

ROOT=Path(__file__).resolve().parents[2]
SCHEMA="huang-hurwitz/matsumoto-source-presentation/v1"
REGISTRY="matsumoto-integral-source-central-extension/v1"


def wi(w):return tuple(-x for x in reversed(w))
def comm(a,b):return a+b+wi(a)+wi(b)


def generator_words():
    j=(1,2,3,4)
    return ((1,),(3,),j,comm(j,(1,)),comm(j,(3,)),j+j)


def relation_specs():
    return (("u-definition",(-4,)+comm((3,),(1,)),0),
        ("v-definition",(-5,)+comm((3,),(2,)),0),
        ("j-square",(3,3),1),
        ("z-a",comm((6,),(1,)),0),("z-b",comm((6,),(2,)),0),("z-j",comm((6,),(3,)),0),
        ("translation-commutator",comm((4,),(5,)),-8),
        ("a-u",comm((1,),(4,)),0),
        ("a-v",(1,5,-1)+wi((-4,-4,5)),-4),
        ("b-u",(2,4,-2)+wi((4,5,5)),4),
        ("b-v",comm((2,),(5,)),0),
        ("j-u",(3,4,-3,4),0),("j-v",(3,5,-3,5),0))


def power(value,n):
    if type(n) is not int:raise ValueError("nonintegral exponent")
    if n<0:value,n=value.inverse(),-n
    out=IDENTITY
    while n:
        if n&1:out=out.compose(value)
        value=value.compose(value);n//=2
    return out


def heisenberg_product(left,right):
    t,m,n=left;s,p,q=right
    return t+s+8*n*p,m+p,n+q


def free_action(letter,value):
    t,m,n=value
    if letter==1:return t+4*n-8*n*n,m-2*n,n
    if letter==-1:return t-4*n+8*n*n,m+2*n,n
    if letter==2:return t+8*m*m-4*m,m,n+2*m
    if letter==-2:return t-8*m*m+4*m,m,n-2*m
    raise ValueError("unknown free source generator")


def word_action(word,value):
    # Conjugation by a word acts on its argument rightmost first; this
    # is not a reversal of the ordered product evaluation convention.
    for x in reversed(word):value=free_action(x,value)
    return value


@dataclass(frozen=True)
class NormalForm:
    central:int=0
    u:int=0
    v:int=0
    free_word:tuple=()
    j_parity:int=0

    def __post_init__(self):
        if any(type(x) is not int for x in (self.central,self.u,self.v,self.j_parity)) or self.j_parity not in (0,1):
            raise ValueError("invalid integral normal-form coordinates")
        if type(self.free_word) is not tuple or any(type(x) is not int or abs(x) not in (1,2) for x in self.free_word):
            raise ValueError("invalid free a,b word")
        if any(a==-b for a,b in zip(self.free_word,self.free_word[1:])):raise ValueError("unreduced free word")

    def append(self,x):
        if type(x) is not int or not 1<=abs(x)<=6:raise ValueError("invalid source letter")
        t,m,n=self.central,self.u,self.v
        w,e=self.free_word,self.j_parity
        s=1 if x>0 else -1;i=abs(x)
        if i in (1,2):
            if e:
                extra=(0,s,0) if i==1 else (0,0,s)
                t,m,n=heisenberg_product((t,m,n),word_action(w,extra))
            letter=s*i
            w=w[:-1] if w and w[-1]==-letter else w+(letter,)
        elif i==3:
            t+=(e+s)//2;e=(e+s)%2
        elif i in (4,5):
            extra=(0,s,0) if i==4 else (0,0,s)
            if e:extra=(extra[0],-extra[1],-extra[2])
            t,m,n=heisenberg_product((t,m,n),word_action(w,extra))
        else:t+=s
        return NormalForm(t,m,n,w,e)

    def as_dict(self):return {"central":self.central,"u":self.u,"v":self.v,"free_word":list(self.free_word),"j_parity":self.j_parity}


def normalize(word):
    value=NormalForm()
    for x in word:value=value.append(x)
    return value


ADAPTED=((Q(1),Q(2),Q(1,2),Q(1,2),Q(-1)),(Q(0),Q(-2),Q(-1),Q(-1),Q(1)),
         (Q(0),Q(1),Q(1),Q(0),Q(-1)),(Q(0),Q(-1),Q(0),Q(1),Q(1)),(Q(0),Q(0),Q(0),Q(0),Q(-1)))


def source_setup():
    path=ROOT/"search/matsumoto_degree_three.json";data=json.loads(path.read_text())
    source3=tuple(GroupoidThree(tuple(tuple(w) for w in d["images"]),tuple(tuple(w) for w in d["inverse_images"]),tuple(d["inverse_arc"])) for d in data["source_states"])
    source=tuple(s.project_two() for s in source3)
    if source[3]!=IDENTITY:raise AssertionError("source c is not class-two identity")
    gen3=tuple(fold3(w,source3) for w in generator_words())
    return path,source3,source,gen3,tuple(s.project_two() for s in gen3)


def evaluate_normal_form(value,states):
    out=power(states[5],value.central).compose(power(states[3],value.u)).compose(power(states[4],value.v))
    return out.compose(fold(value.free_word,states[:2])).compose(power(states[2],value.j_parity))


@lru_cache(maxsize=1)
def _audit():
    path,source3,source,gen3,states=source_setup()
    si=inverse(ADAPTED);matrices=[]
    for s in states:
        a=multiply(multiply(si,s.linear),ADAPTED)
        active=(0,1,4);fixed=(2,3)
        if any(a[i][j]!=(int(i==j) if i in fixed or j in fixed else a[i][j]) for i in range(5) for j in range(5)):
            raise AssertionError("adapted fixed summand lost")
        w=[[a[i][j] for j in active] for i in active]
        if any(x.denominator!=1 for row in w for x in row):raise AssertionError("nonintegral active matrix")
        matrices.append([[int(x) for x in row] for row in w])
    relations=[]
    for name,raw,q in relation_specs():
        expected=power(states[5],q)
        if fold(raw,states)!=expected:raise AssertionError("incorrect central charge: "+name)
        rel=raw+((6,)*(-q) if q<=0 else (-6,)*q)
        if normalize(rel)!=NormalForm():raise AssertionError("collector fails presentation relation: "+name)
        lifted=fold3(rel,gen3)
        if lifted.project_two()!=IDENTITY:raise AssertionError("lift does not enter top kernel")
        based=[x-y for w,e in zip(lifted.images,GENERATORS) for x,y in zip(w[30:],e[30:])]
        relations.append({"name":name,"raw_word":list(raw),"central_charge":q,"relator_word":list(rel),
            "class_two_raw_state":expected.as_dict(),"cubic_based":based,"cubic_inverse_arc":list(lifted.inverse_arc[30:])})
    cases=[]
    words=((3,1,-3,-1),(3,2,-3,-2),(4,5,-4,-5),(1,5,-1),(2,4,-2),
           (3,3),(3,-1,5,-3,2,4,-2,1,-5),(1,2,3,4,5,-1,-2,-3,-4,-5))
    for word in words:
        normal=normalize(word)
        if evaluate_normal_form(normal,states)!=fold(word,states):raise AssertionError("normal-form evaluation mismatch")
        cases.append({"word":list(word),"normal_form":normal.as_dict()})
    if not any(states[5].inverse_arc[0]):raise AssertionError("infinite central unit not detected")
    return {"schema":SCHEMA,"relation_registry":REGISTRY,"input_sha256":sha256(path.read_bytes()).hexdigest(),
        "category":"actual integral framed class-two source image, not the full geometric subgroup",
        "source_words":[list(w) for w in generator_words()],"adapted_basis":serialized(ADAPTED),
        "active_matrices":matrices,"central_unit":states[5].as_dict(),
        "relations":relations,"normal_form":"z^t u^m v^n w(a,b) j^epsilon; integers t,m,n, reduced free w, epsilon=0 or 1",
        "normalization_checks":cases,"claim_levels":{"complete_source_presentation":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_INTEGRAL_SOURCE_PRESENTATION.md",
        "scope":"Ordinary presentation-completeness proof plus exact relation, charge and collector checks; not a Hurwitz certificate or full Lean proof.",
        "not_claimed":["This presentation for the full geometric source subgroup","Hurwitz equivalence or fibration isomorphism",
            "A presentation proved merely by checking relations","A full Lean formalization or novelty"]}


def audit():return deepcopy(_audit())


def verify(data):
    if certificate_json(data)!=certificate_json(_audit()):raise ValueError("source presentation artifact mismatch")
