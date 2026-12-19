#!/usr/bin/env python3
"""Generate/check the finite peripheral and pointed word/action audit."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_peripheral import audit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1]/"search/matsumoto_peripheral.json"
    data = certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != data:
            raise SystemExit("stale: search/matsumoto_peripheral.json")
    else:
        path.write_text(data)
    print("checked peripheral/pointed audit" if args.check else "generated peripheral/pointed audit")


if __name__ == "__main__":
    main()
