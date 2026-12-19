"""Integral class-two data for the exact displayed section-push classification.

Positive linear-normalizer words and primitive integral outer-IA coordinates
support the ordinary all-integer kernel argument. No infinite group is
enumerated, and the matrix replay logs are not Hurwitz certificates.
"""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache, reduce
from hashlib import sha256
from math import gcd
from pathlib import Path

from .certificate import certificate_json
from .class_two_outer import (EYE, PAIRS, ZERO, action, canonical, inverse,
                              multiply, subtract)
from .matsumoto_zero_sector import audit as base_audit

SCHEMA = "huang-hurwitz/matsumoto-section-power/v1"
REGISTRY = "matsumoto-integral-outer-IA/v1"
NORMALIZER_WORDS = ((1,), (3,1,2,-1,-3), (1,2,1,2,3,3,3))
SQUARE_WORD = (1,2,3,4,1,-4,-3,-2,-1,-1)


def decode(a):
    return tuple(tuple(Fraction(*x) for x in row) for row in a)


def integers(a):
    if any(Fraction(x).denominator != 1 for row in a for x in row):
        raise ValueError("nonintegral IA or linear matrix")
    return [[int(x) for x in row] for row in a]


def content(matrices):
    return reduce(gcd,(abs(x) for a in matrices for row in integers(a) for x in row),0)


def replay(word,generators):
    state,steps = EYE,[]
    for i,x in enumerate(word):
        if type(x) is not int or not 1 <= abs(x) <= len(generators):
            raise ValueError("invalid source matrix letter")
        generator = generators[abs(x)-1]
        target = multiply(state,generator if x > 0 else inverse(generator))
        steps.append({"operation":"right-source-matrix-multiply","position":i,"letter":x,
                      "input":integers(state),"output":integers(target),"checker":True})
        state = target
    return state,steps


@lru_cache(maxsize=1)
def _audit():
    base = base_audit()
    matrices = [decode(s["linear"]) for s in base["source"]]
    p,t = decode(base["push_class_two"]["linear"]),decode(base["push_class_two"]["outer_IA"])
    pi = inverse(p)
    if matrices[3] != EYE or any(decode(s["outer_IA"]) != ZERO for s in base["source"]):
        raise AssertionError("source pure-linear hypothesis failed")
    normalization = []
    for i,(a,w) in enumerate(zip(matrices,NORMALIZER_WORDS)):
        target,steps = replay(w,matrices)
        actual = multiply(multiply(p,a),pi)
        if target != actual:
            raise AssertionError("integral source-normalizer identity failed")
        normalization.append({"source_index":i,"source_word":list(w),"target":integers(actual),"steps":steps})
    square,square_steps = replay(SQUARE_WORD,matrices)
    if square != multiply(p,p) or action(p,t) != t:
        raise AssertionError("normalizer reverse-inclusion control failed")
    differences = [subtract(t,action(a,t)) for a in matrices]
    ds = [integers(a) for a in differences]
    if content(differences) != 1 or ds[1][2][0] != 1:
        raise AssertionError("the integral augmentation image is not primitive in content")
    inner,pivots = [],[]
    for k in range(5):
        value = tuple(tuple(int(a == k and b == j)-int(b == k and a == j) for j in range(5)) for a,b in PAIRS)
        if canonical(value) != ZERO:
            raise AssertionError("inner lattice is not killed exactly")
        i = (k+1)%5
        coordinate = [PAIRS.index(tuple(sorted((k,i)))),i]
        inner.append(integers(value))
        pivots.append({"row":coordinate[0],"column":coordinate[1],"value":1 if k < i else -1})
    pivot_set = {(x["row"],x["column"]) for x in pivots}
    for i in range(10):
        for j in range(5):
            if (i,j) not in pivot_set:
                unit = tuple(tuple(int(a == i and b == j) for b in range(5)) for a in range(10))
                if canonical(unit) != unit:
                    raise AssertionError("canonical complement is not integral identity")
    samples = []
    for n in (-16,-8,-4,-3,-2,-1,0,1,2,3,4,8,16,10**12):
        scaled = [tuple(tuple(n*x for x in row) for row in d) for d in differences]
        samples.append({"exponent":n,"seed_content":content(scaled),"unit_coordinate":n})
        if samples[-1]["seed_content"] != abs(n):
            raise AssertionError("content scaling failed")
    path = Path(__file__).resolve().parents[2]/"search/matsumoto_zero_sector.json"
    return {"schema":SCHEMA,"relation_registry":REGISTRY,"base_audit_sha256":sha256(path.read_bytes()).hexdigest(),
            "normalization":normalization,"square":{"source_word":list(SQUARE_WORD),"target":integers(square),"steps":square_steps},
            "integral_outer_IA":{"inner_generators":inner,"unit_pivots":pivots,"complement_rank":45,
                                 "statement":"Only the outer-IA kernel is an intrinsic integral lattice; no integral splitting of the full automorphism extension is assumed."},
            "source_differences":ds,"seed_content":1,"primitive_witness":{"source_index":1,"row":2,"column":0,"value":1},
            "content_samples":samples,
            "kernel_formula":"image(<F,F^(P^n)>) intersect outer_IA = n D_H(T); D_H(T)=span_Z{T-rho(h)T:h in the integral source linear group}",
            "claim_levels":{"finite_integral_algebra":"exact_external","displayed_family_classification":"exact_external"},
            "proof_reference":"reports/MATSUMOTO_SECTION_PUSH_POWER_CLASSIFICATION.md",
            "scope":"Finite integral identities plus an ordinary whole-image kernel/content proof classify the displayed family by |n|. Matrix multiplication logs are not Hurwitz certificates or formal geometric proofs.",
            "not_claimed":["normalization of the full mapping-class factor subgroup by P","a classification of all sections or arbitrary factorwise lifts",
                           "arbitrary ambient section inequivalence","different underlying unsectioned fibrations","a complete Lean theorem or novelty"]}


def audit():
    return deepcopy(_audit())


def verify(data):
    if certificate_json(data) != certificate_json(_audit()):
        raise ValueError("integral section-push classification audit mismatch")
