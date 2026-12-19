#!/usr/bin/env python3
"""Generate or byte-check the W-block classification verification package."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.substitution_transport import combined_instance
from huang_hurwitz.w_block_audit import (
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
from huang_hurwitz.w_block_transport import (
    actual_closed_w4w1_to_w2w3_certificate,
    actual_closed_w_instance,
    block_word_components_upto,
    verify_block_word_components_upto,
    w_family_3_summand_certificate,
    w_family_4_summand_certificate,
)


ROOT = Path(__file__).resolve().parents[1]
ACTUAL_CERTIFICATE = (
    ROOT / "certificates" / "w_block_actual_closed_w4w1_to_w2w3.json"
)
THREE_SUMMAND_CERTIFICATE = (
    ROOT / "certificates" / "w_block_w1w2w4_to_w2_2w3.json"
)
STRESS_CERTIFICATE = (
    ROOT
    / "certificates"
    / "w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json"
)
SHORT_WORDS = ROOT / "search" / "w_block_short_word_classes.json"
GEOMETRY = ROOT / "search" / "w_block_geometric_audit.json"
INDEPENDENT = ROOT / "search" / "w_block_independent_replay.json"
AUDIT = ROOT / "search" / "w_block_classification_audit.json"
LITERATURE = ROOT / "search" / "w_block_literature_audit.json"


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    actual_certificate = actual_closed_w4w1_to_w2w3_certificate()
    three_certificate = w_family_3_summand_certificate()
    stress_certificate = w_family_4_summand_certificate()
    short_words = block_word_components_upto(8)
    geometry = w_block_geometric_audit_data()
    independent = w_block_independent_replay_data()
    audit = w_block_classification_audit_data()
    literature = w_block_literature_audit_data()

    actual_instance = actual_closed_w_instance()
    actual_replay = replay_certificate(actual_certificate, actual_instance.model)
    if not actual_replay.final.equal(actual_instance.target, actual_instance.model):
        raise AssertionError("actual capped W-block certificate has wrong endpoint")
    combined = combined_instance()
    for certificate in (three_certificate, stress_certificate):
        replay_certificate(certificate, combined.model)
    verify_block_word_components_upto(short_words)
    verify_w_block_independent_replay(independent)
    verify_w_block_classification_audit(audit)
    verify_w_block_literature_audit(literature)

    outputs = {
        ACTUAL_CERTIFICATE: _expected_json(actual_certificate),
        THREE_SUMMAND_CERTIFICATE: _expected_json(three_certificate),
        STRESS_CERTIFICATE: _expected_json(stress_certificate),
        SHORT_WORDS: _expected_json(short_words),
        GEOMETRY: _expected_json(geometry),
        INDEPENDENT: _expected_json(independent),
        AUDIT: _expected_json(audit),
        LITERATURE: _expected_json(literature),
    }
    if args.check:
        stale = [
            path
            for path, expected in outputs.items()
            if not path.exists()
            or path.read_text(encoding="utf-8") != expected
        ]
        if stale:
            for path in stale:
                print(f"stale: {path.relative_to(ROOT)}")
            return 1
        print("checked 8 W-block classification artifacts")
        return 0

    for path, expected in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
    print("generated 8 W-block classification artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
