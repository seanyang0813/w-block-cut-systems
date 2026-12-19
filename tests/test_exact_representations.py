from __future__ import annotations

import pytest

from huang_hurwitz.braid import (
    ArtinBraidModel,
    genus_two_chain_model,
    pointed_sphere_braid_model,
)
from huang_hurwitz.flipper_model import FlipperSphereBraidModel
from huang_hurwitz.pointed_genus2 import PointedGenusTwoModel


RAW_B5 = ArtinBraidModel(5)


def test_artin_generator_and_inverse_cancel_exactly():
    for index in range(1, 5):
        generator = RAW_B5.word(index)
        assert RAW_B5.equal(
            RAW_B5.multiply(generator, RAW_B5.inverse(generator)),
            RAW_B5.identity(),
        )


def test_faithful_artin_action_checks_braid_presentation():
    for index in range(1, 4):
        left = RAW_B5.word(index, index + 1, index)
        right = RAW_B5.word(index + 1, index, index + 1)
        assert RAW_B5.equal(left, right)
    for first in range(1, 5):
        for second in range(first + 2, 5):
            assert RAW_B5.equal(
                RAW_B5.word(first, second), RAW_B5.word(second, first)
            )


def test_pointed_sphere_and_genus_two_central_quotients_are_distinct():
    center = RAW_B5.word(1, 2, 3, 4).power(5)
    pointed_sphere = pointed_sphere_braid_model(6)
    genus_two = genus_two_chain_model()
    assert pointed_sphere.equal(center, pointed_sphere.identity())
    assert not genus_two.equal(center, genus_two.identity())
    assert genus_two.equal(center.power(2), genus_two.identity())


def test_huang_terminal_section_5_identity_is_exact_in_raw_b5():
    w = RAW_B5.word(4, 3, 2, 1, 1, 2, 3, 4)
    w_prime = RAW_B5.word(3, 2, 1, 1, 2, 3)
    left = w_prime.power(2).multiply(w.power(2)).multiply(
        RAW_B5.word(1, 2).power(6)
    )
    right = RAW_B5.word(1, 2, 3, 4).power(10)
    assert RAW_B5.equal(left, right)
    assert genus_two_chain_model().equal(right, genus_two_chain_model().identity())


def test_w_commutes_with_first_three_generators_exactly():
    w = RAW_B5.word(4, 3, 2, 1, 1, 2, 3, 4)
    for index in (1, 2, 3):
        assert RAW_B5.equal(
            w.multiply(RAW_B5.word(index)),
            RAW_B5.word(index).multiply(w),
        )


def test_flipper_six_puncture_calibration_passes_every_gate():
    report = FlipperSphereBraidModel().calibration_report()
    assert report == {
        "flipper_version": "0.15.6",
        "genus": 0,
        "punctures": 6,
        "lamination_coordinates": 12,
        "composition_left_after_right": True,
        "right_half_twist_square_is_right_dehn_twist": True,
        "twist_naturality": True,
        "adjacent_braid_relations": True,
        "far_commutations": True,
        "sphere_relation": True,
        "full_twist_relation": True,
    }


def test_flipper_sphere_named_lamination_witness_is_exact():
    sphere = FlipperSphereBraidModel()
    identity = sphere.identity()
    assert sphere.image_lamination_coordinates(identity, "a") == (
        sphere.lamination_coordinates("a")
    )
    with pytest.raises(ValueError, match="unknown SB_6 lamination"):
        sphere.lamination_coordinates("missing")


def test_flipper_is_native_sphere_not_raw_braid_group():
    sphere = FlipperSphereBraidModel()
    sphere_relation = sphere.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    full_twist = sphere.word(1, 2, 3, 4, 5).power(6)
    pointed_center = sphere.word(1, 2, 3, 4).power(5)
    assert sphere.is_identity(sphere_relation)
    assert sphere.is_identity(full_twist)
    assert sphere.is_identity(pointed_center)
    assert not ArtinBraidModel(6).equal(
        sphere_relation, ArtinBraidModel(6).identity()
    )


def test_flipper_pointed_genus_two_five_chain_calibration():
    report = PointedGenusTwoModel().calibration_report()
    assert report == {
        "flipper_version": "0.15.6",
        "genus": 2,
        "marked_points": 1,
        "chain_intersection_matrix": [
            [0, 1, 0, 0, 0],
            [1, 0, 1, 0, 0],
            [0, 1, 0, 1, 0],
            [0, 0, 1, 0, 1],
            [0, 0, 0, 1, 0],
        ],
        "chain_intersections_are_standard": True,
        "right_twist_assignment": True,
        "adjacent_braid_relations": True,
        "far_commutations": True,
        "b6_full_twist_is_identity": True,
        "palindrome_is_nonidentity": True,
        "palindrome_square_is_identity": True,
        "closed_centrality_relator_survives": True,
        "closed_three_chain_relator_survives": True,
    }
