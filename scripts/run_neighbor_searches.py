#!/usr/bin/env python3
"""Generate or byte-check text-only neighboring-factorization searches."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, render_markdown, replay_certificate
from huang_hurwitz.neighbors import (
    FAMILIES,
    MODEL,
    MATSUMOTO_BRAID_MODEL,
    NEIGHBOR_BLOCK_RELATIONS,
    SOURCE,
    baykur_korkmaz_matsumoto_rewrite_certificate,
    neighboring_report_data,
    render_neighboring_markdown,
    rotated_factorization,
    rotation_search,
    verify_neighboring_report,
)
from huang_hurwitz.search import search_certificate


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()

    data = neighboring_report_data()
    verify_neighboring_report(data)
    artifacts = {
        ROOT / "search" / "neighboring_factorizations.json": certificate_json(data),
        ROOT / "reports" / "neighboring_factorizations.md": render_neighboring_markdown(
            data
        ),
    }
    rewrite_certificate = baykur_korkmaz_matsumoto_rewrite_certificate()
    replay_certificate(
        rewrite_certificate,
        MATSUMOTO_BRAID_MODEL,
        block_registry=NEIGHBOR_BLOCK_RELATIONS,
    )
    artifacts[
        ROOT / "certificates" / "baykur_korkmaz_matsumoto_rewrite.json"
    ] = certificate_json(rewrite_certificate)
    for family in FAMILIES:
        for exponent in range(1, family.rotation_order):
            result = rotation_search(family, exponent)
            certificate = search_certificate(
                family.base(),
                result,
                model=MODEL,
                title=f"{family.key} rotation {exponent} shortest Hurwitz path",
                metadata={
                    "source": SOURCE,
                    "rotation_exponent": exponent,
                    "endpoint_definition": (
                        "global conjugation of the base factors by total_word^k"
                    ),
                    "geometry_dependency": "none beyond the textual standard-chain convention",
                },
            )
            final = replay_certificate(certificate, MODEL).final
            if not final.equal(rotated_factorization(family, exponent), MODEL):
                raise AssertionError("neighbor search certificate endpoint mismatch")
            stem = f"neighbor_{family.key}_rotation_{exponent}"
            artifacts[ROOT / "certificates" / f"{stem}.json"] = certificate_json(
                certificate
            )
            artifacts[ROOT / "reports" / f"{stem}.md"] = render_markdown(
                certificate, MODEL
            )

    stale: list[Path] = []
    for path, expected in artifacts.items():
        if not expected.endswith("\n"):
            expected += "\n"
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != expected:
                stale.append(path)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(expected, encoding="utf-8")
    if stale:
        for path in stale:
            print(f"stale: {path.relative_to(ROOT)}")
        return 1
    print(
        "checked" if args.check else "generated",
        f"{len(artifacts)} neighboring-factorization artifacts",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
