#!/usr/bin/env python3
"""Run or byte-check all finite baseline searches."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, render_markdown, replay_certificate
from huang_hurwitz.huang import HAMADA, MODEL, XIAO
from huang_hurwitz.search import (
    XIAO_PRE_ROTATION_TARGET,
    frontier_closure_certificate,
    render_search_markdown,
    search_certificate,
    search_report_data,
    verify_frontier_closure_certificate,
    xiao_full_search,
    xiao_segment_search,
)


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = search_report_data()
    segment_result = xiao_segment_search()
    segment_certificate = search_certificate(
        XIAO.factors,
        segment_result,
        title="Search-rediscovered Xiao Hurwitz segment",
        metadata={
            "endpoint": "[D,sigma,E,gamma,F,G,alpha]",
            "independent_of_paper_path": "neighbors generated from endpoints and full move set",
            "geometric_assumptions": list(XIAO.assumption_ids),
        },
    )
    if not replay_certificate(segment_certificate, MODEL).final.equal(
        XIAO_PRE_ROTATION_TARGET, MODEL
    ):
        raise AssertionError("segment certificate endpoint mismatch")
    full_result = xiao_full_search()
    full_certificate = search_certificate(
        XIAO.factors,
        full_result,
        title="Search-rediscovered Xiao to Hamada certificate",
        metadata={
            "endpoint": "Hamada",
            "independent_of_paper_path": "neighbors generated from endpoints and full move set",
            "geometric_assumptions": list(XIAO.assumption_ids),
        },
    )
    if not replay_certificate(full_certificate, MODEL).final.equal(HAMADA.factors, MODEL):
        raise AssertionError("full search certificate endpoint mismatch")
    frontier_certificate = frontier_closure_certificate(
        XIAO.factors,
        HAMADA.factors,
        max_depth=3,
        include_cyclic=True,
        metadata={
            "title": "Xiao-to-Hamada depth-3 lower-bound closure",
            "declared_metric": (
                "unit-cost adjacent forward/inverse Hurwitz moves and every "
                "nonzero cyclic rotation"
            ),
            "geometric_assumptions": list(XIAO.assumption_ids),
        },
    )
    verify_frontier_closure_certificate(frontier_certificate)
    geodesic_data = {
        "schema": "huang-hurwitz/all-shortest-paths/v1",
        "title": "All Xiao-to-Hamada depth-4 geodesics",
        "initial": "Xiao",
        "goal": "Hamada",
        "geometric_assumptions": list(XIAO.assumption_ids),
        "result": full_result.as_dict(),
    }
    artifacts = {
        ROOT / "search" / "results.json": certificate_json(data),
        ROOT / "search" / "xiao_to_hamada_geodesics.json": certificate_json(
            geodesic_data
        ),
        ROOT / "reports" / "search.md": render_search_markdown(data),
        ROOT / "certificates" / "search_xiao_depth3_frontier.json": certificate_json(
            frontier_certificate
        ),
        ROOT / "certificates" / "search_xiao_segment.json": certificate_json(
            segment_certificate
        ),
        ROOT / "reports" / "search_xiao_segment.md": render_markdown(
            segment_certificate, MODEL
        ),
        ROOT / "certificates" / "search_xiao_to_hamada.json": certificate_json(
            full_certificate
        ),
        ROOT / "reports" / "search_xiao_to_hamada.md": render_markdown(
            full_certificate, MODEL
        ),
    }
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
        f"{len(artifacts)} bounded-search artifacts",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
