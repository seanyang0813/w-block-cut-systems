#!/usr/bin/env python3
"""Finite generator/arc and source controls for the ordinary all-level proof."""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_nilpotent import magnus
from huang_hurwitz.matsumoto_weighted_push import FIBER_WEIGHTS, source_word, leading_tensor
from huang_hurwitz.two_boundary_groupoid import B, F, push_basis

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("matsumoto_zero_sector.json","matsumoto_two_boundary_stabilizer.json")
SIGNED = tuple(x for i in range(1,5) for x in (i,-i))


def vector(w):
    return [sum(1 if x > 0 else -1 for x in w.letters if abs(x) == i) for i in range(1,6)]


def linear(g):
    return list(map(list,zip(*(vector(w) for w in g.forward.images))))


def terms(p):
    return [{"indices":list(w),"coefficient":n} for w,n in sorted(p.items())]


@lru_cache(maxsize=1)
def build():
    qs, steps = push_basis(), []
    for x in SIGNED:
        q = qs[x-1] if x > 0 else qs[-x-1].inverse()
        a = q.arc.inverse()
        l = linear(q)
        if q.cap_images() != F[:4] or q.forward.images[4] != F[4] or [r[:4] for r in l[:4]] != [[int(i == j) for j in range(4)] for i in range(4)]:
            raise ValueError("signed actual push fails the filtered-generator hypotheses")
        steps.append({"position":len(steps),"operation":"actual-weighted-push-generator",
                      "input":{"source_push_letter":x,"fiber_weights":list(FIBER_WEIGHTS),"connecting_arc":"unchanged; inverse arc a=c^-1"},
                      "output":{"full_state":q.as_dict(),"linear":l,"capped_images":[list(w.letters) for w in q.cap_images()],
                                "inverse_arc":list(a.letters),"inverse_arc_weight_one":vector(a)[:4],
                                "based_shift_lower_bound":1,"arc_operator_shift_lower_bound":1},"checker":True})
    g,h = qs[:2]
    gh = g.compose(h)
    a = g.arc.inverse()*g.forward.apply(h.arc.inverse())
    if gh.arc.inverse() != a:
        raise ValueError("inverse-arc operator has the wrong composition order")
    steps.append({"position":len(steps),"operation":"inverse-arc-filtered-composition-law",
                  "input":{"left_push":1,"right_push":2,"operator":"S_(A,a)(f)=a*A(f)"},
                  "output":{"product_state":gh.as_dict(),"inverse_arc":list(a.letters),"law":"a_gh=a_g*A_g(a_h)"},"checker":True})
    c = g.compose(h).compose(g.inverse()).compose(h.inverse())
    v = vector(c.arc.inverse())
    if linear(c) != [[int(i == j) for j in range(5)] for i in range(5)] or v != [0,0,0,0,-2]:
        raise ValueError("the based-only false-bound control changed")
    steps.append({"position":len(steps),"operation":"ordinary-degree-one-arc-retention-control",
                  "input":{"source_word":[1,2,-1,-2]},
                  "output":{"full_state":c.as_dict(),"based_linear":linear(c),"inverse_arc_linear":v,
                            "based_identity_does_not_mean_groupoid_identity":True},"checker":True})
    b = B.letters
    bi = B.inverse().letters
    cycles = [w[i:]+w[:i] for w in (b,bi) for i in range(8)]
    if len({w[:2] for w in cycles}) != 16 or any(all(abs(i) in (1,2) for i in w[:5]) for w in cycles):
        raise ValueError("the closed surface Dehn proof does not preserve the free source pair")
    steps.append({"position":len(steps),"operation":"closed-free-pair-Dehn-control",
                  "input":{"surface_relator":list(b),"source_pair":[1,2]},
                  "output":{"symmetrized_relators":[list(w) for w in cycles],"maximal_piece":1,
                            "every_length_five_window_uses_omitted_generator":True},"checker":True})
    for k in range(1,9):
        w = source_word(k)
        series = magnus(w.letters,k)
        actual = {m:n for m,n in series.items() if len(m) == k}
        if any(m and len(m) < k for m in series) or actual != leading_tensor(k):
            raise ValueError("recursive source witness has incorrect depth or leading tensor")
        steps.append({"position":len(steps),"operation":"recursive-source-leading-term-control",
                      "input":{"source_depth":k},
                      "output":{"source_word":list(w.letters),"leading_terms":terms(actual),"lower_terms_zero":True,
                                "primitive_coordinate":list((0,)*(k-1)+(1,)),"primitive_coefficient":1},"checker":True})
    return {"schema":"huang-hurwitz/matsumoto-weighted-push-filtration/v1",
            "relation_registry":"weighted-paired-push-filtration/v1",
            "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
            "fiber_weights":list(FIBER_WEIGHTS),"depth_rule":{"ordinary_level":"r>=1","class_upper_bound":"2*r","killed_source_depth":"2*r+1"},
            "witness_recipe":{"initial_source_word":[2],"recurrence":"u_(k+1)=[Q1,u_k]","level_depth":"2*r+1"},
            "steps":steps,"finite_source_depths_checked":list(range(1,9)),
            "claim_levels":{"exact_generator_and_source_controls":"exact_external","all_level_bound_and_geometry":"exact_external"},
            "proof_reference":"reports/MATSUMOTO_NO_FINITE_SECTION_CUTOFF.md",
            "scope":"Finite exact hypotheses and conventions; all-level filtered-operator and geometric arguments are ordinary proofs.",
            "not_claimed":["A sharp class formula at every level","One fixed pair invisible at all levels",
                           "Pairwise classification of all nonzero witnesses","A complete Lean proof of the geometry",
                           "New higher-degree surface-quotient searches","Arbitrary ambient four-manifold inequivalence"]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    args = p.parse_args()
    path = ROOT/"search/matsumoto_weighted_push_filtration.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale weighted paired-push artifact")
    else:
        path.write_text(text)
    print("checked weighted paired-push hypotheses" if args.check else "generated weighted paired-push hypotheses")
