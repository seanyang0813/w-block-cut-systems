#!/usr/bin/env python3
"""Independent sparse-polynomial degree-three audit; Python stdlib only.

Uses dictionary convolution/substitution, not the dense producer's formulas.
The existing independent exact free/orbifold word kernel supplies primitives.
This is a finite diagnostic, not a Hurwitz or full-subgroup certificate.
"""
from functools import lru_cache
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product as cartesian
import json
from math import gcd
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
K = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_zero_sector.py"))
ONE = {(): 1}
MONOMIALS = tuple(m for d in (1,2,3) for m in cartesian(range(1,6), repeat=d))


def plus(*polynomials):
    result = {}
    for polynomial in polynomials:
        for m, x in polynomial.items():
            result[m] = result.get(m, 0)+x
    return {m: x for m, x in result.items() if x}


def scale(p, c):
    return {m: c*x for m, x in p.items() if c*x}


def multiply(a, b):
    result = {}
    aa = [[(m,x) for m,x in a.items() if len(m) == d] for d in range(4)]
    bb = [[(m,x) for m,x in b.items() if len(m) == d] for d in range(4)]
    for d in range(4):
        for e in range(4-d):
            for m, x in aa[d]:
                for n, y in bb[e]:
                    result[m+n] = result.get(m+n, 0)+x*y
    return {m: x for m, x in result.items() if x}


def invert(value):
    a = plus(value, scale(ONE, -1))
    square = multiply(a, a)
    return plus(ONE, scale(a, -1), square, scale(multiply(square, a), -1))


def scan(word):
    out = ONE
    for x in word:
        if type(x) is not int or not 1 <= abs(x) <= 5:
            raise ValueError("bad free letter")
        j = abs(x)
        generator = {():1, (j,):1} if x > 0 else {():1, (j,):-1, (j,j):1, (j,j,j):-1}
        out = multiply(out, generator)
    return out


@lru_cache(maxsize=64)
def table(frozen_images):
    aug = tuple({m:x for m,x in p if m} for p in frozen_images)
    result = {(): ONE}
    for m in MONOMIALS:
        result[m] = multiply(result[m[:-1]], aug[m[-1]-1])
    return result


def apply(value, images):
    substitutions = table(tuple(tuple(sorted(p.items())) for p in images))
    return plus(*(scale(substitutions[m], x) for m, x in value.items()))


GEN = tuple({():1, (i,):1} for i in range(1,6))
IDENTITY = (GEN, GEN, ONE)


def compose(left, right):
    a, ai, c = left
    b, bi, d = right
    return (tuple(apply(w, a) for w in b), tuple(apply(w, bi) for w in ai), multiply(c, apply(d, a)))


def inverse(value):
    a, ai, c = value
    return ai, a, apply(invert(c), ai)


def fold(word, states):
    out = IDENTITY
    for x in word:
        if type(x) is not int or not 1 <= abs(x) <= len(states):
            raise ValueError("bad geometric letter")
        out = compose(out, states[abs(x)-1] if x > 0 else inverse(states[-x-1]))
    return out


def encode(actual):
    a, b, c = actual
    forward = K["old_action"](actual)
    backward = K["comp"](K["OLD"], K["comp"](b, K["NEW"]))
    arc = K["sub"](K["inv"](c), K["OLD"])
    return tuple(scan(w) for w in forward), tuple(scan(w) for w in backward), scan(arc)


def pd(value):
    return [value.get(m, 0) for m in MONOMIALS]


def state_dict(value):
    a, b, c = value
    return {"images":[pd(w) for w in a], "inverse_images":[pd(w) for w in b], "inverse_arc":pd(c)}


def lower(value):
    a, ai, arc = value
    pairs = K["PAIRS"]
    linear = [[w.get((i,),0) for w in a] for i in range(1,6)]
    central = [[Q(w.get((i+1,j+1),0)-w.get((j+1,i+1),0),2) for w in a] for i,j in pairs]
    based = K["mul"](central, K["inverse"](linear))
    return {"linear":linear, "based_IA":K["serial"](based),
        "inverse_arc":{"homology":[arc.get((i,),0) for i in range(1,6)],
            "central":[[x.numerator,x.denominator] for i,j in pairs
                       for x in (Q(arc.get((i+1,j+1),0)-arc.get((j+1,i+1),0),2),)]}}


def witness(value):
    if lower(value) != lower(IDENTITY) or value == IDENTITY:
        raise ValueError("not a new cubic residual")
    differences = [(i+1,m,x) for i,(a,b) in enumerate(zip(value[0],GEN))
                   for m in MONOMIALS for x in (a.get(m,0)-b.get(m,0),) if x]
    if not differences or any(len(m) != 3 for i,m,x in differences):
        raise ValueError("bad leading degree")
    i,m,x = differences[0]
    return {"generator":i, "monomial":list(m), "coefficient":x,
            "based_content":gcd(*(x for i,m,x in differences))}


@lru_cache(maxsize=1)
def expected():
    previous = json.loads((ROOT/"search/matsumoto_framed_collision.json").read_text())
    raw, ext, mul, inv = (K[name] for name in ("raw","extension","pmul","pinv"))
    q4 = mul(mul(ext(4), inv(mul(raw(5), ext(-5)))), ext(-4))
    pushes = {4:q4}
    for i in (3,2,1):
        pushes[i] = mul(mul(ext(i), pushes[i+1]), ext(-i))
    actual = tuple(raw(i) for i in range(1,6))+tuple(pushes[i] for i in range(1,5))+tuple(ext(i) for i in range(1,6))
    states = tuple(map(encode, actual))
    pword = K["sub"]((5,), K["OLD"])
    bword = K["sub"](K["SECOND"], K["OLD"])
    for s, g in zip(states, actual):
        if inverse(s) != encode(inv(g)) or compose(s,inverse(s)) != IDENTITY:
            raise ValueError("primitive inverse failed")
        if apply(scan(pword),s[0]) != scan(pword) or apply(scan(bword),s[0]) != multiply(multiply(invert(s[2]),scan(bword)),s[2]):
            raise ValueError("primitive boundary failed")
    conj = lambda a,b:K["red"](a+b+K["inv"](a))
    words = (conj((1,2,3,4),(5,)),conj((1,1,2,3),(4,)),conj((2,1,1,2),(3,)),(2,1)*6)
    source = tuple(encode(K["raw_word"](w)) for w in words)
    if any(s != fold(w,states[:5]) for s,w in zip(source,words)):
        raise ValueError("source literal word failed")
    P = (5,)
    first = K["pair"](tuple(P+w+(-5,) for w in K["ID"][:4])+((5,),),
                      tuple((-5,)+w+P for w in K["ID"][:4])+((5,),), P)
    second = K["pair"](K["ID"],K["ID"],K["inv"](K["SECOND"]))
    units = tuple(map(encode,(first,second)))
    if units[0] == units[1] or any(s == IDENTITY for s in units) or fold((1,2,3,4)*2,source) != compose(*units):
        raise ValueError("unit boundary product failed")
    j = fold((1,2,3,4),source)
    c = source[3]
    comm = compose(compose(compose(j,c),inverse(j)),inverse(c))
    boundary_word = (4,5)*6+(-1,-2)*6
    if comm != fold(boundary_word,states[:5]):
        raise ValueError("capping control failed")
    g = IDENTITY
    for i,x in enumerate(previous["geometric_word"]):
        g = compose(g,states[abs(x)-1] if x > 0 else inverse(states[-x-1]))
        if lower(g) != previous["framed_steps"][i]["output"]:
            raise ValueError("class-two prefix projection failed")
    if compose(g,inverse(g)) != IDENTITY:
        raise ValueError("conjugator inverse failed")
    J = (1,2,3,4)
    target = J+(1,)+K["inv"](J)+(-1,1)
    residual = compose(compose(compose(g,source[0]),inverse(g)),inverse(fold(target,source)))
    p = states[5]
    r = fold((1,2,-1,-2),states[5:9])
    pr = compose(p,r)
    left = compose(compose(p,c),inverse(p))
    right = compose(compose(pr,c),inverse(pr))
    if left != right:
        raise ValueError("separating-factor control failed")
    primitives = []
    for i,(a,s) in enumerate(zip(actual,states),1):
        primitives.append({"letter":i,"old_images":[list(w) for w in K["old_action"](a)],
            "old_inverse_images":[list(w) for w in K["comp"](K["OLD"],K["comp"](a[1],K["NEW"]))],
            "old_inverse_arc":list(K["sub"](K["inv"](a[2]),K["OLD"])),"state":state_dict(s)})
    return {"schema":"huang-hurwitz/matsumoto-degree-three-diagnostic/v1",
        "relation_registry":"integral-magnus-three-two-object/v1",
        "inputs":{name:sha256((ROOT/"search"/name).read_bytes()).hexdigest() for name in
                  ("matsumoto_framed_collision.json","matsumoto_class_two_collision.json")},
        "coordinates":{"basis":"old a_i=x_i*x_6, rank five",
            "series":"augmentation coefficients, lexicographic degrees 1,2,3; x_i maps to 1+X_i",
            "arc":"inverse of the connecting-arc prefix, with both boundary units retained"},
        "primitives":primitives,"source_words":[list(w) for w in words],
        "source_states":[state_dict(s) for s in source],"boundary_units":[state_dict(s) for s in units],
        "separating_source":{"state":state_dict(c),"witness":witness(c)},
        "raw_capping_control":{"chain_word":list(boundary_word),"state":state_dict(comm),"witness":witness(comm)},
        "known_conjugator":{"word":previous["geometric_word"],"endpoint":state_dict(g),
            "class_two_prefixes_checked":len(previous["geometric_word"])},
        "fixed_source_relation":{"source_index":0,"target_word":list(target),"residual":state_dict(residual),
            "witness":witness(residual),
            "interpretation":"One old source-word expression does not persist unchanged; this is not failure of subgroup membership."},
        "separating_factor_blindness":{"P_c_P_inverse":state_dict(left),"PR_c_PR_inverse":state_dict(right),
            "equal":True,"interpretation":"The two mixed factorizations still have identical separating factors at this truncation."},
        "claim_levels":{"finite_integer_diagnostics":"exact_external"},
        "scope":"Finite representation diagnostics, not a Hurwitz certificate, exhaustive search or complete higher-image-kernel calculation.",
        "not_claimed":["Failure of all conjugators","Failure of the known g to conjugate the whole degree-three subgroups",
            "Hurwitz or fibration inequivalence of the mixed pair","A full degree-three image-kernel presentation",
            "A complete Lean formalization or novelty"]}


def verify(data):
    if json.dumps(data,sort_keys=True,separators=(",",":"),allow_nan=False) != json.dumps(expected(),sort_keys=True,separators=(",",":"),allow_nan=False):
        raise ValueError("degree-three diagnostic differs from independent computation")
    return {"actual_primitives":14,"framed_prefix_projections":225,"new_cubic_controls":3,
            "separating_factors_equal":True,"claim":"finite diagnostics only"}


if __name__ == "__main__":
    data = json.loads((ROOT/"search/matsumoto_degree_three.json").read_text())
    print("PASS independent degree-three diagnostics:",verify(data))
    print("Scope: no whole higher-image-kernel, subgroup nonconjugacy or Hurwitz theorem is certified.")
