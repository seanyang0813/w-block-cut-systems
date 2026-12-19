from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.class_two_outer import (EYE, ZERO, action, compose, encode,
                                         modulo, multiply, subtract)
from huang_hurwitz.free_group import FreeGroupAutomorphism, FreeWord
from huang_hurwitz.matsumoto_zero_sector import audit, verify
from huang_hurwitz.two_boundary_groupoid import (BoundaryAction, F, IDENTITY,
    P, SECOND, TO_NEW, TO_OLD, extension_generator, old_action,
    positive_boundary_twists, push_basis, raw_generator, raw_word)

ROOT = Path(__file__).resolve().parents[1]
INDEPENDENT = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_zero_sector.py"))


def test_stored_audit_and_independent_full_magnus_reconstruction():
    data = audit()
    assert json.loads((ROOT/"search/matsumoto_zero_sector.json").read_text()) == data
    verify(data)
    assert INDEPENDENT["verify"](data) == {"pushes":4,"finite_outer_orders":[216,5832],"arithmetic_levels":6}


def test_exact_old_new_basis_inverse_and_four_actual_pushes():
    assert TO_NEW.compose(TO_OLD) == TO_OLD.compose(TO_NEW) == IDENTITY
    for i,q in enumerate(push_basis()):
        assert q.cap_images() == F[:4]
        assert q.push_loop() == F[i]
        assert q.compose(q.inverse()) == q.inverse().compose(q) == BoundaryAction.identity()


def test_both_boundary_framings_survive_and_the_full_twist_is_calibrated():
    first,second = positive_boundary_twists()
    assert first != second != BoundaryAction.identity()
    assert second.forward == IDENTITY
    assert second.arc == SECOND.inverse()
    assert first.arc == P
    assert raw_word((1,2,3,4,5)*6) == first.compose(second)
    for value in (*[raw_generator(i) for i in range(1,6)],*push_basis()):
        for central in (first,second):
            assert central.compose(value) == value.compose(central)


def test_zero_elliptic_loop_and_nonzero_outer_IA_witness():
    assert push_basis()[0].push_loop().letters == (1,)
    p,t = encode(old_action(push_basis()[0]))
    n = subtract(p,EYE)
    assert multiply(n,n) == tuple((0,)*5 for _ in range(5))
    assert action(p,t) == t
    assert any(x for row in modulo(t,3) for x in row)
    assert audit()["push_class_two"]["primitive_witness"]["value"] == [5,1]


@pytest.mark.parametrize("i,j",[(1,2),(2,-3),(5,1),(-5,4),(0,2),(0,0),(4,0)])
def test_outer_encoding_is_a_homomorphism_on_actual_actions(i,j):
    left = raw_generator(i) if i else push_basis()[0]
    right = raw_generator(j) if j else push_basis()[0].inverse()
    assert encode(old_action(left.compose(right))) == compose(encode(old_action(left)),encode(old_action(right)))


@pytest.mark.parametrize("letters",[(1,),(1,2,-3),(5,4,3,-2,-1)])
def test_inner_actions_are_killed_but_not_replaced_by_identity_automorphisms(letters):
    g = FreeWord.from_letters(letters)
    phi = FreeGroupAutomorphism(tuple(g*x*g.inverse() for x in F))
    assert phi != IDENTITY
    assert encode(phi) == (EYE,ZERO)


@pytest.mark.parametrize("modulus",[3,9,27,81])
def test_characteristic_ring_coefficients_do_not_require_a_field(modulus):
    assert modulo(((Fraction(1,2),Fraction(-1,2)),),modulus) == ((pow(2,-1,modulus),(-pow(2,-1,modulus))%modulus),)


@pytest.mark.parametrize("value",[0,1,2,True,-3])
def test_bad_moduli_are_rejected(value):
    with pytest.raises(ValueError): modulo(EYE,value)


@pytest.mark.parametrize("value",[0,6,-6,True])
def test_bad_raw_and_extended_generators_are_rejected(value):
    with pytest.raises(ValueError): raw_generator(value)
    with pytest.raises(ValueError): extension_generator(value)


def test_inconsistent_groupoid_arc_or_inverse_is_rejected():
    q = push_basis()[0]
    with pytest.raises(ValueError): BoundaryAction(q.forward,IDENTITY,q.arc)
    with pytest.raises(ValueError): BoundaryAction(q.forward,q.backward,FreeWord.from_letters(()))
    with pytest.raises(ValueError): raw_generator(1).push_loop()


def test_cached_audit_is_not_mutable_through_the_public_result():
    data = audit()
    data["pushes"] = []
    assert len(audit()["pushes"]) == 4


@pytest.mark.parametrize("field",["registry","source","raw_arc","extension","push","frame","linear","IA","witness","order","group","basis","sample","tower","boolean","scope","claim","unknown"])
def test_tampering_fails_in_producer_and_independent_verifier(field):
    data = deepcopy(audit())
    if field == "registry": data["relation_registry"] = "unregistered"
    elif field == "source": data["source"][0]["chain_word"] = []
    elif field == "raw_arc": data["raw_generators"][4]["arc_image_prefix"] = []
    elif field == "extension": data["extensions"][0]["images"][0] = []
    elif field == "push": data["pushes"][0]["loop"] = [2]
    elif field == "frame": data["positive_boundary_twists"][1]["arc_image_prefix"] = []
    elif field == "linear": data["push_class_two"]["linear"][0][0] = [2,1]
    elif field == "IA": data["push_class_two"]["outer_IA"][0][0] = [2,1]
    elif field == "witness": data["push_class_two"]["primitive_witness"]["value"] = [0,1]
    elif field == "order": data["finite_mod3"]["joined_outer_order"] = 216
    elif field == "group": data["finite_mod3"]["source_linear_group"].pop()
    elif field == "basis": data["finite_mod3"]["augmentation_basis"] = [[0]*50]*3
    elif field == "sample": data["actual_power_samples"].pop()
    elif field == "tower": data["arithmetic_tower_samples"][0]["B1_conjugate_outer_IA_modulus"] = [[0]*5]*10
    elif field == "boolean": data["push_class_two"]["N_squared_zero"] = 1
    elif field == "scope": data["not_claimed"] = []
    elif field == "claim": data["claim_levels"]["section_tower"] = "formal"
    else: data["ignored"] = True
    with pytest.raises(ValueError): verify(data)
    with pytest.raises(ValueError): INDEPENDENT["verify"](data)
