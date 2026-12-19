#!/usr/bin/env python3
"""Generate or byte-check Huang factorization/equivalence artifacts."""

from __future__ import annotations

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.huang import (
    MODEL,
    equivalence_artifacts,
    factorization_data,
    monodromy_checks,
)


ROOT = Path(__file__).resolve().parents[1]


def _json(data) -> str:
    return certificate_json(data)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    artifacts: dict[Path, str] = {
        ROOT / "data" / "factorizations.json": _json(factorization_data()),
        ROOT / "certificates" / "monodromy_checks.json": _json(monodromy_checks()),
    }
    for stem, (certificate, markdown, latex) in equivalence_artifacts().items():
        replay_certificate(certificate, MODEL)
        artifacts[ROOT / "certificates" / f"{stem}.json"] = _json(certificate)
        artifacts[ROOT / "reports" / f"{stem}.md"] = markdown
        artifacts[ROOT / "reports" / f"{stem}.tex"] = latex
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
        f"{len(artifacts)} Huang factorization artifacts",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

