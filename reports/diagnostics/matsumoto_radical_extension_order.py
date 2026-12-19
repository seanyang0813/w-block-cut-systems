"""Produce small dual witnesses that three times the radical extension is nonzero.

Only coefficient-nine algebra is computed. The ordinary norm argument in the
precision report supplies the upper bound nine for the integral-adic extension.
"""
from __future__ import annotations

import json

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_mod9_paired_lift as l
import matsumoto_mod9_radical_repair as repair


def witness(s, surface):
    module = l.data9(s, surface)
    marked = repair.boundary_split(module)
    indices = c.rref(module['form'])[1]
    assert len(indices) == 104
    section = np.eye(125, dtype=np.int64)[:, indices]
    change = np.hstack((module['boundary'], section))
    inverse = l.inverse9(change)
    actions = [inverse @ op @ change % 9 for op in module['ops']]
    functionals = l.inverse9(marked['change'])[18:]
    assert functionals.shape == (3, 21)
    for action in actions:
        assert not np.any(action[21:, :21])
        assert np.array_equal(functionals @ action[:21, :21] % 9, functionals)
    generators = [actions[c.G.index(g)] for g in ((1, 0), (0, 1))]
    coefficients = np.vstack([(g[21:, 21:] - np.eye(104, dtype=np.int64)).T
                              for g in generators]) % 9
    rhs = 3 * np.vstack([(functionals @ g[:21, 21:]).T for g in generators]) % 9
    rows, columns = c.rref(coefficients.T)[1], c.rref(coefficients)[1]
    assert len(rows) == len(columns) == 90
    rest = [i for i in range(208) if i not in rows]
    free = [i for i in range(104) if i not in columns]
    multiplier = coefficients[np.ix_(rest, columns)] @ l.inverse9(
        coefficients[np.ix_(rows, columns)]) % 9
    schur = (coefficients[np.ix_(rest, free)]
             - multiplier @ coefficients[np.ix_(rows, free)]) % 9
    right = (rhs[rest] - multiplier @ rhs[rows]) % 9
    assert not np.any(schur % 3) and not np.any(right % 3)
    duals, _ = c.kernel((schur // 3).T)
    tests = duals.T @ (right // 3) % 3
    choices = np.argwhere(tests)
    assert len(choices)
    index, component = map(int, choices[0])
    small = duals[:, index] * pow(int(tests[index, component]), -1, 3) % 3
    projection = np.zeros((len(rest), 208), dtype=np.int64)
    projection[np.arange(len(rest)), rest] = 1
    projection[:, rows] = -multiplier % 9
    dual = small @ projection % 9
    assert not np.any(dual @ coefficients % 9)
    assert int(dual @ rhs[:, component] % 9) == 3
    return {'parameter': s, 'quotient_section_indices': list(map(int, indices)),
            'invariant_radical_functional': ''.join(str(int(x)) for x in functionals[component]),
            'dual_coefficients': ''.join(str(int(x)) for x in dual),
            'extension_multiple': 3, 'dual_rhs': 3}


def main():
    surface = a.covered_fiber()
    print(json.dumps({'schema': 'matsumoto-radical-extension-order-witness/v1',
                      'modulus': 9, 'witnesses': [witness(s, surface) for s in (0, -3)],
                      'scope': 'nonzero three-times native radical extension, not isometry obstruction'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
