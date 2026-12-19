"""Produce exact presentation/cocore-projection controls, not geometric proofs.

JSON is printed to stdout; the independent replay imports none of this file.
The existing source model is a disclosed dependency, not a new curve encoding.
"""
from __future__ import annotations

import json

import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as p
import matsumoto_integer_cycle_coordinates as z


def eliminate(state, generator, image, label, conjugator):
    replacement = tuple((i,) if i != generator else image for i in range(1, 5))
    result = {key: list(c.substitute(word, replacement))
              for key, word in state.items() if key != label}
    return result, {'operation': 'eliminate-generator/v1', 'generator': generator,
                    'image': list(image), 'relator': label,
                    'conjugator': list(conjugator), 'input': state, 'output': result}


def main():
    state = {name: list(word) for name, word in zip(('B0', 'B1', 'B2', 'c'), p.SOURCE)}
    state, first = eliminate(state, 1, (), 'B0', ())
    state, second = eliminate(state, 3, (4, 2, 2), 'B1', (-2, -4))
    surface = p.covered_fiber()
    pieces = []
    weights = ((0, 0), (1, 0), (2, 1), (0, 1))
    for parameter in (0, -3):
        data = z.source(parameter, surface)
        assert data['basis'][144:, :116].tolist() == [[0]*116 for _ in range(9)]
        assert data['basis'][144:, 116:].tolist() == S.eye(9).tolist()
        words = p.words(parameter)
        _, boundary = c.boundaries(words, p.RHO_F)
        rows = c.rref(boundary.T)[1]
        columns = [i for i in range(153) if i not in data['free']]
        assert len(rows) == len(columns) == 28 and max(columns) < 144
        assert abs(S.Matrix(boundary[rows, :][:, columns].tolist()).det()) == 1
        cycle = data['basis'][:, 116]
        assert cycle[144:].tolist() == [1] + [0]*8
        h = p.ALPHA + (c.inverse(p.G_WORD)*(-parameter) if parameter < 0
                       else p.G_WORD*parameter) + p.THETA + p.Q_WORD
        extra = [[sum((1 if t > 0 else -1)*weights[abs(t)-1][j] for t in word)
                  for word in words[:4]] for j in range(2)]
        pieces.append({'parameter': parameter, 'conjugator': list(h),
                       'additional_abelian_relations': extra,
                       'unit_minor_rows': rows, 'unit_minor_columns': columns,
                       'cocore_projection_lift': [[i, int(v)] for i, v in enumerate(cycle) if v]})
    peripheral = 2*S.eye(10)
    peripheral[9, 9] = 0
    for i in range(9):
        peripheral[i, 9] = peripheral[9, i] = 1
    diagonal, left, right = p.smith(peripheral)
    print(json.dumps({'schema': 'matsumoto-section-exterior-algebra/v1',
                      'source_relators': [list(w) for w in p.SOURCE],
                      'surface_relator': list(c.RELATOR),
                      'eliminations': [first, second],
                      'boundary_after_elimination': [-2, 4, 2, 2, -4, -2],
                      'boundary_conjugate_commutator_factors': [[], [2]],
                      'pieces': pieces,
                      'peripheral_abelian_presentation': {
                          'bindings': 9, 'boundary_twist_exponent': 2,
                          'relation_matrix': [list(map(int, row)) for row in peripheral.tolist()],
                          'left_unimodular': [list(map(int, row)) for row in left.tolist()],
                          'right_unimodular': [list(map(int, row)) for row in right.tolist()],
                          'diagonal': [int(diagonal[i, i]) for i in range(10)]},
                      'scope': 'exact free-group, quotient-lattice and cellular controls; no geometric disk equivalence'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
