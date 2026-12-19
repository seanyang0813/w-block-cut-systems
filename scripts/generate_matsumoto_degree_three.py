#!/usr/bin/env python3
"""Generate/check integral degree-three diagnostics; not a Hurwitz log."""
import argparse
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_degree_three import audit

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1]/"search/matsumoto_degree_three.json"
    text = certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale: degree-three diagnostic")
    else:
        path.write_text(text)
    print("checked degree-three diagnostic" if args.check else "generated degree-three diagnostic")
