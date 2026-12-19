"""Full source contraction, integral norm and adversarial replay checks."""
from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import runpy
import pytest

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def checker():
    return runpy.run_path(str(ROOT / "scripts/verify_matsumoto_push_contraction.py"))


@pytest.fixture(scope="module")
def artifact():
    return json.loads((ROOT / "search/matsumoto_push_contraction.json").read_text())


def test_full_source_contraction_replay(checker, artifact):
    assert checker["verify"](artifact) == {"tensor_basis_inputs": 256, "full_coordinates": 750,
        "primitive_preimages": 10, "source_degree_rank": 60, "image_rank": 10,
        "kernel_rank": 50, "scope": "source degree-four map to the declared cubic groupoid image"}


def test_producer_is_deterministic(artifact):
    p = runpy.run_path(str(ROOT / "scripts/generate_matsumoto_push_contraction.py"))
    assert p["build"]() == artifact


def test_every_multilinear_basis_input_has_integral_norm(checker, artifact):
    assert [r["input"]["push_indices"] for r in artifact["steps"][:256]] == list(map(list, product(range(4), repeat=4)))
    assert sum(any(r["output"]["actual_top"]) for r in artifact["steps"][:256]) == 192
    for row in artifact["steps"][:256]:
        m = row["output"]["endpoint_tensor"]
        assert all(m[i][j] == m[j][i] for i in range(4) for j in range(4))
        assert all(m[i][i] % 2 == 0 for i in range(4))


def test_ten_preimages_are_primitive_not_just_rational(artifact):
    assert [r["output"]["sym2_coordinates"] for r in artifact["steps"][256:]] == [
        [int(i == j) for j in range(10)] for i in range(10)]
    assert all(abs(r["output"]["exponent"]) == 1 for r in artifact["steps"][256:])


def test_an_actual_kernel_word_is_nontrivial_before_truncation(checker):
    # U and V have different nonzero free-Lie multidegrees, but the same
    # top image. Source freeness is the separate based-loop theorem.
    u, v = (0, 1, 0, 2), (1, 0, 1, 3)
    a, b = checker["replay"](u), checker["replay"](v)
    assert a["sym2_coordinates"] == b["sym2_coordinates"]
    assert a["actual_top"] == b["actual_top"]
    p = runpy.run_path(str(ROOT / "scripts/generate_matsumoto_push_contraction.py"))
    def leading(q):
        a, b, c, d = ({(i,): 1} for i in q)
        return p["bracket"](a, p["bracket"](b, p["bracket"](c, d)))
    x, y = leading(u), leading(v)
    assert x and y and set(x).isdisjoint(y)
    assert all(tuple(w.count(i) for i in range(4)) == (2, 1, 1, 0) for w in x)
    assert all(tuple(w.count(i) for i in range(4)) == (1, 2, 0, 1) for w in y)


@pytest.mark.parametrize("kind", ["schema", "registry", "hash", "pairing", "source_degree", "source_rank",
    "image_rank", "kernel_rank", "formal", "scope", "limits", "unknown_field"])
def test_corrupt_headers_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    if kind == "schema": d["schema"] += "-unknown"
    elif kind == "registry": d["relation_registry"] = "unregistered"
    elif kind == "hash": d["inputs"]["matsumoto_push_kernel.json"] = "0"*64
    elif kind == "pairing": d["pairing"][0][1] *= -1
    elif kind == "source_degree": d["source_degree"] = 3
    elif kind == "source_rank": d["source_degree_rank"] = 64
    elif kind == "image_rank": d["image_rank"] = 30
    elif kind == "kernel_rank": d["kernel_rank"] = 0
    elif kind == "formal": d["claim_levels"]["full_source_degree_four_contraction"] = "formal"
    elif kind == "scope": d["scope"] = "All untruncated geometric pushes"
    elif kind == "limits": d["not_claimed"] = []
    else: d["hidden_assumption"] = True
    with pytest.raises(ValueError): checker["verify"](d)


@pytest.mark.parametrize("kind", ["position", "operation", "flag", "missing", "reordered", "indices", "boolean",
    "bracketing", "endpoint", "diagonal_half", "coordinates", "based", "arc", "extra_output", "wrong_preimage",
    "preimage_sign", "nonprimitive", "preimage_top", "preimage_position"])
def test_corrupt_replay_rejected(checker, artifact, kind):
    d = deepcopy(artifact)
    row, last = d["steps"][1], d["steps"][256]
    if kind == "position": row["position"] = -1
    elif kind == "operation": row["operation"] = "unnamed-simplification"
    elif kind == "flag": row["checker"] = False
    elif kind == "missing": d["steps"].pop()
    elif kind == "reordered": d["steps"][1], d["steps"][2] = d["steps"][2], d["steps"][1]
    elif kind == "indices": row["input"]["push_indices"] = [0, 0, 0, 4]
    elif kind == "boolean": row["input"]["push_indices"][0] = False
    elif kind == "bracketing": row["input"]["bracketing"] = "[[a,b],[c,d]]"
    elif kind == "endpoint": row["output"]["endpoint_tensor"][0][1] += 1
    elif kind == "diagonal_half": row["output"]["endpoint_tensor"][0][0] //= 2
    elif kind == "coordinates": row["output"]["sym2_coordinates"][0] += 1
    elif kind == "based": row["output"]["actual_top"][0] += 2
    elif kind == "arc": row["output"]["actual_top"][-1] += 2
    elif kind == "extra_output": row["output"]["unchecked"] = True
    elif kind == "wrong_preimage": last["output"]["push_indices"][0] = 3
    elif kind == "preimage_sign": last["output"]["exponent"] *= -1
    elif kind == "nonprimitive": last["output"]["sym2_coordinates"][0] *= 2
    elif kind == "preimage_top": last["output"]["actual_top"][0] += 1
    else: last["position"] = True
    with pytest.raises(ValueError): checker["verify"](d)


def test_independent_checker_has_no_producer_dense_or_symbolic_import():
    text = (ROOT / "scripts/verify_matsumoto_push_contraction.py").read_text()
    assert "from huang_hurwitz" not in text and "import sympy" not in text
    assert "generate_matsumoto" not in text
