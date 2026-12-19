"""Complete displayed profile; deliberately incomplete ambient class match."""
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_internal_profile.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_internal_profile.json").read_text())


def test_independent_complete_displayed_profile_and_partial_ambient_match(checker, artifact):
    assert checker["verify"](artifact) == {
        "internal_class_counts": [7, 7], "factor_multiplicities": [4, 2, 2, 2, 2, 2, 2],
        "ambient_matched_indices": [0, 3, 4, 7], "ambient_unresolved_indices": [1, 2, 5, 6],
        "full_cubic_transporter_replays": 6, "claim": "displayed cubic factors only, not a Hurwitz theorem",
    }


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "claim", "scope", "limits", "unknown_as_proved"])
def test_false_claims_and_unknown_upgrades_are_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema":
        d["schema"] = "unknown"
    elif kind == "registry":
        d["relation_registry"] = "unknown"
    elif kind == "hash":
        d["inputs"]["matsumoto_integral_three.json"] = "0"*64
    elif kind == "claim":
        d["claim_levels"]["displayed_internal_profile_and_partial_ambient_match"] = "formal"
    elif kind == "scope":
        d["scope"] = "All ambient conjugators excluded"
    elif kind == "limits":
        d["not_claimed"] = []
    else:
        d["ambient_unresolved_indices"] = []
    with pytest.raises(ValueError):
        checker["verify"](d)


@pytest.mark.parametrize("kind", [
    "position", "operation", "flag", "factor", "source_state", "target_state", "top_boolean", "top_dimension",
    "top_value", "source_word", "conjugator_arc", "result_arc", "expected_state", "missing", "partition", "multiplicities",
])
def test_corrupt_actual_transporters_and_profiles_are_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    row = d["steps"][1]
    if kind == "position":
        row["position"] = True
    elif kind == "operation":
        row["operation"] = "unregistered-simplification"
    elif kind == "flag":
        row["checker"] = False
    elif kind == "factor":
        row["input"]["target_index"] = 5
    elif kind == "source_state":
        row["input"]["source_state"]["images"][0][0] += 1
    elif kind == "target_state":
        row["input"]["target_state"]["inverse_arc"][-1] += 1
    elif kind == "top_boolean":
        row["input"]["recipe"]["top_coordinates"][0] = False
    elif kind == "top_dimension":
        row["input"]["recipe"]["top_coordinates"].pop()
    elif kind == "top_value":
        row["input"]["recipe"]["top_coordinates"][0] += 1
    elif kind == "source_word":
        row["input"]["recipe"]["source_word"] = [5]
    elif kind == "conjugator_arc":
        row["output"]["conjugator"]["inverse_arc"][-1] += 1
    elif kind == "result_arc":
        row["output"]["result"]["inverse_arc"][-1] += 1
    elif kind == "expected_state":
        row["output"]["expected"]["images"][0][-1] += 1
    elif kind == "missing":
        d["steps"].pop()
    elif kind == "partition":
        d["class_partition"] = [[0, 4], [1, 2], [3], [5], [6], [7]]
    else:
        d["factor_multiplicities"][0] = 2
    with pytest.raises(ValueError):
        checker["verify"](d)
