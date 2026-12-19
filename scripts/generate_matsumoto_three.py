#!/usr/bin/env python3
"""Generate/check compact census, cores, raw identities and full replay logs."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json,replay_certificate
from huang_hurwitz.matsumoto_three import (
    MODEL,POSITIVE_EXAMPLES,classification_audit,core_audit,source_audit,normalization_certificate,
)

ROOT=Path(__file__).resolve().parents[1]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--audit-only',action='store_true')
    args=parser.parse_args()
    outputs={ROOT/'search/matsumoto_three_classes.json':classification_audit(),
             ROOT/'search/matsumoto_three_cores.json':core_audit(),
             ROOT/'search/matsumoto_three_sources.json':source_audit()}
    for name,w in (() if args.audit_only else POSITIVE_EXAMPLES.items()):
        data=normalization_certificate(w)
        replay_certificate(data,MODEL)
        outputs[ROOT/f'certificates/matsumoto_three_{name}.json']=data
    for path,data in outputs.items():
        expected=certificate_json(data).rstrip()+'\n'
        if args.check:
            if not path.is_file() or path.read_text()!=expected:
                raise SystemExit(f'stale: {path.relative_to(ROOT)}')
        else:
            path.write_text(expected,encoding='utf-8')
    print(f"{'checked' if args.check else 'generated'} {len(outputs)} three-generator artifacts")


if __name__=='__main__':
    main()
