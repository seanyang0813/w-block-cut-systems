from __future__ import annotations

from huang_hurwitz.genus2 import (
    IDENTITY_4,
    NEGATIVE_IDENTITY_4,
    GenusTwoHyperellipticModel,
)
from huang_hurwitz.section5 import NAMED_EXPANSIONS


MODEL = GenusTwoHyperellipticModel()


def test_faithful_genus2_calibration():
    assert MODEL.calibration_report() == {
        "braid_relations": True,
        "far_commutations": True,
        "symplectic_generators": True,
        "four_chain_center_is_minus_identity_on_homology": True,
        "four_chain_square_is_identity": True,
        "five_chain_sixth_power_is_identity": True,
    }


def test_sphere_central_ambiguity_is_detected_by_homology():
    hyperelliptic = MODEL.word(1, 2, 3, 4).power(5)
    assert MODEL.homology_matrix(hyperelliptic) == NEGATIVE_IDENTITY_4
    assert not MODEL.is_identity(hyperelliptic)
    assert MODEL.homology_matrix(hyperelliptic.power(2)) == IDENTITY_4
    assert MODEL.is_identity(hyperelliptic.power(2))


def test_hamada_total_monodromy_is_identity_upstairs():
    factors = [
        NAMED_EXPANSIONS[name]
        for name in ("alpha", "D", "sigma", "E", "gamma", "F", "G")
    ]
    total = MODEL.identity()
    for factor in factors:
        total = MODEL.multiply(total, factor)
    assert MODEL.is_identity(total)


def test_separating_hamada_factors_act_trivially_on_homology():
    for name in ("alpha", "sigma", "gamma"):
        assert MODEL.homology_matrix(NAMED_EXPANSIONS[name]) == IDENTITY_4

