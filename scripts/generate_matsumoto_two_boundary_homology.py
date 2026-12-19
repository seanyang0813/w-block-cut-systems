#!/usr/bin/env python3
"""Generate/check exact two-section boundary-homology obstruction data."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_two_boundary_homology import audit


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1]/"search/matsumoto_two_boundary_homology.json"
    value = certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != value:
            raise SystemExit("stale: search/matsumoto_two_boundary_homology.json")
    else:
        path.write_text(value)
    print("checked two-section boundary-homology audit" if args.check else "generated two-section boundary-homology audit")
