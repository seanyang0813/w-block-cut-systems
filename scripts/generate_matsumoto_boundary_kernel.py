#!/usr/bin/env python3
"""Generate/check the scoped Matsumoto boundary-kernel obstruction."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_boundary_kernel import audit


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_boundary_kernel.json"
    text = certificate_json(audit()).rstrip() + "\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale: search/matsumoto_boundary_kernel.json")
    else:
        path.write_text(text)
    print("checked boundary-kernel obstruction" if args.check else "generated boundary-kernel obstruction")


if __name__ == "__main__":
    main()
