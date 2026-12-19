#!/usr/bin/env python3
"""Generate/check the positive capping-kernel generation certificate."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_capping_stabilizer import audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1]/"certificates/matsumoto_capping_kernel_generation.json"
    value = certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != value:
            raise SystemExit("stale: certificates/matsumoto_capping_kernel_generation.json")
    else:
        path.write_text(value)
    print("checked capping-kernel generation" if args.check else "generated capping-kernel generation")


if __name__ == "__main__":
    main()
