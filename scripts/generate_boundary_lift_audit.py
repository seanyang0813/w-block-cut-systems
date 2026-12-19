#!/usr/bin/env python3
"""Generate or byte-check the exact B_6 boundary-lift audit."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.boundary_lift import (
    boundary_lift_audit_data,
    verify_boundary_lift_audit,
)
from huang_hurwitz.certificate import certificate_json


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search" / "baykur_korkmaz_matsumoto_boundary_lift.json"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    data = boundary_lift_audit_data()
    verify_boundary_lift_audit(data)
    expected = certificate_json(data)
    if not expected.endswith("\n"):
        expected += "\n"
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text(encoding="utf-8") != expected:
            print(f"stale: {OUTPUT.relative_to(ROOT)}")
            return 1
        print("checked 1 boundary-lift audit artifact")
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(expected, encoding="utf-8")
    print("generated 1 boundary-lift audit artifact")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
