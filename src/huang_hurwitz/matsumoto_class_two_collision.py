"""An actual geometric word conjugates the first Smith-blind subgroup images.

This is representation/subgroup evidence, never a Hurwitz certificate.
"""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import sympy as sp

from .certificate import certificate_json
from .class_two_outer import EYE,ZERO,action,compose,encode,inverse,multiply,serialized,subtract
from .matsumoto_integral_transport import pointed_word
from .matsumoto_commutator_section import audit as module_audit
from .matsumoto_section_power import decode,integers
from .matsumoto_zero_sector import audit as base_audit
from .two_boundary_groupoid import extension_generator,old_action,push_basis,raw_generator

SCHEMA="huang-hurwitz/matsumoto-class-two-collision/v1"
REGISTRY="matsumoto-realized-subgroup-conjugacy/v1"
LINEAR=((-1,1,3,-1,-1),(2,-1,-4,1,1),(-2,0,1,-1,1),(2,1,1,1,-2),(-2,1,3,0,1))
MODULE_MATRIX=((4,2,1),(-5,-2,-1),(2,1,1))
JWORD=(1,2,3,4)


def word_inverse(w):return tuple(-x for x in reversed(w))
def power_word(w,n):return w*n if n>=0 else word_inverse(w)*(-n)


def source_normalizer_words():
    k0=JWORD+(1,)+word_inverse(JWORD)+(-1,)
    k2=JWORD+(3,)+word_inverse(JWORD)+(-3,)
    return ((1,0,k0+(1,)),
            (1,1,power_word(k0,6)+power_word(k2,3)+(-1,3,1)),
            (1,2,word_inverse(k0)+(-1,-3)+word_inverse(JWORD)),
            (-1,0,word_inverse(k0)+(1,)),
            (-1,1,word_inverse(k2)+(3,)),
            (-1,2,k0+power_word(k2,-2)+(-3,)+word_inverse(JWORD)+(-1,)))


def geometric_word(base):
    b0=tuple(base["source"][0]["chain_word"])
    b2=tuple(base["source"][2]["chain_word"])
    p,q=(1,5),(2,4)
    start=(6,)*3+(-7,)*4+(9,)*2+power_word(p,-4)+word_inverse(q)+power_word(word_inverse(b2)+word_inverse(b0),2)
    correction=()
    for i,j,n in ((1,2,6),(1,3,-2),(2,3,1),(2,4,2)):
        comm=(5+i,5+j,-5-i,-5-j)
        correction+=power_word(comm,n)
    for i,n in ((2,1),(3,1),(4,-2),(5,1)):
        extended=tuple((9+abs(x))*(1 if x>0 else -1) for x in pointed_word(i))
        correction+=power_word(extended,n)
    return correction+start


def inverse_state(state):
    l,t=state;li=inverse(l)
    return li,subtract(ZERO,action(li,t))


def state_dict(state):
    l,t=state
    return {"linear":integers(l),"outer_IA":serialized(t)}


@lru_cache(maxsize=1)
def _audit():
    base,old=base_audit(),module_audit()
    primitives=tuple(raw_generator(i) for i in range(1,6))+push_basis()+tuple(extension_generator(i) for i in range(1,6))
    states=[encode(old_action(g)) for g in primitives]
    value,steps=(EYE,ZERO),[]
    word=geometric_word(base)
    for i,x in enumerate(word):
        generator=states[abs(x)-1]
        target=compose(value,generator if x>0 else inverse_state(generator))
        steps.append({"operation":"right-geometric-representation-compose","position":i,"letter":x,
                      "input":state_dict(value),"output":state_dict(target),"checker":True})
        value=target
    l,t=value
    if l!=LINEAR:
        raise AssertionError("actual geometric word has the wrong exact linear image")
    source=[decode(row["linear"]) for row in base["source"]]
    normalization=[]
    for sign,index,w in source_normalizer_words():
        state,log=EYE,[]
        for i,x in enumerate(w):
            a=source[abs(x)-1]
            target=multiply(state,a if x>0 else inverse(a))
            log.append({"operation":"right-source-matrix-multiply","position":i,"letter":x,
                        "input":integers(state),"output":integers(target),"checker":True})
            state=target
        ll=l if sign>0 else inverse(l)
        if state!=multiply(multiply(ll,source[index]),inverse(ll)):
            raise AssertionError("positive whole-source normalization word is false")
        normalization.append({"conjugator_sign":sign,"source_index":index,"source_word":list(w),
                              "target":integers(state),"steps":log})
    bp=old["augmentation_modules"]["P"]["basis"]
    br=old["augmentation_modules"]["R"]["basis"]
    phi=((1,0,-1),(0,1,2))
    targets=[tuple(tuple(Fraction(bp[j][r][k]+sum(phi[i][j]*br[i][r][k] for i in range(2)))
                         for k in range(5)) for r in range(10)) for j in range(3)]
    images=[]
    for j,b in enumerate(bp):
        image=action(l,b)
        target=tuple(tuple(sum(MODULE_MATRIX[i][j]*targets[i][r][k] for i in range(3))
                           for k in range(5)) for r in range(10))
        if image!=target:
            raise AssertionError("whole integral kernel module is not transported")
        images.append(integers(image))
    mm=sp.Matrix(MODULE_MATRIX)
    if mm.det()!=1 or any(sp.denom(x)!=1 for x in mm.inv()):
        raise AssertionError("the module transport is not an integral isomorphism")
    b=sp.Matrix(50,3,lambda i,j:sp.Rational(targets[j][i//5][i%5]))
    affine=[]
    for i,a in enumerate(source[:3]):
        v=subtract(t,action(a,t));flat=sp.Matrix([sp.Rational(x) for row in v for x in row])
        coords,params=b.gauss_jordan_solve(flat)
        if params or any(sp.denom(x)!=1 for x in coords):
            raise AssertionError("source affine displacement misses the target integral module")
        affine.append({"source_index":i,"translation":integers(v),"coordinates":[int(x) for x in coords]})
    root=Path(__file__).resolve().parents[2]
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
        "inputs":{name:sha256((root/"search"/name).read_bytes()).hexdigest()
                  for name in ("matsumoto_zero_sector.json","matsumoto_commutator_section.json","matsumoto_mixed_sections.json","matsumoto_integral_transport.json")},
        "geometric_alphabet":{"1-5":"actual raw chain G_i","6-9":"actual based pushes Q_(i-5)","10-14":"specified extensions E_(i-9)"},
        "generator_states":[{"letter":i,**state_dict(s)} for i,s in enumerate(states,1)],
        "geometric_word":list(word),"representation_steps":steps,"final_state":state_dict(value),
        "source_normalization":normalization,
        "module_transport":{"matrix":[list(row) for row in MODULE_MATRIX],"inverse":integers(mm.inv().tolist()),"determinant":1,"basis_images":images},
        "source_affine_membership":affine,
        "theorem":"An actual labelled-boundary mapping class g conjugates the COMPLETE class-two generated-subgroup images K_(1,0) and K_(1,1).",
        "claim_levels":{"finite_replays_and_memberships":"exact_external","whole_image_conjugacy":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_CLASS_TWO_COLLISION.md",
        "scope":"An actual geometric word is evaluated in the characteristic class-two outer representation. This proves subgroup-image conjugacy, not a Hurwitz path or actual fibration equivalence.",
        "not_claimed":["Hurwitz equivalence of the original mixed factorizations","Hurwitz equivalence of their ordered tuples even in this quotient",
                       "conjugacy of the full geometric factor-generated subgroups","a full mixed-word classification or all-section theorem",
                       "a complete Lean formalization or novelty"]}


def audit():return deepcopy(_audit())


def verify(data):
    if certificate_json(data)!=certificate_json(_audit()):
        raise ValueError("class-two collision artifact mismatch")
