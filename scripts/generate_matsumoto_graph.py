#!/usr/bin/env python3
"""Generate/check the closed subgroup normal-form calibration table."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_graph_audit import graph_audit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search/matsumoto_graph_calibration.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = graph_audit()
    text = certificate_json(data).rstrip()+"\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text() != text:
            raise SystemExit("graph calibration missing or stale")
    else:
        OUTPUT.write_text(text,encoding="utf-8")
    print(f"{'checked' if args.check else 'generated'} {len(data['rows'])} words, {data['distinct_normal_forms']} states, {len(data['involutions'])} involution controls")


if __name__ == "__main__":
    main()
