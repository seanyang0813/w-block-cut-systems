"""Propose integral unit minors; the separate replayer checks all conclusions.

Finite-field pivots propose minors only. Integer inverses are supplied in
the witness and directly replayed. No Smith normal form is computed.
"""
from __future__ import annotations

import json

import sympy as S

import matsumoto_mod3_cover as cover
import matsumoto_cellular_head_replay as replay


def minor(matrix, rank):
    rows, columns = cover.rref(matrix.T)[1], cover.rref(matrix)[1]
    if len(rows) != rank or len(columns) != rank:
        raise ValueError('unexpected proposal rank')
    selected = S.Matrix(matrix.tolist()).extract(rows, columns)
    inverse = selected.inv()
    if any(x.q != 1 for x in inverse):
        raise ValueError('proposed minor is not an integer unit')
    return {'rows': rows, 'columns': columns,
            'inverse': [[int(x) for x in row] for row in inverse.tolist()]}


def main():
    native = replay.prepare()
    cases = [{'parameter': parameter, 'source_sha256': replay.binding(d1, d2),
              'd1_minor': minor(d1, 8), 'd2_minor': minor(d2, 28)}
             for parameter, (d1, d2) in zip((0, -3), native)]
    witness = {'schema': 'matsumoto-integral-cellular-head/v1', 'cases': cases}
    replay.replay(witness, native)
    print(json.dumps(witness, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
