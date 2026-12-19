#!/usr/bin/env python3
"""Generate or byte-check the geometric W-decomposition proof package."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.geometric_decomposition import (
    genus2_kappa_one_decomposition_audit_data,
    geometric_decomposition_audit_data,
    individual_neck_orbit_audit_data,
    independent_check_geometric_decomposition,
    next_theorem_small_case_audit_data,
    verify_genus2_kappa_one_decomposition_audit,
    verify_geometric_decomposition_audit,
    verify_geometric_decomposition_independent_check,
    verify_individual_neck_orbit_audit,
    verify_next_theorem_small_case_audit,
)
from huang_hurwitz.geometric_decomposition_literature import (
    geometric_decomposition_literature_audit_data,
    verify_geometric_decomposition_literature_audit,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "search" / "geometric_decomposition_audit.json"
INDEPENDENT = ROOT / "search" / "geometric_decomposition_independent_check.json"
LITERATURE = ROOT / "search" / "geometric_decomposition_literature_audit.json"
KAPPA_ONE = ROOT / "search" / "genus2_kappa_one_decomposition_audit.json"
INDIVIDUAL_NECKS = ROOT / "search" / "individual_neck_orbit_audit.json"
NEXT_THEOREM_SMALL_CASE = ROOT / "search" / "next_theorem_small_case_audit.json"


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    audit = geometric_decomposition_audit_data()
    independent = independent_check_geometric_decomposition(audit)
    literature = geometric_decomposition_literature_audit_data()
    kappa_one = genus2_kappa_one_decomposition_audit_data()
    individual_necks = individual_neck_orbit_audit_data()
    next_theorem_small_case = next_theorem_small_case_audit_data()
    verify_geometric_decomposition_audit(audit)
    verify_geometric_decomposition_independent_check(independent, audit)
    verify_geometric_decomposition_literature_audit(literature)
    verify_genus2_kappa_one_decomposition_audit(kappa_one)
    verify_individual_neck_orbit_audit(individual_necks)
    verify_next_theorem_small_case_audit(next_theorem_small_case)

    outputs = {
        AUDIT: _expected_json(audit),
        INDEPENDENT: _expected_json(independent),
        LITERATURE: _expected_json(literature),
        KAPPA_ONE: _expected_json(kappa_one),
        INDIVIDUAL_NECKS: _expected_json(individual_necks),
        NEXT_THEOREM_SMALL_CASE: _expected_json(next_theorem_small_case),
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
        print("checked 6 geometric-decomposition artifacts")
        return 0

    for path, expected in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
    print("generated 6 geometric-decomposition artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
