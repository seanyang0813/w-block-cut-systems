"""Integral obstruction to a prescribed rational mixed-module transport.

This concerns complete class-two subgroup images, not Hurwitz equivalence.
The geometric composition log is not an elementary-Hurwitz certificate.
"""
from copy import deepcopy
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

from .certificate import certificate_json
from .class_two_outer import EYE, ZERO, PAIRS, action, encode, multiply, subtract
from .matsumoto_commutator_section import audit as previous_audit
from .matsumoto_section_power import decode, integers
from .matsumoto_zero_sector import audit as base_audit
from .two_boundary_groupoid import BoundaryAction, extension_word, old_action, push_basis, raw_generator

SCHEMA = "huang-hurwitz/matsumoto-integral-transport/v1"
REGISTRY = "matsumoto-prescribed-transport-parity/v1"
X = ((0,0,1,1,0),(0,0,-1,-1,0),(0,0,0,0,0),(0,0,0,0,0),(0,0,1,1,0))
PHI = ((1,0,-1),(0,1,2))
WITNESS = (3,6,11,12,13,16,18,28,31,73,77,105)


def transport_matrix(exponent):
    if type(exponent) is not int:
        raise ValueError("expected an integer transport exponent")
    return tuple(tuple(e+exponent*x for e,x in zip(row,s)) for row,s in zip(EYE,X))


def pointed_word(index):
    if type(index) is not int or not 2 <= index <= 5:
        raise ValueError("expected a point-push index from two to five")
    r = (1,2,3,4,5,5,4,3,2,1)
    m = tuple(range(-(index-1),0))
    return m+r+tuple(-x for x in reversed(m))+tuple(-x for x in reversed(r))


def units():
    pivots = {(PAIRS.index(tuple(sorted((k,(k+1)%5)))),(k+1)%5) for k in range(5)}
    return tuple(tuple(tuple(Fraction(a == i and b == j) for b in range(5)) for a in range(10))
                 for i in range(10) for j in range(5) if (i,j) not in pivots)


def dual_value(triple):
    flat = [x for matrix in triple for row in matrix for x in row]
    value = sum(flat[i] for i in WITNESS)
    if Fraction(value).denominator != 1:
        raise AssertionError("nonintegral dual value")
    return int(value)


@lru_cache(maxsize=1)
def _audit():
    base,previous = base_audit(),previous_audit()
    matrices = [decode(row["linear"]) for row in base["source"][:3]]
    bp = [tuple(tuple(map(Fraction,row)) for row in t) for t in previous["augmentation_modules"]["P"]["basis"]]
    br = [tuple(tuple(map(Fraction,row)) for row in t) for t in previous["augmentation_modules"]["R"]["basis"]]
    q = transport_matrix(1)
    if multiply(X,X) != tuple((0,)*5 for _ in range(5)):
        raise AssertionError("transport is not a square-zero transvection")
    products = []
    for a in matrices:
        if multiply(q,a) != multiply(a,q):
            raise AssertionError("linear transport does not centralize the source")
        products.append(integers(multiply(q,a)))
    images = []
    for j,t in enumerate(bp):
        target = tuple(tuple(t[r][k]+sum(PHI[i][j]*br[i][r][k] for i in range(2))
                             for k in range(5)) for r in range(10))
        if action(q,t) != target:
            raise AssertionError("rational transport does not shift the graph")
        images.append(integers(target))
    if any(action(q,t) != t for t in br):
        raise AssertionError("rational transport moves the commutator module")
    pushes = push_basis()
    g0 = pushes[2].inverse().compose(raw_generator(-3)).compose(pushes[2])
    linear,v0 = encode(old_action(g0))
    if linear != q:
        raise AssertionError("the specified actual odd lift has the wrong linear part")
    delta = lambda t: tuple(subtract(t,action(a,t)) for a in matrices)
    coboundary_values = [dual_value(delta(t)) for t in units()]
    module_values = []
    for i in range(3):
        for t in bp+br:
            module_values.append(dual_value(tuple(t if k == i else ZERO for k in range(3))))
    affine_value = dual_value(delta(v0))
    if len(coboundary_values) != 45 or any(x%2 for x in coboundary_values+module_values) or affine_value%2 != 1:
        raise AssertionError("the universal integral IA parity obstruction failed")
    r = pushes[0].compose(pushes[1]).compose(pushes[0].inverse()).compose(pushes[1].inverse())
    controls = (("R_inverse",r.inverse()),("T3",extension_word(pointed_word(3))),
                ("T4_inverse",extension_word(pointed_word(4)).inverse()),("g0",g0),("g0",g0))
    value,steps = BoundaryAction.identity(),[]
    for i,(name,control) in enumerate(controls):
        target = value.compose(control)
        steps.append({"operation":"right-groupoid-compose","position":i,"control":name,
                      "input":value.as_dict(),"output":target.as_dict(),"checker":True})
        value = target
    even_l,even_t = encode(old_action(value))
    if even_l != transport_matrix(2) or even_t != ZERO:
        raise AssertionError("the actual even correction is not the pure-linear transport square")
    root = Path(__file__).resolve().parents[2]
    return {"schema":SCHEMA,"relation_registry":REGISTRY,
        "inputs":{name:sha256((root/"search"/name).read_bytes()).hexdigest()
                  for name in ("matsumoto_zero_sector.json","matsumoto_commutator_section.json","matsumoto_mixed_sections.json")},
        "linear_transport":{"X":integers(X),"Q":integers(q),"source_commuting_products":products,
                            "P_basis_images":images,"R_basis_images":[integers(t) for t in br]},
        "odd_lift":{"word":"Q3^-1 G3^-1 Q3","groupoid":g0.as_dict(),"outer_IA":base_serial(v0),
                    "source_coboundaries":[integers(t) for t in delta(v0)]},
        "parity_obstruction":{"row_order":"three source matrices, each flattened row-major 10 by 5; wedge pairs lexicographic, all indices zero-based",
                              "dual_support":list(WITNESS),"integral_IA_basis_values":coboundary_values,
                              "combined_module_values":module_values,"odd_lift_value":affine_value,"modulus":2},
        "even_lift":{"word":"R^-1 T3 T4^-1 g0^2","T3_chain_word":list(pointed_word(3)),"T4_chain_word":list(pointed_word(4)),
                     "groupoid_steps":steps,"linear":integers(even_l),"outer_IA":integers(even_t)},
        "all_parameter_transport":"In complete class-two subgroup images, C^j K_(a,b) C^-j = K_(a,b+2ja), for all integers a,b,j.",
        "odd_obstruction":"No integral outer automorphism with linear part Q^(2j+1) conjugates any K_(a,b) to any K_(c,d). This is a prescribed-linear-part obstruction, not full nonconjugacy.",
        "claim_levels":{"exact_transport_and_dual_certificate":"exact_external","all_parameter_model_statement":"exact_external"},
        "proof_reference":"reports/MATSUMOTO_INTEGRAL_TRANSPORT_PARITY.md",
        "scope":"Actual geometric-word composition plus exact class-two and integral dual identities. Model subgroup conjugacy is not an elementary Hurwitz certificate or an actual fibration equivalence.",
        "not_claimed":["full class-two subgroup-conjugacy classification","Hurwitz equivalence or inequivalence of the first Smith-blind pair",
                       "normalization of the actual factor subgroup by C","actual commutation or mixed substitution identities",
                       "all sections, arbitrary ambient equivalence, a complete Lean theorem or novelty"]}


def base_serial(t):
    return [[[Fraction(x).numerator,Fraction(x).denominator] for x in row] for row in t]


def audit():
    return deepcopy(_audit())


def verify(data):
    if certificate_json(data) != certificate_json(_audit()):
        raise ValueError("integral transport artifact mismatch")
