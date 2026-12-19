"""Complete source image, primitive graded lattice and origin integrity."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_kernel.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_push_kernel.json").read_text())


def test_complete_actual_push_image(checker, artifact):
    assert checker["verify"](artifact) == {"lower_free_rank": 4, "lower_central_commutator_rank": 6,
        "top_kernel_rank": 30, "closure_rounds": 2, "nilpotency_class": 4, "lower_central_ranks": [4, 6, 20, 10]}


def test_deterministic_push_kernel_producer(artifact):
    from huang_hurwitz.matsumoto_push_kernel import build
    assert build() == artifact


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "claim", "scope", "limits", "class", "ranks"])
def test_source_or_geometry_upgrades_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema": d["schema"] = "unknown"
    elif kind == "registry": d["relation_registry"] = "unknown"
    elif kind == "hash": d["input_sha256"] = "0"*64
    elif kind == "claim": d["claim_levels"]["complete_actual_push_images"] = "formal"
    elif kind == "scope": d["scope"] = "Full geometric push group"
    elif kind == "limits": d["not_claimed"] = []
    elif kind == "class": d["nilpotency_class"] = 3
    else: d["lower_central_ranks"] = [4, 6, 20, 0]
    with pytest.raises(ValueError): checker["verify"](d)


@pytest.mark.parametrize("kind", ["lower_position", "lower_flag", "linear", "linear_rows", "linear_det", "commutator",
    "origin_index", "origin_arc", "missing_origin", "operation", "basis_arc", "preimage", "reverse", "pivot_boolean",
    "determinant", "false_stable", "missing_action", "action", "expansion", "graded_flag", "completion", "inverse",
    "bracket_preimage", "bracket_reverse"])
def test_corrupt_actual_and_integer_witnesses_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    low, r, last, graded = d["lower"], d["rounds"][0], d["rounds"][-1], d["graded"]
    if kind == "lower_position": low["position"] = False
    elif kind == "lower_flag": low["checker"] = False
    elif kind == "linear": low["output"]["linear_columns"][0][0] += 1
    elif kind == "linear_rows": low["output"]["linear_rows"] = [0]*4
    elif kind == "linear_det": low["output"]["linear_minor_determinant"] += 1
    elif kind == "commutator": low["output"]["commutator_columns"][-1][0] += 1
    elif kind == "origin_index": d["origins"][0]["left"] = 4
    elif kind == "origin_arc": d["origins"][0]["vector"][-1] += 1
    elif kind == "missing_origin": d["origins"].pop()
    elif kind == "operation": r["operation"] = "unnamed"
    elif kind == "basis_arc": r["basis"][-1][0] += 1
    elif kind == "preimage": r["basis_from_inputs"][0][0] += 1
    elif kind == "reverse": r["inputs_from_basis"][0][0] += 1
    elif kind == "pivot_boolean": r["pivot_rows"][0] = False
    elif kind == "determinant": r["minor_determinant"] += 1
    elif kind == "false_stable": r["stable"] = True
    elif kind == "missing_action": last["signed_actions"].pop()
    elif kind == "action": last["signed_actions"][0]["matrix"][0][0] += 1
    elif kind == "expansion": r["next_inputs"][0]["generator"] = 5
    elif kind == "graded_flag": graded["checker"] = False
    elif kind == "completion": graded["output"]["completion"][0][0] += 1
    elif kind == "inverse": graded["output"]["inverse"][0][0] += 1
    elif kind == "bracket_preimage": graded["output"]["basis_from_brackets"][0][0] += 1
    else: graded["output"]["brackets_from_basis"][0][0] += 1
    with pytest.raises(ValueError): checker["verify"](d)


def test_checker_independent_of_producer():
    text = (ROOT / "scripts/verify_matsumoto_push_kernel.py").read_text()
    assert "from huang_hurwitz" not in text and "import sympy" not in text
