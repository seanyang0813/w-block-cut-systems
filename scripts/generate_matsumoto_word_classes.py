#!/usr/bin/env python3
"""Generate/check the census and three complete raw-braid normalization logs."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json,replay_certificate
from huang_hurwitz.matsumoto_word_classes import (
    BRAID, POSITIVE_EXAMPLES, classification_table, normalization_certificate,
)
from huang_hurwitz.matsumoto_word_normalizer import normalizer_audit

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true")
    parser.add_argument("--audit-only",action="store_true",help="skip the three already separate full normalization certificates")
    args = parser.parse_args()
    outputs = {ROOT/"search/matsumoto_word_classes.json": classification_table(),
               ROOT/"search/matsumoto_word_normalizer.json": normalizer_audit(ROOT)}
    for name,word in (() if args.audit_only else POSITIVE_EXAMPLES.items()):
        data = normalization_certificate(word)
        replay_certificate(data,BRAID)
        outputs[ROOT/f"certificates/matsumoto_word_{name}.json"] = data
    for path,data in outputs.items():
        expected = certificate_json(data).rstrip()+"\n"
        if args.check:
            if not path.is_file() or path.read_text() != expected:
                raise SystemExit(f"stale: {path.relative_to(ROOT)}")
        else:
            path.write_text(expected,encoding="utf-8")
    print(f"{'checked' if args.check else 'generated'} {len(outputs)} word-classification artifacts")


if __name__ == "__main__":
    main()
