#!/usr/bin/env python3
"""Independent actual even-lift replay and universal mod-two dual audit.

Only stdlib exact rationals and the previous independent tuple/Magnus
checker are used. No producer, project-model or SymPy imports.
"""
from fractions import Fraction as Q
from functools import lru_cache
from hashlib import sha256
from pathlib import Path
import json
import runpy

ROOT = Path(__file__).resolve().parents[1]
PREVIOUS = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_mixed_sections.py"))
K = PREVIOUS["K"]
mul,act,minus,same = (K[k] for k in ("mul","act","minus","same"))
integral = PREVIOUS["integral"]
X = [[0,0,1,1,0],[0,0,-1,-1,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,1,1,0]]
PHI = [[1,0,-1],[0,1,2]]
SUPPORT = [3,6,11,12,13,16,18,28,31,73,77,105]


def point_word(i):
    r = (1,2,3,4,5,5,4,3,2,1)
    m = tuple(range(-(i-1),0))
    return m+r+tuple(-x for x in reversed(m))+tuple(-x for x in reversed(r))


def ext_word(word):
    state = K["IDENTITY"]
    for x in word:
        state = K["pmul"](state,K["extension"](x))
    return state


def dual(triple):
    flat = [x for matrix in triple for row in matrix for x in row]
    value = sum(flat[i] for i in SUPPORT)
    if Q(value).denominator != 1:
        raise ValueError("nonintegral dual certificate value")
    return int(value)


@lru_cache(maxsize=1)
def expected():
    PREVIOUS["verify"](json.loads((ROOT/"search/matsumoto_mixed_sections.json").read_text()))
    base = json.loads((ROOT/"search/matsumoto_zero_sector.json").read_text())
    old = json.loads((ROOT/"search/matsumoto_commutator_section.json").read_text())
    matrices = [[[Q(*x) for x in row] for row in source["linear"]] for source in base["source"][:3]]
    bp,br = (old["augmentation_modules"][name]["basis"] for name in ("P","R"))
    q = [[e+x for e,x in zip(row,s)] for row,s in zip(K["EYE"],X)]
    if mul(X,X) != [[0]*5 for _ in range(5)]:
        raise ValueError("linear transport is not a transvection")
    products = []
    for a in matrices:
        if mul(q,a) != mul(a,q):
            raise ValueError("linear transport does not centralize source")
        products.append(integral(mul(q,a)))
    images = []
    for j,t in enumerate(bp):
        target = [[t[r][k]+sum(PHI[i][j]*br[i][r][k] for i in range(2)) for k in range(5)] for r in range(10)]
        if act(q,t) != target:
            raise ValueError("rational graph transport is false")
        images.append(integral(target))
    if any(act(q,t) != t for t in br):
        raise ValueError("commutator module is moved")
    pushes = [K["pair"](tuple(tuple(x) for x in row["images"]),tuple(tuple(x) for x in row["inverse_images"]),
                        tuple(row["arc_image_prefix"])) for row in base["pushes"]]
    g0 = K["pmul"](K["pmul"](K["pinv"](pushes[2]),K["raw"](-3)),pushes[2])
    l,v0 = K["encode"](K["old_action"](g0))
    if l != q:
        raise ValueError("actual odd lift has wrong linear matrix")
    delta = lambda t: [minus(t,act(a,t)) for a in matrices]
    pivots = {(K["PAIRS"].index(tuple(sorted((k,(k+1)%5)))),(k+1)%5) for k in range(5)}
    coboundary_values = []
    for i in range(10):
        for j in range(5):
            if (i,j) not in pivots:
                unit = [[int(a == i and b == j) for b in range(5)] for a in range(10)]
                if K["canonical"](unit) != unit:
                    raise ValueError("unit is not in the primitive integral complement")
                coboundary_values.append(dual(delta(unit)))
    module_values = []
    for i in range(3):
        for t in bp+br:
            module_values.append(dual([t if k == i else K["ZERO"] for k in range(3)]))
    affine_value = dual(delta(v0))
    if len(coboundary_values) != 45 or any(x%2 for x in coboundary_values+module_values) or affine_value%2 != 1:
        raise ValueError("universal parity obstruction fails")
    r = K["pmul"](K["pmul"](K["pmul"](pushes[0],pushes[1]),K["pinv"](pushes[0])),K["pinv"](pushes[1]))
    controls = (("R_inverse",K["pinv"](r)),("T3",ext_word(point_word(3))),
                ("T4_inverse",K["pinv"](ext_word(point_word(4)))),("g0",g0),("g0",g0))
    state,steps = K["IDENTITY"],[]
    for i,(name,control) in enumerate(controls):
        target = K["pmul"](state,control)
        steps.append({"operation":"right-groupoid-compose","position":i,"control":name,
                      "input":K["pdict"](state),"output":K["pdict"](target),"checker":True})
        state = target
    even_l,even_t = K["encode"](K["old_action"](state))
    if even_l != mul(q,q) or even_t != K["ZERO"]:
        raise ValueError("actual even correction is not the pure-linear square")
    return {"schema":"huang-hurwitz/matsumoto-integral-transport/v1","relation_registry":"matsumoto-prescribed-transport-parity/v1",
        "inputs":{name:sha256((ROOT/"search"/name).read_bytes()).hexdigest()
                  for name in ("matsumoto_zero_sector.json","matsumoto_commutator_section.json","matsumoto_mixed_sections.json")},
        "linear_transport":{"X":X,"Q":integral(q),"source_commuting_products":products,
                            "P_basis_images":images,"R_basis_images":[integral(t) for t in br]},
        "odd_lift":{"word":"Q3^-1 G3^-1 Q3","groupoid":K["pdict"](g0),"outer_IA":K["serial"](v0),
                    "source_coboundaries":[integral(t) for t in delta(v0)]},
        "parity_obstruction":{"row_order":"three source matrices, each flattened row-major 10 by 5; wedge pairs lexicographic, all indices zero-based",
                              "dual_support":SUPPORT,"integral_IA_basis_values":coboundary_values,
                              "combined_module_values":module_values,"odd_lift_value":affine_value,"modulus":2},
        "even_lift":{"word":"R^-1 T3 T4^-1 g0^2","T3_chain_word":list(point_word(3)),"T4_chain_word":list(point_word(4)),
                     "groupoid_steps":steps,"linear":integral(even_l),"outer_IA":integral(even_t)},
        "all_parameter_transport":"In complete class-two subgroup images, C^j K_(a,b) C^-j = K_(a,b+2ja), for all integers a,b,j.",
        "odd_obstruction":"No integral outer automorphism with linear part Q^(2j+1) conjugates any K_(a,b) to any K_(c,d). This is a prescribed-linear-part obstruction, not full nonconjugacy.",
        "claim_levels":{"exact_transport_and_dual_certificate":"exact_external","all_parameter_model_statement":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_INTEGRAL_TRANSPORT_PARITY.md",
        "scope":"Actual geometric-word composition plus exact class-two and integral dual identities. Model subgroup conjugacy is not an elementary Hurwitz certificate or an actual fibration equivalence.",
        "not_claimed":["full class-two subgroup-conjugacy classification","Hurwitz equivalence or inequivalence of the first Smith-blind pair",
                       "normalization of the actual factor subgroup by C","actual commutation or mixed substitution identities",
                       "all sections, arbitrary ambient equivalence, a complete Lean theorem or novelty"]}


def verify(data):
    same(data,expected())
    return {"integral_IA_units":45,"module_checks":15,"dual_support":12,"actual_even_compositions":5,"claim":"prescribed transport only"}


if __name__ == "__main__":
    print("PASS independent integral transport audit:",verify(json.loads((ROOT/"search/matsumoto_integral_transport.json").read_text())))
    print("Scope: prescribed-linear-part parity and complete model conjugacy only; actual mixed Hurwitz equivalence remains unresolved.")
