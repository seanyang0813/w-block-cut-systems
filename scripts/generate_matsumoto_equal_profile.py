#!/usr/bin/env python3
"""Generate/check the exact finite audit of the equal-nonzero-profile pair."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_equal_profile import equal_profile_audit

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search/matsumoto_equal_profile.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = certificate_json(equal_profile_audit()).rstrip()+"\n"
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text() != text:
            raise SystemExit("equal-profile audit missing or stale")
    else:
        OUTPUT.write_text(text, encoding="utf-8")
    print("checked equal-profile audit" if args.check else "generated equal-profile audit")


if __name__ == "__main__":
    main()
