from __future__ import annotations

import itertools
import json
from pathlib import Path

import pytest

from huang_hurwitz.w_block_transport import (
    KERNEL_VECTOR,
    WWordCounts,
    canonical_block_word,
    canonical_counts,
    classify_counts,
    feasible_family_interval,
    invariant_vector,
    w_block_equivalence_certificate,
)


ROOT = Path(__file__).resolve().parents[1]


def test_integer_kernel_on_large_exact_box():
    matrix = (
        (1, 1, 1, 1),
        (4, 6, 16, 18),
        (3, 2, 2, 1),
    )
    for difference in itertools.product(range(-8, 9), repeat=4):
        image = tuple(
            sum(coefficient * weight for coefficient, weight in zip(difference, row))
            for row in matrix
        )
        if image == (0, 0, 0):
            assert difference == tuple(difference[0] * x for x in KERNEL_VECTOR)


def test_arbitrary_words_have_the_predicted_normal_form():
    source = (4, 3, 1, 2, 4)
    target = (2, 1, 4, 4, 3)
    assert invariant_vector(source) == invariant_vector(target)
    assert canonical_block_word(source) == canonical_block_word(target)
    certificate = w_block_equivalence_certificate(source, target)
    assert certificate["metadata"]["canonical_block_word"] == list(
        canonical_block_word(source)
    )


def test_affine_chart_handles_negative_b():
    assert classify_counts(1, 16, 2) == (1, -1, 1)
    assert feasible_family_interval(1, 16, 2) == (1, -1, 1, 1, 1)
    counts = WWordCounts(0, 2, 1, 0)
    assert canonical_counts(counts) == WWordCounts(1, 1, 0, 1)
    assert counts.invariant_k == 3


def test_distinct_invariants_are_rejected():
    with pytest.raises(ValueError, match="different"):
        w_block_equivalence_certificate((1,), (2,))


def test_exhaustive_short_word_artifact_has_complete_declared_scope():
    with (ROOT / "search" / "w_block_short_word_classes.json").open(
        encoding="utf-8"
    ) as source:
        report = json.load(source)
    assert report["max_block_count"] == 8
    assert report["state_cap"] is None
    assert report["canonicalization"] == "none; full literal block words are BFS states"
    assert report["words_checked"] == 87_381
    assert report["count_vectors_checked"] == 495
    assert report["component_count"] == report["invariant_class_count"] == 285
    assert report["every_component_preserves_invariants"]
    assert report["every_component_has_one_normal_form"]
    assert report["every_invariant_class_is_one_component"]
