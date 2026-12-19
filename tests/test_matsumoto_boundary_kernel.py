from copy import deepcopy
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.matsumoto_boundary_kernel import audit, even_schreier, quotient_image, quotient_reduce, verify


ROOT = Path(__file__).resolve().parents[1]
CHECKER = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_boundary_kernel.py"))


def test_independent_based_action_and_quotient_checks():
    assert CHECKER["verify"](audit()) == (4, 7)


def test_artifact_is_current():
    import json
    data = json.loads((ROOT / "search/matsumoto_boundary_kernel.json").read_text())
    verify(data)
    CHECKER["verify"](data)


def test_fresh_snapshots_cannot_poison_cached_expected_state():
    value = audit()
    value["control"]["v"] = []
    assert audit()["control"]["v"]


def test_nonabelian_witness_invisible_to_quotient_abelianization():
    value = audit()["control"]["quotient_loop"]
    assert sum((1 if x > 0 else -1) for x in value if abs(x) == 1) == 0
    assert sum((1 if x > 0 else -1) for x in value if abs(x) == 2) == 0
    assert sum(abs(x) == 3 for x in value) % 2 == 0
    assert value


def test_all_power_non_cancellation_is_not_inferred_from_finite_rows():
    g = tuple(audit()["control"]["quotient_loop"])
    assert quotient_reduce(g + g) == g + g
    assert quotient_reduce(g * 100) == g * 100
    assert len(quotient_reduce(g * 100)) == 2600


def test_larger_known_stabilizers_already_match_the_detected_action():
    data = audit()["known_stabilizers"]
    assert data["quotient_action_can_be_matched_by_known_stabilizers"] is True
    assert len(data["Q_neutral_residual_point_loop"]) == 100
    assert not quotient_image(data["Q_neutral_residual_point_loop"])


def test_schreier_rewrite_rejects_odd_input():
    with pytest.raises(ValueError):
        even_schreier((1,))


@pytest.mark.parametrize("word", [(True,), (0,), (4,), (1.0,)])
def test_quotient_reducer_rejects_malformed_letters(word):
    with pytest.raises(ValueError):
        quotient_reduce(word)


@pytest.mark.parametrize("word", [(False,), (0,), (6,), ("1",)])
def test_sphere_projection_rejects_malformed_letters(word):
    with pytest.raises(ValueError):
        quotient_image(word)


def corrupt(data, kind):
    if kind == "sphere":
        data["generators"][0]["sphere_images"][0] = []
    elif kind == "quotient":
        data["quotient"]["sphere_generator_images"][2] = [1]
    elif kind == "loop":
        data["control"]["quotient_loop"] = []
    elif kind == "power":
        data["power_controls"][-1]["length"] += 1
    elif kind == "boolean":
        data["control"]["closed_identity"] = 1
    elif kind == "doublecoset":
        data["control"]["integer_powers_have_distinct_factor_double_cosets"] = False
    elif kind == "category":
        data["not_checked"] = []
    elif kind == "promotion":
        data["claim_levels"]["marked_inequivalence"] = "exact_external"
    elif kind == "stabilizer":
        data["known_stabilizers"]["target_matching_word_in_even_basis"] = []
    elif kind == "innerbasis":
        data["known_stabilizers"]["even_inner_basis"][0]["quotient_loop"] = []
    else:
        data["extra"] = True


@pytest.mark.parametrize("kind", ["sphere", "quotient", "loop", "power", "boolean", "doublecoset", "category", "promotion", "stabilizer", "innerbasis", "extra"])
def test_independent_and_producer_reject_corruptions(kind):
    data = deepcopy(audit())
    corrupt(data, kind)
    with pytest.raises(ValueError):
        verify(data)
    with pytest.raises(ValueError):
        CHECKER["verify"](data)
