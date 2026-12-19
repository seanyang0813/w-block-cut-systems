from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.neighbors import (
    MATSUMOTO_BRAID_MODEL,
    MODEL,
    NEIGHBOR_BLOCK_RELATIONS,
    baykur_korkmaz_matsumoto_rewrite_certificate,
    neighboring_report_data,
    rotated_factorization,
    rotation_search,
    verify_neighboring_report,
    FAMILIES,
)
from huang_hurwitz.search import apply_search_path


def test_text_only_rotation_families_have_certified_minimal_paths():
    expected = {
        "phi1": [
            (1, 3, 1, 1),
            (2, 5, 5, 20),
            (3, 5, 5, 20),
            (4, 3, 1, 1),
        ],
        "phi2": [(1, 5, 2, 2), (2, 6, 8, 16), (3, 5, 2, 2)],
    }
    for family in FAMILIES:
        observed = []
        for exponent in range(1, family.rotation_order):
            result = rotation_search(family, exponent)
            goal = rotated_factorization(family, exponent)
            assert result.minimality_certified
            assert result.all_shortest_paths_enumerated
            assert apply_search_path(
                family.base(), result.operations, model=MODEL
            ).equal(goal, MODEL)
            observed.append(
                (
                    exponent,
                    len(result.operations),
                    result.shortest_path_count,
                    result.shortest_move_sequence_count,
                )
            )
        assert observed == expected[family.key]


def test_neighbor_orbits_close_and_project_bijectively():
    data = neighboring_report_data()
    expected = {
        "phi1": (125, 6, 7),
        "phi2": (1024, 9, 12),
    }
    for family_name, (states, radius, diameter) in expected.items():
        orbit = data["families"][family_name]["orbit"]
        assert orbit["closed"]
        assert orbit["state_count"] == states
        assert orbit["permutation_projection"]["bijective_on_orbit"]
        assert orbit["simple_graph"]["radius"] == radius
        assert orbit["simple_graph"]["diameter"] == diameter

    matsumoto = data["matsumoto_boundary_lift"]
    pilot = matsumoto["half_monodromy_conjugation_pilot"]
    assert matsumoto["checks"]["braid_total_is_full_twist"]
    assert matsumoto["checks"]["closed_total_is_identity"]
    assert pilot["distinct_in_b6"]
    assert pilot["identical_after_capping"]
    assert not pilot["search"]["found"]
    assert pilot["search"]["exhausted_within_bound"]
    assert pilot["lower_bound_frontier"]["no_path_within_bound"]

    comparison = data["baykur_korkmaz_matsumoto_lift"]
    assert comparison["derivation"]["step_count"] == 111
    assert len(comparison["derivation"]["recovered_p_factors"]) == 6
    assert comparison["comparison"]["distinct_in_boundary_sensitive_b6"]
    assert comparison["comparison"]["factorwise_identical_after_capping"]
    assert comparison["lower_bound_frontier"]["no_path_within_bound"]


def test_baykur_korkmaz_rewrite_replays_and_rejects_tampering():
    certificate = baykur_korkmaz_matsumoto_rewrite_certificate()
    report = replay_certificate(
        certificate,
        MATSUMOTO_BRAID_MODEL,
        block_registry=NEIGHBOR_BLOCK_RELATIONS,
    )
    assert report.steps_checked == 111
    assert len(report.final.factors) == 8

    tampered = copy.deepcopy(certificate)
    block_step = next(
        step for step in tampered["steps"] if step["kind"] == "named_block_relation"
    )
    block_step["relation"] = "unknown"
    with pytest.raises(CertificateError, match="failed"):
        replay_certificate(
            tampered,
            MATSUMOTO_BRAID_MODEL,
            block_registry=NEIGHBOR_BLOCK_RELATIONS,
        )


def test_neighbor_report_exact_regeneration_rejects_tampering():
    data = neighboring_report_data()
    verify_neighboring_report(data)
    tampered = copy.deepcopy(data)
    tampered["families"]["phi2"]["orbit"]["state_count"] += 1
    with pytest.raises(CertificateError, match="does not match exact regeneration"):
        verify_neighboring_report(tampered)
