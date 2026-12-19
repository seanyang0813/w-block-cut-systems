#!/usr/bin/env python3
"""Exact paired-twist controls; infinite fixed groups remain ordinary proofs."""
import argparse
from functools import lru_cache
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
N = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_marked_normal_form.py"))
F = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_finiteness.py"))
ARTIFACT = ROOT / "search/matsumoto_paired_twist.json"
red, inv, conj = N["red"], N["inv"], N["conj"]
form, subst = N["product_form"], N["map_word"]
IDENTITY = tuple((i,) for i in range(1, 7))


def compose(left, right):
    return tuple(subst(w, left, 6) for w in right)


def power_action(images, inverse, n):
    if type(n) is not int:
        raise ValueError("power must be an exact integer")
    out = IDENTITY
    for _ in range(abs(n)):
        out = compose(images if n >= 0 else inverse, out)
    return out


def predicted_action(n):
    if type(n) is not int:
        raise ValueError("power must be an exact integer")
    p = (1, 2)*n if n >= 0 else (2, 1)*(-n)
    return ((1,), (2,)) + tuple(form(v+(i,)+v, 6)
            for i in range(3, 7) for v in ((p if i % 2 else inv(p)),))


def retract_base_dihedral(e_word):
    core, tail = N["split_core"](e_word)
    if tail:
        raise ValueError("outside the core")
    return form(tuple(epsilon+1 for index, epsilon in core if index == ()), 2)


def canonical(data):
    return json.dumps(data, indent=2, sort_keys=True, allow_nan=False)+"\n"


@lru_cache(maxsize=1)
def _baseline():
    prior = N["expected"]()
    a,b,c,j,*_ = N["V"]["sources"]()
    lifts = tuple(map(tuple, prior["steps"][1]["output"]["raw_E_lifts"]))
    u = red(c+conj(j,c))

    def direct(g):
        images = []
        for lift in lifts:
            loop = N["V"]["inner"](N["P"]["action"](red(conj(g,lift)+inv(j))))
            if len(loop) % 2:
                raise ValueError("odd capping loop in an E conjugation")
            images.append(N["to_e"](form(N["sub"](loop,N["PW"])+(1,),4)))
        return tuple(images)

    def two_sided(g):
        images, back = direct(g), direct(inv(g))
        if compose(images,back) != IDENTITY or compose(back,images) != IDENTITY:
            raise ValueError("actual paired-twist/source action has no inverse")
        return images, back

    rows=[]
    def record(name,before,after):
        rows.append({"position":len(rows),"operation":name,"input":before,
                     "output":after,"checker":True})

    images, back = two_sided(u)
    if images != predicted_action(1) or back != predicted_action(-1):
        raise ValueError("actual paired-twist action is not the signed insertion formula")
    record("direct-paired-twist-action-and-inverse", {"raw_u":u},
           {"E_images":images,"E_inverse_images":back,"literal_inverse_checks":True})
    powers=(-3,-1,0,1,2,4)
    for n in powers:
        if power_action(images,back,n) != predicted_action(n):
            raise ValueError("signed insertion iterate failed")
    record("finite-signed-power-controls", {"powers":powers},
           {"E_images":[predicted_action(n) for n in powers],"all_integer_proof_formalized":False})
    raw_equal = N["E"]["raw_equal"]
    cp = conj(j,c)
    if not all(raw_equal(conj(x,u),u) for x in (c,j)) or not raw_equal(c+cp,cp+c):
        raise ValueError("paired-twist raw centralizer relations failed")
    closed_loop = N["E"]["closed_difference"](u,c+c)
    if not closed_loop or len(closed_loop)%2:
        raise ValueError("paired twist was confused with raw c²")
    record("raw-centralizer-and-closed-paired-product-controls", {"c":c,"j":j,"c_prime":cp},
           {"c_and_j_commute_u":True,"c_commutes_c_prime":True,
            "u_closed_c_squared_even_loop":closed_loop,"u_equals_raw_c_squared":False})

    old = N["E"]["expected"]()
    for row in old["steps"]:
        if row["operation"] != "actual-symmetric-Schreier-lift":
            continue
        w = tuple(row["input"]["normalizer_word"])
        raw = N["E"]["chain"](w)
        transport, _ = two_sided(raw)
        if transport[0] != (1,):
            raise ValueError("basis transporter does not fix j")
        core, tail = N["split_core"](transport[1])
        if tail or len(core)%2 != 1 or core != tuple(reversed(core)):
            raise ValueError("transported j1 is not a core involution")
        middle = core[len(core)//2]
        if middle in (((),0),((),1)) or retract_base_dihedral(transport[1]):
            raise ValueError("transported second root was not killed by the base retraction")
        x = tuple(row["input"]["closed_factor_word"])
        qx = F["qnormal"](x)
        target = F["qnormal"](x+(3,)+inv(x))
        if not qx or qx == (3,) or target in ((),(3,)):
            raise ValueError("the free-complement class gate failed")
        record("actual-centralizer-basis-transport-and-retraction", {"source_word":w,"closed_word":x},
               {"E_images":transport,"new_factor_label":[middle[0],middle[1]],
                "quotient_conjugate_c":target,"j_fixed":True,
                "base_dihedral_retraction_of_j1_image":[],"two_sided_inverse":True})
    if retract_base_dihedral((2,)) != (2,) or predicted_action(0) != IDENTITY:
        raise ValueError("identity-transport/nonzero-power negative control failed")
    record("excluded-parameter-negative-controls", {"zero_power":0,"identity_transporter":[]},
           {"zero_power_fixes_whole_E":True,"untransported_j1_survives_retraction":True})
    return {"schema":"huang-hurwitz/paired-twist-rigidity-controls/v1",
            "relation_registry":"paired-twist-rigidity-controls/v1",
            "scope":{"actual_source_action_controls":True,"all_word_fixed_groups_formalized":False,
                     "self_commensurator_formalized":False,"arbitrary_pair_classification":False,
                     "full_ambient_commensurator":False,"new_elementary_Hurwitz_log":False},"steps":rows}


def expected():
    return json.loads(canonical(_baseline()))


def verify(data):
    if canonical(data) != canonical(_baseline()):
        raise ValueError("paired-twist fixed-action audit mismatch")
    return len(data["steps"])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument("--write",action="store_true")
    mode.add_argument("--check",action="store_true")
    args=parser.parse_args()
    if args.write:
        ARTIFACT.write_text(canonical(expected()))
    count=verify(json.loads(ARTIFACT.read_text()))
    print(f"PASS independent paired-twist controls: {count} operations; actual E actions and four basis transports")
    print("Scope: finite source controls; all-word fixed groups and commensurator theorem are ordinary proofs.")


if __name__=="__main__":
    main()
