#!/usr/bin/env python3
"""Stdlib replay of finite hypotheses for the ordinary all-level theorem.

Actual tuple groupoids and recursive GROUP series replace the producer's
project models and expanded-word Magnus multiplication.
"""
from functools import lru_cache
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
V = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_two_boundary_stabilizer.py"))
Z,F = V["Z"],V["F"]
red,inv,sub,mul,pinv = (Z[k] for k in ("red","inv","sub","pmul","pinv"))
exact,fields = F["exact"],F["fields"]
SIGNED = tuple(x for i in range(1,5) for x in (i,-i))
NAMES = ("matsumoto_zero_sector.json","matsumoto_two_boundary_stabilizer.json")
WEIGHTS = [1,1,1,1,2]


def vector(w):
    return [sum(1 if x > 0 else -1 for x in w if abs(x) == i) for i in range(1,6)]


def linear(g):
    return list(map(list,zip(*(vector(w) for w in g[0]))))


def polynomial_product(a,b,limit):
    out = {}
    for u,x in a.items():
        for v,y in b.items():
            if len(u)+len(v) <= limit:
                out[u+v] = out.get(u+v,0)+x*y
    return {w:x for w,x in out.items() if x}


def polynomial_inverse(a,limit):
    if a.get(()) != 1:
        raise ValueError("expected a unit-augmentation source series")
    higher = {w:x for w,x in a.items() if w}
    out,term = {():1},{():1}
    for j in range(1,limit+1):
        term = polynomial_product(term,higher,limit)
        for w,x in term.items():
            out[w] = out.get(w,0)+(-1)**j*x
    return {w:x for w,x in out.items() if x}


def terms(p):
    return [{"indices":list(w),"coefficient":n} for w,n in sorted(p.items())]


@lru_cache(maxsize=1)
def expected_steps():
    qs,steps = V["pushes"](),[]
    cap = Z["ID"][:4]+(Z["B"],)
    for x in SIGNED:
        q = qs[x] if x > 0 else pinv(qs[-x])
        a,l = inv(q[2]),linear(q)
        capped = tuple(sub(w,cap) for w in q[0][:4])
        if capped != Z["ID"][:4] or q[0][4] != (5,) or [row[:4] for row in l[:4]] != [[int(i == j) for j in range(4)] for i in range(4)]:
            raise ValueError("actual signed push does not raise the declared weight")
        if vector(a)[:4] != [(1 if x > 0 else -1)*int(i == abs(x)) for i in range(1,5)]:
            raise ValueError("inverse arc does not have the declared source leading loop")
        steps.append({"position":len(steps),"operation":"actual-weighted-push-generator",
                      "input":{"source_push_letter":x,"fiber_weights":WEIGHTS,"connecting_arc":"unchanged; inverse arc a=c^-1"},
                      "output":{"full_state":Z["pdict"](q),"linear":l,"capped_images":[list(w) for w in capped],
                                "inverse_arc":list(a),"inverse_arc_weight_one":vector(a)[:4],
                                "based_shift_lower_bound":1,"arc_operator_shift_lower_bound":1},"checker":True})
    g,h = qs[1],qs[2]
    gh = mul(g,h)
    a = red(inv(g[2])+sub(inv(h[2]),g[0]))
    if inv(gh[2]) != a:
        raise ValueError("full inverse-arc composition convention failed")
    steps.append({"position":len(steps),"operation":"inverse-arc-filtered-composition-law",
                  "input":{"left_push":1,"right_push":2,"operator":"S_(A,a)(f)=a*A(f)"},
                  "output":{"product_state":Z["pdict"](gh),"inverse_arc":list(a),"law":"a_gh=a_g*A_g(a_h)"},"checker":True})
    c = mul(mul(mul(g,h),pinv(g)),pinv(h))
    av = vector(inv(c[2]))
    if linear(c) != [[int(i == j) for j in range(5)] for i in range(5)] or av != [0,0,0,0,-2]:
        raise ValueError("omitted-arc negative control failed")
    steps.append({"position":len(steps),"operation":"ordinary-degree-one-arc-retention-control",
                  "input":{"source_word":[1,2,-1,-2]},
                  "output":{"full_state":Z["pdict"](c),"based_linear":linear(c),"inverse_arc_linear":av,
                            "based_identity_does_not_mean_groupoid_identity":True},"checker":True})
    b = Z["B"]
    cycles = [w[i:]+w[:i] for w in (b,inv(b)) for i in range(8)]
    if len(set(w[:2] for w in cycles)) != 16 or any(not any(abs(x) > 2 for x in w[:5]) for w in cycles):
        raise ValueError("the specified free pair need not survive closed capping")
    steps.append({"position":len(steps),"operation":"closed-free-pair-Dehn-control",
                  "input":{"surface_relator":list(b),"source_pair":[1,2]},
                  "output":{"symmetrized_relators":[list(w) for w in cycles],"maximal_piece":1,
                            "every_length_five_window_uses_omitted_generator":True},"checker":True})
    limit = 8
    a,u,w = {():1,(0,):1},{():1,(1,):1},(2,)
    ai = polynomial_inverse(a,limit)
    for k in range(1,9):
        leading = {m:x for m,x in u.items() if len(m) == k}
        formula = {(0,)*(k-1-j)+(1,)+(0,)*j:(-1)**j*comb(k-1,j) for j in range(k)}
        if any(m and len(m) < k for m in u) or leading != formula:
            raise ValueError("source group-series recursion disagrees with the all-k leading formula")
        steps.append({"position":len(steps),"operation":"recursive-source-leading-term-control",
                      "input":{"source_depth":k},
                      "output":{"source_word":list(w),"leading_terms":terms(leading),"lower_terms_zero":True,
                                "primitive_coordinate":list((0,)*(k-1)+(1,)),"primitive_coefficient":1},"checker":True})
        if k < 8:
            u = polynomial_product(polynomial_product(polynomial_product(a,u,limit),ai,limit),polynomial_inverse(u,limit),limit)
            w = red((1,)+w+(-1,)+inv(w))
    return steps


def verify(data):
    header = {"schema":"huang-hurwitz/matsumoto-weighted-push-filtration/v1",
              "relation_registry":"weighted-paired-push-filtration/v1",
              "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
              "fiber_weights":WEIGHTS,"depth_rule":{"ordinary_level":"r>=1","class_upper_bound":"2*r","killed_source_depth":"2*r+1"},
              "witness_recipe":{"initial_source_word":[2],"recurrence":"u_(k+1)=[Q1,u_k]","level_depth":"2*r+1"},
              "finite_source_depths_checked":list(range(1,9)),
              "claim_levels":{"exact_generator_and_source_controls":"exact_external","all_level_bound_and_geometry":"exact_external"},
              "proof_reference":"reports/MATSUMOTO_NO_FINITE_SECTION_CUTOFF.md",
              "scope":"Finite exact hypotheses and conventions; all-level filtered-operator and geometric arguments are ordinary proofs.",
              "not_claimed":["A sharp class formula at every level","One fixed pair invisible at all levels",
                             "Pairwise classification of all nonzero witnesses","A complete Lean proof of the geometry",
                             "New higher-degree surface-quotient searches","Arbitrary ambient four-manifold inequivalence"]}
    try:
        fields(data,(*header,"steps"))
        for k,value in header.items():
            exact(data[k],value,"invalid weighted-push header, quantifier or proof scope")
        exact(data["steps"],expected_steps(),"invalid weighted hypothesis, inverse arc, word or tensor control")
    except (KeyError,IndexError,TypeError,StopIteration) as exc:
        raise ValueError("malformed weighted paired-push artifact") from exc
    return {"signed_actual_generators":8,"paired_arc_controls":2,"source_leading_depths":8,
            "operations":19,"scope":"finite hypotheses and conventions; not a formal all-level proof"}


if __name__ == "__main__":
    data = json.loads((ROOT/"search/matsumoto_weighted_push_filtration.json").read_text())
    print("PASS independent weighted paired-push controls:",verify(data))
    print("Scope: finite exact hypotheses; all-level operator, Dehn and geometric arguments remain ordinary proofs.")
