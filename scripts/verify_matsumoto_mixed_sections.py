#!/usr/bin/env python3
"""Independent mixed graph/row-lattice replay and determinantal divisors.

No producer/model imports or SymPy. Uses the previous independent actual
groupoid/module checker. Smith data are computed by all small minors,
not the producer's Smith-normal-form routine.
"""
from fractions import Fraction as Q
from functools import lru_cache,reduce
from hashlib import sha256
from itertools import combinations
from math import gcd,prod
from pathlib import Path
import json
import runpy

ROOT=Path(__file__).resolve().parents[1]
PREVIOUS=runpy.run_path(str(ROOT/"scripts/verify_matsumoto_commutator_section.py"))
K=PREVIOUS["K"]
same,mul,act,subtraction=(K[k] for k in ("same","mul","act","minus"))
integral=PREVIOUS["integral"]
PHI=[[1,0,-1],[0,1,2]]
G=[[2,0,0,0,0],[0,1,0,0,0],[1,0,1,0,0],[1,0,0,1,0],[0,0,0,0,2]]
ROWS=(48,44,43,14,45)


def transpose(a):
    return [list(row) for row in zip(*a)]


def smith_by_minors(a):
    previous=1
    out=[]
    for size in range(1,min(len(a),len(a[0]))+1):
        divisor=0
        for rows in combinations(range(len(a)),size):
            for cols in combinations(range(len(a[0])),size):
                value=PREVIOUS["determinant"]([[a[i][j] for j in cols] for i in rows])
                if value.denominator!=1:
                    raise ValueError("nonintegral determinantal divisor")
                divisor=gcd(divisor,abs(int(value)))
        if not divisor:
            break
        if divisor%previous:
            raise ValueError("nondivisible determinantal ideals")
        out.append(divisor//previous)
        previous=divisor
    return out


@lru_cache(maxsize=1)
def arithmetic_table():
    out=[]
    for a in range(-8,9):
        for b in range(-8,9):
            coefficient=[[a*int(i==j) for j in range(3)] for i in range(3)]+[[b*x for x in row] for row in PHI]
            factors=smith_by_minors(mul(G,coefficient))
            out.append({"a":a,"b":b,"rank":len(factors),"smith_factors":factors,"saturation_index":prod(factors)})
    return out


def verify(data):
    path=ROOT/"search/matsumoto_commutator_section.json"
    old=json.loads(path.read_text())
    PREVIOUS["verify"](old)
    base=json.loads((ROOT/"search/matsumoto_zero_sector.json").read_text())
    l=[[Q(*x) for x in row] for row in base["push_class_two"]["linear"]]
    s=old["outer_IA"]
    if act(l,s)!=s:
        raise ValueError("L does not fix the commutator IA vector")
    modules=old["augmentation_modules"]
    intertwining=[]
    for p,r in zip(modules["P"]["generator_actions"],modules["R"]["generator_actions"]):
        mp=[[Q(*x) for x in row] for row in p["matrix"]]
        mr=[[Q(*x) for x in row] for row in r["matrix"]]
        if mul(PHI,mp)!=mul(mr,PHI):
            raise ValueError("graph map fails generator equivariance")
        intertwining.append({"source_letter":p["source_letter"],"both_sides":integral(mul(PHI,mp))})
    for p,r in zip(modules["P"]["seed_coordinates"],modules["R"]["seed_coordinates"]):
        if mul(PHI,[[Q(*x)] for x in p])!=[[Q(*x)] for x in r]:
            raise ValueError("graph map does not match seed differences")
    combined=modules["P"]["basis"]+modules["R"]["basis"]
    embedding=[[v[i//5][i%5] for v in combined] for i in range(50)]
    selected=[embedding[i] for i in ROWS]
    coords=integral([PREVIOUS["solve"](transpose(G),row) for row in embedding])
    back=integral([PREVIOUS["solve"](transpose(selected),row) for row in G])
    if mul(coords,G)!=embedding or mul(back,selected)!=G or PREVIOUS["determinant"](G)!=4 or PREVIOUS["determinant"](selected)!=-4:
        raise ValueError("row lattice has not been proved by both containments")
    pushes=[K["pair"](tuple(tuple(x) for x in row["images"]),tuple(tuple(x) for x in row["inverse_images"]),tuple(row["arc_image_prefix"])) for row in base["pushes"]]
    p,q=pushes[:2]
    r=K["pmul"](K["pmul"](K["pmul"](p,q),K["pinv"](p)),K["pinv"](q))
    mixed=K["pmul"](p,r)
    lm,tm=K["encode"](K["old_action"](mixed))
    t=[[Q(*x) for x in row] for row in base["push_class_two"]["outer_IA"]]
    if lm!=l or tm!=[[x+y for x,y in zip(a,b)] for a,b in zip(t,s)]:
        raise ValueError("actual ordered mixed product has the wrong outer action")
    loop=K["red"]((1,)+tuple(old["based_loop"])+(-1,)+K["inv"](tuple(old["based_loop"])))
    if not loop:
        raise ValueError("noncommutation control has an empty actual loop")
    expected={"schema":"huang-hurwitz/matsumoto-mixed-sections/v1","relation_registry":"matsumoto-mixed-graph-Smith/v1",
        "input_sha256":sha256(path.read_bytes()).hexdigest(),"rho_L_fixes_S":True,"graph_map":PHI,"graph_kernel":[1,-2,1],"intertwining":intertwining,
        "row_lattice":{"basis":G,"all_rows_coordinates":coords,"selected_source_rows":list(ROWS),"selected_rows":selected,
                       "selected_minor_determinant":-4,"basis_from_selected_rows":back,"index":4},
        "actual_mixed_control":{"exponents":[1,1],"groupoid":K["pdict"](mixed),"linear":integral(lm),"outer_IA":K["serial"](tm)},
        "noncommutation_control":{"actual_push_loop_commutator":list(loop),
            "explanation":"The based push-loop homomorphism sends [P,R] to [a1,[a1,a2]], a nonempty reduced free word; rho(L)S=S makes its class-two outer image identity. Nonidentity alone is not a Hurwitz obstruction."},
        "reduced_matrix":"[[2a,0,0],[0,a,0],[a,0,a],[a+b,0,-b],[0,2b,4b]]",
        "smith_formula":{"a_nonzero":"(g,epsilon*g,epsilon*|a|), g=gcd(a,b), epsilon=gcd(|a|/g,2)","a_zero":"empty if b=0; otherwise (|b|,2|b|)"},
        "arithmetic_grid":arithmetic_table(),"grid_scope":"All 289 integer pairs -8<=a,b<=8; complete arithmetic checks only, not Hurwitz equivalences or an all-parameter proof by sampling.",
        "kernel_formula":"D_(a,b)={a*x+b*Phi(x):x in D_P}; actual class-two image intersection with outer_IA is D_(a,b)",
        "claim_levels":{"exact_lattice_and_graph":"exact_external","mixed_equivalence_obstruction":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_MIXED_SECTION_GRAPH.md",
        "scope":"Exact graph and row-lattice data plus an ordinary all-parameter minors proof give necessary Smith obstructions only. Equal invariants do not prove image conjugacy or Hurwitz equivalence.",
        "not_claimed":["complete mixed-word classification","actual commutation of P and R","inequivalence from a nonidentity conjugator alone",
                       "all-section or arbitrary ambient classification","a new underlying fibration","a complete Lean theorem or novelty"]}
    same(data,expected)
    return {"graph_rank":3,"ambient_row_index":4,"arithmetic_pairs":289,"claim":"necessary only"}


if __name__=="__main__":
    print("PASS independent mixed graph/Smith audit:",verify(json.loads((ROOT/"search/matsumoto_mixed_sections.json").read_text())))
    print("Scope: exact algebra and necessary obstructions; no mixed Hurwitz classification or formal geometry.")
