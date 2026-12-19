from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

from huang_hurwitz.matsumoto_nilpotent import formal_word, magnus, nilpotent_audit

spec = spec_from_file_location("nilpotent_independent_checker", Path(__file__).resolve().parents[1] / "scripts/verify_matsumoto_nilpotent.py")
checker = module_from_spec(spec)
spec.loader.exec_module(checker)


def test_zero_polynomial_case_has_nonzero_second_tensor():
    expansion = magnus(formal_word(2), 2)
    assert expansion == {(): 1, (0,1): 1, (1,0): -1}


def test_generated_rows_have_independently_verified_binomial_tensors():
    data = nilpotent_audit()
    assert checker.verify(data) == 6
    assert data["closed_negative_control"]["v2_nonidentity"]
    assert "not a Hurwitz" in data["scope"]


@pytest.mark.parametrize("change", ["coefficient", "duplicate", "word", "power", "degree", "source", "closed", "bound", "content_boolean", "coefficient_boolean", "source_boolean", "power_boolean"])
def test_independent_checker_rejects_tampering(change):
    data = deepcopy(nilpotent_audit())
    row = data["rows"][2]
    if change == "coefficient":
        row["leading_tensor"][0]["coefficient"] += 1
    elif change == "duplicate":
        row["leading_tensor"].append(row["leading_tensor"][0])
    elif change == "word":
        row["raw_braid_word"] = []
    elif change == "power":
        row["powers"][0]["scaled_content"] = 1
    elif change == "degree":
        row["k"] = True
    elif change == "source":
        data["source_words"]["d"] = []
    elif change == "bound":
        row["surface_Johnson_bound_from_ordinary_proof"] += 1
    elif change == "content_boolean":
        row["difference_content"] = True
    elif change == "coefficient_boolean":
        row["witness_coefficient"] = True
    elif change == "source_boolean":
        data["source_words"]["b"][1] = True
    elif change == "power_boolean":
        row["powers"][2]["scaled_content"] = True
    else:
        data["closed_negative_control"]["v2_nonidentity"] = False
    with pytest.raises(ValueError):
        checker.verify(data)


@pytest.mark.parametrize("value", [0, -1, True, 1.5])
def test_invalid_tensor_degree_rejected(value):
    with pytest.raises(ValueError):
        formal_word(value)


def test_magnus_inverse_series_and_group_cancellation():
    assert magnus((1,-1,2,-2), 5) == {(): 1}
    assert magnus((-1,), 3) == {(): 1, (0,): -1, (0,0): 1, (0,0,0): -1}
