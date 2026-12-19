#!/usr/bin/env python3
"""Check the small source generation witness, not a Hurwitz log."""
import json
from pathlib import Path

from huang_hurwitz.matsumoto_middle_absorber import generation_audit

TARGET = Path(__file__).resolve().parents[1] / 'search/matsumoto_middle_absorber.json'


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    parser.parse_args()
    expected = json.dumps(generation_audit(), indent=2, sort_keys=True, allow_nan=False) + '\n'
    if TARGET.read_text() != expected:
        raise SystemExit('middle-absorber generation witness is stale')
    print('PASS proper raw B6 complement contains standard middle B4')


if __name__ == '__main__':
    main()
