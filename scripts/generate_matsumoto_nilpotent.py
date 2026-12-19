#!/usr/bin/env python3
"""Generate/check deterministic finite data for the Magnus-Torelli tower."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_nilpotent import nilpotent_audit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search/matsumoto_nilpotent.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = certificate_json(nilpotent_audit()).rstrip()+"\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text() != text:
            raise SystemExit("nilpotent audit is missing or stale")
    else:
        OUTPUT.write_text(text, encoding="utf-8")
    print("checked nilpotent audit" if args.check else "generated nilpotent audit")


if __name__ == "__main__":
    main()
