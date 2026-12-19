#!/usr/bin/env python3
"""Generate or byte-check the Section 5 certificate and readable reports."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.section5 import (
    generate_section5_certificate,
    render_section5_latex,
    render_section5_markdown,
    section5_json,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = {
    ROOT / "certificates" / "section5.json": section5_json,
    ROOT / "reports" / "section5.md": render_section5_markdown,
    ROOT / "reports" / "section5.tex": render_section5_latex,
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if committed artifacts differ from deterministic regeneration",
    )
    args = parser.parse_args()
    certificate = generate_section5_certificate()
    stale: list[Path] = []
    for path, renderer in OUTPUTS.items():
        expected = renderer(certificate)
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
        f"{len(certificate['steps'])} Section 5 equality steps",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

