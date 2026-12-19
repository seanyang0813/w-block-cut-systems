#!/usr/bin/env python3
"""Exact finite controls for the ordinary absorbed-push filling theorem."""
import argparse
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.matsumoto_capping_stabilizer import STANDARD, even_rewrite, RAW, sphere_action
from huang_hurwitz.matsumoto_two_boundary_stabilizer import push_action
from huang_hurwitz.pointed_outer import (
    BOUNDARY_WORD as B, _CAPPING_SUBSTITUTION, _evaluate,
    _orbifold_reduce, _rewrite_even_orbifold_word, reduce_closed_surface_word,
)
from huang_hurwitz.two_boundary_groupoid import raw_word, positive_boundary_twists

ROOT = Path(__file__).resolve().parents[1]
NAMES = ("matsumoto_peripheral.json", "matsumoto_two_boundary_stabilizer.json")
R = (1,2,3,4,5,5,4,3,2,1)
Z = (1,2,3,4,5)*6
KS = ((-4,3,-2), (-4,3,-2,1,-2), (-4,3,-2,1,-3),
      (-4,3,-2,1,-4), (-4,3,-2,1,-4,3,-2,1), (-4,3,-2,1))
ELIMINATION = ((), (1,), (2,), (3,), (4,), (-1,), (-2,), (-3,), (-4,))
RELATOR = (4,-3,2,-1,-4,3,-2,1)


def word(w): return FreeWord.from_letters(w)
def inv(w): return tuple(-x for x in reversed(w))
def conj(g,w): return word(g+w+inv(g)).letters
def substitute(w,images): return word(w).substitute(tuple(word(x) for x in images)).letters


def surface_loop(w):
    return _rewrite_even_orbifold_word(_orbifold_reduce(tuple(w))).substitute(_CAPPING_SUBSTITUTION)


def epsilon(w):
    return [sum((1 if j%2 == 0 else -1)*int(abs(x) == i) for j,x in enumerate(w)) for i in range(1,6)]


@lru_cache(maxsize=1)
def build():
    steps, transports = [], [tuple(-x for x in range(i-1,0,-1)) for i in range(1,7)]
    rs = [conj(m,R) for m in transports]
    braids = [R+R]+[word(rs[i]+inv(R)).letters for i in range(1,5)]+[word(R+rs[i]).letters for i in range(1,5)]
    loops = tuple(surface_loop(w) for w in STANDARD)
    for i,(w,b,v) in enumerate(zip(STANDARD,braids,loops),1):
        sphere=tuple(sphere_action(RAW.word(*b)))
        images = _evaluate(tuple(b)).images
        residuals = [reduce_closed_surface_word(y*v*word((j,)).inverse()*v.inverse()) for j,y in enumerate(images,1)]
        if sphere != tuple(word(w)*word((j,))*word(w).inverse() for j in range(1,6)) or any(x.letters for x in residuals):
            raise ValueError("even-cover generator has the wrong marked forgetting action")
        steps.append({"position":len(steps),"operation":"even-cover-forgetting-generator",
            "input":{"basis_index":i,"sphere_loop":list(w),"braid_word":list(b)},
            "output":{"surface_loop":list(v.letters),"based_sphere_images":[list(x.letters) for x in sphere],"marked_images":[list(x.letters) for x in images],
                      "closed_inner_residuals":[list(x.letters) for x in residuals],"epsilon":epsilon(w)},"checker":True})
    h = R+R+inv(Z)
    t = positive_boundary_twists()[1]
    periph = []
    for i,(m,k) in enumerate(zip(transports,KS),1):
        xi = (i,) if i < 6 else (-5,-4,-3,-2,-1)
        square = xi+xi
        b = conj(m,h)
        sphere=tuple(sphere_action(RAW.word(*b)))
        g = raw_word(b)
        w = word(k)*B.inverse()*word(k).inverse()
        p = push_action(w.letters)
        cap = g.cap_images()
        sch = even_rewrite(square)
        filled = sch.substitute(loops)
        if sphere != tuple(word(square)*word((j,))*word(square).inverse() for j in range(1,6)) or g.push_loop() != w or g != p.compose(t.inverse()).compose(t.inverse()) or cap != tuple(word((j,)) for j in range(1,5)) or reduce_closed_surface_word(filled).letters:
            raise ValueError("peripheral, exact framing or filling equality failed")
        periph.append(sch.letters)
        steps.append({"position":len(steps),"operation":"framed-Weierstrass-peripheral",
            "input":{"puncture":i,"sphere_loop":list(square),"transport":list(m),"braid_word":list(b),"source_conjugator":list(k),"boundary_exponent":-2},
            "output":{"schreier_word":list(sch.letters),"filled_surface_loop":list(filled.letters),"based_sphere_images":[list(x.letters) for x in sphere],
                      "source_push_word":list(w.letters),"full_state":g.as_dict(),"push_state":p.as_dict(),
                      "first_cap_images":[list(x.letters) for x in cap]},"checker":True})
    reduced = [substitute(w,ELIMINATION) for w in periph]
    v = loops[1:5]
    inverse_v = ((1,-2,3,-4),(1,1,-2,3,-4),(2,1,-2,3,-4),(3,1,-2,3,-4))
    iv=tuple(word(w) for w in inverse_v)
    identity=tuple(word((i,)) for i in range(1,5))
    if any(reduced[:5]) or reduced[5] != RELATOR or word(RELATOR).substitute(v) != B.inverse() or tuple(w.substitute(v) for w in iv) != identity or tuple(w.substitute(iv) for w in v) != identity:
        raise ValueError("filling elimination does not give the exact surface group")
    steps.append({"position":len(steps),"operation":"nonabelian-filling-presentation",
        "input":{"peripheral_relators":[list(w) for w in periph],"elimination":[list(w) for w in ELIMINATION]},
        "output":{"reduced_relators":[list(w) for w in reduced],"remaining_surface_relator":list(RELATOR),
                  "remaining_basis_in_handles":[list(x.letters) for x in v],"handles_in_remaining_basis":[list(x) for x in inverse_v],
                  "relator_in_handles":list(B.inverse().letters)},"checker":True})
    unit = tuple(B*word((i,))*B.inverse() for i in range(1,5))
    if _evaluate(Z).images != unit:
        raise ValueError("first boundary framing is not the positive primitive unit")
    steps.append({"position":len(steps),"operation":"primitive-first-boundary-unit",
        "input":{"full_twist":list(Z)},"output":{"first_cap_images":[list(w.letters) for w in unit],"positive_unit_exponent":1},"checker":True})
    control = (2,3,-2,-3)
    s = substitute(control,STANDARD)
    filled = word(control).substitute(loops)
    negative = reduce_closed_surface_word(filled)
    if any(epsilon(s)) or not negative.letters:
        raise ValueError("homology-only kernel was confused with nonabelian filling")
    steps.append({"position":len(steps),"operation":"relative-homology-only-control",
        "input":{"even_basis_word":list(control),"sphere_loop":list(s)},
        "output":{"epsilon":epsilon(s),"surface_loop":list(filled.letters),"closed_Dehn_reduced":list(negative.letters),"nonabelian_filling_nontrivial":True},"checker":True})
    return {"schema":"huang-hurwitz/matsumoto-absorbed-push-geometry/v1",
        "relation_registry":"absorbed-push-filling-controls/v1",
        "inputs":{n:sha256((ROOT/"search"/n).read_bytes()).hexdigest() for n in NAMES},
        "steps":steps,"claim_levels":{"finite_source_controls":"exact_external","absorbed_subgroup_geometry":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_ABSORBED_PUSH_GEOMETRY.md",
        "scope":"Finite actual forgetting, filling and full framing controls; the infinite-rank subgroup identification is an ordinary proof.",
        "not_claimed":["Six words form a finite group basis","Normality of the absorbed subgroup in the full source F4",
                       "Equality with the full relative-homology epsilon kernel","Classification of arbitrary nonzero push pairs",
                       "A full Lean proof of geometry","An elementary Hurwitz replay log","A canonical based isomorphism without marking choices"]}


if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--check",action="store_true")
    args=p.parse_args()
    path=ROOT/"search/matsumoto_absorbed_push_geometry.json"
    text=certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale absorbed-push geometry artifact")
    else:
        path.write_text(text)
    print("checked absorbed-push geometry controls" if args.check else "generated absorbed-push geometry controls")
