from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.genus2 import GenusTwoHyperellipticModel
from huang_hurwitz.substitution_transport import (
    combined_instance,
    local_instance,
    w4w1_to_w2w3_certificate,
)
from huang_hurwitz.w_block_audit import independent_replay_certificate
from huang_hurwitz.w_block_transport import (
    actual_closed_w4w1_to_w2w3_certificate,
    w_family_3_summand_certificate,
    w_family_4_summand_certificate,
)


ROOT = Path(__file__).resolve().parents[1]


def _load(name: str) -> dict:
    with (ROOT / "certificates" / name).open(encoding="utf-8") as source:
        return json.load(source)


@pytest.mark.parametrize(
    ("name", "generator", "model", "moves"),
    [
        (
            "baykur_korkmaz_w4w1_to_w2w3.json",
            w4w1_to_w2w3_certificate,
            local_instance().model,
            77,
        ),
        (
            "w_block_actual_closed_w4w1_to_w2w3.json",
            actual_closed_w4w1_to_w2w3_certificate,
            GenusTwoHyperellipticModel(),
            77,
        ),
        (
            "w_block_w1w2w4_to_w2_2w3.json",
            w_family_3_summand_certificate,
            combined_instance().model,
            266,
        ),
        (
            "w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json",
            w_family_4_summand_certificate,
            combined_instance().model,
            930,
        ),
    ],
)
def test_certificate_regeneration_and_independent_replay(
    name, generator, model, moves
):
    certificate = _load(name)
    assert certificate == generator()
    replay = independent_replay_certificate(certificate, model)
    assert replay["operation_count"] == moves
    assert replay["every_recorded_state_checked"]
    assert replay["every_local_move_checked"]
    assert replay["every_step_product_checked"]
    assert replay["final_endpoint_checked"]


def test_independent_replayer_rejects_a_tampered_step():
    certificate = _load("baykur_korkmaz_w4w1_to_w2w3.json")
    tampered = copy.deepcopy(certificate)
    tampered["steps"][0]["index"] = 100_000
    with pytest.raises(CertificateError, match="failed"):
        independent_replay_certificate(tampered, local_instance().model)


def test_closed_mapping_class_model_is_calibrated():
    report = GenusTwoHyperellipticModel().calibration_report()
    assert report
    assert all(report.values())
