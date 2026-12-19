"""Construct an integral free-plus-trivial frame for the native boundary.

Discovery uses small Smith transformations. Separate replay checks only
integer inverses and actual native deck actions, without these solvers.
"""
from __future__ import annotations

import json
import sys

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal


def build():
    surface = a.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    actions = [normal.boundary_operators(m) for m in modules]
    if any(not np.array_equal(x, y) for x, y in zip(*actions)):
        raise ValueError('the native boundary actions differ')
    ops = actions[0]
    indices = c.rref(sum(ops))[1]
    if len(indices) != 2:
        raise ValueError('wrong free boundary norm rank')
    free = S.Matrix(np.column_stack([op[:, j] for j in indices for op in ops]).tolist())
    diagonal, left, right = a.smith(free)
    if [abs(diagonal[i, i]) for i in range(18)] != [1]*18:
        raise ValueError('free boundary orbit lattice is not primitive')
    equations = S.Matrix(np.vstack([op-np.eye(21, dtype=np.int64) for op in ops]).tolist())
    d, _, r = a.smith(equations)
    rank = sum(bool(d[i, i]) for i in range(21))
    fixed = r[:, rank:]
    if fixed.cols != 5:
        raise ValueError('wrong integral fixed rank')
    quotient = left[18:, :]*fixed
    d, l, r = a.smith(quotient)
    if [abs(d[i, i]) for i in range(3)] != [1]*3:
        raise ValueError('fixed classes do not integrally complete the free orbits')
    # l*quotient*r = (I3,0), with signed diagonal allowed.
    inverse_diagonal = S.diag(*(1/d[i, i] for i in range(3)))
    lift = r[:, :3]*inverse_diagonal*l
    if quotient*lift != S.eye(3):
        raise ValueError('small fixed-quotient right inverse failed')
    frame = free.row_join(fixed*lift)
    inverse = frame.inv()
    if abs(frame.det()) != 1 or any(x.q != 1 for x in inverse):
        raise ValueError('boundary frame is not integral unimodular')
    for g, op in zip(c.G, ops):
        target = S.diag(S.Matrix(c.deck(np.eye(18, dtype=np.int64), 2, g).tolist()), S.eye(3))
        if S.Matrix(op.tolist())*frame != frame*target:
            raise ValueError('integral free-plus-trivial deck equation failed')
    return {'schema': 'matsumoto-native-boundary-integral-split/v1',
            'parameters': [0, -3], 'boundary_rank': 21, 'free_group_ring_rank': 2,
            'trivial_integral_rank': 3, 'free_generator_indices': indices,
            'frame': [[int(x) for x in row] for row in frame.tolist()],
            'inverse': [[int(x) for x in row] for row in inverse.tolist()],
            'claim_status': 'exact_external integer frame; independent replay required',
            'scope': 'native boundary module only, not geometric relative equivalence'}


def main():
    witness = build()
    if '--summary' in sys.argv:
        witness = {k: witness[k] for k in ('schema', 'parameters', 'boundary_rank', 'free_group_ring_rank',
                                          'trivial_integral_rank', 'free_generator_indices', 'scope')}
    print(json.dumps(witness, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
