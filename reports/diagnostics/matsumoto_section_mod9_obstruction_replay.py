"""Independently replay a marked chosen-parent obstruction, without its solver.

Reconstruct source cells from earlier exact Fox primitives and use direct
unit Gaussian inversion from the older checker. Verify a dual by weighted
gradients, not by repeating the producer's elimination or its rank claim.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_mod3_boundary_replay as r
import matsumoto_covered_fiber_pairing as a
from matsumoto_mod9_obstruction_replay import inverse9


def source9(parameter, surface):
    raw = r.integer_data(parameter, surface)
    boundary = raw['boundary_matrix']
    old, free = c.kernel(boundary)
    columns, rows = c.rref(boundary)[1], c.rref(boundary.T)[1]
    assert len(columns) == len(rows) == 28 and len(free) == 125
    basis = np.zeros((153, 125), dtype=np.int64)
    basis[free] = np.eye(125, dtype=np.int64)
    basis[columns] = -inverse9(boundary[np.ix_(rows, columns)])@boundary[np.ix_(rows, free)] % 9
    assert not np.any(boundary@basis % 9) and np.array_equal(basis % 3, old)
    native = raw['raw_boundary'][free] % 9
    assert np.array_equal(basis@native % 9, raw['raw_boundary'] % 9)
    ops = [c.deck(basis, 17, g)[free] % 9 for g in c.G]
    for g, op in zip(c.G, ops):
        assert np.array_equal(basis@op % 9, c.deck(basis, 17, g) % 9)
    gram = basis.T@raw['chain_form']@basis % 9
    mu = basis[144:] % 9
    assert np.array_equal(gram, gram.T) and not np.any(gram@native % 9)
    assert np.array_equal(mu, np.hstack((np.zeros((9, 116), dtype=np.int64), np.eye(9, dtype=np.int64))))
    return {'boundary': native, 'ops': ops, 'form': gram, 'mu': mu}


def indices_ok(values, length, bound):
    return (isinstance(values, list) and len(values) == length
            and all(type(x) is int and 0 <= x < bound for x in values)
            and len(set(values)) == length)


def replay(witness, source, target, parent):
    if witness.get('schema') != 'matsumoto-section-prescribed-digit-lift/v1':
        raise ValueError('wrong schema')
    for name, expected in (('modulus', 9), ('parent_modulus', 3), ('source_parameter', 0), ('target_parameter', -3)):
        if type(witness.get(name)) is not int or witness[name] != expected:
            raise ValueError('wrong '+name)
    if witness.get('has_lift') is not False:
        raise ValueError('not a negative witness')
    checksum = hashlib.sha256(parent.astype(np.uint8).tobytes()).hexdigest()
    if witness.get('parent_matrix_sha256') != checksum:
        raise ValueError('wrong prescribed parent')
    inverse9(parent)
    assert np.array_equal(parent@source['boundary'] % 3, target['boundary'] % 3)
    assert np.array_equal(parent.T@target['form']@parent % 3, source['form'] % 3)
    assert np.array_equal(target['mu']@parent % 3, source['mu'] % 3)
    for x, y in zip(source['ops'], target['ops']):
        assert not np.any((parent@x-y@parent) % 3)
    details = witness['controls']
    if details.get('consistent') is not False or type(details.get('unknowns')) is not int or details['unknowns'] != 2000:
        raise ValueError('wrong affine-system metadata')
    if type(details.get('dual_rhs_value')) is not int or details['dual_rhs_value'] != 1:
        raise ValueError('wrong dual normalization')
    indices, pivots = details['generator_indices'], details['cover_pivot_columns']
    if not indices_ok(indices, 16, 125) or not indices_ok(pivots, 125, 144):
        raise ValueError('invalid generator/cover indices')
    gen = np.eye(125, dtype=np.int64)[:, indices]
    cover = np.column_stack([op@gen[:, i] % 9 for i in range(16) for op in source['ops']])
    cinverse = inverse9(cover[:, pivots])
    free = [i for i in range(144) if i not in pivots]
    relations = np.zeros((144, 19), dtype=np.int64)
    relations[free] = np.eye(19, dtype=np.int64)
    relations[pivots] = -cinverse@cover[:, free] % 9
    boundary_coordinates = np.zeros((144, 21), dtype=np.int64)
    boundary_coordinates[pivots] = cinverse@source['boundary'] % 9
    assert not np.any(cover@relations % 9)
    assert np.array_equal(cover@boundary_coordinates % 9, source['boundary'])
    phase, last = details.get('phase'), details.get('index')
    bounds = {'relation': (0, 125, 19), 'boundary': (2375, 125, 21),
              'section': (5000, 9, 16), 'paired': (5144, 144, 16)}
    if phase not in bounds or type(last) is not int or not 0 <= last < bounds[phase][2]:
        raise ValueError('invalid equation phase/index')
    start, width, _ = bounds[phase]
    count = start+(last+1)*width
    encoded = details.get('dual_coefficients')
    if (type(details.get('equations_used')) is not int or details['equations_used'] != count
            or not isinstance(encoded, str) or len(encoded) != count or set(encoded)-set('012')):
        raise ValueError('invalid dual layout/encoding')
    dual = np.array([int(x) for x in encoded], dtype=np.int64)
    initial = parent@gen % 3
    orbit = np.column_stack([op@initial[:, i] % 9 for i in range(16) for op in target['ops']])
    gradient = np.zeros((125, 16), dtype=np.int64)
    right, offset = 0, 0

    def divided_rhs(value):
        value = np.asarray(value, dtype=np.int64) % 9
        if np.any(value % 3):
            raise ValueError('equation does not vanish at prescribed reduction')
        return -(value//3) % 3

    def result():
        if offset != count:
            raise ValueError('equation count mismatch')
        if np.any(gradient % 3):
            raise ValueError('dual does not annihilate correction coefficients')
        if right != 1:
            raise ValueError('dual does not give the normalized contradiction')
        return {'coefficient_gradient_zero': True, 'weighted_rhs': 1, 'equations_checked': count,
                'dual_support_size': int(np.count_nonzero(dual)), 'full_section_projection_retained': True,
                'native_boundary_and_all_deck_labels_retained': True,
                'producer_coefficient_rank_recomputed': False,
                'conclusion': 'no mod9 paired marked lift of THIS prescribed mod3 map'}

    for current_phase, columns in (('relation', relations), ('boundary', boundary_coordinates)):
        for j in range(columns.shape[1]):
            weights = dual[offset:offset+125]
            offset += 125
            residual = orbit@columns[:, j] % 9
            if current_phase == 'boundary':
                residual = (residual-target['boundary'][:, j]) % 9
            right = (right+int(weights@divided_rhs(residual))) % 3
            for i in range(16):
                for g, op in enumerate(target['ops']):
                    gradient[:, i] += int(columns[9*i+g, j] % 3)*((op % 3).T@weights)
            gradient %= 3
            if phase == current_phase and j == last:
                return result()
    for i in range(16):
        weights = dual[offset:offset+9]
        offset += 9
        residual = target['mu']@initial[:, i]-source['mu']@gen[:, i]
        right = (right+int(weights@divided_rhs(residual))) % 3
        gradient[:, i] = (gradient[:, i]+target['mu'].T@weights) % 3
        if phase == 'section' and i == last:
            return result()
    for i in range(last+1):
        for j in range(16):
            for g, op in enumerate(target['ops']):
                weight = int(dual[offset])
                offset += 1
                residual = (initial[:, i]@target['form']@op@initial[:, j]
                            -gen[:, i]@source['form']@source['ops'][g]@gen[:, j]) % 9
                right = (right+weight*int(divided_rhs(residual))) % 3
                if weight:
                    matrix = (target['form'] % 3)@(op % 3) % 3
                    gradient[:, i] += weight*(matrix@initial[:, j])
                    gradient[:, j] += weight*(matrix.T@initial[:, i])
                    gradient %= 3
    return result()


def main():
    base = Path(__file__).parent
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else base/'matsumoto_section_mod9_parent_obstruction.json'
    witness = json.loads(path.read_text())
    parent_data = json.loads((base/'matsumoto_mod3_section_paired_witness.json').read_text())
    parent = np.array([[int(x) for x in row] for row in parent_data['matrix_rows']], dtype=np.int64)
    surface = a.covered_fiber()
    source, target = source9(0, surface), source9(-3, surface)
    answer = replay(witness, source, target, parent)
    bad_values = []
    for name, value in (('modulus', True), ('parent_modulus', 9), ('source_parameter', False),
                        ('target_parameter', 3), ('parent_matrix_sha256', '0'*64), ('has_lift', True)):
        bad = deepcopy(witness)
        bad[name] = value
        bad_values.append(bad)
    for name, value in (('dual_coefficients', '0'*witness['controls']['equations_used']),
                        ('equations_used', 5575), ('phase', 'unknown'), ('index', True), ('dual_rhs_value', 2)):
        bad = deepcopy(witness)
        bad['controls'][name] = value
        bad_values.append(bad)
    bad = deepcopy(witness)
    bad['controls']['cover_pivot_columns'][1] = bad['controls']['cover_pivot_columns'][0]
    bad_values.append(bad)
    for bad in bad_values:
        try:
            replay(bad, source, target, parent)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid obstruction accepted')
    # Symmetric paired rows (i,j,identity) and (j,i,identity) coincide.
    # Add their difference to the dual to accept a genuinely different proof.
    alternate = deepcopy(witness)
    dual = np.array([int(x) for x in alternate['controls']['dual_coefficients']], dtype=np.int64)
    one, two = 5144+9, 5144+144
    dual[one], dual[two] = (dual[one]+1) % 3, (dual[two]-1) % 3
    alternate['controls']['dual_coefficients'] = ''.join(str(int(x)) for x in dual)
    replay(alternate, source, target, parent)
    print(json.dumps({'schema': 'matsumoto-section-mod9-parent-obstruction-replay/v1',
                      'lifting_solver_imported': False, 'shared_earlier_exact_source_primitives': True,
                      'negative_controls_passed': len(bad_values), 'different_valid_dual_accepted': True,
                      'result': answer, 'scope': 'one parent only; NOT all maps, integral descent or geometry'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
