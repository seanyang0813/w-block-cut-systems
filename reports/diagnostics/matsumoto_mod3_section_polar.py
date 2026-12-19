"""Construct a section-marked mod3 comparison by TWO linear solves and polar repair.

This is a research producer. A failed conditional linear solve is not an
inequivalence result. Successful matrices still require independent replay.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_boundary_extension as extension
import matsumoto_mod3_projective_reduction as field
import matsumoto_prime_power_core as core
from matsumoto_section_lattice_replay import decode


def rank(matrix):
    return len(c.rref(matrix)[1])


def quotient(module):
    boundary = S.Matrix(module['boundary'].tolist())
    rows = list(boundary.T.rref()[1])
    complement = [i for i in range(125) if i not in rows]
    projection = S.zeros(104, 125)
    for i, column in enumerate(complement):
        projection[i, column] = 1
    correction = -boundary[complement, :]*boundary[rows, :].inv()
    for i, column in enumerate(rows):
        projection[:, column] = correction[:, i]
    return np.array(projection.tolist(), dtype=np.int64) % 3


def prepared(parameter, surface, marking):
    source = integer.source(parameter, surface)
    module = {'boundary': source['boundary'] % 3, 'form': source['form'] % 3,
              'ops': [op % 3 for op in source['ops']]}
    module['mu'] = source['basis'][144:, :] % 3
    module['W'] = np.array(decode(marking['adjoint_lifts'], 125, 8).tolist(), dtype=np.int64) % 3
    module['projection'] = quotient(source)
    pres = extension.presentation(module)
    module['presentation'] = pres
    identity = np.eye(125, dtype=np.int64)
    jacobian = np.hstack([(module['ops'][c.G.index(g)]-identity) % 3 for g in ((1, 0), (0, 1))])
    jacobian = jacobian[:, c.rref(jacobian)[1]]
    generators = pres['covering'][:, ::9]
    change = np.hstack((jacobian, generators))
    module['top_projection'] = field.inverse(change)[109:]
    return module


def seed(source, target):
    witness = json.loads(Path(__file__).with_name('matsumoto_mod3_native_boundary_paired_witness.json').read_text())
    linear = np.array([[int(v) for v in row] for row in witness['matrix_rows']], dtype=np.int64)
    assert np.array_equal(linear.T@target['form']@linear % 3, source['form'])
    assert np.array_equal(linear@source['boundary'] % 3, target['boundary'])
    for x, y in zip(source['ops'], target['ops']):
        assert not np.any((linear@x-y@linear) % 3)
    reduced = core.reduce(source, core.boundary_split(source, 3), 3)
    basis = reduced['decomposition']
    gram = reduced['projective_gram']
    h = gram.reshape(8, 9, 8, 9)[:, 0, :, :].sum(axis=2) % 3
    left = source['mu'].sum(axis=0)@basis[:, :72:9] % 3
    right = target['mu'].sum(axis=0)@linear@basis[:, :72:9] % 3
    inverse = field.inverse(h)
    v, w = inverse@right % 3, inverse@left % 3
    assert int(v@h@v % 3) == int(w@h@w % 3) != 0
    if np.array_equal(v, w):
        t = np.eye(8, dtype=np.int64)
    else:
        difference = (w-v) % 3
        length = int(difference@h@difference % 3)
        if length:
            t = (np.eye(8, dtype=np.int64)-2*pow(length, -1, 3)*np.outer(difference, difference@h)) % 3
        else:
            difference = (w+v) % 3
            length = int(difference@h@difference % 3)
            assert length
            t = -(np.eye(8, dtype=np.int64)-2*pow(length, -1, 3)*np.outer(difference, difference@h)) % 3
    assert np.array_equal(right@t % 3, left)
    assert np.array_equal(t.T@h@t % 3, h)
    initial = np.kron(t, np.eye(9, dtype=np.int64))
    ratio = field.inverse(gram)@initial.T@gram@initial % 3
    corrected = initial@core.root_correction(ratio, 3, 5) % 3
    assert np.array_equal(corrected.T@gram@corrected % 3, gram)
    diagonal = np.eye(125, dtype=np.int64)
    diagonal[:72, :72] = corrected
    automorphism = basis@diagonal@reduced['inverse'] % 3
    result = linear@automorphism % 3
    assert np.array_equal(target['mu'].sum(axis=0)@result % 3, source['mu'].sum(axis=0) % 3)
    assert np.array_equal(result.T@target['form']@result % 3, source['form'])
    return result


def solve(source, target, phase, initial=None, transported=None):
    pres = source['presentation']
    generators = pres['covering'][:, ::9]
    system = extension.LinearSystem(2000)
    operators = np.array(target['ops'])
    def orbit_block(coefficients):
        return np.hstack([np.sum(coefficients[9*j:9*j+9, None, None]*operators, axis=0) % 3 for j in range(16)])
    # Fix only the paired PROJECTIVE top, not the old full core top action.
    if initial is not None:
        top = target.get('constraint_top_projection', target['top_projection'])
        for i in range(16):
            coefficients = np.zeros((top.shape[0], 2000), dtype=np.int64)
            coefficients[:, 125*i:125*(i+1)] = top
            system.feed(coefficients, top@initial@generators[:, i] % 3)
    constraints = [(pres['relations'][:, j], np.zeros(125, dtype=np.int64)) for j in range(19)]
    constraints += [(pres['boundary_coordinates'][:, j], target['boundary'][:, j]) for j in range(21)]
    for i, (coefficients, rhs) in enumerate(constraints):
        system.feed(orbit_block(coefficients), rhs)
        if system.inconsistent:
            return None, {'phase': phase, 'consistent': False, 'at': i}
    for i in range(16):
        coefficients = np.zeros((9, 2000), dtype=np.int64)
        coefficients[:, 125*i:125*(i+1)] = target['mu']
        system.feed(coefficients, source['mu']@generators[:, i] % 3)
        if system.inconsistent:
            return None, {'phase': phase, 'consistent': False, 'at': 'mu', 'column': i, 'rank': len(system.rows)}
    if transported is None:
        coords = np.zeros((144, 8), dtype=np.int64)
        coords[pres['pivots']] = pres['inverse']@source['W'] % 3
        for i in range(8):
            system.feed(target['projection']@orbit_block(coords[:, i]) % 3,
                        target['projection']@target['W'][:, i] % 3)
            if system.inconsistent:
                return None, {'phase': phase, 'consistent': False, 'at': 'adjoint-mark', 'column': i, 'rank': len(system.rows)}
    else:
        for i in range(16):
            coefficients = np.zeros((125, 2000), dtype=np.int64)
            coefficients[:, 125*i:125*(i+1)] = source['form']
            system.feed(coefficients, transported@generators[:, i] % 3)
    if system.inconsistent:
        return None, {'phase': phase, 'consistent': False, 'rank': len(system.rows)}
    images = system.solution().reshape(16, 125).T
    orbit = np.column_stack([op@images[:, j] % 3 for j in range(16) for op in target['ops']])
    matrix = orbit[:, pres['pivots']]@pres['inverse'] % 3
    assert np.array_equal(matrix@pres['covering'] % 3, orbit)
    for x, y in zip(source['ops'], target['ops']):
        assert not np.any((matrix@x-y@matrix) % 3)
    assert np.array_equal(matrix@source['boundary'] % 3, target['boundary'])
    assert np.array_equal(target['mu']@matrix % 3, source['mu'])
    return matrix, {'phase': phase, 'consistent': True, 'rank': len(system.rows), 'nullity': 2000-len(system.rows)}


def main():
    marking = json.loads(Path(__file__).with_name('matsumoto_section_lattice_witness.json').read_text())
    surface = surface_model.covered_fiber()
    source, target = [prepared(s, surface, case) for s, case in zip((0, -3), marking['cases'])]
    target_reduction = core.reduce(target, core.boundary_split(target, 3), 3)
    target['constraint_top_projection'] = target_reduction['inverse'][:72].reshape(8, 9, 125).sum(axis=1) % 3
    initial = seed(source, target)
    print('augmentation-normalized paired seed ready', file=sys.stderr, flush=True)
    linear, first = solve(source, target, 'marked-linear', initial=initial)
    print(first, file=sys.stderr, flush=True)
    if linear is None:
        print(json.dumps({'schema': 'matsumoto-mod3-section-polar-proposal/v1', 'stage': first,
                          'scope': 'failure for prescribed top is not inequivalence'}, sort_keys=True, indent=2))
        return
    print('chosen marked linear map rank '+str(rank(linear)), file=sys.stderr, flush=True)
    field.inverse(linear)
    transported = linear.T@target['form']@linear % 3
    adjoint, second = solve(source, source, 'marked-adjoint', transported=transported)
    print(second, file=sys.stderr, flush=True)
    if adjoint is None:
        print(json.dumps({'schema': 'matsumoto-mod3-section-polar-proposal/v1', 'stages': [first, second],
                          'scope': 'failure for one chosen linear map is not inequivalence'}, sort_keys=True, indent=2))
        return
    assert np.array_equal(source['form']@adjoint % 3, transported)
    power = (adjoint-np.eye(125, dtype=np.int64)) % 3
    nilpotence = 1
    while np.any(power) and nilpotence <= 125:
        power = power@(adjoint-np.eye(125, dtype=np.int64)) % 3
        nilpotence += 1
    assert not np.any(power), 'this adjoint is not unipotent; do not infer nonexistence'
    root = core.root_correction(adjoint, 3, nilpotence)
    result = linear@root % 3
    assert np.array_equal(result.T@target['form']@result % 3, source['form'])
    assert np.array_equal(target['mu']@result % 3, source['mu'])
    assert np.array_equal(result@source['boundary'] % 3, target['boundary'])
    inverse = field.inverse(result)
    value = {'schema': 'matsumoto-mod3-section-paired-witness/v1', 'source_parameter': 0,
             'target_parameter': -3, 'modulus': 3, 'stages': [first, second],
             'adjoint_nilpotence': nilpotence,
             'linear_rows': [''.join(str(int(x)) for x in row) for row in linear],
             'adjoint_rows': [''.join(str(int(x)) for x in row) for row in adjoint],
             'matrix_rows': [''.join(str(int(x)) for x in row) for row in result],
             'inverse_rows': [''.join(str(int(x)) for x in row) for row in inverse],
             'scope': 'actual mod3 section/boundary paired map; not Z3 or integral descent'}
    print(json.dumps(value, sort_keys=True, indent=None if '--compact' in sys.argv else 2,
                     separators=(',', ':') if '--compact' in sys.argv else None))


if __name__ == '__main__':
    main()
