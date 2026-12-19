from __future__ import annotations

import copy
from collections import Counter

import pytest

from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.marked_lift_equivalence import (
    BK_TO_MATSUMOTO_INVERSE_POSITIONS,
    MATSUMOTO_TO_BK_FORWARD_POSITIONS,
    MODEL,
    marked_lift_equivalence_audit_data,
    marked_lift_equivalence_certificate,
    verify_marked_lift_equivalence_audit,
)
from huang_hurwitz.neighbors import matsumoto_factorization


def test_marked_lifts_have_a_replayable_pure_hurwitz_equivalence():
    certificate = marked_lift_equivalence_certificate()
    replay = replay_certificate(certificate, MODEL)

    assert replay.final.equal(matsumoto_factorization(), MODEL)
    assert replay.steps_checked == 12
    assert Counter(step["kind"] for step in certificate["steps"]) == Counter(
        {"inverse_hurwitz": 12}
    )
    assert [
        step["index"]
        for step in certificate["steps"]
        if step["kind"] == "inverse_hurwitz"
    ] == list(BK_TO_MATSUMOTO_INVERSE_POSITIONS)
    assert BK_TO_MATSUMOTO_INVERSE_POSITIONS == tuple(
        reversed(MATSUMOTO_TO_BK_FORWARD_POSITIONS)
    )
    assert all(step["verified"] is True for step in certificate["steps"])


def test_relative_cocycle_laws_and_candidate_falsifications_are_regenerated():
    data = marked_lift_equivalence_audit_data()
    verify_marked_lift_equivalence_audit(data)

    assert data["equivalence"]["holds_in_boundary_fixing_b6_subgroup"]
    assert data["equivalence"]["pure_hurwitz_equivalent"]
    assert not data["equivalence"]["uses_global_conjugation"]
    assert not data["equivalence"]["uses_boundary_permutation"]
    assert not data["equivalence"]["uses_framing_conjugation"]
    assert not data["conclusion"]["genuine_marked_lift_invariant"]
    assert data["candidate_invariant_falsification"][
        "relative_boundary_homology"
    ]["factorwise_equal_after_destroying_path"]


def test_marked_lift_equivalence_audit_rejects_tampering():
    data = marked_lift_equivalence_audit_data()
    tampered = copy.deepcopy(data)
    tampered["conclusion"]["genuine_marked_lift_invariant"] = True
    with pytest.raises(CertificateError, match="exact regeneration"):
        verify_marked_lift_equivalence_audit(tampered)
