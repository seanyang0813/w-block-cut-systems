#!/usr/bin/env python3
"""Generate/check a complete finite-image audit, not a Hurwitz certificate."""
import argparse
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_finite_three import audit

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--check",action="store_true");args=p.parse_args()
    path=Path(__file__).resolve().parents[1]/"search/matsumoto_finite_three.json"
    text=certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text()!=text:raise SystemExit("stale finite degree-three audit")
    else:path.write_text(text)
    print("checked finite degree-three audit" if args.check else "generated finite degree-three audit")
