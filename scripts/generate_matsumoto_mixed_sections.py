#!/usr/bin/env python3
"""Generate/check exact mixed section graph and Smith-obstruction data."""
import argparse
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_mixed_sections import audit

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args=parser.parse_args()
    path=Path(__file__).resolve().parents[1]/"search/matsumoto_mixed_sections.json"
    text=certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text()!=text:
            raise SystemExit("stale: search/matsumoto_mixed_sections.json")
    else:
        path.write_text(text)
    print("checked mixed section graph audit" if args.check else "generated mixed section graph audit")
