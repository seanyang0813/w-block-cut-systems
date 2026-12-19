from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.substitution_transport import combined_instance
from huang_hurwitz.w_block_audit import (
    independent_replay_certificate,
    verify_w_block_classification_audit,
    verify_w_block_independent_replay,
    w_block_classification_audit_data,
    w_block_geometric_audit_data,
    w_block_independent_replay_data,
)
from huang_hurwitz.w_block_literature import (
    verify_w_block_literature_audit,
    w_block_literature_audit_data,
)
from huang_hurwitz.w_block_transport import w_family_3_summand_certificate


def test_independent_replay_covers_every_retained_w_block_certificate():
    data = w_block_independent_replay_data()
    verify_w_block_independent_replay(data)

    logs = data["certificates"]
    assert {
        name: log["operation_count"] for name, log in logs.items()
    } == {
        "published_77_universal": 77,
        "actual_closed_77": 77,
        "three_summand": 266,
        "stress": 930,
    }
    for log in logs.values():
        assert log["every_recorded_state_checked"]
        assert log["every_local_move_checked"]
        assert log["every_step_product_checked"]
        assert log["final_endpoint_checked"]


@pytest.mark.parametrize(
    ("field", "replacement", "message"),
    [
        ("before", [], "before-state mismatch"),
        ("product_before", {"free_word": [], "central_power": 99}, "pre-product mismatch"),
        ("kind", "unnamed_simplification", "is not pure Hurwitz"),
        ("index", 100_000, "failed"),
    ],
)
def test_independent_replay_rejects_malformed_steps(field, replacement, message):
    certificate = w_family_3_summand_certificate()
    tampered = copy.deepcopy(certificate)
    tampered["steps"][0][field] = replacement
    with pytest.raises(CertificateError, match=message):
        independent_replay_certificate(tampered, combined_instance().model)


def test_independent_replay_artifact_rejects_tampering():
    data = w_block_independent_replay_data()
    tampered = copy.deepcopy(data)
    tampered["certificates"]["stress"]["operation_count"] -= 1
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_w_block_independent_replay(tampered)


def test_combined_classification_audit_is_exactly_regenerable():
    data = w_block_classification_audit_data()
    verify_w_block_classification_audit(data)

    classification = data["classification"]
    assert classification["integer_kernel_generator"] == [1, -1, -1, 1]
    assert classification["monoid_presentation"] == (
        "N^4 / <e1+e4=e2+e3>"
    )
    short = data["short_word_falsification"]["summary"]
    assert short["words_checked"] == 87_381
    assert short["component_count"] == short["invariant_class_count"] == 285
    assert all(
        data["actual_capped_representation"]["block_products_are_identity"].values()
    )


def test_all_w_block_audit_claim_levels_use_the_spec_vocabulary():
    allowed = {"formal", "exact_external", "bounded_search", "assumption", "conjecture"}
    classification = w_block_classification_audit_data()
    assert set(classification["claim_levels"].values()) <= allowed

    geometry = w_block_geometric_audit_data()
    assert {
        item["level"] for item in geometry["claim_separation"].values()
    } <= allowed

    literature = w_block_literature_audit_data()
    assert {
        item["level"]
        for item in literature["five_way_novelty_distinction"].values()
    } <= allowed


def test_combined_classification_audit_rejects_tampering():
    data = w_block_classification_audit_data()
    tampered = copy.deepcopy(data)
    tampered["classification"]["integer_kernel_generator"][0] = 2
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_w_block_classification_audit(tampered)


def test_literature_audit_keeps_novelty_conjectural_and_is_regenerable():
    data = w_block_literature_audit_data()
    verify_w_block_literature_audit(data)
    distinctions = data["five_way_novelty_distinction"]
    assert distinctions["abstract_block_shuttle"]["status"] == "standard prior art"
    for key in (
        "specific_W4W1_application",
        "arbitrary_word_family_theorem",
        "iff_classification_and_monoid_presentation",
        "section_preserving_profile_consequence",
    ):
        assert distinctions[key]["level"] == "conjecture"
        assert distinctions[key]["status"] == "novelty unconfirmed"


def test_literature_audit_rejects_tampering():
    data = w_block_literature_audit_data()
    tampered = copy.deepcopy(data)
    tampered["five_way_novelty_distinction"]["specific_W4W1_application"][
        "level"
    ] = "formal"
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_w_block_literature_audit(tampered)
