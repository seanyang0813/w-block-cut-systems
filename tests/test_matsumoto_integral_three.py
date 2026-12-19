"""Independent whole integral cubic witnesses, not geometric equivalence."""
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz import matsumoto_integral_three as model

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_integral_three.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_integral_three.json").read_text())


def test_independent_whole_integral_collision(checker, artifact):
    assert checker["verify"](artifact) == {
        "actual_conjugator_letters": 255, "kernel_ranks": [44, 44],
        "closure_rounds": [3, 3], "signed_final_actions": 32,
        "original_generator_inclusions": 16, "top_coordinates": 750,
        "claim": "integral framed subgroup images only",
    }


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "claim", "scope", "not_claimed", "word", "correction"])
def test_false_headers_and_conjugators_are_rejected(checker, artifact, kind):
    data = deepcopy(artifact)
    if kind == "schema":
        data["schema"] = "unregistered"
    elif kind == "registry":
        data["relation_registry"] = "unregistered"
    elif kind == "hash":
        data["inputs"]["matsumoto_degree_three.json"] = "0"*64
    elif kind == "claim":
        data["claim_levels"]["actual_origin_lattices_and_inclusions"] = "formal"
    elif kind == "scope":
        data["scope"] = "Hurwitz equivalence"
    elif kind == "not_claimed":
        data["not_claimed"] = []
    elif kind == "word":
        data["geometric_word"].pop()
    else:
        data["correction_word"][0] *= -1
    with pytest.raises(ValueError):
        checker["verify"](data)


@pytest.mark.parametrize("kind", [
    "recipe", "origin_arc", "basis_boolean", "basis_arc", "preimage", "input_containment",
    "position", "operation", "minor", "pivots", "stable_boolean", "missing_inverse", "action_arc", "unknown_expansion",
])
def test_corrupt_integer_closure_is_rejected(checker, artifact, kind):
    data = deepcopy(artifact["kernel_certificates"][0])
    first, final = data["rounds"][0], data["rounds"][-1]
    if kind == "recipe":
        data["origins"][0]["kind"] = "formal-zero-arc-surrogate"
    elif kind == "origin_arc":
        data["origins"][0]["vector"][749] += 1
    elif kind == "basis_boolean":
        first["basis"][0][0] = False
    elif kind == "basis_arc":
        first["basis"][749][0] += 1
    elif kind == "preimage":
        first["basis_from_inputs"][0][0] += 1
    elif kind == "input_containment":
        first["inputs_from_basis"][0][0] += 1
    elif kind == "position":
        first["position"] = True
    elif kind == "operation":
        first["operation"] = "unnamed-simplification"
    elif kind == "minor":
        first["minor_determinant"] *= 2
    elif kind == "pivots":
        first["pivot_rows"][0] = first["pivot_rows"][1]
    elif kind == "stable_boolean":
        first["stable"] = 0
    elif kind == "missing_inverse":
        final["signed_actions"].pop(1)
    elif kind == "action_arc":
        # A top-basis coefficient changes the actual full vector; it cannot
        # be accepted by checking only rational span or linear homology.
        first["signed_actions"][0]["matrix"][0][0] += 1
    else:
        first["next_inputs"][0]["generator"] = 9
    with pytest.raises(ValueError):
        checker["check_closure"](data, 0)


@pytest.mark.parametrize("kind", ["generator", "source_word", "module", "top", "missing", "transport", "direction"])
def test_bad_original_generator_membership_is_rejected(checker, artifact, kind):
    data = deepcopy(artifact)
    row = data["generator_inclusions"][0]
    member = row["memberships"][0]
    if kind == "generator":
        member["generator_index"] = True
    elif kind == "source_word":
        member["target_source_word"] = [5]
    elif kind == "module":
        member["module_coordinates"][0] += 1
    elif kind == "top":
        member["top_coordinates"][0] += 1
    elif kind == "missing":
        row["memberships"].pop()
    elif kind == "transport":
        data["kernel_transports"][0][0][0] += 1
    else:
        row["conjugator_sign"] = -1
    with pytest.raises(ValueError):
        checker["verify"](data)


def test_top_tensor_action_has_full_magnus_controls(checker):
    d = json.loads((ROOT / "search/matsumoto_degree_three.json").read_text())
    encode = checker["SOURCE"]["from_dict"]
    s = encode(d["source_states"][3])
    primitives = [encode(row["state"]) for row in d["primitives"]]
    arc_detected = False
    for j in (0, 2, 5, 6, 9, 13):
        for g in (primitives[j], checker["I"]["inverse"](primitives[j])):
            actual = checker["top"](checker["conj"](g, s))
            assert checker["top_action"](g, checker["top"](s)) == actual
            arc_detected |= any(actual[625:])
    assert arc_detected


def test_producer_top_encoder_keeps_actual_arc(artifact):
    vectors = [row["vector"] for row in artifact["kernel_certificates"][0]["origins"]]
    assert any(any(v[625:]) for v in vectors)
    for v in vectors:
        assert model.top(model.top_state(v)) == tuple(v)
    value = model.combine([model.top_state(vectors[0]), model.top_state(vectors[1])], [3, -2])
    assert model.top(value) == tuple(3*x-2*y for x, y in zip(vectors[0], vectors[1]))


@pytest.mark.parametrize("bad", [[0]*749, [False]+[0]*749, [0]*749+[1.0]])
def test_noninteger_top_vectors_are_rejected(bad):
    with pytest.raises(ValueError):
        model.top_state(bad)


def test_unstable_integer_basis_really_expands(artifact):
    # At equal rank the integer lattice still enlarges: fourfold for the
    # first group and twofold for the second. Rational rank misses this.
    for family, index in ((0, 4), (1, 2)):
        rows = artifact["kernel_certificates"][family]["rounds"]
        assert [len(r["basis"][0]) for r in rows][-2:] == [44, 44]
        assert rows[-2]["pivot_rows"] == rows[-1]["pivot_rows"]
        assert rows[-2]["minor_determinant"] == index*rows[-1]["minor_determinant"]
        assert not rows[-2]["stable"] and rows[-1]["stable"]
