"""All-internal-conjugator obstruction for one ambient map, never all maps."""
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_cyclic_parity.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_cyclic_parity.json").read_text())


def test_complete_fixed_conjugator_obstruction(checker, artifact):
    assert checker["verify"](artifact) == {
        "excluded_source_indices": [1, 2, 5, 6], "old_fixed_kernel_ranks": [3]*4,
        "modulus": 2, "replayed_steps": 12, "scope": "specified ambient conjugator only"}


def test_deterministic_producer_matches_artifact(artifact):
    producer = runpy.run_path(str(ROOT / "scripts/generate_matsumoto_cyclic_parity.py"))
    assert producer["build"]() == artifact


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "indices", "conjugator", "claim", "scope", "limits"])
def test_unproved_upgrades_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema":
        d["schema"] = "unknown"
    elif kind == "registry":
        d["relation_registry"] = "unknown"
    elif kind == "hash":
        d["inputs"]["matsumoto_integral_three.json"] = "0"*64
    elif kind == "indices":
        d["excluded_source_indices"] = list(range(8))
    elif kind == "conjugator":
        d["ambient_conjugator"] = "all ambient conjugators"
    elif kind == "claim":
        d["claim_levels"]["specified_conjugator_internal_factor_class_obstruction"] = "formal"
    elif kind == "scope":
        d["scope"] = "Hurwitz inequivalent sectioned fibrations"
    else:
        d["not_claimed"] = []
    with pytest.raises(ValueError):
        checker["verify"](d)


@pytest.mark.parametrize("kind", [
    "position", "operation", "flag", "unknown_field", "missing", "index", "old_action", "unimodular",
    "inverse", "image", "nonprimitive_kernel", "kernel_copy", "old_word", "old_boolean", "source_word",
    "residue_even", "primitive_defect_even", "fixed_defect_even", "factor_action_even", "primitive_action_even",
    "character", "character_boolean", "character_dimension", "pairing", "pairing_boolean",
])
def test_corrupt_replays_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    k, state, parity = d["steps"][:3]
    if kind == "position":
        k["position"] = False
    elif kind == "operation":
        state["operation"] = "unnamed-simplification"
    elif kind == "flag":
        parity["checker"] = False
    elif kind == "unknown_field":
        state["output"]["assume_equal"] = True
    elif kind == "missing":
        d["steps"].pop()
    elif kind == "index":
        k["input"]["target_index"] = 2
    elif kind == "old_action":
        k["input"]["old_action"][0][0] += 2
    elif kind == "unimodular":
        k["output"]["unimodular"][0][0] += 1
    elif kind == "inverse":
        k["output"]["inverse"][0][0] += 1
    elif kind == "image":
        k["output"]["image"][0][1] = 1
    elif kind == "nonprimitive_kernel":
        for row in k["output"]["basis"]:
            row[0] *= 2
        state["input"]["old_fixed_basis"] = deepcopy(k["output"]["basis"])
    elif kind == "kernel_copy":
        state["input"]["old_fixed_basis"][0][0] += 1
    elif kind == "old_word":
        state["input"]["lower_transporter"]["old_module_coordinates"] = [0, 0, 0, 0]
    elif kind == "old_boolean":
        state["input"]["lower_transporter"]["old_module_coordinates"][0] = False
    elif kind == "source_word":
        state["input"]["lower_transporter"]["source_word"] = [5]
    elif kind == "residue_even":
        state["output"]["residue"][0] += 2
    elif kind == "primitive_defect_even":
        state["output"]["primitive_defect"][0] += 2
    elif kind == "fixed_defect_even":
        state["output"]["fixed_defects"][0][0] += 2
    elif kind == "factor_action_even":
        state["output"]["factor_action"][0][0] += 2
    elif kind == "primitive_action_even":
        state["output"]["primitive_action"][0][0] += 2
    elif kind == "character":
        parity["input"]["character"] = [0]*44
    elif kind == "character_boolean":
        parity["input"]["character"][0] = False
    elif kind == "character_dimension":
        parity["input"]["character"].pop()
    elif kind == "pairing":
        parity["output"]["primitive_defect"] = 1
    else:
        parity["output"]["target"] = True
    with pytest.raises(ValueError):
        checker["verify"](d)


def test_checker_source_has_no_producer_or_symbolic_imports():
    text = (ROOT / "scripts/verify_matsumoto_cyclic_parity.py").read_text()
    assert "from huang_hurwitz" not in text
    assert "import sympy" not in text
    assert "generate_matsumoto" not in text
