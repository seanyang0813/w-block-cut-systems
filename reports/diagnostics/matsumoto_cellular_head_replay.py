"""Integral exactness replay for the encoded Matsumoto cellular heads.

No rank, inverse, Smith, Hermite or cycle-coordinate solver is called.
Shared source-word and Fox-boundary routines are disclosed inputs. The
covered-fiber module is used ONLY for its source words and native quotient;
its covered_fiber()/Smith routines are not called. This proves properties
of the encoded complexes, not their geometric identification or a map.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as cover
import matsumoto_covered_fiber_pairing as source


def binding(d1, d2):
    packed = json.dumps({'d1': d1.tolist(), 'd2': d2.tolist()},
                        sort_keys=True, separators=(',', ':')).encode('ascii')
    return hashlib.sha256(packed).hexdigest()


def prepare():
    return [cover.boundaries(source.words(s), source.RHO_F) for s in (0, -3)]


def indices(value, size, upper):
    if (not isinstance(value, list) or len(value) != size or
            any(type(i) is not int or not 0 <= i < upper for i in value) or
            len(set(value)) != size):
        raise ValueError('invalid minor indices')
    return value


def matrix(value, size):
    if (not isinstance(value, list) or len(value) != size or
            any(not isinstance(row, list) or len(row) != size or
                any(type(x) is not int or abs(x) > 1000000 for x in row)
                for row in value)):
        raise ValueError('malformed integer minor inverse')
    return np.array(value, dtype=object)


def checked_minor(data, witness, rank):
    if not isinstance(witness, dict):
        raise ValueError('missing minor witness')
    rows = indices(witness.get('rows'), rank, data.shape[0])
    columns = indices(witness.get('columns'), rank, data.shape[1])
    inverse = matrix(witness.get('inverse'), rank)
    minor = data[np.ix_(rows, columns)]
    identity = np.eye(rank, dtype=object)
    if not np.array_equal(minor @ inverse, identity) or not np.array_equal(inverse @ minor, identity):
        raise ValueError('minor has no supplied two-sided integer inverse')
    return rows, columns, inverse


def replay(witness, native):
    if not isinstance(witness, dict) or witness.get('schema') != 'matsumoto-integral-cellular-head/v1':
        raise ValueError('unknown cellular head schema')
    cases = witness.get('cases')
    if (not isinstance(cases, list) or len(cases) != 2 or
            any(not isinstance(case, dict) or type(case.get('parameter')) is not int for case in cases) or
            [case['parameter'] for case in cases] != [0, -3]):
        raise ValueError('wrong ordered cellular pieces')
    if len(native) != 2:
        raise ValueError('wrong number of actual cellular complexes')
    results = []
    for case, (raw1, raw2) in zip(cases, native):
        d1, d2 = np.asarray(raw1, dtype=object), np.asarray(raw2, dtype=object)
        if d1.shape != (9, 36) or d2.shape != (36, 153):
            raise ValueError('wrong actual cellular dimensions')
        if case.get('source_sha256') != binding(raw1, raw2):
            raise ValueError('wrong actual cellular binding')
        if np.any(np.ones((1, 9), dtype=object) @ d1) or np.any(d1 @ d2):
            raise ValueError('augmented cellular chain square failed')
        for g in cover.G:
            if (not np.array_equal(d1 @ cover.deck(np.eye(36, dtype=object), 4, g), cover.deck(d1, 1, g)) or
                    not np.array_equal(d2 @ cover.deck(np.eye(153, dtype=object), 17, g), cover.deck(d2, 4, g))):
                raise ValueError('native group-ring chain equivariance failed')
        checked_minor(d1, case.get('d1_minor'), 8)
        rows, columns, inverse = checked_minor(d2, case.get('d2_minor'), 28)
        # Exact factorization proves rank <=28 and the selected columns
        # generate the WHOLE image over Z, not just over a finite field.
        coefficients = inverse @ d2[rows, :]
        selected = d2[:, columns]
        if not np.array_equal(selected @ coefficients, d2):
            raise ValueError('integral rank factorization failed')
        # An integer left inverse proves the selected image is primitive.
        projection = np.zeros((28, 36), dtype=object)
        projection[:, rows] = inverse
        if not np.array_equal(projection @ selected, np.eye(28, dtype=object)):
            raise ValueError('primitive cellular image check failed')
        # aug*d1=0 bounds rank by8; its unit minor proves rank8 and a
        # primitive image, hence image(d1)=ker(aug). Similarly, ker(d1)
        # and primitive image(d2) have the same rank28 and are equal.
        # The induced 125-dimensional kernel is an integral direct summand.
        results.append({'parameter': case['parameter'], 'd1_rank': 8, 'd2_rank': 28,
                        'kernel_d2_rank': 125, 'image_d1_equals_augmentation_kernel': True,
                        'image_d2_equals_kernel_d1': True,
                        'integral_image_d2_primitive': True,
                        'native_deck_labels_checked': 9,
                        'full_integer_rank_factorization_checked': True})
    return results


def main():
    path = Path(__file__).with_name('matsumoto_cellular_head_witness.json')
    witness = json.loads(path.read_text())
    native = prepare()
    results = replay(witness, native)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'].reverse(); bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['parameter'] = False; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['source_sha256'] = '0'*64; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['d1_minor']['rows'][0] = 9; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['d2_minor']['columns'][0] = -1; bad_cases.append(bad)
    bad = deepcopy(witness)
    bad['cases'][0]['d2_minor']['columns'][0] = bad['cases'][0]['d2_minor']['columns'][1]
    bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['d2_minor']['inverse'][0][0] = 0.0; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['d2_minor']['inverse'][0][0] += 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][1]['d1_minor']['inverse'][0][0] += 1; bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad, native)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid cellular head witness accepted')
    # Deliberately change a NON-selected column by another cycle. This
    # preserves the Z-chain square, primitive image, rank and chosen minors,
    # but NOT the native group-ring action. Rebind the hash to test semantics.
    wrong_native = [(x.copy(), y.copy()) for x, y in native]
    chosen = witness['cases'][0]['d2_minor']['columns']
    other = next(j for j in range(153) if j not in chosen)
    wrong_native[0][1][:, other] += wrong_native[0][1][:, chosen[0]]
    bad = deepcopy(witness)
    bad['cases'][0]['source_sha256'] = binding(*wrong_native[0])
    try:
        replay(bad, wrong_native)
    except ValueError as error:
        if str(error) != 'native group-ring chain equivariance failed':
            raise AssertionError('non-equivariant control failed at the wrong gate') from error
    else:
        raise AssertionError('non-equivariant integral complex accepted')
    # A different ordering of selected columns is a genuinely VALID witness.
    alternative = deepcopy(witness)
    for case in alternative['cases']:
        for name in ('d1_minor', 'd2_minor'):
            m = case[name]
            m['columns'][0], m['columns'][1] = m['columns'][1], m['columns'][0]
            m['inverse'][0], m['inverse'][1] = m['inverse'][1], m['inverse'][0]
    replay(alternative, native)
    print(json.dumps({'schema': 'matsumoto-integral-cellular-head-replay/v1',
                      'results': results, 'negative_controls_passed': len(bad_cases)+1,
                      'valid_reordered_minors_accepted': True,
                      'rank_inverse_or_normal_form_solver_called': False,
                      'scope': 'encoded integral heads only; Tate/Kunneth and geometric interpretations are ordinary arguments'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
