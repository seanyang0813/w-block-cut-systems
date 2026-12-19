import ast
from copy import deepcopy
from itertools import product
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.braid import BraidWord
from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.matsumoto_boundary_kernel import audit as boundary_audit
from huang_hurwitz.matsumoto_capping_stabilizer import (
    RAW, STANDARD, action, audit, basis_lifts, even_rewrite,
    factor_kernel_loop_membership, factor_kernel_membership, inner_loop, kernel_expression, source_action, verify,
)
from huang_hurwitz.matsumoto_graph import source_generators


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT/"scripts/verify_matsumoto_capping_stabilizer.py"
CHECKER = runpy.run_path(str(SCRIPT))


def test_independent_generation_certificate_and_exact_expressions():
    assert CHECKER["verify"](audit()) == (28, 9, 308)


def test_stored_positive_generation_certificate():
    data = json.loads((ROOT/"certificates/matsumoto_capping_kernel_generation.json").read_text())
    verify(data)
    CHECKER["verify"](data)


def test_nine_actual_stabilizer_lifts_have_the_standard_point_loops():
    assert tuple(inner_loop(action(w.letters)).letters for w in basis_lifts()) == STANDARD


def test_even_schreier_rewrite_finite_falsification():
    images = tuple(FreeWord(x) for x in STANDARD)
    count = 0
    for n in (0, 2, 4):
        for w in product((-5, -4, -3, -2, -1, 1, 2, 3, 4, 5), repeat=n):
            if any(a == -b for a, b in zip(w, w[1:])):
                continue
            assert even_rewrite(w).substitute(images) == FreeWord(w)
            count += 1
    assert count == 7381


def test_central_charge_is_retained_not_quotiented_away():
    z = RAW.central_full_twist()
    for n in (-2, -1, 0, 1, 2):
        result = kernel_expression(z.power(n))
        assert result["point_loop"] == []
        assert result["stabilizer_source_word"] == []
        assert result["central_full_twist_power"] == n


def test_odd_sphere_point_push_is_not_a_closed_identity():
    odd = RAW.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    with pytest.raises(ValueError, match="odd"):
        kernel_expression(odd)
    with pytest.raises(ValueError, match="odd"):
        factor_kernel_membership(odd)


def test_nonpointpush_braid_rejected():
    with pytest.raises(ValueError, match="not a sphere point push"):
        kernel_expression(RAW.word(1))


def test_previously_open_pointed_candidate_is_a_stabilizer_not_a_factor_word():
    sphere = RAW.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    k = sphere.multiply(RAW.word(1)).multiply(sphere.inverse()).multiply(RAW.word(-1))
    assert kernel_expression(k)["stabilizer_source_word"]
    assert not factor_kernel_membership(k)


def test_small_factor_group_and_full_stabilizer_remain_different():
    data = boundary_audit()
    r = BraidWord(tuple(data["control"]["r"]))
    u = BraidWord(tuple(data["control"]["u"]))
    assert factor_kernel_membership(r)
    assert not factor_kernel_membership(u)
    assert len(kernel_expression(u)["stabilizer_source_word"]) == 2668
    residual = tuple(data["known_stabilizers"]["Q_neutral_residual_point_loop"])
    # Its H_tilde membership is now a proved kernel criterion, not inferred
    # from disappearance in a quotient without the new normality argument.
    assert factor_kernel_loop_membership(residual)


def test_independent_based_artin_braid_and_commutation_calibrations():
    evaluate = CHECKER["braid_action"]
    for i in range(1, 5):
        assert evaluate((i, i+1, i)) == evaluate((i+1, i, i+1))
    for i in range(1, 6):
        for j in range(i+2, 6):
            assert evaluate((i, j)) == evaluate((j, i))


def test_exact_free_rank_four_semidirect_action():
    data = audit()["split_quotient"]
    assert data["action_on_free_rank_four"] == {
        "p": [[2, 3], [2], [1, -2], [4, 1, -2]],
        "q": [[1], [4, -3], [-1, -4, -2], [4]],
    }
    assert data["raw_section_relation"]["exponent_sum"] == 24


def test_mutating_a_returned_snapshot_cannot_poison_the_expected_state():
    data = audit()
    data["generation_certificates"] = []
    assert len(audit()["generation_certificates"]) == 9


def test_independent_script_has_no_producer_import():
    tree = ast.parse(SCRIPT.read_text())
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            assert not (node.module or "").startswith("huang_hurwitz")
        if isinstance(node, ast.Import):
            assert all(not x.name.startswith("huang_hurwitz") for x in node.names)


@pytest.mark.parametrize("x", [0, True, 8, -8, 1.0])
def test_invalid_stabilizer_source_letter_rejected(x):
    with pytest.raises(ValueError):
        source_action(x)


@pytest.mark.parametrize("w", [(1,), (3,), (True,), (0,), (6,)])
def test_invalid_or_odd_schreier_input_rejected(w):
    with pytest.raises(ValueError):
        even_rewrite(w)


def corrupt(data, kind):
    row = data["generation_certificates"][0]
    if kind == "position":
        row["steps"][0]["position"] += 1
    elif kind == "operation":
        row["steps"][0]["operation"] = "unregistered"
    elif kind == "flag":
        row["steps"][0]["verified"] = False
    elif kind == "boolint":
        row["basis_index"] = False
    elif kind == "before":
        row["steps"][0]["before"] = [1]
    elif kind == "operand":
        row["steps"][0]["operand"] = []
    elif kind == "after":
        row["steps"][0]["after"] = []
    elif kind == "index":
        row["expression"][0] = 29
    elif kind == "target":
        row["target"] = [1]
    elif kind == "missing":
        data["generation_certificates"].pop()
    elif kind == "source":
        data["kernel_generators"][0]["point_loop"] = []
    elif kind == "center":
        data["controls"][-1]["central_full_twist_power"] = 0
    elif kind == "control":
        data["controls"][1]["stabilizer_source_word"] = []
    elif kind == "scope":
        data["not_claimed"] = []
    elif kind == "split":
        data["split_quotient"]["action_on_free_rank_four"]["p"][0] = []
    else:
        data["registry"]["rank"] = 4


@pytest.mark.parametrize("kind", ["position", "operation", "flag", "boolint", "before", "operand", "after", "index", "target", "missing", "source", "center", "control", "scope", "split", "rank"])
def test_corruptions_are_hard_errors_in_both_verifiers(kind):
    data = deepcopy(audit())
    corrupt(data, kind)
    with pytest.raises(ValueError):
        verify(data)
    with pytest.raises(ValueError):
        CHECKER["verify"](data)
