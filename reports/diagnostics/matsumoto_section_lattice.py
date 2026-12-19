"""Produce the actual section-adjoint augmentation embeddings.

The adjoint solve proposes a certificate, not an isometry between the pieces.
JSON goes to stdout. Shared source construction remains a disclosed input.
"""
from __future__ import annotations

import json
import sys

import sympy as S

import matsumoto_covered_fiber_pairing as p
import matsumoto_integer_cycle_coordinates as z


def sparse(matrix):
    assert all(x.q == 1 and abs(x) < 2**53 for x in matrix)
    return {'rows': matrix.rows, 'cols': matrix.cols,
            'entries': [[i, j, int(matrix[i, j])] for i in range(matrix.rows)
                        for j in range(matrix.cols) if matrix[i, j]]}


def main():
    surface = p.covered_fiber()
    cases = []
    for parameter in (0, -3):
        source = z.source(parameter, surface)
        boundary = S.Matrix(source['boundary'].tolist())
        form = S.Matrix(source['form'].tolist())
        mu = S.Matrix(source['basis'][144:, :].tolist())
        chart = list(boundary.T.rref()[1])
        inverse = boundary[chart, :].inv()
        assert abs(boundary[chart, :].det()) == 1
        left = S.zeros(21, 125)
        for j, column in enumerate(chart):
            left[:, column] = inverse[:, j]
        complement = [i for i in range(125) if i not in chart]
        difference = mu[1:, :]-S.ones(8, 1)*mu[:1, :]
        quotient = form[complement, complement]
        solved = quotient.inv(method='DM')*difference[:, complement].T
        lifts = S.zeros(125, 8)
        for i, row in enumerate(complement):
            lifts[row, :] = solved[i, :]
        assert form*lifts == difference.T
        assert lifts.T*form*lifts == -2*(S.eye(8)+S.ones(8))
        cases.append({'parameter': parameter, 'adjoint_lifts': sparse(lifts),
                      'native_radical_left_inverse': sparse(left)})
    gram = -2*(S.eye(8)+S.ones(8))
    diagonal, left, right = p.smith(gram)
    print(json.dumps({'schema': 'matsumoto-section-augmentation-lattice/v1',
                      'group_labels': [list(g) for g in p.c.G], 'cases': cases,
                      'gram_smith': {'left': sparse(left), 'right': sparse(right),
                                     'diagonal': [int(diagonal[i, i]) for i in range(8)]},
                      'scope': 'individual primitive marked embeddings and algebraic repair; no comparison or disk equivalence'},
                     sort_keys=True, indent=None if '--compact' in sys.argv else 2,
                     separators=(',', ':') if '--compact' in sys.argv else None))


if __name__ == '__main__':
    main()
