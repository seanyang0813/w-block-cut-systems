#!/usr/bin/env python3
"""Generate/check prescribed-transport parity and actual even-lift data."""
import argparse
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_integral_transport import audit

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1]/"search/matsumoto_integral_transport.json"
    text = certificate_json(audit()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale: search/matsumoto_integral_transport.json")
    else:
        path.write_text(text)
    print("checked integral transport audit" if args.check else "generated integral transport audit")
