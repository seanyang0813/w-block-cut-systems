#!/usr/bin/env python3
"""Generate or byte-check the published block-transport survey artifacts."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.published_block_survey import (
    PUBLISHED_ROTATION_FAMILIES,
    baykur_hamada_appendix_a1_certificate,
    baykur_hamada_appendix_a2_certificate,
    published_block_survey_data,
    rotation_full_twist_certificate,
    verify_published_block_survey,
)


ROOT = Path(__file__).resolve().parents[1]
AUDIT = ROOT / "search" / "published_block_transport_audit.json"


def _expected_json(data: object) -> str:
    result = certificate_json(data)
    return result if result.endswith("\n") else result + "\n"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    audit = published_block_survey_data()
    verify_published_block_survey(audit)
    outputs = {AUDIT: _expected_json(audit)}
    for family in PUBLISHED_ROTATION_FAMILIES:
        certificate = rotation_full_twist_certificate(family)
        replay_certificate(certificate, family.model())
        outputs[
            ROOT / "certificates" / f"published_full_twist_{family.key}.json"
        ] = _expected_json(certificate)

    for suffix, certificate_factory in (
        ("a1", baykur_hamada_appendix_a1_certificate),
        ("a2", baykur_hamada_appendix_a2_certificate),
    ):
        certificate = certificate_factory()
        outputs[
            ROOT
            / "certificates"
            / f"published_baykur_hamada_appendix_{suffix}.json"
        ] = _expected_json(certificate)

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
        print("checked 7 published block-transport artifacts")
        return 0

    for path, expected in outputs.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(expected, encoding="utf-8")
    print("generated 7 published block-transport artifacts")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
