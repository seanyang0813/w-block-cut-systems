#!/usr/bin/env python3
"""Exact finite source controls for the ordinary full boundary-stabilizer proof."""
import argparse
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import sympy as sp

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.pointed_outer import BOUNDARY_WORD, _evaluate, _generator_automorphism, reduce_closed_surface_word
from huang_hurwitz.two_boundary_groupoid import raw_word, positive_boundary_twists
from huang_hurwitz.matsumoto_two_boundary_stabilizer import push_action, deck_commutator, inner_conjugator

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("matsumoto_zero_sector.json", "matsumoto_push_sym2.json", "matsumoto_push_contraction.json")
PALINDROME = (1,2,3,4,5,5,4,3,2,1)
FULL_TWIST = (1,2,3,4,5)*6
DELTA = tuple(x for end in (5,4,3,2,1) for x in range(1,end+1))
K = (-4,3,-2)
QUADS = tuple(product(range(4), repeat=4))


def comm(a, b):
    return a*b*a.inverse()*b.inverse()


def control_word():
    q = [FreeWord.generator(i) for i in range(1,5)]
    return comm(q[0], comm(q[1], comm(q[0], q[2])))*comm(q[1], comm(q[0], comm(q[1], q[3]))).inverse()


def matrix(images):
    return sp.Matrix([[sum((1 if x > 0 else -1) for x in w.letters if abs(x) == i+1) for w in images] for i in range(4)])


def ints(a):
    return [[int(x) for x in row] for row in a.tolist()]


@lru_cache(maxsize=1)
def build():
    sym, contraction = [json.loads((ROOT/"search"/n).read_text()) for n in NAMES[1:]]
    steps = []
    braid = PALINDROME+PALINDROME+tuple(-x for x in reversed(FULL_TWIST))
    w = FreeWord.from_letters(K)*BOUNDARY_WORD.inverse()*FreeWord.from_letters(K).inverse()
    g, p, t = raw_word(braid), push_action(w.letters), positive_boundary_twists()[1]
    if g != p.compose(t.inverse()).compose(t.inverse()) or g.push_loop() != w:
        raise ValueError("full framed known stabilizer identity failed")
    steps.append({"position":0, "operation":"full-framed-braid-push-identity",
                  "input":{"braid_word":list(braid), "push_word":list(w.letters), "second_boundary_exponent":-2},
                  "output":{"braid_state":g.as_dict(), "push_state":p.as_dict(), "capping_identity":True}, "checker":True})
    r = control_word()
    relator = BOUNDARY_WORD.letters
    cycles = tuple(relator[i:]+relator[:i] for i in range(8))+tuple(BOUNDARY_WORD.inverse().letters[i:]+BOUNDARY_WORD.inverse().letters[:i] for i in range(8))
    if len({w[:2] for w in cycles}) != 16:
        raise ValueError("surface presentation is not the specified small-cancellation control")
    windows = [r.letters[i:]+r.letters[:i] for i in range(len(r.letters))]
    if reduce_closed_surface_word(r) != r or any(w[:5] == v[:5] for w in windows for v in cycles) or r.letters[0] == -r.letters[-1]:
        raise ValueError("source control is not cyclically Dehn reduced")
    a = contraction["steps"][QUADS.index((0,1,0,2))]["output"]["actual_top"]
    b = contraction["steps"][QUADS.index((1,0,1,3))]["output"]["actual_top"]
    if a != b:
        raise ValueError("source control is not cubic blind")
    steps.append({"position":1, "operation":"cyclic-dehn-cubic-kernel-control",
                  "input":{"left_bracket":[0,1,0,2], "right_bracket":[1,0,1,3]},
                  "output":{"source_word":list(r.letters), "surface_relator":list(relator),
                            "dehn_reduced":list(r.letters), "cyclic_length_five_windows":[list(w[:5]) for w in windows],
                            "maximal_relator_piece":1, "cubic_left_top":a, "cubic_right_top":b}, "checker":True})
    form = sp.Matrix(sym["steps"][0]["output"]["omega_inverse"])
    columns = []
    for i in (1,2):
        n = matrix(_generator_automorphism(i,1).images)-sp.eye(4)
        columns.append(next(n[:,j] for j in range(4) if any(n[:,j])))
    plane = sp.Matrix.hstack(*columns)
    j = matrix(_evaluate(DELTA).images)
    if (plane.T*form*plane).det() != 1 or plane.T*form*j*plane != sp.zeros(2) or j*j != sp.eye(4):
        raise ValueError("closed elliptic side exchange failed")
    steps.append({"position":2, "operation":"closed-elliptic-separating-plane-exchange",
                  "input":{"two_chain":[1,2], "half_twist_word":list(DELTA)},
                  "output":{"c_plane":ints(plane), "intersection_form":ints(form), "elliptic_matrix":ints(j),
                            "plane_form":ints(plane.T*form*plane), "cross_form":ints(plane.T*form*j*plane)}, "checker":True})
    nonnormal = FreeWord.generator(1)*BOUNDARY_WORD*FreeWord.generator(1).inverse()
    controls = [("braid",(i,)) for i in range(1,6)]+[("push",w.letters),("push",BOUNDARY_WORD.letters),
                ("push",nonnormal.letters)]+[("push",(i,)) for i in range(1,5)]
    for kind, letters in controls:
        action = raw_word(letters) if kind == "braid" else push_action(letters)
        c = deck_commutator(action)
        witness = inner_conjugator(c)
        steps.append({"position":len(steps), "operation":"exact-outer-deck-commutation",
                      "input":{"word_kind":kind, "word":list(letters)},
                      "output":{"commutator_images":[list(x.letters) for x in c.images],
                                "inner_conjugator":None if witness is None else list(witness.letters),
                                "symmetric_mod_boundary_twists":witness is not None}, "checker":True})
    return {"schema":"huang-hurwitz/matsumoto-two-boundary-stabilizer/v1",
            "relation_registry":"full-source-stabilizer-controls/v1",
            "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES}, "steps":steps,
            "claim_levels":{"finite_source_controls":"exact_external", "full_stabilizer":"exact_external"},
            "proof_reference":"reports/MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md",
            "scope":"Exact source controls; the full marked-centralizer and geometric stabilizer theorem is an ordinary proof.",
            "not_claimed":["A complete Lean proof of the geometry", "An expanded elementary Hurwitz log",
                           "Pairwise classification of all nonzero cubic-blind parameters", "Arbitrary ambient four-manifold inequivalence"]}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check", action="store_true")
    args = p.parse_args()
    path = ROOT/"search/matsumoto_two_boundary_stabilizer.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale full two-boundary stabilizer controls")
    else:
        path.write_text(text)
    print("checked full source stabilizer controls" if args.check else "generated full source stabilizer controls")
