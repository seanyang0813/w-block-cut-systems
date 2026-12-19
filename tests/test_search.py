from __future__ import annotations

import copy

import pytest

from huang_hurwitz.braid import ArtinBraidModel
from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.factorization import Factorization
from huang_hurwitz.huang import HAMADA, MODEL, XIAO
from huang_hurwitz.search import (
    XIAO_PRE_ROTATION_TARGET,
    apply_search_path,
    bidirectional_search,
    conjugator_sweep,
    frontier_closure_certificate,
    search_certificate,
    search_report_data,
    verify_frontier_closure_certificate,
    xiao_full_search,
    xiao_segment_search,
    xiao_shorter_search,
)


def test_bidirectional_search_rediscovers_nontrivial_xiao_segment():
    result = xiao_segment_search()
    assert result.found
    assert len(result.operations) == 3
    assert result.shortest_path_count == 3
    assert result.all_shortest_paths_enumerated
    assert apply_search_path(XIAO.factors, result.operations).equal(
        XIAO_PRE_ROTATION_TARGET, MODEL
    )
    certificate = search_certificate(
        XIAO.factors,
        result,
        title="test segment",
        metadata={},
    )
    assert replay_certificate(certificate, MODEL).final.equal(
        XIAO_PRE_ROTATION_TARGET, MODEL
    )


def test_depth_three_shorter_xiao_search_is_exactly_exhausted():
    result = xiao_shorter_search()
    assert not result.found
    assert result.exhausted_within_bound
    assert not result.truncated
    assert result.max_depth == 3


def test_depth_four_baseline_rediscovers_full_xiao_certificate():
    result = xiao_full_search()
    assert result.found
    assert len(result.operations) == 4
    assert result.minimality_certified
    assert result.shortest_path_count_exact
    assert result.all_shortest_paths_enumerated
    assert result.shortest_path_count == 12
    assert result.shortest_move_sequence_count == 12
    assert len(result.shortest_paths) == 12
    assert apply_search_path(XIAO.factors, result.operations).equal(HAMADA.factors, MODEL)


def test_finite_global_conjugator_sweep_reports_central_duplicate():
    sweep = conjugator_sweep()
    by_name = {record["name"]: record for record in sweep["records"]}
    assert by_name["huang_phi"]["useful_distinct"]
    assert by_name["huang_phi_times_iota"]["duplicate_global_action_of"] == "huang_phi"
    assert sweep["candidate_count"] == 6


def test_search_report_records_every_bound_and_pruning_invariant():
    data = search_report_data()
    for name in (
        "xiao_nontrivial_hurwitz_segment",
        "xiao_to_hamada_shorter_than_paper",
        "xiao_to_hamada_full_baseline",
    ):
        result = data["experiments"][name]
        assert result["bounds"]["max_depth"] >= 0
        assert result["bounds"]["state_cap_per_direction"] == 100000
        assert "no heuristic or beam pruning" in result["pruning_invariants"]
        assert result["canonicalization"]["state"].startswith("ordered tuple")


def test_hurwitz_only_search_accepts_a_fixed_nonidentity_total():
    model = ArtinBraidModel(5)
    start = Factorization(tuple(model.word(index) for index in (1, 2, 3, 4)))
    total = start.product(model)
    goal = start.global_conjugate(total, model)
    result = bidirectional_search(
        start,
        goal,
        model=model,
        max_depth=3,
        enumerate_all_shortest=True,
    )
    assert result.found
    assert not result.total_product_is_identity
    assert result.shortest_path_count == 1
    assert len(result.operations) == 3
    assert apply_search_path(start, result.operations, model=model).equal(goal, model)
    certificate = search_certificate(
        start,
        result,
        model=model,
        title="nonidentity Hurwitz path",
        metadata={},
    )
    assert not certificate["identity_claim"]
    assert replay_certificate(certificate, model).final.equal(goal, model)


def test_cyclic_search_rejects_a_nonidentity_total():
    model = ArtinBraidModel(5)
    start = Factorization(tuple(model.word(index) for index in (1, 2, 3, 4)))
    with pytest.raises(ValueError, match="cyclic permutations preserve"):
        bidirectional_search(
            start,
            start,
            model=model,
            max_depth=1,
            include_cyclic=True,
        )


def test_depth_three_frontier_closure_regenerates_and_rejects_tampering():
    certificate = frontier_closure_certificate(
        XIAO.factors,
        HAMADA.factors,
        max_depth=3,
        include_cyclic=True,
        metadata={"purpose": "test"},
    )
    assert certificate["no_path_within_bound"]
    assert certificate["forward"]["frontier_closed"]
    assert certificate["backward"]["frontier_closed"]
    verify_frontier_closure_certificate(certificate)

    tampered = copy.deepcopy(certificate)
    tampered["forward"]["layers"][0]["state_count"] = 2
    with pytest.raises(CertificateError, match="does not match regeneration"):
        verify_frontier_closure_certificate(tampered)
