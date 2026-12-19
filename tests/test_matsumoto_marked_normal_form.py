"""Finite falsification and independent replay, not the all-word proof."""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz import matsumoto_marked_normal_form as M

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts/verify_matsumoto_marked_normal_form.py"
D = runpy.run_path(str(SCRIPT))


@pytest.fixture(scope="module")
def audit():
    return json.loads(D["ARTIFACT"].read_text())


def test_independent_fixed_audit_and_scope(audit):
    assert D["verify"](audit) == 18
    assert audit["scope"]["all_word_presentation_formalized"] is False
    assert audit["scope"]["Hurwitz_classifier"] is False
    assert audit["scope"]["arbitrary_braid_membership_test"] is False


@pytest.mark.parametrize("i", range(18))
@pytest.mark.parametrize("field,value", [("position", True), ("operation", "unknown"), ("checker", False)])
def test_registry_tampering_rejected(audit, i, field, value):
    bad = deepcopy(audit)
    bad["steps"][i][field] = value
    with pytest.raises(ValueError):
        D["verify"](bad)


@pytest.mark.parametrize("path,value", [
    (("schema",), "unknown"),
    (("scope", "all_word_presentation_formalized"), True),
    (("scope", "Hurwitz_classifier"), True),
    (("steps", 0, "input", "inverse", 0), [2]),
    (("steps", 1, "output", "raw_E_charges", 0), 15.0),
    (("steps", 2, "output", "inverse_basis", 0), [1]),
    (("steps", 3, "input", "source_letter"), True),
    (("steps", 3, "output", "E_images", 0), [1]),
    (("steps", 10, "output", "input_count"), 1813),
    (("steps", 10, "output", "exhaustive_Hurwitz_search"), True),
    (("steps", 12, "output", "central_power"), 0),
])
def test_false_claims_words_actions_and_counts_rejected(audit, path, value):
    bad = deepcopy(audit)
    parent = bad
    for key in path[:-1]:
        parent = parent[key]
    parent[path[-1]] = value
    with pytest.raises(ValueError):
        D["verify"](bad)


def test_fixed_rows_and_cache_are_not_mutable(audit):
    for mutation in (lambda x: x["steps"].pop(), lambda x: x["steps"].reverse(),
                     lambda x: x["steps"].append(deepcopy(x["steps"][0])),
                     lambda x: x.update(unsupported_claim=True)):
        bad = deepcopy(audit)
        mutation(bad)
        with pytest.raises(ValueError):
            D["verify"](bad)
    D["expected"]()["steps"].clear()
    assert D["verify"](audit) == 18


@pytest.mark.parametrize("bad", [None, "a", [0], [5], [-5], [True], [False], [1.0], [[1]]])
def test_strict_source_input(bad):
    with pytest.raises(ValueError):
        M.normal_form(bad)
    with pytest.raises(ValueError):
        M.raw_normal_form(bad)


@pytest.mark.parametrize("w,expected", [
    ((-3, -3), (-3, -3)), ((-3, 3), ()), ((3, -3), ()),
    ((1, -1), ()), ((-2, 2), ()), ((-1, -2), (1, 2)),
])
def test_free_negative_letters_are_not_involutions(w, expected):
    assert M.ered(w) == expected
    assert D["product_form"](w, 6) == expected


@pytest.mark.parametrize("i", range(6))
def test_literal_generators_and_schreier_inverse(audit, i):
    row = audit["steps"][1]["output"]
    assert M.preimage_generators()[i].letters == tuple(row["raw_E_lifts"][i])
    assert M.w_to_e(M.E_IN_W[i]) == (i+1,)
    assert M.e_to_w((i+1,)) == tuple(row["E_in_W"][i])


@pytest.mark.parametrize("i", range(6))
def test_actual_six_actions_agree_with_independent_direct_braid_conjugation(audit, i):
    row = audit["steps"][3+i]
    assert dict(M.actions())[row["input"]["source_letter"]] == tuple(map(tuple, row["output"]["E_images"]))


def test_c_action_is_hurwitz_not_a_permutation():
    assert dict(M.actions())[3][:2] == ((1, 2, 1), (1,))
    assert dict(M.actions())[-3][:2] == ((2,), (2, 1, 2))


def test_all_1814_inputs_agree_with_independent_right_sweep_digest(audit):
    layer, digest = [()], sha256()
    counts, states = [], set()
    for depth in range(5):
        counts.append(len(layer))
        for w in layer:
            value, k = M.raw_normal_form(w)
            data = {"core": [[list(index), e] for index, e in value.core],
                    "free": list(value.free), "central_power": k}
            digest.update(D["canonical"]({"word": w, "normal_form": data}).encode())
            states.add(value)
        if depth < 4:
            layer = [w+(x,) for w in layer for x in (1, -1, 2, -2, 3, -3, 4)
                     if not w or (x != -w[-1] and not x == w[-1] == 4)]
    expected = audit["steps"][10]["output"]
    assert counts == [1, 7, 42, 252, 1512] == expected["layer_counts"]
    assert len(states) == 1810 == expected["actual_marked_states"]
    assert digest.hexdigest() == expected["ordered_rows_sha256"]


@pytest.mark.parametrize("i", range(11, 18))
def test_normal_forms_and_raw_representatives_in_faithful_artin_model(audit, i):
    from huang_hurwitz.braid import ArtinBraidModel
    row = audit["steps"][i]
    value, k = M.raw_normal_form(row["input"]["source_word"])
    assert value.free == tuple(row["output"]["free"])
    assert value.core == tuple((tuple(index), e) for index, e in row["output"]["core"])
    assert k == row["output"]["central_power"]
    actual = ArtinBraidModel(6).identity()
    for x in row["input"]["source_word"]:
        g = M.sources()[abs(x)-1]
        actual = actual.multiply(g if x > 0 else g.inverse())
    reconstructed = M.representative(value).multiply(M.sources()[3].power(2*k))
    assert ArtinBraidModel(6).equal(actual, reconstructed)


@pytest.mark.parametrize("index", [(), (1,), (-2,), (1, -3)])
@pytest.mark.parametrize("epsilon", [0, 1])
def test_indexed_roots_square_to_actual_raw_central_unit(index, epsilon):
    from huang_hurwitz.braid import ArtinBraidModel
    root = M.core_generator_braid(index, epsilon)
    assert root.exponent_sum == 15
    assert ArtinBraidModel(6).equal(root.power(2), M.sources()[3].power(2))
    assert M.core_split(M.core_word(((index, epsilon),))) == (((index, epsilon),), ())


@pytest.mark.parametrize("index,epsilon", [((1, -1), 0), ((0,), 0), ((), True), ((), 2)])
def test_bad_core_indices_rejected(index, epsilon):
    with pytest.raises(ValueError):
        M.core_generator_braid(index, epsilon)
    with pytest.raises(ValueError):
        M.core_word(((index, epsilon),))


@pytest.mark.parametrize("g", [1, -1, 2, -2, 3, -3])
def test_actual_core_action_has_literal_inverse(g):
    for index, epsilon in (((), 0), ((), 1), ((1, -2), 0)):
        transformed = M.core_action(g, index, epsilon)
        e = M.act((-g,), M.core_word(transformed))
        assert M.core_split(e) == (((index, epsilon),), ())


def test_raw_center_and_marked_closed_distinctions():
    assert M.normal_form((4, 4)) == M.normal_form(())
    assert M.raw_normal_form((4, 4)) != M.raw_normal_form(())
    assert M.raw_normal_form((-4,)) == (M.normal_form((4,)), -1)
    # This closed-trivial commutator is not marked-trivial.
    assert M.normal_form((1, 4, -1, -4)).free == ()
    assert M.normal_form((1, 4, -1, -4)).core


def test_reject_noncanonical_representative():
    for value in (None, M.MarkedNormalForm((), (1, -1)),
                  M.MarkedNormalForm((((), 0), ((), 0)), ())):
        with pytest.raises(ValueError):
            M.representative(value)


def test_independent_checker_imports_no_project_or_producer():
    modules = []
    for node in ast.walk(ast.parse(SCRIPT.read_text())):
        if isinstance(node, ast.Import):
            modules.extend(x.name for x in node.names)
        elif isinstance(node, ast.ImportFrom):
            modules.append(node.module or "")
    assert not any(x.startswith("huang_hurwitz") for x in modules)
