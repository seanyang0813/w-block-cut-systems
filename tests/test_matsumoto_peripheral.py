import ast
from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.free_group import FreeWord
from huang_hurwitz.matsumoto_peripheral import (
    RAW, audit, cover_rewrite, fill_vector, positive_conjugator, verify, word,
)
from huang_hurwitz.pointed_outer import PointedOuterAutomorphismModel


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT/"scripts/verify_matsumoto_peripheral.py"
CHECKER = runpy.run_path(str(SCRIPT))


def test_stored_and_generated_audits_have_independent_word_checks():
    data = audit()
    verify(data)
    assert json.loads((ROOT/"search/matsumoto_peripheral.json").read_text()) == data
    assert CHECKER["verify"](data) == {
        "positive_peripheral_conjugacies": 9, "surface_pushes": 4, "filled_source_punctures": 6,
    }


def test_surface_marking_has_two_sided_group_inverse_not_only_homology():
    data = audit()["surface_marking"]
    marking = tuple(word(w) for w in data["h1_h2_mu1_mu2"])
    inverse = tuple(word(w) for w in data["old_basis_in_marking"])
    basis = tuple(FreeWord.generator(i) for i in range(1, 5))
    assert tuple(w.substitute(marking) for w in inverse) == basis
    assert tuple(w.substitute(inverse) for w in marking) == basis
    assert data["mu3_in_marking"] == [-4, -3, 1, 2, -1, -2]


def test_exact_filled_matrices_and_positive_puncture_permutations():
    rows = audit()["actions"]
    assert [r["filled_matrix"] for r in rows] == [
        [[1, 1], [0, 1]], [[1, 0], [-1, 1]], [[-1, 0], [0, -1]],
    ]
    assert [[w["target"] for w in r["peripheral_conjugacies"]] for r in rows] == [[2, 1, 3], [1, 3, 2], [1, 2, 3]]


def test_actual_pointed_inner_loops_and_a_group_basis_inverse():
    data = audit()["pointed"]
    model = PointedOuterAutomorphismModel()
    loops = tuple(word(row["surface_loop"]) for row in data["pushes"])
    inverse = tuple(word(w) for w in data["cover_basis_in_push_basis"])
    basis = tuple(FreeWord.generator(i) for i in range(1, 5))
    assert tuple(w.substitute(loops) for w in inverse) == basis
    assert tuple(w.substitute(inverse) for w in loops) == basis
    for row, loop in zip(data["pushes"], loops):
        braid = RAW.word(*row["braid_word"])
        assert model.closed_inner_conjugator_matches(braid, loop)
        assert not model.closed_inner_conjugator_matches(braid, loop.inverse())


@pytest.mark.parametrize("index,braid", [(0, (1, 5)), (1, (2, 4))])
def test_actual_pointed_action_intertwines_the_filled_torus_quotient(index, braid):
    data = audit()
    projection = data["filling"]["cover_a1_a2_a3_a4_vectors"]
    matrix = data["actions"][index]["filled_matrix"]
    images = PointedOuterAutomorphismModel().automorphism(RAW.word(*braid)).images
    for j, image in enumerate(images):
        actual = [sum((1 if x > 0 else -1)*projection[abs(x)-1][i] for x in image.letters) for i in (0, 1)]
        assert actual == [sum(matrix[i][k]*projection[j][k] for k in (0, 1)) for i in (0, 1)]


def test_independent_six_cone_action_respects_braid_and_inverse_relations():
    phi = CHECKER["pointed_images"]
    identity = CHECKER["ID4"]
    for i in range(1, 6):
        assert phi((i, -i)) == identity
    for i in range(1, 5):
        assert phi((i, i+1, i)) == phi((i+1, i, i+1))
    for i in range(1, 6):
        for j in range(i+2, 6):
            assert phi((i, j)) == phi((j, i))


def test_closure_algorithms_preserve_the_relator():
    reduce = CHECKER["closed_reduce"]
    B = CHECKER["B"]
    assert reduce(B) == ()
    assert reduce((1, 2)+B+(-2, -1)) == ()
    assert reduce((1,)) != ()


def test_single_cap_relator_is_noncentral_raw_but_trivial_with_one_boundary():
    data = audit()["single_cap_kernel"]
    h = RAW.word(*data["kernel_relator"])
    assert h.exponent_sum == -10
    assert not RAW.equal(h, RAW.identity())
    assert h.exponent_sum % 30 != 0
    assert PointedOuterAutomorphismModel().automorphism(h).images == tuple(FreeWord.generator(i) for i in range(1, 5))


def test_boundary_unit_is_checked_in_aut_not_only_out():
    data = audit()["single_cap_kernel"]
    model = PointedOuterAutomorphismModel()
    z = RAW.word(*data["full_twist"])
    assert [list(w.letters) for w in model.automorphism(z).images] == data["positive_boundary_action"]
    assert model.automorphism(z).images != tuple(FreeWord.generator(i) for i in range(1, 5))
    assert model.is_identity(z)  # Marked-point equality loses the boundary framing.


def test_all_six_peripheral_squares_have_actual_normal_generator_lifts():
    rows = audit()["single_cap_kernel"]["puncture_square_conjugates"]
    assert len(rows) == 6
    assert [r["sphere_inner_loop"] for r in rows[:5]] == [[i, i] for i in range(1, 6)]
    assert rows[-1]["sphere_inner_loop"] == [-5, -4, -3, -2, -1]*2


def test_returned_audit_mutation_does_not_poison_expected_state():
    data = audit()
    data["pointed"]["pushes"] = []
    assert len(audit()["pointed"]["pushes"]) == 4


@pytest.mark.parametrize("kind", [
    "registry", "unknown", "scope", "claim", "peripheral", "inverse_marking", "mu3",
    "permutation", "negative_peripheral", "conjugator", "action", "matrix", "boolint",
    "cover_inverse", "point_loop", "point_action", "point_sign", "boundary", "puncture", "source_conjugator", "source_target", "coordinate_change",
    "cap_relator", "cap_exponent", "chain_relation", "framing", "normal_generation",
])
def test_corruptions_are_hard_errors_in_both_checkers(kind):
    data = deepcopy(audit())
    if kind == "registry":
        data["relation_registry"] = "unnamed"
    elif kind == "unknown":
        data["ignored"] = True
    elif kind == "scope":
        data["not_claimed"] = []
    elif kind == "claim":
        data["claim_levels"]["ordinary_geometric_deductions"] = "formal"
    elif kind == "peripheral":
        data["surface_marking"]["positive_peripherals"][0] = [-1]
    elif kind == "inverse_marking":
        data["surface_marking"]["old_basis_in_marking"][0] = []
    elif kind == "mu3":
        data["surface_marking"]["mu3_in_marking"] = [1, 2, -1, -2]
    elif kind == "permutation":
        data["actions"][0]["peripheral_conjugacies"][0]["target"] = 1
    elif kind == "negative_peripheral":
        data["actions"][0]["peripheral_conjugacies"][0]["image"] = [-2, -3]
    elif kind == "conjugator":
        data["actions"][0]["peripheral_conjugacies"][0]["conjugator"] = [True]
    elif kind == "action":
        data["actions"][0]["free_rank_four_images"][0] = []
    elif kind == "matrix":
        data["actions"][0]["filled_matrix"][0][1] = -1
    elif kind == "boolint":
        data["pointed"]["pushes"][0]["i"] = True
    elif kind == "cover_inverse":
        data["pointed"]["cover_basis_in_push_basis"][0] = [1]
    elif kind == "point_loop":
        data["pointed"]["pushes"][0]["surface_loop"] = [1]
    elif kind == "point_action":
        data["pointed"]["pushes"][0]["pointed_automorphism"][0] = [1]
    elif kind == "point_sign":
        data["pointed"]["pushes"][0]["sphere_inner_loop"] = [-2, 1]
    elif kind == "boundary":
        data["pointed"]["cap_a5"] = []
    elif kind == "puncture":
        data["filling"]["source_peripherals"][0]["filled_vector"] = [1, 0]
    elif kind == "source_conjugator":
        data["filling"]["source_peripherals"][3]["positive_conjugator"] = []
    elif kind == "source_target":
        data["filling"]["source_peripherals"][3]["target_peripheral"] = 1
    elif kind == "coordinate_change":
        data["filling"]["change_from_previous_coordinates"] = [[1, 0], [0, 1]]
    elif kind == "cap_relator":
        data["single_cap_kernel"]["kernel_relator"] = []
    elif kind == "cap_exponent":
        data["single_cap_kernel"]["exponent_sum"] = 0
    elif kind == "chain_relation":
        data["single_cap_kernel"]["raw_identity_right"] = []
    elif kind == "framing":
        data["single_cap_kernel"]["positive_boundary_action"][0] = [1]
    else:
        data["single_cap_kernel"]["puncture_square_conjugates"][5]["sphere_inner_loop"] = [1, 1]
    with pytest.raises(ValueError):
        verify(data)
    with pytest.raises(ValueError):
        CHECKER["verify"](data)


@pytest.mark.parametrize("value", [(1,), (True, 1), (0, 1), (7, 1)])
def test_invalid_cover_words_are_rejected(value):
    with pytest.raises(ValueError):
        cover_rewrite(value)


@pytest.mark.parametrize("value", [(True,), (0,), (5,), (-5,)])
def test_invalid_filling_words_are_rejected(value):
    with pytest.raises(ValueError):
        fill_vector(value)


def test_positive_conjugacy_does_not_identify_a_commutator_with_its_inverse():
    comm = word((1, 2, -1, -2))
    with pytest.raises(ValueError):
        positive_conjugator(comm, comm.inverse())
    target = word((1, 2))
    c = positive_conjugator(word((2, 1)), target)
    assert c*target*c.inverse() == word((2, 1))


def test_independent_script_imports_no_producer_or_project_model():
    for node in ast.walk(ast.parse(SCRIPT.read_text())):
        if isinstance(node, ast.ImportFrom):
            assert not (node.module or "").startswith("huang_hurwitz")
        if isinstance(node, ast.Import):
            assert all(not x.name.startswith("huang_hurwitz") for x in node.names)
