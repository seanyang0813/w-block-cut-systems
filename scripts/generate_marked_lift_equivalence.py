#!/usr/bin/env python3
"""Generate or byte-check the marked-lift equivalence artifacts."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.marked_lift_equivalence import (
    MODEL,
    marked_lift_equivalence_audit_data,
    marked_lift_equivalence_certificate,
    verify_marked_lift_equivalence_audit,
)


ROOT = Path(__file__).resolve().parents[1]
CERTIFICATE = (
    ROOT / "certificates" / "baykur_korkmaz_matsumoto_marked_equivalence.json"
)
AUDIT = ROOT / "search" / "baykur_korkmaz_matsumoto_marked_equivalence.json"


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    certificate = marked_lift_equivalence_certificate()
    replay_certificate(certificate, MODEL)
    audit = marked_lift_equivalence_audit_data()
    verify_marked_lift_equivalence_audit(audit)
    outputs = {
        CERTIFICATE: _expected_json(certificate),
        AUDIT: _expected_json(audit),
    }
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
        print("checked 2 marked-lift equivalence artifacts")
        return 0

    for path, expected in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
    print("generated 2 marked-lift equivalence artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
