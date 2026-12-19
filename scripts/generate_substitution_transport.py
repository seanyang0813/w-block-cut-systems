#!/usr/bin/env python3
"""Generate or byte-check substitution-transport certificates and audit."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.substitution_transport import (
    combined_instance,
    local_instance,
    substitution_transport_audit_data,
    verify_substitution_transport_audit,
    w1w4_to_w2w3_certificate,
    w4w1_to_w2w3_certificate,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "search" / "substitution_transport_audit.json"
LOCAL_CERTIFICATE = (
    ROOT / "certificates" / "baykur_korkmaz_w4w1_to_w2w3.json"
)
COMBINED_CERTIFICATE = (
    ROOT / "certificates" / "baykur_korkmaz_w1w4_to_w2w3.json"
)


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    local = local_instance()
    combined = combined_instance()
    local_certificate = w4w1_to_w2w3_certificate()
    combined_certificate = w1w4_to_w2w3_certificate()
    local_replay = replay_certificate(local_certificate, local.model)
    combined_replay = replay_certificate(combined_certificate, combined.model)
    if not local_replay.final.equal(local.target, local.model):
        raise AssertionError("local substitution certificate has wrong endpoint")
    if not combined_replay.final.equal(combined.target, combined.model):
        raise AssertionError("combined substitution certificate has wrong endpoint")

    audit = substitution_transport_audit_data()
    verify_substitution_transport_audit(audit)
    outputs = {
        AUDIT: _expected_json(audit),
        LOCAL_CERTIFICATE: _expected_json(local_certificate),
        COMBINED_CERTIFICATE: _expected_json(combined_certificate),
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
        print("checked 3 substitution-transport artifacts")
        return 0

    for path, expected in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
    print("generated 3 substitution-transport artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

