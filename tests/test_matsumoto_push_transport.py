"""Positive repaired image match does not overwrite the old fixed-g obstruction."""
from copy import deepcopy
import json
from pathlib import Path
import runpy
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_transport.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_push_transport.json").read_text())


def test_complete_corrected_internal_match(checker, artifact):
    assert checker["verify"](artifact) == {"matched_types": 8, "matched_occurrences": 16,
        "normalizer_generator_checks": 8, "actual_push_correction": True, "whole_integral_cubic_images": True,
        "scope": "cubic images and internal factor classes, not Hurwitz equivalence"}


def test_deterministic_producer(artifact):
    producer = runpy.run_path(str(ROOT / "scripts/generate_matsumoto_push_transport.py"))
    assert producer["build"]() == artifact


def test_old_fixed_g_obstruction_is_preserved(artifact):
    old = json.loads((ROOT / "search/matsumoto_cyclic_parity.json").read_text())
    assert old["excluded_source_indices"] == [1, 2, 5, 6]
    output = artifact["steps"][0]["output"]
    assert output["old_conjugator"] != output["new_conjugator"]
    assert "Original Hurwitz equivalence" in artifact["not_claimed"]


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "claim", "scope", "limits", "permutation", "occurrences"])
def test_false_geometry_upgrades_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema": d["schema"] = "unknown"
    elif kind == "registry": d["relation_registry"] = "unknown"
    elif kind == "hash": d["inputs"]["search/matsumoto_push_kernel.json"] = "0"*64
    elif kind == "claim": d["claim_levels"]["actual_cubic_whole_images_and_internal_factor_classes"] = "formal"
    elif kind == "scope": d["scope"] = "Section-preserving fibration isomorphism"
    elif kind == "limits": d["not_claimed"] = []
    elif kind == "permutation": d["factor_type_permutation"] = list(range(8))
    else: d["matched_factor_occurrences"] = 32
    with pytest.raises(ValueError): checker["verify"](d)


@pytest.mark.parametrize("kind", ["position", "operation", "flag", "missing", "push_boolean", "push_dimension", "push_value",
    "correction_arc", "old_conjugator", "new_conjugator", "normalizer_even", "source_index", "target_index", "base_word",
    "base_boolean", "fixed_dimension", "fixed_power", "top_dimension", "top_boolean", "top_value", "exponent",
    "conjugator_arc", "result_arc", "expected_arc"])
def test_corrupt_normalizers_and_all_factor_replays_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    normal, row = d["steps"][0], d["steps"][2]
    if kind == "position": row["position"] = True
    elif kind == "operation": row["operation"] = "unnamed"
    elif kind == "flag": row["checker"] = False
    elif kind == "missing": d["steps"].pop()
    elif kind == "push_boolean": normal["input"]["push_top_coordinates"][0] = False
    elif kind == "push_dimension": normal["input"]["push_top_coordinates"].pop()
    elif kind == "push_value": normal["input"]["push_top_coordinates"][0] += 1
    elif kind == "correction_arc": normal["output"]["correction"]["inverse_arc"][-1] += 1
    elif kind == "old_conjugator": normal["output"]["old_conjugator"]["images"][0][0] += 1
    elif kind == "new_conjugator": normal["output"]["new_conjugator"]["inverse_arc"][-1] += 1
    elif kind == "normalizer_even": normal["output"]["target_generator_defects"][0][0] += 2
    elif kind == "source_index": row["input"]["source_index"] = 7
    elif kind == "target_index": row["input"]["target_index"] = 1
    elif kind == "base_word": row["input"]["base_recipe"]["source_word"] = [5]
    elif kind == "base_boolean": row["input"]["base_recipe"]["old_module_coordinates"][0] = False
    elif kind == "fixed_dimension": row["input"]["fixed_basis"].pop()
    elif kind == "fixed_power": row["input"]["fixed_powers"][0] += 1
    elif kind == "top_dimension": row["input"]["top_coordinates"].pop()
    elif kind == "top_boolean": row["input"]["top_coordinates"][0] = False
    elif kind == "top_value": row["input"]["top_coordinates"][0] += 1
    elif kind == "exponent": row["input"]["primitive_exponent"] += 1
    elif kind == "conjugator_arc": row["output"]["conjugator"]["inverse_arc"][-1] += 1
    elif kind == "result_arc": row["output"]["conjugated_target"]["inverse_arc"][-1] += 1
    else: row["output"]["image_source"]["inverse_arc"][-1] += 1
    with pytest.raises(ValueError): checker["verify"](d)


def test_checker_has_no_producer_or_symbolic_imports():
    text = (ROOT / "scripts/verify_matsumoto_push_transport.py").read_text()
    assert "from huang_hurwitz" not in text and "import sympy" not in text
