"""Independent full actual F3[G] section/boundary paired-map replay.

No new marked-linear solver, projective decomposition, adjoint solver or
binomial square-root producer is imported. The old exact source/Fox data
and finite-field source basis remain disclosed shared primitives. Polar
repair is checked by a DIFFERENT operation: adjoint exponent13.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_mod3_boundary_replay as old_source


SIZE = 125


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decode(rows):
    require(isinstance(rows, list) and len(rows) == SIZE and
            all(isinstance(row, str) and len(row) == SIZE and
                not set(row)-set('012') for row in rows), 'invalid ternary matrix encoding')
    return np.array([[int(v) for v in row] for row in rows], dtype=np.int64)


def encode(matrix):
    return [''.join(str(int(v)) for v in row) for row in matrix]


def power(matrix, exponent):
    result = np.eye(SIZE, dtype=np.int64)
    while exponent:
        if exponent % 2:
            result = result@matrix % 3
        matrix = matrix@matrix % 3
        exponent //= 2
    return result


def source(parameter, surface):
    raw = old_source.integer_data(parameter, surface)
    basis, free = c.kernel(raw['boundary_matrix'])
    require(basis.shape == (153, SIZE), 'wrong actual source cycle rank')
    require(not np.any(raw['boundary_matrix']@basis % 3), 'source is not a cycle basis')
    boundary = raw['raw_boundary'][free] % 3
    require(np.array_equal(basis@boundary % 3, raw['raw_boundary'] % 3), 'native boundary source changed')
    form = basis.T@raw['chain_form']@basis % 3
    require(np.array_equal(form, form.T) and not np.any(form@boundary % 3), 'invalid source pairing/radical')
    return {'form': form, 'boundary': boundary, 'mu': basis[144:, :] % 3,
            'ops': [c.deck(basis, 17, g)[free] % 3 for g in c.G]}


def intertwines(matrix, left, right):
    return all(not np.any((matrix@g-h@matrix) % 3) for g, h in zip(left, right))


def replay(witness, left, right):
    require(witness.get('schema') == 'matsumoto-mod3-section-paired-witness/v1', 'unknown section-paired schema')
    require(type(witness.get('modulus')) is int and witness['modulus'] == 3, 'wrong finite coefficient ring')
    require(type(witness.get('source_parameter')) is int and witness['source_parameter'] == 0 and
            type(witness.get('target_parameter')) is int and witness['target_parameter'] == -3, 'wrong ordered actual pair')
    matrix, inverse = decode(witness['matrix_rows']), decode(witness['inverse_rows'])
    identity = np.eye(SIZE, dtype=np.int64)
    require(np.array_equal(matrix@inverse % 3, identity) and
            np.array_equal(inverse@matrix % 3, identity), 'two-sided inverse failed')
    require(intertwines(matrix, left['ops'], right['ops']), 'native deck labels changed')
    require(np.array_equal(matrix@left['boundary'] % 3, right['boundary']), 'native boundary changed')
    require(np.array_equal(matrix.T@right['form']@matrix % 3, left['form']), 'full ordered source form congruence failed')
    require(np.array_equal(right['mu']@matrix % 3, left['mu']), 'complete section projection changed')
    expected_mu = np.hstack((np.zeros((9, 116), dtype=np.int64), np.eye(9, dtype=np.int64)))
    require(np.array_equal(left['mu'], expected_mu) and np.array_equal(right['mu'], expected_mu), 'canonical exterior kernel coordinates changed')
    restriction, back = matrix[:116, :116], inverse[:116, :116]
    require(np.array_equal(restriction@back % 3, np.eye(116, dtype=np.int64)) and
            np.array_equal(back@restriction % 3, np.eye(116, dtype=np.int64)), 'exterior restriction inverse failed')
    require(np.array_equal(restriction.T@right['form'][:116, :116]@restriction % 3,
                           left['form'][:116, :116]), 'exterior intersection form changed')
    require(np.array_equal(restriction@left['boundary'][:116, 1:] % 3,
                           right['boundary'][:116, 1:]), 'twenty inherited exterior sweeps changed')
    linear, adjoint = decode(witness['linear_rows']), decode(witness['adjoint_rows'])
    require(intertwines(linear, left['ops'], right['ops']) and
            np.array_equal(linear@left['boundary'] % 3, right['boundary']) and
            np.array_equal(right['mu']@linear % 3, left['mu']), 'marked linear stage failed')
    transported = linear.T@right['form']@linear % 3
    require(np.array_equal(left['form']@adjoint % 3, transported), 'adjoint equation failed')
    require(intertwines(adjoint, left['ops'], left['ops']) and
            np.array_equal(adjoint@left['boundary'] % 3, left['boundary']) and
            np.array_equal(left['mu']@adjoint % 3, left['mu']), 'adjoint discarded a mark')
    require(type(witness.get('adjoint_nilpotence')) is int and witness['adjoint_nilpotence'] == 10,
            'wrong declared adjoint nilpotence')
    difference = (adjoint-identity) % 3
    require(not np.any(power(difference, 10)) and np.any(power(difference, 9)), 'exact nilpotence ten failed')
    require(np.array_equal(power(adjoint, 27), identity), 'adjoint order does not divide27')
    require(not np.array_equal(power(adjoint, 9), identity), 'adjoint does not have exact order27')
    root = power(adjoint, 13)  # 2*13+1=27, unlike the producer's binomial series.
    require(np.array_equal(root@root@adjoint % 3, identity), 'independent inverse-square-root equation failed')
    require(np.array_equal(linear@root % 3, matrix), 'final matrix does not replay the two stages')
    return {'coefficient_ring': 'F3[C3 x C3]', 'dimension': SIZE,
            'two_sided_inverse_checked': True, 'native_deck_elements_checked': 9,
            'native_boundary_columns_checked': 21, 'section_projection_rows_checked': 9,
            'full_pairing_congruence_checked': True, 'linear_and_marked_adjoint_stages_checked': True,
            'exterior_kernel_dimension': 116, 'exterior_restriction_inverse_and_form_checked': True,
            'inherited_exterior_boundary_sweeps_checked': 20,
            'adjoint_exact_nilpotence': 10, 'independent_root_is_adjoint_power': 13,
            'solver_coefficient_ranks_independently_recomputed': False,
            'Z3_or_integral_descent_proved': False, 'geometric_equivalence_inferred': False}


def main():
    base = Path(__file__).parent
    witness = json.loads((base/'matsumoto_mod3_section_paired_witness.json').read_text())
    surface = surface_model.covered_fiber()
    left, right = source(0, surface), source(-3, surface)
    result = replay(witness, left, right)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['modulus'] = 9; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['source_parameter'] = False; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['matrix_rows'][0] = '3'+bad['matrix_rows'][0][1:]; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['inverse_rows'][0] = bad['inverse_rows'][0][:-1]; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['adjoint_nilpotence'] = 9; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['adjoint_rows'][0] = '0'*SIZE; bad_cases.append((bad, None))
    bad = deepcopy(witness); bad['linear_rows'][0] = '0'*SIZE; bad_cases.append((bad, None))
    # An independently checked OLD paired map is not enough: its section
    # defect must be rejected specifically by the new section equation.
    old = json.loads((base/'matsumoto_mod3_native_boundary_paired_witness.json').read_text())
    bad = deepcopy(witness)
    bad['matrix_rows'], bad['inverse_rows'] = old['matrix_rows'], old['inverse_rows']
    bad_cases.append((bad, 'complete section projection changed'))
    for bad, reason in bad_cases:
        try:
            replay(bad, left, right)
        except ValueError as error:
            if reason is not None:
                require(str(error) == reason, 'old paired map rejected for the wrong reason')
        else:
            raise AssertionError('invalid section-paired witness accepted')
    # A different, actually section-preserving radical shear is VALID.
    norm = sum(right['ops']) % 3
    candidates = norm@right['boundary'][:, 1:] % 3
    index = next(i for i in range(20) if np.any(candidates[:, i]))
    radical = candidates[:, index:index+1]
    rows = norm.T@right['form'] % 3
    index = next(i for i in range(SIZE) if np.any(rows[i]))
    eta = rows[index:index+1]
    require(not np.any(eta@radical % 3) and not np.any(right['mu']@radical % 3), 'invalid alternative shear data')
    shear = (np.eye(SIZE, dtype=np.int64)+radical@eta) % 3
    back = (np.eye(SIZE, dtype=np.int64)-radical@eta) % 3
    alternative = deepcopy(witness)
    alternative['matrix_rows'] = encode(shear@decode(witness['matrix_rows']) % 3)
    alternative['inverse_rows'] = encode(decode(witness['inverse_rows'])@back % 3)
    alternative['linear_rows'] = encode(shear@decode(witness['linear_rows']) % 3)
    require(alternative['matrix_rows'] != witness['matrix_rows'], 'alternative did not change the map')
    replay(alternative, left, right)
    print(json.dumps({'schema': 'matsumoto-mod3-section-paired-replay/v1', 'result': result,
                      'negative_controls_passed': len(bad_cases),
                      'old_paired_map_rejected_specifically_for_section_defect': True,
                      'valid_section_preserving_radical_shear_accepted': True,
                      'new_linear_or_adjoint_or_binomial_root_producer_imported': False,
                      'shared_earlier_exact_source_basis': True}, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
