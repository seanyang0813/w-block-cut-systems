"""Mixed section-push graph modules and necessary Smith obstructions.

No sufficiency/Hurwitz classification is inferred from equal Smith data.
"""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from math import gcd
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

from .certificate import certificate_json
from .class_two_outer import EYE,ZERO,action,encode
from .matsumoto_commutator_section import audit as commutator_audit
from .matsumoto_section_power import decode,integers
from .matsumoto_zero_sector import audit as base_audit
from .two_boundary_groupoid import F,old_action,push_basis

SCHEMA = "huang-hurwitz/matsumoto-mixed-sections/v1"
REGISTRY = "matsumoto-mixed-graph-Smith/v1"
PHI = sp.Matrix([[1,0,-1],[0,1,2]])
G = sp.Matrix([[2,0,0,0,0],[0,1,0,0,0],[1,0,1,0,0],[1,0,0,1,0],[0,0,0,0,2]])
ROWS = (48,44,43,14,45)


def ints(matrix):
    if any(sp.denom(x) != 1 for x in matrix):
        raise ValueError("nonintegral mixed lattice coefficient")
    return [[int(x) for x in row] for row in matrix.tolist()]


def rational_matrix(a):
    return sp.Matrix([[sp.Rational(*x) for x in row] for row in a])


def smith_formula(a,b):
    if type(a) is not int or type(b) is not int:
        raise ValueError("expected integer mixed exponents")
    if a == 0:
        return () if b == 0 else (abs(b),2*abs(b))
    g = gcd(abs(a),abs(b))
    epsilon = gcd(abs(a)//g,2)
    return g,g*epsilon,abs(a)*epsilon


@lru_cache(maxsize=1)
def _audit():
    old,base = commutator_audit(),base_audit()
    l = decode(base["push_class_two"]["linear"])
    t = decode(base["push_class_two"]["outer_IA"])
    s = tuple(tuple(Fraction(x) for x in row) for row in old["outer_IA"])
    if action(l,s) != s:
        raise AssertionError("the mixed cocycle has a nonconstant L action")
    modules = old["augmentation_modules"]
    intertwining = []
    for p,r in zip(modules["P"]["generator_actions"],modules["R"]["generator_actions"]):
        mp,mr = rational_matrix(p["matrix"]),rational_matrix(r["matrix"])
        if PHI*mp != mr*PHI:
            raise AssertionError("the graph map is not source-equivariant")
        intertwining.append({"source_letter":p["source_letter"],"both_sides":ints(PHI*mp)})
    for p,r in zip(modules["P"]["seed_coordinates"],modules["R"]["seed_coordinates"]):
        if PHI*sp.Matrix([sp.Rational(*x) for x in p]) != sp.Matrix([sp.Rational(*x) for x in r]):
            raise AssertionError("graph map does not match a source seed")
    combined = modules["P"]["basis"]+modules["R"]["basis"]
    b = sp.Matrix(50,5,lambda i,j:combined[j][i//5][i%5])
    selected = b[list(ROWS),:]
    row_coords = b*G.inv()
    basis_coords = G*selected.inv()
    if row_coords*G != b or basis_coords*selected != G or G.det()!=4 or selected.det()!=-4:
        raise AssertionError("ambient row-lattice certificate failed")
    table = []
    for a in range(-8,9):
        for beta in range(-8,9):
            coefficient = (a*sp.eye(3)).col_join(beta*PHI)
            matrix = G*coefficient
            normal = smith_normal_form(matrix,domain=ZZ)
            factors = tuple(abs(int(normal[i,i])) for i in range(3) if normal[i,i])
            if factors != smith_formula(a,beta):
                raise AssertionError("Smith formula falsified on the finite arithmetic grid")
            table.append({"a":a,"b":beta,"rank":len(factors),"smith_factors":list(factors),
                          "saturation_index":int(sp.prod(factors))})
    p,q,*_=push_basis()
    r=p.compose(q).compose(p.inverse()).compose(q.inverse())
    mixed=p.compose(r)
    lm,tm=encode(old_action(mixed))
    if mixed.cap_images()!=F[:4] or lm!=l or tm!=tuple(tuple(x+y for x,y in zip(u,v)) for u,v in zip(t,s)):
        raise AssertionError("actual mixed product and predicted class-two action disagree")
    loop=(1,1,2,-1,-2,-1,2,1,-2,-1)
    root=Path(__file__).resolve().parents[2]
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
        "input_sha256":sha256((root/"search/matsumoto_commutator_section.json").read_bytes()).hexdigest(),
        "rho_L_fixes_S":True,"graph_map":ints(PHI),"graph_kernel":[1,-2,1],"intertwining":intertwining,
        "row_lattice":{"basis":ints(G),"all_rows_coordinates":ints(row_coords),"selected_source_rows":list(ROWS),
                       "selected_rows":ints(selected),"selected_minor_determinant":-4,"basis_from_selected_rows":ints(basis_coords),"index":4},
        "actual_mixed_control":{"exponents":[1,1],"groupoid":mixed.as_dict(),"linear":integers(lm),
                                "outer_IA":[[[x.numerator,x.denominator] for x in row] for row in tm]},
        "noncommutation_control":{"actual_push_loop_commutator":list(loop),
                                 "explanation":"The based push-loop homomorphism sends [P,R] to [a1,[a1,a2]], a nonempty reduced free word; rho(L)S=S makes its class-two outer image identity. Nonidentity alone is not a Hurwitz obstruction."},
        "reduced_matrix":"[[2a,0,0],[0,a,0],[a,0,a],[a+b,0,-b],[0,2b,4b]]",
        "smith_formula":{"a_nonzero":"(g,epsilon*g,epsilon*|a|), g=gcd(a,b), epsilon=gcd(|a|/g,2)","a_zero":"empty if b=0; otherwise (|b|,2|b|)"},
        "arithmetic_grid":table,"grid_scope":"All 289 integer pairs -8<=a,b<=8; complete arithmetic checks only, not Hurwitz equivalences or an all-parameter proof by sampling.",
        "kernel_formula":"D_(a,b)={a*x+b*Phi(x):x in D_P}; actual class-two image intersection with outer_IA is D_(a,b)",
        "claim_levels":{"exact_lattice_and_graph":"exact_external","mixed_equivalence_obstruction":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_MIXED_SECTION_GRAPH.md",
        "scope":"Exact graph and row-lattice data plus an ordinary all-parameter minors proof give necessary Smith obstructions only. Equal invariants do not prove image conjugacy or Hurwitz equivalence.",
        "not_claimed":["complete mixed-word classification","actual commutation of P and R","inequivalence from a nonidentity conjugator alone",
                       "all-section or arbitrary ambient classification","a new underlying fibration","a complete Lean theorem or novelty"]}


def audit():
    return deepcopy(_audit())


def verify(data):
    if certificate_json(data)!=certificate_json(_audit()):
        raise ValueError("mixed section graph audit mismatch")
