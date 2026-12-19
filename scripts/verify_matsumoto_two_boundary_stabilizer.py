#!/usr/bin/env python3
"""Stdlib exact controls; NOT a formal proof of the marked-surface geometry."""
from functools import lru_cache
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
Z = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_zero_sector.py"))
C = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_push_contraction.py"))
F = C["F"]
exact, fields = F["exact"], F["fields"]
red, inv, sub, comp, mul, pinv = (Z[k] for k in ("red","inv","sub","comp","pmul","pinv"))
ID, B = Z["ID"], Z["B"]
K = (-4,3,-2)
PALINDROME = (1,2,3,4,5,5,4,3,2,1)
FULL_TWIST = (1,2,3,4,5)*6
DELTA = tuple(x for end in (5,4,3,2,1) for x in range(1,end+1))
NAMES = ("matsumoto_zero_sector.json","matsumoto_push_sym2.json","matsumoto_push_contraction.json")


def comm_word(a, b):
    return red(a+b+inv(a)+inv(b))


@lru_cache(maxsize=1)
def pushes():
    q4 = mul(mul(Z["extension"](4),pinv(mul(Z["raw"](5),Z["extension"](-5)))),Z["extension"](-4))
    out = {4:q4}
    for i in (3,2,1):
        out[i] = mul(mul(Z["extension"](i),out[i+1]),Z["extension"](-i))
    for i, q in out.items():
        cap = ID[:4]+(B,)
        if tuple(sub(w,cap) for w in q[0][:4]) != ID[:4] or sub(inv(q[2]),cap) != (i,):
            raise ValueError("actual source push basis failed")
    return out


def push_word(w):
    out = Z["IDENTITY"]
    for x in w:
        out = mul(out,pushes()[x] if x > 0 else pinv(pushes()[-x]))
    return out


def cyclic_reduce(w):
    w, prefix = red(w), ()
    while len(w) > 1 and w[0] == -w[-1]:
        prefix += w[:1]
        w = w[1:-1]
    return prefix,w


def inner_witness(images):
    v, core = cyclic_reduce(images[0])
    if core != (1,):
        return None
    t, core2 = cyclic_reduce(red(inv(v)+images[1]+v))
    if core2 != (2,) or any(abs(x) != 1 for x in t):
        return None
    w = red(v+t)
    if any(y != red(w+(i,)+inv(w)) for i,y in enumerate(images,1)):
        return None
    return w


def sym_control(kind, w):
    g = Z["raw_word"](w) if kind == "braid" else push_word(w)
    a = Z["old_action"](g)
    ai = Z["old_action"](pinv(g))
    d = tuple((-i,) for i in range(1,6))
    commutator = comp(comp(comp(a,d),ai),d)
    witness = inner_witness(commutator)
    return {"commutator_images":[list(x) for x in commutator],
            "inner_conjugator":None if witness is None else list(witness),
            "symmetric_mod_boundary_twists":witness is not None}


def mat(images):
    return [[sum(1 if x > 0 else -1 for x in w if abs(x) == i+1) for w in images] for i in range(4)]


@lru_cache(maxsize=1)
def expected_steps():
    steps = []
    braid = PALINDROME+PALINDROME+inv(FULL_TWIST)
    w = red(K+inv(B)+inv(K))
    g,p = Z["raw_word"](braid),push_word(w)
    boundary = Z["pair"](ID,ID,inv(Z["SECOND"]))
    if mul(mul(p,pinv(boundary)),pinv(boundary)) != g:
        raise ValueError("independent full framed identity failed")
    cap = ID[:4]+(B,)
    if tuple(sub(x,cap) for x in g[0][:4]) != ID[:4] or sub(inv(g[2]),cap) != w:
        raise ValueError("capping identity or based push loop failed")
    steps.append({"position":0,"operation":"full-framed-braid-push-identity",
                  "input":{"braid_word":list(braid),"push_word":list(w),"second_boundary_exponent":-2},
                  "output":{"braid_state":Z["pdict"](g),"push_state":Z["pdict"](p),"capping_identity":True},"checker":True})
    u = comm_word((1,),comm_word((2,),comm_word((1,),(3,))))
    v = comm_word((2,),comm_word((1,),comm_word((2,),(4,))))
    r = red(u+inv(v))
    relators = tuple(t[i:]+t[:i] for t in (B,inv(B)) for i in range(8))
    if len(set(t[:2] for t in relators)) != 16 or not r or r[0] == -r[-1]:
        raise ValueError("surface Dehn or cyclic reduction control failed")
    windows = [(r+r)[i:i+5] for i in range(len(r))]
    if any(x == t[:5] for x in windows for t in relators):
        raise ValueError("source powers have a Dehn shortening; no nontriviality conclusion")
    a,b = (C["replay"](q)["actual_top"] for q in ((0,1,0,2),(1,0,1,3)))
    if a != b:
        raise ValueError("independent cubic source control failed")
    steps.append({"position":1,"operation":"cyclic-dehn-cubic-kernel-control",
                  "input":{"left_bracket":[0,1,0,2],"right_bracket":[1,0,1,3]},
                  "output":{"source_word":list(r),"surface_relator":list(B),"dehn_reduced":list(r),
                            "cyclic_length_five_windows":[list(x) for x in windows],"maximal_relator_piece":1,
                            "cubic_left_top":a,"cubic_right_top":b},"checker":True})
    columns = []
    for i in (1,2):
        a = mat(Z["K"]["pointed_images"]((i,)))
        n = [[x-int(k == j) for j,x in enumerate(row)] for k,row in enumerate(a)]
        columns.append(next([row[j] for row in n] for j in range(4) if any(row[j] for row in n)))
    plane = list(map(list,zip(*columns)))
    j = mat(Z["K"]["pointed_images"](DELTA))
    form = C["setup"]()[0]
    mm, tr = C["P"]["mm"],C["S"]["transpose"]
    pf = mm(mm(tr(plane),form),plane)
    cross = mm(mm(mm(tr(plane),form),j),plane)
    if pf[0][0]*pf[1][1]-pf[0][1]*pf[1][0] != 1 or cross != [[0,0],[0,0]] or mm(j,j) != C["P"]["eye"](4):
        raise ValueError("exact source splitting exchange failed")
    steps.append({"position":2,"operation":"closed-elliptic-separating-plane-exchange",
                  "input":{"two_chain":[1,2],"half_twist_word":list(DELTA)},
                  "output":{"c_plane":plane,"intersection_form":form,"elliptic_matrix":j,
                            "plane_form":pf,"cross_form":cross},"checker":True})
    controls = [("braid",(i,)) for i in range(1,6)]+[("push",w),("push",B),
                ("push",red((1,)+B+(-1,)))]+[("push",(i,)) for i in range(1,5)]
    for kind, letters in controls:
        steps.append({"position":len(steps),"operation":"exact-outer-deck-commutation",
                      "input":{"word_kind":kind,"word":list(letters)},"output":sym_control(kind,letters),"checker":True})
    return steps


def verify(data):
    header = {"schema":"huang-hurwitz/matsumoto-two-boundary-stabilizer/v1",
              "relation_registry":"full-source-stabilizer-controls/v1",
              "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
              "claim_levels":{"finite_source_controls":"exact_external","full_stabilizer":"exact_external"},
              "proof_reference":"reports/MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md",
              "scope":"Exact source controls; the full marked-centralizer and geometric stabilizer theorem is an ordinary proof.",
              "not_claimed":["A complete Lean proof of the geometry","An expanded elementary Hurwitz log",
                             "Pairwise classification of all nonzero cubic-blind parameters","Arbitrary ambient four-manifold inequivalence"]}
    try:
        fields(data,(*header,"steps"))
        for k,value in header.items():
            exact(data[k],value,"invalid untruncated stabilizer header or scope")
        exact(data["steps"],expected_steps(),"invalid source operation, framing, word, splitting or exact state")
    except (KeyError,IndexError,TypeError,StopIteration) as exc:
        raise ValueError("malformed full source stabilizer controls") from exc
    return {"full_source_operations":15,"nontrivial_closed_control_length":40,"signed_source_pushes":4,
            "scope":"finite full-word controls; ordinary geometry is separate"}


if __name__ == "__main__":
    data = json.loads((ROOT/"search/matsumoto_two_boundary_stabilizer.json").read_text())
    print("PASS independent full-source stabilizer controls:",verify(data))
    print("Scope: exact source identities and controls, not a formal proof of the geometric centralizer theorem.")
