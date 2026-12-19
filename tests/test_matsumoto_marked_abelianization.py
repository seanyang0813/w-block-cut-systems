"""Marked-image abelianizations, not original factorization equivalence."""
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_marked_abelianization.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_marked_abelianization.json").read_text())


def test_complete_marked_abelianizations_and_actual_transport(checker, artifact):
    assert checker["verify"](artifact) == {
        "marked_generator_types": 8, "factor_entries": 16,
        "class_two": {"free_rank": 2, "torsion": [2, 2, 8]},
        "class_three": {"free_rank": 4, "torsion": [2, 4, 4]},
        "literal_marked_lattice_equality": True,
        "actual_transport_permutation": [0, 6, 5, 7, 4, 2, 1, 3],
        "claim": "image abelianizations, not Hurwitz equivalence",
    }


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "scope", "claim", "limits", "factor_pattern"])
def test_invalid_headers_are_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema":
        d["schema"] = "unknown"
    elif kind == "registry":
        d["relation_registry"] = "unknown"
    elif kind == "hash":
        d["inputs"]["matsumoto_integral_three.json"] = "0"*64
    elif kind == "scope":
        d["scope"] = "Full geometric Hurwitz equivalence"
    elif kind == "claim":
        d["claim_levels"]["marked_image_abelianization"] = "formal"
    elif kind == "limits":
        d["not_claimed"] = []
    else:
        d["factor_type_pattern"][0] = 1
    with pytest.raises(ValueError):
        checker["verify"](d)


@pytest.mark.parametrize("kind", [
    "missing_zero_lift", "relator_flag", "relator_position", "relator_operation", "word_input", "word_output",
    "origin_coordinate", "lift_coordinate", "lift_output", "missing_action", "action_output",
    "basis_boolean", "basis_preimage", "opposite_containment", "split_inverse", "split_relation", "torsion",
    "transport_permutation", "transport_map", "transport_coordinate", "transport_flag",
])
def test_malformed_relators_and_integer_witnesses_are_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    f = d["families"][0]
    rel = f["class_two_relators"][0]
    lat = f["lattices"]["3"]
    if kind == "missing_zero_lift":
        cubic = json.loads((ROOT / "search/matsumoto_integral_three.json").read_text())
        origins = {checker["recipe_key"](r) for r in cubic["kernel_certificates"][0]["origins"]}
        i = next(i for i, r in enumerate(f["class_two_relators"]) if checker["recipe_key"](r["input"]) not in origins)
        f["class_two_relators"].pop(i)
    elif kind == "relator_flag":
        rel["checker"] = False
    elif kind == "relator_position":
        rel["position"] = False
    elif kind == "relator_operation":
        rel["operation"] = "unnamed-simplification"
    elif kind == "word_input":
        f["word_exponent_replay"][0]["input"][0][0] += 1
    elif kind == "word_output":
        f["word_exponent_replay"][-1]["output"][0][0] += 1
    elif kind == "origin_coordinate":
        f["origin_coordinates"][0][0] += 1
    elif kind == "lift_coordinate":
        f["class_three_relators"][0]["input"]["top_coordinates"][0] += 1
    elif kind == "lift_output":
        f["class_three_relators"][0]["output"][0] += 1
    elif kind == "missing_action":
        f["class_three_relators"].pop()
    elif kind == "action_output":
        f["class_three_relators"][-1]["output"][0] += 1
    elif kind == "basis_boolean":
        lat["basis"][0][0] = False
    elif kind == "basis_preimage":
        lat["basis_from_relators"][0][0] += 1
    elif kind == "opposite_containment":
        lat["relators_from_basis"][0][0] += 1
    elif kind == "split_inverse":
        lat["splitting_inverse"][0][0] += 1
    elif kind == "split_relation":
        lat["split_relations"][0][0] += 1
    elif kind == "torsion":
        lat["torsion_orders"] = [2, 2, 8]
    elif kind == "transport_permutation":
        d["actual_transport"][0]["output"]["permutation"][0] = 1
    elif kind == "transport_map":
        d["actual_transport"][0]["output"]["generator_class_map"][0][0] += 1
    elif kind == "transport_coordinate":
        d["actual_transport"][0]["output"]["difference_coordinates"][0][0] += 1
    else:
        d["actual_transport"][0]["checker"] = False
    with pytest.raises(ValueError):
        checker["verify"](d)
