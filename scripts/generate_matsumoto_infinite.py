#!/usr/bin/env python3
"""Generate or byte-check the infinite Matsumoto twist audit."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_infinite import (
    matsumoto_infinite_twist_audit_data,
    verify_matsumoto_infinite_twist_audit,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "search" / "matsumoto_infinite_twists.json"


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    data = matsumoto_infinite_twist_audit_data()
    verify_matsumoto_infinite_twist_audit(data)
    expected = _expected_json(data)

    if args.check:
        if not AUDIT.exists() or AUDIT.read_text(encoding="utf-8") != expected:
            print(f"stale: {AUDIT.relative_to(ROOT)}")
            return 1
        print("checked 1 infinite Matsumoto twist artifact")
        return 0

    AUDIT.parent.mkdir(parents=True, exist_ok=True)
    AUDIT.write_text(expected, encoding="utf-8")
    print("generated 1 infinite Matsumoto twist artifact")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

