#!/usr/bin/env python3
"""Generate/check the fresh audit and four full absorption replay logs."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json, replay_certificate
from huang_hurwitz.matsumoto_followup import (
    MODEL, absorption_certificate, followup_audit,
)

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    outputs = {ROOT / "search/matsumoto_followup.json": followup_audit()}
    for n in (-2, -1, 1, 2):
        data = absorption_certificate(n)
        replay_certificate(data, MODEL)
        name = f"matsumoto_absorption_{'minus' if n < 0 else 'plus'}{abs(n)}.json"
        outputs[ROOT / "certificates" / name] = data
    for path, data in outputs.items():
        expected = certificate_json(data).rstrip() + "\n"
        if args.check:
            if not path.is_file() or path.read_text() != expected:
                raise SystemExit(f"stale: {path.relative_to(ROOT)}")
        else:
            path.write_text(expected, encoding="utf-8")
    print(f"{'checked' if args.check else 'generated'} {len(outputs)} follow-up artifacts")


if __name__ == "__main__":
    main()
