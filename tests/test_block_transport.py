from __future__ import annotations

import copy

import pytest

from huang_hurwitz.block_transport import (
    apply_forward_positions,
    block_exchange_forward_positions,
    full_twist_forward_positions,
    full_twist_target,
)
from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.published_block_survey import (
    APPENDIX_A1_INVERSE_POSITIONS,
    APPENDIX_A2_INVERSE_POSITIONS,
    PUBLISHED_ROTATION_FAMILIES,
    baykur_hamada_appendix_a1_certificate,
    baykur_hamada_appendix_a2_certificate,
    published_block_survey_data,
    rotation_full_twist_certificate,
    verify_published_block_survey,
)
from huang_hurwitz.substitution_transport import ExactFreeGroupModel


def test_full_twist_identity_replays_for_all_four_published_families():
    expected_counts = {"phi1": 12, "phi2": 20, "phi3": 20, "phi4": 30}
    for family in PUBLISHED_ROTATION_FAMILIES:
        model = family.model()
        base = family.base()
        positions = full_twist_forward_positions(len(base.factors))
        moved = apply_forward_positions(base, positions, model)
        assert moved.equal(full_twist_target(base, model), model)
        certificate = rotation_full_twist_certificate(family)
        replay = replay_certificate(certificate, model)
        assert replay.steps_checked == expected_counts[family.key]
        assert replay.final.equal(full_twist_target(base, model), model)


def test_block_exchange_positions_have_declared_size_and_endpoint():
    family = PUBLISHED_ROTATION_FAMILIES[0]
    model = family.model()
    left = family.base()
    right = family.base()
    combined = type(left)(left.factors + right.factors)
    positions = block_exchange_forward_positions(4, 4)
    assert len(positions) == 16
    moved = apply_forward_positions(combined, positions, model)
    expected = type(left)(
        full_twist_target(right, model).factors + left.factors
    )
    assert moved.equal(expected, model)


def test_published_survey_records_exact_successes_and_honest_nonapplications():
    data = published_block_survey_data()
    verify_published_block_survey(data)
    assert data["sakalli_van_horn_morris"][
        "nontrivial_rotation_targets_verified"
    ] == 16
    assert data["baykur_korkmaz_matsumoto"]["pure_hurwitz_equivalent"]
    assert data["baykur_korkmaz_matsumoto"]["operation_count"] == 12
    assert all(
        not item["full_twist_block_pattern_detected"]
        for item in data["cross_family_nonapplications"]
    )
    assert data["hamada"]["equations_7_to_10"]["status"] == (
        "conditional_block_transport_analogy"
    )
    assert data["baykur_korkmaz_substitution_transport"][
        "published_pair_operation_count"
    ] == 77
    assert data["baykur_hamada_appendix"]["appendix_a1"][
        "operation_count"
    ] == 6
    assert data["baykur_hamada_appendix"]["appendix_a2"][
        "operation_count"
    ] == 22


@pytest.mark.parametrize(
    ("certificate_factory", "expected_positions"),
    [
        (baykur_hamada_appendix_a1_certificate, APPENDIX_A1_INVERSE_POSITIONS),
        (baykur_hamada_appendix_a2_certificate, APPENDIX_A2_INVERSE_POSITIONS),
    ],
)
def test_baykur_hamada_appendix_arrows_replay_in_universal_free_group(
    certificate_factory, expected_positions
):
    certificate = certificate_factory()
    group = certificate["group"]
    model = ExactFreeGroupModel(
        tuple(group["generators"]), group["presentation"]
    )
    replay = replay_certificate(certificate, model)

    assert replay.steps_checked == len(expected_positions)
    assert [step["index"] for step in certificate["steps"]] == list(
        expected_positions
    )


def test_published_survey_rejects_tampering():
    data = published_block_survey_data()
    tampered = copy.deepcopy(data)
    tampered["baykur_korkmaz_matsumoto"]["operation_count"] = 11
    with pytest.raises(CertificateError, match="exact regeneration"):
        verify_published_block_survey(tampered)


@pytest.mark.parametrize("value", [-1, True, 1.5])
def test_full_twist_positions_reject_invalid_counts(value):
    with pytest.raises(ValueError, match="factor count"):
        full_twist_forward_positions(value)  # type: ignore[arg-type]
