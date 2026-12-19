"""Canonical cellular extension and its native-boundary cohomology map.

Exact research producer. A finite cocycle is not assumed to lift integrally.
The group resolution is the tensor product of the two cyclic resolutions,
in degree n ordered as x-degree n-j, y-degree j, j=0,...,n.
"""
from __future__ import annotations

import json
import sys

import numpy as np
import sympy as S

import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_cover as cover
import matsumoto_normalization_replay as normal
import matsumoto_mod3_boundary_replay as source_model
import matsumoto_prime_power_core as finite_solver


def cochain(operators, degree):
    size = operators[0].rows
    identity = S.eye(size)
    x, y = (operators[cover.G.index(g)] for g in ((1, 0), (0, 1)))
    xs, ys = (x-identity, identity+x+x*x), (y-identity, identity+y+y*y)
    result = S.zeros((degree+2)*size, (degree+1)*size)
    for j in range(degree+2):
        a, b = degree+1-j, j
        if a:
            result[j*size:(j+1)*size, j*size:(j+1)*size] = xs[(a+1) % 2]
        if b:
            result[j*size:(j+1)*size, (j-1)*size:j*size] = (-1)**a*ys[(b+1) % 2]
    return result


def integral_cohomology(operators, degree):
    previous, following = cochain(operators, degree-1), cochain(operators, degree)
    assert following*previous == S.zeros(following.rows, previous.cols)
    diagonal, left, right = surface_model.smith(following)
    rank = sum(diagonal[i, i] != 0 for i in range(min(diagonal.shape)))
    kernel = right[:, rank:]
    projection = right.inv()[rank:, :]
    assert following*kernel == S.zeros(following.rows, kernel.cols)
    assert projection*kernel == S.eye(kernel.cols)
    boundaries = projection*previous
    assert kernel*boundaries == previous
    d, l, r = surface_model.smith(boundaries)
    factors = [abs(int(d[i, i])) for i in range(min(d.shape))]
    assert len(factors) == kernel.cols and all(factors)
    return {'kernel': kernel, 'projection': projection, 'boundaries': boundaries,
            'smith_left': l, 'smith_right': r, 'factors': factors,
            'representatives': kernel*l.inv(), 'following_rank': rank}


def resolution_chain(degree):
    regular = [S.Matrix(cover.deck(np.eye(9, dtype=np.int64), 1, g).tolist()) for g in cover.G]
    coboundary = cochain(regular, degree-1)
    result = S.zeros(9*degree, 9*(degree+1))
    for i in range(degree):
        for j in range(degree+1):
            result[9*i:9*(i+1), 9*j:9*(j+1)] = coboundary[9*j:9*(j+1), 9*i:9*(i+1)]
    return result


def cellular_class(parameter, module, surface):
    d2 = S.Matrix(source_model.integer_data(parameter, surface)['boundary_matrix'].tolist())
    d1 = S.Matrix(cover.boundaries((), surface_model.RHO_F)[0].tolist())
    comparison1 = S.zeros(36, 18)
    comparison1[9:18, :9] = S.eye(9)
    comparison1[18:27, 9:18] = S.eye(9)
    assert d1*comparison1 == resolution_chain(1)
    rhs = comparison1*resolution_chain(2)
    columns = cover.rref(np.array(d2.tolist(), dtype=np.int64))[1]
    rows = cover.rref(np.array(d2.T.tolist(), dtype=np.int64))[1]
    minor = d2[rows, columns]
    assert abs(minor.det()) == 1
    lifts = S.zeros(153, 3)
    coordinates = minor.inv()*rhs[rows, [0, 9, 18]]
    for j, row in enumerate(columns):
        lifts[row, :] = coordinates[j, :]
    comparison2 = S.Matrix.hstack(*(S.Matrix(cover.deck(np.array(lifts[:, i].tolist(), dtype=np.int64), 17, g).tolist())
                                   for i in range(3) for g in cover.G))
    assert d2*comparison2 == rhs
    raw = comparison2*resolution_chain(3)
    assert d2*raw == S.zeros(36, 36)
    representative = raw[module['free'], [0, 9, 18, 27]]
    assert S.Matrix(module['basis'].tolist())*representative == raw[:, [0, 9, 18, 27]]
    operators = [S.Matrix(x.tolist()) for x in module['ops']]
    flat = S.Matrix.vstack(*(representative[:, j] for j in range(4)))
    assert cochain(operators, 3)*flat == S.zeros(625, 1)
    return {'representative': flat, 'comparison2_generators': lifts, 'cochain2': cochain(operators, 2)}


def boundary_class_map(module, cellular, representatives):
    delta = np.array(cellular['cochain2'].tolist(), dtype=np.int64) % 9
    kappa = np.array(cellular['representative'].tolist(), dtype=np.int64) % 9
    dual, details = finite_solver.affine(np.vstack((delta.T, kappa.T)),
                                        np.vstack((np.zeros((375, 1), dtype=np.int64), [[1]])), 9)
    assert dual is not None
    boundary = S.Matrix(module['boundary'].tolist())
    included = S.Matrix.vstack(*(boundary*representatives[21*j:21*(j+1), :] for j in range(4)))
    reduced = np.array((included % 9).tolist(), dtype=np.int64)
    values = integer.multiply(dual.T, reduced) % 9
    rhs = (reduced-integer.multiply(kappa, values)) % 9
    fillings, proof = finite_solver.affine(delta, rhs, 9)
    assert fillings is not None
    return {'values': values, 'dual': dual, 'fillings': fillings,
            'dual_ranks': details['unit_ranks'], 'filling_ranks': proof['unit_ranks']}


def sparse(matrix):
    if any(x.q != 1 or abs(x) >= 2**53 for x in matrix):
        raise ValueError('nonintegral or oversized certificate coefficient')
    return {'rows': matrix.rows, 'cols': matrix.cols,
            'entries': [[i, j, int(matrix[i, j])] for i in range(matrix.rows)
                        for j in range(matrix.cols) if matrix[i, j]]}


def digit_rows(matrix):
    return [''.join(str(int(x)) for x in row) for row in matrix.tolist()]


def build():
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    operators = [S.Matrix(x.tolist()) for x in normal.boundary_operators(modules[0])]
    assert all(np.array_equal(x, y) for x, y in zip(normal.boundary_operators(modules[0]), normal.boundary_operators(modules[1])))
    h3 = integral_cohomology(operators, 3)
    indices = [i for i, v in enumerate(h3['factors']) if v != 1]
    base_representatives = h3['representatives'][:, indices]
    fiber_cocycle = S.zeros(84, 1)
    fiber_cocycle[21, 0], fiber_cocycle[42, 0] = 1, -1
    assert cochain(operators, 3)*fiber_cocycle == S.zeros(105, 1)
    representatives = base_representatives.row_join(fiber_cocycle)
    following = cochain(operators, 3)
    rows, columns = list(following.T.rref()[1]), list(following.rref()[1])
    assert len(rows) == len(columns) == 47 and following[rows, columns].det()
    triple_fillings = h3['smith_right'][:, :37]*S.diag(*(3//v for v in h3['factors']))*h3['smith_left']
    assert cochain(operators, 2)*triple_fillings == 3*h3['kernel']
    cases = []
    for parameter, module in zip((0, -3), modules):
        cellular = cellular_class(parameter, module, surface)
        mapping = boundary_class_map(module, cellular, representatives)
        cases.append({'parameter': parameter, 'class_values_mod9': mapping['values'].tolist()[0],
                      'cellular_comparison2_generators': sparse(cellular['comparison2_generators']),
                      'kappa_generators': sparse(S.Matrix.hstack(*(cellular['representative'][125*j:125*(j+1), :] for j in range(4)))),
                      'cohomology_dual_mod9': digit_rows(mapping['dual'].T)[0],
                      'class_fillings_mod9_rows': digit_rows(mapping['fillings']),
                      'producer_elimination_ranks': {'dual': mapping['dual_ranks'], 'fillings': mapping['filling_ranks']}})
    return {'schema': 'matsumoto-native-boundary-cellular-class/v1',
            'resolution': 'cyclic tensor, degree n ordered x-degree n-j and y-degree j',
            'boundary': {'integral_cocycle_basis': sparse(h3['kernel']),
                         'integral_cocycle_left_inverse': sparse(h3['projection']),
                         'following_minor_rows': rows, 'following_minor_columns': columns,
                         'triple_cocycle_fillings': sparse(triple_fillings),
                         'cohomology_representatives': sparse(base_representatives),
                         'H3_torsion': [3, 3, 3]},
            'cases': cases,
            'claim_status': 'exact_external: source cellular extensions and integer cocycles; independent replay required',
            'scope': 'native boundary forces 3*kappa; full kappa orbit and geometry undecided'}


def main():
    witness = build()
    if '--summary' in sys.argv:
        witness = {'boundary_H3': witness['boundary']['H3_torsion'],
                   'cases': [{key: case[key] for key in ('parameter', 'class_values_mod9', 'producer_elimination_ranks')}
                             for case in witness['cases']],
                   'bytes': len(json.dumps(witness, indent=2, sort_keys=True))}
    print(json.dumps(witness, sort_keys=True, separators=(',', ':') if '--compact' in sys.argv else None,
                     indent=None if '--compact' in sys.argv else 2))


if __name__ == '__main__':
    main()
