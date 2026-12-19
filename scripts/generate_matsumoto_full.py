#!/usr/bin/env python3
"""Generate/check finite full-S census, local gates and capping controls."""

import argparse
from pathlib import Path

from huang_hurwitz.certificate import certificate_json
from huang_hurwitz.matsumoto_full import census,gate_audit,geometry_audit

ROOT=Path(__file__).resolve().parents[1]


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    for name,data in [('classes',census()),('gates',gate_audit()),('geometry',geometry_audit())]:
        path=ROOT/f'search/matsumoto_full_{name}.json'
        value=certificate_json(data).rstrip()+'\n'
        if args.check:
            if not path.is_file() or path.read_text()!=value:
                raise SystemExit(f'stale: {path.relative_to(ROOT)}')
        else:
            path.write_text(value,encoding='utf-8')
    print('checked 3 full-S artifacts' if args.check else 'generated 3 full-S artifacts')


if __name__=='__main__':
    main()
