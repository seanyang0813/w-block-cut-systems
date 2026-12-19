#!/usr/bin/env python3
"""Generate/check the realized first-pair class-two subgroup conjugacy."""
import argparse
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_class_two_collision import audit

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--check",action="store_true")
    args=parser.parse_args();path=Path(__file__).resolve().parents[1]/"search/matsumoto_class_two_collision.json"
    text=certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text()!=text:raise SystemExit("stale: class-two collision artifact")
    else:path.write_text(text)
    print("checked class-two collision audit" if args.check else "generated class-two collision audit")
