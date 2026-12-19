#!/usr/bin/env python3
"""Generate/check the small source-generation replay, not a Hurwitz log."""
import argparse
import json
from pathlib import Path
from huang_hurwitz.matsumoto_full_monodromy import generation_audit

ROOT=Path(__file__).resolve().parents[1]
TARGET=ROOT/'search/matsumoto_full_monodromy.json'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    mode=parser.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true');mode.add_argument('--check',action='store_true')
    args=parser.parse_args()
    value=json.dumps(generation_audit(),indent=2,sort_keys=True,allow_nan=False)+'\n'
    if args.write:TARGET.write_text(value)
    if TARGET.read_text()!=value:raise SystemExit('full-monodromy generation replay is stale')
    print('PASS full raw B6 source generation: central products and five generators')


if __name__=='__main__':main()
