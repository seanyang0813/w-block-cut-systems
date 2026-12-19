"""Independent replay of normalized bar contraction and SK1 evaluation.

No producer, matrix inverse, Smith computation or equation solver is
imported. The geometric theorem remains an ordinary external deduction.
"""
from __future__ import annotations

from copy import deepcopy
from itertools import product
import json
from math import comb
from pathlib import Path

import numpy as np


GROUP = list(product(range(3), repeat=2))
NONZERO = GROUP[1:]


def decode_rows(rows, height, width):
    digits = (width+3)//4
    if (not isinstance(rows, list) or len(rows) != height or
            any(type(row) is not str or len(row) != digits or
                any(c not in '0123456789abcdef' for c in row) for row in rows)):
        raise ValueError('malformed binary contraction rows')
    return np.array([[(int(row, 16) >> j) & 1 for j in range(width)] for row in rows], dtype=np.int64)


def encode_rows(matrix):
    width = (matrix.shape[1]+3)//4
    return [format(sum(int(v) << j for j, v in enumerate(row)), f'0{width}x') for row in matrix]


def decode_four(matrix):
    if (not isinstance(matrix, list) or len(matrix) != 4 or
            any(not isinstance(row, list) or len(row) != 4 or
                any(type(v) is not int or abs(v) > 1000000 for v in row) for row in matrix)):
        raise ValueError('malformed integer evaluation frame')
    return np.array(matrix, dtype=np.int64)


def boundary(degree):
    lower, upper = list(product(NONZERO, repeat=degree-1)), list(product(NONZERO, repeat=degree))
    index = {bar: i for i, bar in enumerate(lower)}
    result = np.zeros((len(lower), len(upper)), dtype=np.int64)
    for column, bar in enumerate(upper):
        faces = [bar[1:], bar[:-1]]
        for i in range(degree-1):
            merged = tuple((bar[i][k]+bar[i+1][k]) % 3 for k in range(2))
            faces.append(bar[:i]+(merged,)+bar[i+2:])
        for face in faces:
            if (0, 0) not in face:
                result[index[face], column] ^= 1
    return result


def replay(witness):
    if witness.get('schema') != 'matsumoto-relative-surgery-algebra/v1':
        raise ValueError('unknown surgery algebra schema')
    native = witness.get('native_group')
    if (native != [list(g) for g in GROUP] or not isinstance(native, list) or
            any(type(x) is not int for g in native for x in g)):
        raise ValueError('native group labels changed')
    if type(witness.get('coefficient_modulus')) is not int or witness['coefficient_modulus'] != 2:
        raise ValueError('wrong contraction coefficient field')
    if witness.get('encoding') != 'fixed-width hex rows, column j is bit j':
        raise ValueError('unknown contraction encoding')
    s1, s2 = decode_rows(witness.get('s1_rows'), 64, 8), decode_rows(witness.get('s2_rows'), 512, 64)
    d2, d3 = boundary(2), boundary(3)
    if (np.any(d2@d3 % 2) or not np.array_equal(d2@s1 % 2, np.eye(8, dtype=np.int64)) or
            not np.array_equal((d3@s2+s1@d2) % 2, np.eye(64, dtype=np.int64))):
        raise ValueError('normalized bar contraction failed')
    points = witness.get('projective_points')
    if points != [[1, 0], [0, 1], [1, 1], [1, 2]]:
        raise ValueError('projective evaluation source changed')
    if any(type(x) is not int for point in points for x in point):
        raise ValueError('noninteger projective point')
    expected = np.array([[x**3 % 3, x*x*y % 3, x*y*y % 3, y**3 % 3] for x, y in points], dtype=np.int64)
    evaluation = decode_four(witness.get('cubic_evaluation_mod3'))
    inverse = decode_four(witness.get('cubic_evaluation_integer_inverse'))
    if (not np.array_equal(evaluation, expected) or
            not np.array_equal(evaluation@inverse, np.eye(4, dtype=np.int64)) or
            not np.array_equal(inverse@evaluation, np.eye(4, dtype=np.int64))):
        raise ValueError('actual cubic evaluation or its two-sided inverse failed')
    free_rank = (3**2-1)*(3-3)//(2*(3-1))
    sk1_rank = (3**2-1)//(3-1)-comb(3+2-1, 3)
    assert free_rank == sk1_rank == 0
    return {'group_order': 9, 'H1_group_mod2_zero': True, 'H2_group_mod2_zero': True,
            'normalized_bar_dimensions_degrees_1_2_3': [8, 64, 512],
            'exact_contraction_degrees_checked': [1, 2],
            'cubic_evaluation_two_sided_integer_inverse_checked': True,
            'Whitehead_free_rank_from_Bouc_Romero_Lemma3_3': free_rank,
            'SK1_rank_from_Bouc_Romero_Theorem3_7': sk1_rank,
            'external_surgery_theorems_mechanically_verified': False}


def main():
    path = Path(__file__).with_name('matsumoto_relative_surgery_gate_witness.json')
    witness = json.loads(path.read_text())
    result = replay(witness)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['coefficient_modulus'] = 3; bad_cases.append(bad)
    bad = deepcopy(witness); bad['native_group'][1] = [1, 0]; bad_cases.append(bad)
    bad = deepcopy(witness); bad['s2_rows'][0] = '0'; bad_cases.append(bad)
    for key, height, width in [('s1_rows', 64, 8), ('s2_rows', 512, 64)]:
        bad = deepcopy(witness)
        matrix = decode_rows(bad[key], height, width); matrix[0, 0] ^= 1
        bad[key] = encode_rows(matrix); bad_cases.append(bad)
    # An invertible but wrong SOURCE evaluation must still be rejected.
    bad = deepcopy(witness)
    evaluation = decode_four(bad['cubic_evaluation_mod3'])
    inverse = decode_four(bad['cubic_evaluation_integer_inverse'])
    evaluation[2] += evaluation[0]; inverse[:, 0] -= inverse[:, 2]
    bad['cubic_evaluation_mod3'], bad['cubic_evaluation_integer_inverse'] = evaluation.tolist(), inverse.tolist()
    assert np.array_equal(evaluation@inverse, np.eye(4, dtype=np.int64))
    bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid surgery algebra witness accepted')
    # A genuinely different contraction is VALID: add a boundary cycle.
    alternative = deepcopy(witness)
    s2 = decode_rows(alternative['s2_rows'], 512, 64)
    kernel_change = boundary(4)[:, 0]
    assert np.any(kernel_change) and not np.any(boundary(3)@kernel_change % 2)
    s2[:, 0] ^= kernel_change
    alternative['s2_rows'] = encode_rows(s2)
    replay(alternative)
    print(json.dumps({'schema': 'matsumoto-relative-surgery-algebra-replay/v1',
                      'result': result, 'negative_controls_passed': len(bad_cases),
                      'valid_alternative_contraction_accepted': True,
                      'producer_or_inverse_or_Smith_solver_imported': False,
                      'scope': 'algebraic gates only, not geometric normal bordisms or homeomorphisms'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
