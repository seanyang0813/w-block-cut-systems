"""Exact source controls; the all-word marked-geometry proof is ordinary."""
import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/verify_matsumoto_centralizer_intersections.py"
D = runpy.run_path(str(SCRIPT))


@pytest.fixture(scope="module")
def audit():
    return json.loads(D["ARTIFACT"].read_text())


def test_audit_and_scope(audit):
    assert D["verify"](audit) == 13
    assert audit["scope"]["subsurface_and_CRS_geometry_formalized"] is False
    assert audit["scope"]["whole_marked_factor_presentation"] is False
    assert audit["scope"]["new_elementary_Hurwitz_certificate"] is False


@pytest.mark.parametrize("i", range(13))
@pytest.mark.parametrize("field,value", [("position", True), ("operation", "unnamed"), ("checker", False)])
def test_reject_corrupted_registry_rows(audit, i, field, value):
    bad = deepcopy(audit)
    bad["steps"][i][field] = value
    with pytest.raises(ValueError):
        D["verify"](bad)


@pytest.mark.parametrize("path,value", [
    (("schema",), "other"),
    (("external_source", "sha256"), "0" * 64),
    (("scope", "subsurface_and_CRS_geometry_formalized"), True),
    (("steps", 0, "output", "reversed_order_equals_mz"), True),
    (("steps", 1, "output", "cap_one_images", 0), [-1]),
    (("steps", 1, "output", "z_cap_one_nonidentity"), False),
    (("steps", 2, "output", "raw_stabilizer_quotient_word"), []),
    (("steps", 4, "input", "n"), 0),
    (("steps", 4, "input", "n"), -2.0),
    (("steps", 12, "output", "trace"), [2, 0, 3]),
])
def test_reject_false_mathematical_controls(audit, path, value):
    bad = deepcopy(audit)
    parent = bad
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = value
    with pytest.raises(ValueError):
        D["verify"](bad)


def test_missing_extra_reordered_and_mutable_controls(audit):
    for mutation in (lambda x: x["steps"].pop(),
                     lambda x: x["steps"].append(deepcopy(x["steps"][0])),
                     lambda x: x["steps"].reverse(),
                     lambda x: x.update(unsupported_claim=True)):
        bad = deepcopy(audit)
        mutation(bad)
        with pytest.raises(ValueError):
            D["verify"](bad)
    D["expected"]()["steps"].clear()
    assert D["verify"](audit) == 13


@pytest.mark.parametrize("n", [-8, -2, -1, 0, 1, 2, 8])
def test_all_integer_slope_polynomial(n):
    matrix, det, trace = D["slope_polynomial"]()
    def evaluate(p):
        return sum(c * n ** i for i, c in enumerate(p))
    assert [[evaluate(p) for p in row] for row in matrix] == [[1 + 4*n*n, 2*n], [2*n, 1]]
    assert evaluate(det) == 1 and evaluate(trace) == 2 + 4*n*n
    assert (evaluate(trace) > 2) == (n != 0)


@pytest.mark.parametrize("n", [True, False, 1.0, "1", None])
def test_power_rejects_non_integer(n):
    with pytest.raises(ValueError):
        D["power"]((1, 2), n)


def test_power_inverse():
    assert D["power"]((1, 2), -2) == (-2, -1, -2, -1)
    assert D["power"]((1, 2), 0) == ()


def test_witness_centrality_is_not_factor_membership(audit):
    # m centralizes BOTH involutions even before capping, but is outside
    # H_tilde. The intersection theorem is inside that specified subgroup.
    assert audit["steps"][2]["output"]["raw_stabilizer_quotient_word"] == [-1]
    for row in audit["steps"][4:12]:
        assert row["output"]["witness_raw_commutes_r"] is True
        assert row["output"]["witness_in_raw_factor_group"] == (row["input"]["factor"] == "c")


def test_lantern_against_project_faithful_model(audit):
    from huang_hurwitz.braid import ArtinBraidModel, BraidWord
    M = ArtinBraidModel(6)
    row = audit["steps"][0]
    a, ap, g = (row["input"][key] for key in ("a", "a_prime", "gamma"))
    m, z = (row["output"][key] for key in ("m", "z"))
    def word(value):
        return BraidWord.from_letters(value)
    assert M.equal(word(a + ap + g), word(m + z))
    assert not M.equal(word(ap + a + g), word(m + z))


def test_no_discovery_or_project_imports():
    modules = []
    for node in ast.walk(ast.parse(SCRIPT.read_text())):
        if isinstance(node, ast.Import):
            modules.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            modules.append(node.module or "")
    assert not any(x.startswith("huang_hurwitz") for x in modules)
    assert "probe" not in SCRIPT.read_text()
