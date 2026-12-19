#!/usr/bin/env python3
"""Generate/check actual-origin integral cubic witnesses, not Hurwitz moves."""
import argparse
import logging
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_integral_three import audit

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--check",action="store_true");parser.add_argument("--verbose",action="store_true");args=parser.parse_args()
    if args.verbose:logging.basicConfig(level=logging.INFO,format="%(asctime)s %(message)s")
    path=Path(__file__).resolve().parents[1]/"search/matsumoto_integral_three.json"
    text=certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text()!=text:raise SystemExit("stale integral cubic audit")
    else:path.write_text(text)
    print("checked integral cubic audit" if args.check else "generated integral cubic audit")
