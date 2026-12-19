"""Produce small algebraic witnesses for the relative TOP surgery gate.

Neither the external K/L-theory theorems nor geometric surgery are
formally or computationally proved by this witness.
"""
from __future__ import annotations

from itertools import product
import json
import sympy as S

import matsumoto_mod3_cover as source


def contraction(degree):
    nonzero = [g for g in source.G if g != (0, 0)]
    before, after = list(product(nonzero, repeat=degree)), list(product(nonzero, repeat=degree+1))
    index = {x: i for i, x in enumerate(before)}
    width = (len(before)+3)//4
    return [format(1 << index[bar[1:]], f'0{width}x') for bar in after]


def build():
    assert list(source.G) == list(product(range(3), repeat=2))
    points = [(1, 0), (0, 1), (1, 1), (1, 2)]
    evaluation = S.Matrix([[x**3 % 3, x*x*y % 3, x*y*y % 3, y**3 % 3] for x, y in points])
    inverse = evaluation.inv()
    assert evaluation.det() == -1 and all(x.q == 1 for x in inverse)
    return {'schema': 'matsumoto-relative-surgery-algebra/v1',
            'native_group': [list(g) for g in source.G], 'coefficient_modulus': 2,
            'encoding': 'fixed-width hex rows, column j is bit j',
            's1_rows': contraction(1), 's2_rows': contraction(2),
            'projective_points': [list(p) for p in points],
            'cubic_evaluation_mod3': evaluation.tolist(),
            'cubic_evaluation_integer_inverse': inverse.tolist(),
            'claim_status': 'exact_external algebra only; K/L-theory and TOP realization use cited ordinary theorems',
            'scope': 'not a geometric surgery certificate, homeomorphism algorithm, or Lean theorem'}


if __name__ == '__main__':
    # Convert SymPy integers without accepting floats as input data.
    print(json.dumps(build(), default=int, sort_keys=True, indent=2))
