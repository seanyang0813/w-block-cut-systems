#!/usr/bin/env python3
"""Generate or byte-check the Matsumoto gluing/stabilizer artifacts."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.matsumoto_gluing import (
    MODEL,
    matsumoto_gluing_audit_data,
    matsumoto_stabilizer_certificates,
    verify_matsumoto_gluing_audit,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "search" / "matsumoto_gluing_audit.json"
CERTIFICATE_FILENAMES = {
    "b0": "matsumoto_stabilizer_b0.json",
    "b1": "matsumoto_stabilizer_b1.json",
    "b2": "matsumoto_stabilizer_b2.json",
    "c": "matsumoto_stabilizer_c.json",
    "t_3": "matsumoto_stabilizer_t3.json",
    "t_1_t_5": "matsumoto_stabilizer_t1_t5.json",
    "t_2_t_4": "matsumoto_stabilizer_t2_t4.json",
}


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    certificates = matsumoto_stabilizer_certificates()
    if set(certificates) != set(CERTIFICATE_FILENAMES):
        raise AssertionError("Matsumoto stabilizer artifact inventory changed")
    for certificate in certificates.values():
        replay_certificate(certificate, MODEL)

    audit = matsumoto_gluing_audit_data()
    verify_matsumoto_gluing_audit(audit)
    outputs = {
        ROOT / "certificates" / CERTIFICATE_FILENAMES[key]: _expected_json(certificate)
        for key, certificate in certificates.items()
    }
    outputs[AUDIT] = _expected_json(audit)

    if args.check:
        stale = [
            path
            for path, expected in outputs.items()
            if not path.exists() or path.read_text(encoding="utf-8") != expected
        ]
        if stale:
            for path in stale:
                print(f"stale: {path.relative_to(ROOT)}")
            return 1
        print(f"checked {len(outputs)} Matsumoto gluing artifacts")
        return 0

    for path, expected in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
    print(f"generated {len(outputs)} Matsumoto gluing artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
