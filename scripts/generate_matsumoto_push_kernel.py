#!/usr/bin/env python3
"""Generate/check actual four-push lower presentation and cubic kernel."""
import argparse
from pathlib import Path
from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_push_kernel import build

ROOT = Path(__file__).resolve().parents[1]
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / "search/matsumoto_push_kernel.json"
    text = certificate_json(build()).rstrip()+"\n"
    if args.check:
        if not path.is_file() or path.read_text() != text:
            raise SystemExit("stale push kernel artifact")
    else:
        path.write_text(text)
    print("checked complete push kernel" if args.check else "generated complete push kernel")
