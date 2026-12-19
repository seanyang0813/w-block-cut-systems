"""Replay section-adjoint embeddings without importing the new producer.

No new adjoint/quotient solve, inverse, Smith computation or isometry search.
The earlier exact source constructor is shared and internally uses its
already-audited unit-minor basis construction; it is not solver-free source
geometry. Geometry, discriminant-complement theory and realization remain
ordinary mathematics, not outputs of this finite checker.
"""
from __future__ import annotations

from copy import deepcopy
from itertools import product
import json
from pathlib import Path

import sympy as S

import matsumoto_covered_fiber_pairing as p
import matsumoto_integer_cycle_coordinates as z


GROUP = tuple(product(range(3), repeat=2))
GRAM = -2*(S.eye(8)+S.ones(8))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decode(value, rows, cols):
    require(isinstance(value, dict) and type(value.get('rows')) is int and
            type(value.get('cols')) is int and value['rows'] == rows and
            value['cols'] == cols, 'wrong sparse dimensions')
    entries = value.get('entries')
    require(isinstance(entries, list), 'invalid sparse entries')
    result, previous = S.zeros(rows, cols), (-1, -1)
    for entry in entries:
        require(isinstance(entry, list) and len(entry) == 3 and
                all(type(v) is int for v in entry), 'invalid sparse integer')
        i, j, v = entry
        require(0 <= i < rows and 0 <= j < cols and 0 < abs(v) < 2**53 and
                (i, j) > previous, 'invalid or unordered sparse coordinate')
        result[i, j] = v
        previous = i, j
    return result


def encode(matrix):
    return {'rows': matrix.rows, 'cols': matrix.cols,
            'entries': [[i, j, int(matrix[i, j])] for i in range(matrix.rows)
                        for j in range(matrix.cols) if matrix[i, j]]}


def augmentation_action(g):
    result = S.zeros(8)
    for j, h in enumerate(GROUP[1:]):
        gh = ((g[0]+h[0]) % 3, (g[1]+h[1]) % 3)
        if gh != (0, 0):
            result[GROUP.index(gh)-1, j] += 1
        if g != (0, 0):
            result[GROUP.index(g)-1, j] -= 1
    return result


def replay(witness, modules):
    require(witness.get('schema') == 'matsumoto-section-augmentation-lattice/v1', 'unknown lattice schema')
    labels = witness.get('group_labels')
    require(isinstance(labels, list) and all(isinstance(g, list) and
            all(type(v) is int for v in g) for g in labels) and
            labels == [list(g) for g in GROUP], 'native group labels changed')
    require(isinstance(witness.get('cases'), list) and len(witness['cases']) == 2, 'wrong case count')
    results = []
    for expected, case, module in zip((0, -3), witness['cases'], modules):
        require(type(case.get('parameter')) is int and case['parameter'] == expected, 'wrong actual parameter')
        b = S.Matrix(module['form'].tolist())
        j = S.Matrix(module['boundary'].tolist())
        mu = S.Matrix(module['basis'][144:, :].tolist())
        left = decode(case['native_radical_left_inverse'], 21, 125)
        w = decode(case['adjoint_lifts'], 125, 8)
        require(left*j == S.eye(21) and b*j == S.zeros(125, 21), 'native primitive radical equation failed')
        expected_mu_j = S.zeros(9, 21)
        expected_mu_j[:, 0] = -S.ones(9, 1)
        require(mu*j == expected_mu_j, 'fiber/sweep section marking changed')
        difference = mu[1:, :]-S.ones(8, 1)*mu[:1, :]
        require(b*w == difference.T, 'actual section-adjoint equation failed')
        require(w.T*b*w == GRAM, 'not the actual negative twice A8 Gram matrix')
        y = S.eye(125)[:, 117:125]
        require(difference*y == S.eye(8) and w.T*b*y == S.eye(8), 'primitive embedding witness failed')
        for g, operator in zip(GROUP, module['ops']):
            op = S.Matrix(operator.tolist())
            delta = op*w-w*augmentation_action(g)
            require(j*left*delta == delta, 'adjoint labels fail the augmentation action modulo native radical')
        # An actual nontrivial fiber shear preserves the whole quotient but
        # NOT mu. Its exact inverse and repair follow from eta(f)=0.
        fixed = sum((S.Matrix(op[:, 0]) for op in module['ops']), S.zeros(125, 1))
        eta, fiber = fixed.T*b, j[:, 0]
        require(any(eta) and eta*j == S.zeros(1, 21) and (eta*fiber)[0] == 0,
                'nontrivial square-zero fiber shear control failed')
        require(mu*fiber == -S.ones(9, 1), 'fiber correction has wrong sign or coefficient')
        for operator in module['ops']:
            op = S.Matrix(operator.tolist())
            require(eta*op == eta and op*fiber == fiber, 'fiber shear is not native equivariant')
        results.append({'parameter': expected, 'primitive_embedding': '-2 A8',
                        'adjoint_columns': 8, 'native_deck_actions_checked': 9,
                        'maximum_lift_coefficient': int(max(abs(v) for v in w)),
                        'fiber_shear_counterexample_to_automatic_mu_preservation': True})
    smith = witness['gram_smith']
    left, right = decode(smith['left'], 8, 8), decode(smith['right'], 8, 8)
    diagonal = smith['diagonal']
    require(isinstance(diagonal, list) and len(diagonal) == 8 and
            all(type(v) is int for v in diagonal) and
            [abs(v) for v in diagonal] == [2]*7+[18], 'wrong marked-lattice discriminant factors')
    require(abs(left.det()) == abs(right.det()) == 1 and
            left*GRAM*right == S.diag(*diagonal), 'integer Gram diagonalization failed')
    return {'cases': results, 'lattice_determinant': int(GRAM.det()),
            'discriminant_group': '(C2)^7 + C18',
            'paired_section_comparison_constructed': False,
            'relative_k_or_geometric_realization_checked': False}


def main():
    base = Path(__file__).parent
    witness = json.loads((base/'matsumoto_section_lattice_witness.json').read_text())
    surface = p.covered_fiber()
    modules = [z.source(s, surface) for s in (0, -3)]
    result = replay(witness, modules)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['group_labels'][1] = [1, 0]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['parameter'] = False; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['adjoint_lifts']['entries'][0][2] = 0.5; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['adjoint_lifts']['entries'].reverse(); bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['native_radical_left_inverse']['entries'] = []; bad_cases.append(bad)
    bad = deepcopy(witness); bad['gram_smith']['diagonal'][-1] = 9; bad_cases.append(bad)
    bad = deepcopy(witness)
    w = decode(bad['cases'][0]['adjoint_lifts'], 125, 8)
    w[:, 0], w[:, 1] = w[:, 1], w[:, 0]
    require(w.T*S.Matrix(modules[0]['form'].tolist())*w == GRAM,
            'wrong-label control must retain the abstract Gram matrix')
    bad['cases'][0]['adjoint_lifts'] = encode(w)
    bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad, modules)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid section-adjoint witness accepted')
    # A different lift of the SAME quotient embedding must be accepted.
    alternative = deepcopy(witness)
    w = decode(alternative['cases'][0]['adjoint_lifts'], 125, 8)
    w[:, 0] += S.Matrix(modules[0]['boundary'][:, 0])
    alternative['cases'][0]['adjoint_lifts'] = encode(w)
    replay(alternative, modules)
    print(json.dumps({'schema': 'matsumoto-section-augmentation-replay/v1',
                      'result': result, 'negative_controls_passed': len(bad_cases),
                      'valid_radical_shift_of_lift_accepted': True,
                      'new_producer_or_adjoint_inverse_Smith_solver_imported': False,
                      'shared_earlier_exact_source_constructor': True}, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
