from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.class_two_outer import EYE, ZERO, action, canonical, multiply
from huang_hurwitz.matsumoto_integral_transport import audit, transport_matrix, units, verify

ROOT = Path(__file__).resolve().parents[1]
INDEPENDENT = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_integral_transport.py"))


def test_stored_transport_is_replayed_independently():
    data = audit()
    assert json.loads((ROOT/"search/matsumoto_integral_transport.json").read_text()) == data
    verify(data)
    assert INDEPENDENT["verify"](data) == {
        "integral_IA_units":45,"module_checks":15,"dual_support":12,
        "actual_even_compositions":5,"claim":"prescribed transport only"}


@pytest.mark.parametrize("exponent",[-10**12,-3,-1,0,1,2,7,10**12])
def test_transport_power_law_and_module_formula(exponent):
    q = transport_matrix(exponent)
    assert multiply(q,transport_matrix(-exponent)) == EYE
    assert multiply(q,transport_matrix(2)) == transport_matrix(exponent+2)
    with (ROOT/"search/matsumoto_commutator_section.json").open() as stream:
        old = json.load(stream)
    bp,br = (old["augmentation_modules"][name]["basis"] for name in ("P","R"))
    for j,t in enumerate(bp):
        target = tuple(tuple(Fraction(t[r][k]+exponent*sum(INDEPENDENT["PHI"][i][j]*br[i][r][k] for i in range(2)))
                             for k in range(5)) for r in range(10))
        assert action(q,t) == target
    assert all(action(q,t) == tuple(tuple(map(Fraction,row)) for row in t) for t in br)


@pytest.mark.parametrize("bad",[True,False,1.0,"2",None])
def test_transport_rejects_nonintegers(bad):
    with pytest.raises(ValueError):
        transport_matrix(bad)


def test_dual_covers_the_entire_integral_IA_complement():
    assert len(units()) == 45
    assert all(canonical(t) == t for t in units())
    data = audit()["parity_obstruction"]
    assert len(data["integral_IA_basis_values"]) == 45
    assert len(data["combined_module_values"]) == 15
    assert all(x%2 == 0 for x in data["integral_IA_basis_values"]+data["combined_module_values"])
    assert data["odd_lift_value"] == -1


def test_even_conjugator_is_an_actual_word_but_not_a_hurwitz_certificate():
    data = audit()
    assert data["even_lift"]["outer_IA"] == [list(row) for row in ZERO]
    assert data["even_lift"]["linear"] == [list(row) for row in transport_matrix(2)]
    assert [step["control"] for step in data["even_lift"]["groupoid_steps"]] == ["R_inverse","T3","T4_inverse","g0","g0"]
    assert "not an elementary Hurwitz certificate" in data["scope"]
    assert "Hurwitz equivalence or inequivalence of the first Smith-blind pair" in data["not_claimed"]


def test_mutating_returned_data_does_not_change_the_cached_audit():
    data = audit()
    data["parity_obstruction"]["dual_support"] = []
    assert len(audit()["parity_obstruction"]["dual_support"]) == 12


@pytest.mark.parametrize("field",[
    "schema","registry","hash","X","Q","commuting","P_image","R_image",
    "odd_arc","odd_IA","coboundary","dual","unit_value","module_value","affine_value",
    "modulus","even_word","point_word","position","input","output","operation","control",
    "checker","even_IA","even_linear","scope","claim","boolean","unknown"])
def test_malformed_transport_data_are_rejected_by_both_checkers(field):
    data = deepcopy(audit())
    dual,even = data["parity_obstruction"],data["even_lift"]
    step = even["groupoid_steps"][2]
    if field == "schema":data["schema"] = "unknown"
    elif field == "registry":data["relation_registry"] = "unknown"
    elif field == "hash":data["inputs"]["matsumoto_mixed_sections.json"] = "0"*64
    elif field == "X":data["linear_transport"]["X"][0][0] = 1
    elif field == "Q":data["linear_transport"]["Q"][0][0] = 2
    elif field == "commuting":data["linear_transport"]["source_commuting_products"][0][0][0] += 1
    elif field == "P_image":data["linear_transport"]["P_basis_images"][0][0][0] += 1
    elif field == "R_image":data["linear_transport"]["R_basis_images"][0][0][0] += 1
    elif field == "odd_arc":data["odd_lift"]["groupoid"]["arc_image_prefix"] = []
    elif field == "odd_IA":data["odd_lift"]["outer_IA"][0][0] = [100,1]
    elif field == "coboundary":data["odd_lift"]["source_coboundaries"][0][0][0] += 1
    elif field == "dual":dual["dual_support"].pop()
    elif field == "unit_value":dual["integral_IA_basis_values"][0] += 2
    elif field == "module_value":dual["combined_module_values"][0] += 2
    elif field == "affine_value":dual["odd_lift_value"] = 0
    elif field == "modulus":dual["modulus"] = 3
    elif field == "even_word":even["word"] = "g0"
    elif field == "point_word":even["T3_chain_word"] = []
    elif field == "position":step["position"] = -1
    elif field == "input":step["input"]["images"][0] = []
    elif field == "output":step["output"]["inverse_images"][0] = []
    elif field == "operation":step["operation"] = "Hurwitz"
    elif field == "control":step["control"] = "unknown"
    elif field == "checker":step["checker"] = False
    elif field == "even_IA":even["outer_IA"][0][0] = 1
    elif field == "even_linear":even["linear"][0][0] = 2
    elif field == "scope":data["scope"] = "This proves actual Hurwitz equivalence."
    elif field == "claim":data["claim_levels"]["all_parameter_model_statement"] = "formal"
    elif field == "boolean":even["linear"][0][0] = True
    else:data["unexpected"] = True
    with pytest.raises(ValueError):verify(data)
    with pytest.raises(ValueError):INDEPENDENT["verify"](data)
