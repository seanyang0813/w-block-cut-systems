from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.class_two_outer import EYE,ZERO,encode
from huang_hurwitz.matsumoto_commutator_section import audit,verify
from huang_hurwitz.two_boundary_groupoid import F,old_action,push_basis

ROOT = Path(__file__).resolve().parents[1]
INDEPENDENT = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_commutator_section.py"))


def test_stored_audit_and_independent_integral_module_certificates():
    data = audit()
    assert json.loads((ROOT/"search/matsumoto_commutator_section.json").read_text()) == data
    verify(data)
    assert INDEPENDENT["verify"](data) == {"actual_groupoid_steps":4,"module_ranks":[3,2],"IA_commutator_content":1}


def test_actual_commutator_is_homologically_invisible_but_not_class_two_trivial():
    q1,q2,*_=push_basis()
    r=q1.compose(q2).compose(q1.inverse()).compose(q2.inverse())
    assert r.cap_images() == F[:4]
    assert r.push_loop().letters == (1,2,-1,-2)
    linear,s = encode(old_action(r))
    assert linear == EYE
    assert s != ZERO
    assert all(x.denominator == 1 for row in s for x in row)
    assert audit()["factorwise_integral_homology_unchanged"] is True


def test_full_integral_module_bases_have_different_ranks_without_saturation_claims():
    data = audit()
    assert data["augmentation_modules"]["P"]["rank"] == 3
    assert data["augmentation_modules"]["R"]["rank"] == 2
    assert data["combined_module_rank"] == 5
    assert data["augmentation_modules"]["P"]["pivot_minor_determinant"] == [-12,1]
    assert data["augmentation_modules"]["R"]["pivot_minor_determinant"] == [-2,1]
    for module in data["augmentation_modules"].values():
        assert module["integral_module_basis"] is True
        assert all(x[1] == 1 for row in module["seed_coordinates"] for x in row)
        assert all(x[1] == 1 for a in module["generator_actions"] for row in a["matrix"] for x in row)


def test_displayed_R_module_has_an_exact_small_source_action():
    row = audit()["augmentation_modules"]["R"]["generator_actions"][1]
    assert row["source_letter"] == 2
    assert row["matrix"] == [[[1,1],[-2,1]],[[0,1],[1,1]]]


def test_power_controls_include_zero_and_large_exponents():
    rows = audit()["power_controls"]
    assert any(x["exponent"] == 10**12 for x in rows)
    assert all(x["kernel_content"] == abs(x["exponent"]) for x in rows)
    assert all(x["kernel_rank"] == (2 if x["exponent"] else 0) for x in rows)


def test_mutation_does_not_change_the_cached_expected_data():
    x = audit()
    x["augmentation_modules"] = {}
    assert set(audit()["augmentation_modules"]) == {"P","R"}


@pytest.mark.parametrize("field",["registry","input_hash","operation","position","input","output","checker","frame","inverse","loop","old_word","linear","IA","homology","content","witness","basis","origin","rank","combined","pivot","det","seed","action","integral","power","classification","scope","claim","boolean","unknown"])
def test_tampering_is_rejected_by_both_implementations(field):
    x = deepcopy(audit())
    module = x["augmentation_modules"]["R"]
    step = x["groupoid_steps"][0]
    if field == "registry": x["relation_registry"] = "unknown"
    elif field == "input_hash": x["inputs"]["matsumoto_zero_sector.json"] = "0"*64
    elif field == "operation": step["operation"] = "unnamed relation"
    elif field == "position": step["position"] = -1
    elif field == "input": step["input"]["images"][0] = []
    elif field == "output": step["output"]["images"][0] = []
    elif field == "checker": step["checker"] = False
    elif field == "frame": x["commutator"]["arc_image_prefix"] = []
    elif field == "inverse": x["commutator"]["inverse_images"][0] = []
    elif field == "loop": x["based_loop"] = []
    elif field == "old_word": x["old_images"][0] = []
    elif field == "linear": x["linear"][0][0] = 2
    elif field == "IA": x["outer_IA"][0][0] = 1
    elif field == "homology": x["factorwise_integral_homology_unchanged"] = False
    elif field == "content": x["kernel_seed_content"] = 2
    elif field == "witness": x["primitive_witness"]["value"] = 2
    elif field == "basis": module["basis"][0][0][0] += 1
    elif field == "origin": module["origins"][0]["source_word"] = [1]
    elif field == "rank": module["rank"] = 3
    elif field == "combined": x["combined_module_rank"] = 3
    elif field == "pivot": module["pivot_rows"] = [0,0]
    elif field == "det": module["pivot_minor_determinant"] = [0,1]
    elif field == "seed": module["seed_coordinates"][1][0] = [2,1]
    elif field == "action": module["generator_actions"][0]["matrix"][0][0] = [1,2]
    elif field == "integral": module["integral_module_basis"] = False
    elif field == "power": x["power_controls"].pop()
    elif field == "classification": x["classification"] = "all sections classified"
    elif field == "scope": x["not_claimed"] = []
    elif field == "claim": x["claim_levels"]["section_family_classification"] = "formal"
    elif field == "boolean": module["rank"] = True
    else: x["ignored"] = True
    with pytest.raises(ValueError): verify(x)
    with pytest.raises(ValueError): INDEPENDENT["verify"](x)
