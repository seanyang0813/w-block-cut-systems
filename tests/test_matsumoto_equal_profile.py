from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import pytest

from huang_hurwitz.matsumoto_equal_profile import equal_profile_audit, formal_pair_word
from huang_hurwitz.matsumoto_nilpotent import magnus

spec = spec_from_file_location("equal_profile_independent_checker", Path(__file__).resolve().parents[1] / "scripts/verify_matsumoto_equal_profile.py")
checker = module_from_spec(spec)
spec.loader.exec_module(checker)


@pytest.fixture(scope="module")
def audit():
    return equal_profile_audit()


def test_same_nonzero_first_degree_but_different_mod3_second_degree(audit):
    assert checker.verify(audit) == 2
    a, b = audit["rows"]
    assert a["integer_degree_one"] == b["integer_degree_one"] == [{"indices": [0], "coefficient": 3}]
    assert a["Mess_polynomial_from_ordinary_proof"] == b["Mess_polynomial_from_ordinary_proof"] == [3]
    assert a["mod3_R_difference"] == []
    assert b["mod3_R_difference"][0] == {"indices": [0,1], "coefficient": 1}
    assert all(row["raw_product_Delta4"] for row in audit["rows"])


def test_grid_includes_detected_and_undetected_commutator_powers(audit):
    assert len(audit["arithmetic_grid"]) == 48
    for row in audit["arithmetic_grid"]:
        assert bool(row["mod_p_R_difference"]) == (row["commutator_power"] % row["prime"] != 0)


@pytest.mark.parametrize("change", ["integer", "mod3", "duplicate", "word", "formal", "factor", "source", "polynomial", "flag", "prime", "closed", "grid", "boolean_coefficient", "boolean_power", "boolean_source", "missing_row"])
def test_independent_checker_rejects_tampering(audit, change):
    data = deepcopy(audit)
    row = data["rows"][1]
    if change == "integer":
        row["integer_degree_one"][0]["coefficient"] = 4
    elif change == "mod3":
        row["mod3_R_difference"][0]["coefficient"] = 2
    elif change == "duplicate":
        row["mod3_degree_two"].append(row["mod3_degree_two"][0])
    elif change == "word":
        row["raw_braid_word"] = []
    elif change == "formal":
        row["formal_free_word_xy"] = [1]
    elif change == "factor":
        row["factorization"][8] = []
    elif change == "source":
        data["source_words"]["e"] = []
    elif change == "polynomial":
        row["Mess_polynomial_from_ordinary_proof"] = [4]
    elif change == "flag":
        row["raw_product_Delta4"] = False
    elif change == "prime":
        data["coefficient_prime"] = 2
    elif change == "closed":
        data["closed_control"]["conjugator_difference_is_nontrivial_commutator"] = False
    elif change == "grid":
        data["arithmetic_grid"][0]["mod_p_degree_two"] = []
    elif change == "boolean_coefficient":
        row["mod3_degree_two"][0]["coefficient"] = True
    elif change == "boolean_power":
        row["commutator_power"] = True
    elif change == "boolean_source":
        data["source_words"]["b"][1] = True
    else:
        data["rows"].pop()
    with pytest.raises(ValueError):
        checker.verify(data)


def test_formal_negative_powers_are_expanded_with_integral_binomials():
    assert magnus(formal_pair_word(-3,-1), 2) == {(): 1, (0,): -3, (0,0): 6, (0,1): -1, (1,0): 1}


@pytest.mark.parametrize("n,q", [(True,1), (3,True), (3.0,1), (3,"1")])
def test_word_constructor_rejects_nonintegers(n,q):
    with pytest.raises(ValueError):
        formal_pair_word(n,q)
