from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.class_two_outer import EYE
from huang_hurwitz.matsumoto_section_power import audit,content,integers,replay,verify

ROOT = Path(__file__).resolve().parents[1]
INDEPENDENT = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_section_power.py"))


def test_stored_audit_and_independent_integral_replay():
    data = audit()
    assert json.loads((ROOT/"search/matsumoto_section_power.json").read_text()) == data
    verify(data)
    assert INDEPENDENT["verify"](data) == {"normalizer_words":3,"matrix_steps":23,"integral_IA_rank":45,"primitive_content":1}


def test_inner_lattice_has_unit_pivots_not_a_rational_saturation_assumption():
    data = audit()["integral_outer_IA"]
    for j,matrix in enumerate(data["inner_generators"]):
        for i,pivot in enumerate(data["unit_pivots"]):
            assert matrix[pivot["row"]][pivot["column"]] == (pivot["value"] if i == j else 0)
    assert data["complement_rank"] == 45


def test_whole_augmentation_seeds_are_integral_with_unit_content():
    data = audit()
    assert content(data["source_differences"]) == 1
    assert data["source_differences"][1][2][0] == 1
    assert all(row["seed_content"] == abs(row["exponent"]) for row in data["content_samples"])
    assert any(row["exponent"] == 10**12 for row in data["content_samples"])


def test_nonintegral_coordinates_are_not_truncated_or_two_localized():
    with pytest.raises(ValueError): integers(((Fraction(1,2),),))
    with pytest.raises(ValueError): content([((Fraction(1,2),),)])


@pytest.mark.parametrize("word",[(0,),(True,),(5,),(-5,)])
def test_invalid_replay_letters_are_rejected(word):
    with pytest.raises(ValueError): replay(word,[EYE]*4)
    with pytest.raises(ValueError): INDEPENDENT["replay"](word,[INDEPENDENT["EYE"]]*4)


def test_mutation_does_not_poison_the_cached_audit():
    data = audit()
    data["normalization"] = []
    assert len(audit()["normalization"]) == 3


@pytest.mark.parametrize("field",["registry","base_hash","word","position","operation","input","output","checker","square","difference","primitive","lattice","pivot","rank","splitting","content","sample","kernel","scope","claim","boolean","unknown"])
def test_corrupted_integral_audits_are_rejected(field):
    data = deepcopy(audit())
    step = data["normalization"][1]["steps"][0]
    if field == "registry": data["relation_registry"] = "unknown"
    elif field == "base_hash": data["base_audit_sha256"] = "0"*64
    elif field == "word": data["normalization"][1]["source_word"] = []
    elif field == "position": step["position"] = -1
    elif field == "operation": step["operation"] = "unnamed simplification"
    elif field == "input": step["input"][0][0] += 1
    elif field == "output": step["output"][0][0] += 1
    elif field == "checker": step["checker"] = False
    elif field == "square": data["square"]["source_word"] = []
    elif field == "difference": data["source_differences"][1][2][0] = 2
    elif field == "primitive": data["primitive_witness"]["value"] = 2
    elif field == "lattice": data["integral_outer_IA"]["inner_generators"][0][0][1] = 2
    elif field == "pivot": data["integral_outer_IA"]["unit_pivots"][0]["value"] = 2
    elif field == "rank": data["integral_outer_IA"]["complement_rank"] = 44
    elif field == "splitting": data["integral_outer_IA"]["statement"] = "the entire integral extension splits"
    elif field == "content": data["seed_content"] = 2
    elif field == "sample": data["content_samples"][-1]["seed_content"] = 0
    elif field == "kernel": data["kernel_formula"] = "contains a divisible element"
    elif field == "scope": data["not_claimed"] = []
    elif field == "claim": data["claim_levels"]["displayed_family_classification"] = "formal"
    elif field == "boolean": data["seed_content"] = True
    else: data["ignored"] = True
    with pytest.raises(ValueError): verify(data)
    with pytest.raises(ValueError): INDEPENDENT["verify"](data)
