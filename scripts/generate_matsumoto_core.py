#!/usr/bin/env python3
"""Generate/check finite core graphs for the all-word subgroup type theorem."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_core import core_audit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search/matsumoto_core_types.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    data = core_audit()
    text = certificate_json(data).rstrip()+"\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text() != text:
            raise SystemExit("core graph audit missing or stale")
    else:
        OUTPUT.write_text(text,encoding="utf-8")
    print(f"{'checked' if args.check else 'generated'} {len(data['rows'])} reduced words: {data['counts']}")


if __name__ == "__main__":
    main()
