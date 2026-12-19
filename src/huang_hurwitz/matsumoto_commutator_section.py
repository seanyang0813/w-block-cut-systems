"""Actual IA boundary commutator and exact rational augmentation modules."""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

import sympy as sp

from .certificate import certificate_json
from .class_two_outer import EYE, ZERO, action, encode, inverse, multiply, subtract
from .matsumoto_section_power import content,decode,integers
from .matsumoto_zero_sector import audit as base_audit
from .two_boundary_groupoid import BoundaryAction,F,old_action,push_basis

SCHEMA = "huang-hurwitz/matsumoto-commutator-section/v1"
REGISTRY = "matsumoto-IA-commutator-module/v1"


def rationals(a):
    return [[[int(sp.numer(x)),int(sp.denom(x))] for x in row] for row in a]


def module_data(t,matrices,origins):
    seeds = [subtract(t,action(a,t)) for a in matrices]
    basis = []
    for seed,word in origins:
        h = EYE
        for x in word:
            a = matrices[abs(x)-1]
            h = multiply(h,a if x > 0 else inverse(a))
        basis.append(action(h,seeds[seed]))
    b = sp.Matrix(50,len(basis),lambda i,j:sp.Rational(basis[j][i//5][i%5]))
    pivots = tuple(b.T.rref()[1])
    if len(pivots) != len(basis):
        raise AssertionError("proposed orbit basis is dependent")
    minor = b[list(pivots),:]
    def coordinates(value):
        v = sp.Matrix([sp.Rational(x) for row in value for x in row])
        c = minor.inv()*v[list(pivots),:]
        if b*c != v:
            raise AssertionError("proposed module is not stable or misses a seed")
        return tuple(c)
    seed_coordinates = [coordinates(s) for s in seeds]
    actions = []
    for x in (1,2,3,-1,-2,-3):
        a = matrices[abs(x)-1]
        a = a if x > 0 else inverse(a)
        columns = [coordinates(action(a,v)) for v in basis]
        actions.append({"source_letter":x,"matrix":rationals(tuple(zip(*columns)))})
    if any(sp.denom(x) != 1 for row in seed_coordinates for x in row) or any(pair[1] != 1 for a in actions for row in a["matrix"] for pair in row):
        raise AssertionError("the proposed integral module basis is not closed integrally")
    return {"rank":len(basis),"basis":[integers(v) for v in basis],
            "integral_module_basis":True,
            "origins":[{"seed_source_index":seed,"source_word":list(word)} for seed,word in origins],
            "pivot_rows":list(pivots),"pivot_minor_determinant":[int(minor.det().p),int(minor.det().q)],
            "seed_coordinates":rationals(seed_coordinates),"generator_actions":actions}


@lru_cache(maxsize=1)
def _audit():
    base = base_audit()
    q = push_basis()
    value,steps = BoundaryAction.identity(),[]
    for i,x in enumerate((1,2,-1,-2)):
        target = value.compose(q[abs(x)-1] if x > 0 else q[-x-1].inverse())
        steps.append({"operation":"right-based-push-compose","position":i,"letter":x,
                      "input":value.as_dict(),"output":target.as_dict(),"checker":True})
        value = target
    if value.cap_images() != F[:4] or value.push_loop().letters != (1,2,-1,-2):
        raise AssertionError("the actual based commutator push was not recovered")
    linear,s = encode(old_action(value))
    if linear != EYE or s == ZERO:
        raise AssertionError("the commutator is not a nonzero outer-IA element")
    matrices = [decode(x["linear"]) for x in base["source"]]
    differences = [subtract(s,action(a,s)) for a in matrices]
    if content(differences) != 1:
        raise AssertionError("the IA commutator augmentation lost primitive content")
    t = decode(base["push_class_two"]["outer_IA"])
    modules = {"P":module_data(t,matrices,((1,()),(2,()),(1,(1,)))),
               "R":module_data(s,matrices,((1,()),(2,())))}
    combined = modules["P"]["basis"]+modules["R"]["basis"]
    combined_rank = sp.Matrix(50,5,lambda i,j:combined[j][i//5][i%5]).rank()
    if combined_rank != 5:
        raise AssertionError("the two displayed modules have a nonzero rational intersection")
    witness = next((i,j,k,int(x)) for i,a in enumerate(differences) for j,row in enumerate(a) for k,x in enumerate(row) if abs(x)==1)
    samples = []
    for n in (-16,-8,-4,-2,-1,0,1,2,3,4,8,16,10**12):
        scaled = [tuple(tuple(n*x for x in row) for row in a) for a in differences]
        samples.append({"exponent":n,"kernel_content":content(scaled),"kernel_rank":2 if n else 0})
    root = Path(__file__).resolve().parents[2]
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
            "inputs":{name:sha256((root/"search"/name).read_bytes()).hexdigest()
                      for name in ("matsumoto_zero_sector.json","matsumoto_section_power.json")},
            "groupoid_steps":steps,"commutator":value.as_dict(),"based_loop":[1,2,-1,-2],
            "old_images":[list(w.letters) for w in old_action(value).images],"linear":integers(linear),"outer_IA":integers(s),
            "factorwise_integral_homology_unchanged":all(multiply(multiply(linear,a),inverse(linear))==a for a in matrices),
            "source_differences":[integers(a) for a in differences],"kernel_seed_content":1,
            "primitive_witness":{"source_index":witness[0],"row":witness[1],"column":witness[2],"value":witness[3]},
            "augmentation_modules":modules,"combined_module_rank":int(combined_rank),"power_controls":samples,
            "classification":"For the union of displayed P and R power families: common zero; otherwise (integral outer-IA rank, content)=(3,|n|) for P and (2,|n|) for R.",
            "claim_levels":{"exact_algebra_and_module_ranks":"exact_external","section_family_classification":"exact_external"},
            "proof_reference":"reports/MATSUMOTO_HOMOLOGY_INVISIBLE_SECTIONS.md",
            "scope":"Actual groupoid replay and exact rational seed/orbit/closure data; infinite whole-kernel and section deductions remain ordinary proofs, not a full formalization.",
            "not_claimed":["classification of mixed P^a R^b words","classification of all sections or arbitrary factorwise lifts",
                           "arbitrary ambient section inequivalence","new underlying unsectioned fibrations","a complete Lean theorem or novelty"]}


def audit():
    return deepcopy(_audit())


def verify(data):
    if certificate_json(data) != certificate_json(_audit()):
        raise ValueError("homology-invisible section audit mismatch")
