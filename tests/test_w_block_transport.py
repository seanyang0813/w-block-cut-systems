from __future__ import annotations

import copy
import itertools

import pytest

from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.substitution_transport import combined_instance
from huang_hurwitz.w_block_transport import (
    KERNEL_VECTOR,
    WWordCounts,
    actual_closed_w4w1_to_w2w3_certificate,
    actual_closed_w_instance,
    block_word_components_upto,
    canonical_block_word,
    canonical_counts,
    classify_counts,
    check_invariant_class_same,
    difference_invariant_kernel,
    family_formula_word,
    feasible_family_interval,
    invariant_vector,
    w_block_equivalence_certificate,
    w_family_3_summand_certificate,
    w_family_4_summand_certificate,
    w_family_family_certificate,
    verify_block_word_components_upto,
)


def test_family_certificate_reduces_r_to_zero_with_valid_invariants():
    certificate = w_family_family_certificate(2, 0, 2, 2)
    model = combined_instance().model
    replay = replay_certificate(certificate, model)

    source = family_formula_word(2, 0, 2, 2)
    target = family_formula_word(2, 0, 2, 0)
    assert check_invariant_class_same(source, target)
    assert difference_invariant_kernel(source, target) == -2
    assert source == (2, 2, 3, 3)
    assert target == (1, 1, 4, 4)
    assert replay.steps_checked == 818


def test_family_certificate_also_handles_increasing_r():
    certificate = w_family_family_certificate(2, 0, 2, 0, r_target=2)
    replay = replay_certificate(certificate, combined_instance().model)
    assert replay.steps_checked == 818
    assert certificate["metadata"]["family_formula"]["r_target"] == 2


def test_family_chart_and_normal_form_cover_negative_b_classes():
    assert classify_counts(4, 44, 8) == (2, 0, 2)
    assert classify_counts(1, 16, 2) == (1, -1, 1)
    assert feasible_family_interval(1, 16, 2) == (1, -1, 1, 1, 1)
    assert canonical_block_word((3,)) == (3,)
    counts = WWordCounts(0, 2, 1, 0)
    assert canonical_counts(counts) == WWordCounts(1, 1, 0, 1)


def test_integer_kernel_is_exact_on_a_large_difference_box():
    zero = (0, 0, 0)
    matrix = (
        (1, 1, 1, 1),
        (4, 6, 16, 18),
        (3, 2, 2, 1),
    )
    for difference in itertools.product(range(-8, 9), repeat=4):
        image = tuple(
            sum(
                coefficient * weight
                for coefficient, weight in zip(difference, row, strict=True)
            )
            for row in matrix
        )
        if image == zero:
            assert difference == tuple(difference[0] * x for x in KERNEL_VECTOR)


def test_arbitrary_word_constructor_uses_the_unique_normal_form():
    source = (4, 3, 1, 2, 4)
    target = (2, 1, 4, 4, 3)
    assert invariant_vector(source) == invariant_vector(target)
    assert canonical_block_word(source) == canonical_block_word(target)
    certificate = w_block_equivalence_certificate(source, target)
    replay = replay_certificate(certificate, combined_instance().model)
    assert replay.steps_checked == len(certificate["steps"])
    assert certificate["metadata"]["canonical_block_word"] == list(
        canonical_block_word(source)
    )


def test_arbitrary_word_constructor_rejects_distinct_invariants():
    with pytest.raises(ValueError, match=r"different \(k,n,s\)"):
        w_block_equivalence_certificate((1,), (2,))


def test_required_three_summand_certificate_replays():
    certificate = w_family_3_summand_certificate()
    replay = replay_certificate(certificate, combined_instance().model)
    assert replay.steps_checked == len(certificate["steps"])
    assert replay.steps_checked == 266
    assert certificate["metadata"]["source_block_word"] == [1, 2, 4]
    assert certificate["metadata"]["target_block_word"] == [2, 2, 3]


def test_required_stress_certificate_replays():
    certificate = w_family_4_summand_certificate()
    replay = replay_certificate(certificate, combined_instance().model)
    assert replay.steps_checked == len(certificate["steps"])
    assert replay.steps_checked > 266
    assert certificate["metadata"]["source_block_word"] == [1, 1, 2, 4, 4]
    assert certificate["metadata"]["target_block_word"] == [2, 2, 2, 3, 3]


def test_actual_capped_mapping_class_certificate_is_not_homology_only():
    instance = actual_closed_w_instance()
    certificate = actual_closed_w4w1_to_w2w3_certificate()
    replay = replay_certificate(certificate, instance.model)
    assert replay.steps_checked == 77
    assert replay.final.equal(instance.target, instance.model)
    descriptor = instance.model.descriptor()
    assert descriptor["kind"] == "faithful_hyperelliptic_genus2"
    assert "sphere_component" in descriptor
    assert certificate["metadata"]["model_uses_homology_only"] is False
    assert certificate["metadata"]["source_lock"]["figure_encoding_used"] is False


def test_block_word_components_upto_8_is_complete_and_invariant_partitioned():
    report = block_word_components_upto(8)
    verify_block_word_components_upto(report)

    assert report["words_checked"] == 87_381
    assert report["count_vectors_checked"] == 495
    assert report["count_vectors_checked"] == report["expected_count_vectors"]
    assert report["component_count"] == 285
    assert report["invariant_class_count"] == 285
    assert report["every_component_preserves_invariants"]
    assert report["every_component_has_one_normal_form"]
    assert report["every_invariant_class_is_one_component"]


def test_family_certificate_rejects_tampered_move():
    certificate = w_family_3_summand_certificate()
    tampered = copy.deepcopy(certificate)
    tampered["steps"][0]["index"] = 10_000
    with pytest.raises(CertificateError, match="step 0 failed"):
        replay_certificate(tampered, combined_instance().model)


def test_short_word_audit_rejects_tampering():
    report = block_word_components_upto(4)
    tampered = copy.deepcopy(report)
    tampered["component_count"] += 1
    with pytest.raises(ValueError, match="exact regeneration"):
        verify_block_word_components_upto(tampered)
