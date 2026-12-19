"""Finite controls, not a computer proof of group homology or non-FP2."""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/verify_matsumoto_finiteness.py"
D = runpy.run_path(str(SCRIPT))


@pytest.fixture(scope="module")
def audit():
    return json.loads(D["ARTIFACT"].read_text())


def test_fixed_audit_and_explicit_scope(audit):
    assert D["verify"](audit) == 9
    assert audit["scope"]["infinite_homology_and_non_FP2_formalized"] is False
    assert audit["scope"]["Hurwitz_or_fibration_classification"] is False
    assert audit["scope"]["finite_graphs_are_full_group_models"] is False


@pytest.mark.parametrize("i", range(9))
@pytest.mark.parametrize("field,value", [("position", True), ("operation", "unknown"), ("checker", False)])
def test_replay_registry_tampering(audit, i, field, value):
    bad = deepcopy(audit)
    bad["steps"][i][field] = value
    with pytest.raises(ValueError):
        D["verify"](bad)


@pytest.mark.parametrize("path,value", [
    (("schema",), "unknown"),
    (("external_source", "sha256"), "wrong"),
    (("scope", "infinite_homology_and_non_FP2_formalized"), True),
    (("scope", "Hurwitz_or_fibration_classification"), True),
    (("steps", 0, "output", "distinct_indices"), 425),
    (("steps", 0, "output", "c_squared_fixes_base_involution"), True),
    (("steps", 0, "output", "signed_source_transports"), 636.0),
    (("steps", 1, "output", "cycle_rank_Z_and_F2"), 1),
    (("steps", 7, "output", "basis_two_gons"), 1364),
    (("steps", 8, "output", "central_generator_t"), 1),
])
def test_scope_counts_coefficients_and_raw_framing_tampering(audit, path, value):
    bad = deepcopy(audit)
    parent = bad
    for x in path[:-1]:
        parent = parent[x]
    parent[path[-1]] = value
    with pytest.raises(ValueError):
        D["verify"](bad)


def test_shape_and_expected_data_are_not_mutable(audit):
    for mutate in (lambda x: x["steps"].reverse(), lambda x: x["steps"].pop(),
                   lambda x: x.update(extra=True)):
        bad = deepcopy(audit)
        mutate(bad)
        with pytest.raises(ValueError):
            D["verify"](bad)
    D["expected"]()["steps"].clear()
    assert D["verify"](audit) == 9


@pytest.mark.parametrize("bad", [None, "a", [0], [4], [-4], [True], [1.0]])
def test_strict_quotient_alphabet(bad):
    with pytest.raises(ValueError):
        D["qnormal"](bad)


@pytest.mark.parametrize("bad", [-1, True, 1.0, None])
def test_strict_graph_radius(bad):
    with pytest.raises(ValueError):
        D["graph_control"](bad)


def stack_quotient(w):
    result = []
    for x in w:
        x = 3 if abs(x) == 3 else x
        if result and (result[-1] == -x or result[-1] == x == 3):
            result.pop()
        else:
            result.append(x)
    return tuple(result)


def test_all_short_quotient_normal_forms_against_separate_stack():
    layer = [()]
    for _ in range(5):
        for w in layer:
            assert D["qnormal"](w) == stack_quotient(w)
        layer = [w + (x,) for w in layer for x in (1, -1, 2, -2, 3, -3)]


@pytest.mark.parametrize("radius", range(7))
def test_induced_finite_graph_rank_and_connected_tree(radius, audit):
    row = D["graph_control"](radius)
    cycles = (4**radius-1)//3
    assert row == audit["steps"][radius+1]["output"]
    assert row["vertices"] == 1+5*cycles
    assert row["directed_positive_edges"] == 6*cycles
    assert row["cycle_rank_Z_and_F2"] == cycles
    assert row["tree_edges_after_collapse"] == row["vertices"]-1


def test_actual_source_class_action_matches_production_normal_form(audit):
    from huang_hurwitz import matsumoto_marked_normal_form as M
    independent = audit["steps"][0]["output"]
    labels = {}
    for w in D["qball"](4):
        nf = M.normal_form(w+(4,)+M.inv(w))
        assert nf.core == tuple(reversed(nf.core))
        labels[w] = nf.core[len(nf.core)//2]
    assert len(set(labels.values())) == independent["distinct_indices"] == 426
    for w in D["qball"](3):
        for g in (1, -1, 2, -2, 3, -3):
            nf = M.normal_form((g,)+w+(4,)+M.inv(w)+(-g,))
            assert nf.core[len(nf.core)//2] == labels[stack_quotient((g,)+w)]
    assert M.normal_form((3, 3, 4, -3, -3)) != M.normal_form((4,))


def test_raw_parity_pullback_in_project_implementation(audit):
    from huang_hurwitz import matsumoto_marked_normal_form as M
    for case in audit["steps"][-1]["output"]["cases"]:
        nf, central = M.raw_normal_form(case["word"])
        assert case["t"] == len(nf.core)+2*central
        assert case["t"] % 2 == case["core_parity"]
    assert M.raw_normal_form((4, 4))[1] == 1
    assert M.normal_form((4, 4)) == M.normal_form(())


def test_primary_source_hash_and_no_project_discovery_imports(audit):
    assert sha256(D["PDF"].read_bytes()).hexdigest() == audit["external_source"]["sha256"]
    for node in ast.walk(ast.parse(SCRIPT.read_text())):
        if isinstance(node, ast.Import):
            assert all(not x.name.startswith("huang_hurwitz") for x in node.names)
        if isinstance(node, ast.ImportFrom):
            assert not (node.module or "").startswith("huang_hurwitz")
