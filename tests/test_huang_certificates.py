from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.huang import (
    BAYKUR_KORKMAZ,
    FACTORIZATIONS,
    HAMADA,
    MODEL,
    PHI,
    XIAO,
    build_bk_to_hamada_certificate,
    build_xiao_to_hamada_certificate,
    factorization_data,
    monodromy_checks,
)


def test_all_three_length_seven_type_4_3_factorizations_are_encoded():
    assert {factorization.key for factorization in FACTORIZATIONS} == {
        "baykur_korkmaz",
        "hamada",
        "xiao",
    }
    for factorization in FACTORIZATIONS:
        assert len(factorization.labels) == 7
        assert len(factorization.factors.factors) == 7
        assert factorization.curve_types.count("nonseparating") == 4
        assert factorization.curve_types.count("separating") == 3


def test_every_total_monodromy_is_identity_in_faithful_upstairs_model():
    result = monodromy_checks()
    assert len(result["checks"]) == 3
    assert all(check["sphere_identity"] for check in result["checks"])
    assert all(check["upstairs_identity"] for check in result["checks"])


def test_baykur_korkmaz_full_certificate_replays_to_hamada():
    certificate = build_bk_to_hamada_certificate()
    report = replay_certificate(certificate, MODEL)
    assert report.steps_checked == 5
    assert report.final.equal(HAMADA.factors, MODEL)
    assert [step["kind"] for step in certificate["steps"]] == [
        "global_conjugation",
        "inverse_hurwitz",
        "inverse_hurwitz",
        "inverse_hurwitz",
        "cyclic_permutation",
    ]
    assert certificate["steps"][0]["conjugator"] == MODEL.encode(PHI)


def test_xiao_full_certificate_replays_to_hamada():
    certificate = build_xiao_to_hamada_certificate()
    report = replay_certificate(certificate, MODEL)
    assert report.steps_checked == 4
    assert report.final.equal(HAMADA.factors, MODEL)
    assert [step["kind"] for step in certificate["steps"]] == [
        "inverse_hurwitz",
        "inverse_hurwitz",
        "forward_hurwitz",
        "cyclic_permutation",
    ]


def test_factorization_json_records_geometric_assumptions():
    data = factorization_data()
    by_key = {item["key"]: item for item in data["factorizations"]}
    assert by_key["hamada"]["assumption_ids"] == ["GEO-STANDARD-CHAIN"]
    assert "GEO-BK-FIGURE-8" in by_key[BAYKUR_KORKMAZ.key]["assumption_ids"]
    assert "GEO-XIAO-FIGURE-9" in by_key[XIAO.key]["assumption_ids"]


def test_every_referenced_geometric_assumption_is_in_the_ledger():
    root = Path(__file__).resolve().parents[1]
    ledger = json.loads(
        (root / "data" / "geometric_assumptions.json").read_text(encoding="utf-8")
    )
    assert ledger["schema"] == "huang-hurwitz/geometric-assumptions/v1"
    entries = {entry["id"]: entry for entry in ledger["assumptions"]}
    referenced = {
        assumption
        for factorization in FACTORIZATIONS
        for assumption in factorization.assumption_ids
    }
    assert referenced <= set(entries)
    assert all(entries[identifier]["status"] == "geometric_assumption" for identifier in referenced)
    assert all(entry["needed_evidence"] for entry in entries.values())


@pytest.mark.parametrize("builder", [build_bk_to_hamada_certificate, build_xiao_to_hamada_certificate])
def test_full_equivalence_certificate_tampering_is_rejected(builder):
    certificate = copy.deepcopy(builder())
    certificate["steps"][0]["after"][0] = []
    with pytest.raises(CertificateError):
        replay_certificate(certificate, MODEL)
