"""Direct cellular-class replay without the producer/cohomology solver.

Only integer identities, one nonzero rank minor and finite matrix products
are used at this layer. Shared audited source/surface primitives remain.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import numpy as np
import sympy as S

import c3x3_conductor_replay as elementary
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_boundary_replay as source_model
import matsumoto_mod3_cover as cover
import matsumoto_normalization_replay as codec


def matrices(operators):
    size = operators[0].rows
    identity = S.eye(size)
    x, y = (operators[cover.G.index(g)] for g in ((1, 0), (0, 1)))
    if x**3 != identity or y**3 != identity or x*y != y*x:
        raise ValueError('not the declared C3xC3 action')
    u, v, nx, ny, zero = x-identity, y-identity, identity+x+x*x, identity+y+y*y, S.zeros(size)
    second = S.BlockMatrix([[u, zero, zero], [v, nx, zero],
                            [zero, -ny, u], [zero, zero, v]]).as_explicit()
    third = S.BlockMatrix([[nx, zero, zero, zero], [-v, u, zero, zero],
                           [zero, ny, nx, zero], [zero, zero, -v, u],
                           [zero, zero, zero, ny]]).as_explicit()
    if third*second != S.zeros(5*size, 3*size):
        raise ValueError('cyclic tensor differential does not square to zero')
    return second, third, (u, v, nx, ny)


def indices(value, count, bound):
    if not isinstance(value, list) or len(value) != count or len(set(value)) != count or any(
            type(x) is not int or not 0 <= x < bound for x in value):
        raise ValueError('invalid rank-minor indices')
    return value


def digits(value, rows, columns):
    if not isinstance(value, list) or len(value) != rows or any(
            not isinstance(row, str) or len(row) != columns or set(row)-set('012345678') for row in value):
        raise ValueError('invalid coefficient9 encoding')
    return S.Matrix([[int(x) for x in row] for row in value])


def sparse(matrix):
    return {'rows': matrix.rows, 'cols': matrix.cols,
            'entries': [[i, j, int(matrix[i, j])] for i in range(matrix.rows)
                        for j in range(matrix.cols) if matrix[i, j]]}


def replay(witness, surface, modules):
    if witness.get('schema') != 'matsumoto-native-boundary-cellular-class/v1' or witness.get('resolution') != (
            'cyclic tensor, degree n ordered x-degree n-j and y-degree j'):
        raise ValueError('wrong cellular-class schema or resolution convention')
    r_ops = [S.Matrix(x.tolist()) for x in codec.boundary_operators(modules[0])]
    if any(x != S.Matrix(y.tolist()) for x, y in zip(r_ops, codec.boundary_operators(modules[1]))):
        raise ValueError('native boundary actions do not coincide')
    before, after, _ = matrices(r_ops)
    data = witness['boundary']
    kernel = codec.decode(data['integral_cocycle_basis'], 84, 37)
    left = codec.decode(data['integral_cocycle_left_inverse'], 37, 84)
    if after*kernel != S.zeros(105, 37) or left*kernel != S.eye(37):
        raise ValueError('integer cocycle basis is not primitive')
    rows = indices(data['following_minor_rows'], 47, 105)
    columns = indices(data['following_minor_columns'], 47, 84)
    if not after[rows, columns].det():
        raise ValueError('cocycle rank certificate failed')
    boundaries = left*before
    if kernel*boundaries != before:
        raise ValueError('boundary coordinates do not agree')
    triple = codec.decode(data['triple_cocycle_fillings'], 63, 37)
    if before*triple != 3*kernel:
        raise ValueError('H3 boundary exponent is not certified')
    if elementary.rank_mod3(boundaries.tolist()) != 34 or data.get('H3_torsion') != [3, 3, 3]:
        raise ValueError('wrong integer boundary H3 group')
    representatives = codec.decode(data['cohomology_representatives'], 84, 3)
    if after*representatives != S.zeros(105, 3):
        raise ValueError('finite cocycle substituted for an INTEGER cocycle')
    if elementary.rank_mod3(boundaries.row_join(left*representatives).tolist()) != 37:
        raise ValueError('boundary H3 representatives are not a basis')
    fiber = S.zeros(21, 1)
    fiber[0] = 1
    if any(g*fiber != fiber for g in r_ops):
        raise ValueError('native fiber is not fixed by G')
    gamma_fiber = S.Matrix.vstack(S.zeros(21, 1), fiber, -fiber, S.zeros(21, 1))
    if after*gamma_fiber != S.zeros(105, 1):
        raise ValueError('native fiber cochain is not an integer cocycle')
    representatives = representatives.row_join(gamma_fiber)
    regular = [S.Matrix(cover.deck(np.eye(9, dtype=np.int64), 1, g).tolist()) for g in cover.G]
    _, _, (u, v, nx, ny) = matrices(regular)
    zero = S.zeros(9)
    resolution2 = S.BlockMatrix([[nx, -v, zero], [zero, u, ny]]).as_explicit()
    resolution3 = S.BlockMatrix([[u, v, zero, zero], [zero, nx, -ny, zero],
                                 [zero, zero, u, v]]).as_explicit()
    first = S.zeros(36, 18)
    first[9:18, :9], first[18:27, 9:18] = S.eye(9), S.eye(9)
    d1 = S.Matrix(cover.boundaries((), surface_model.RHO_F)[0].tolist())
    if d1*first != u.row_join(v):
        raise ValueError('resolution comparison uses the wrong native quotient')
    cases = witness.get('cases')
    if not isinstance(cases, list) or [x.get('parameter') for x in cases] != [0, -3]:
        raise ValueError('wrong cellular source cases')
    results = []
    for case, module in zip(cases, modules):
        parameter = case['parameter']
        d2 = S.Matrix(source_model.integer_data(parameter, surface)['boundary_matrix'].tolist())
        if d1*d2 != S.zeros(9, 153):
            raise ValueError('source augmented chain is inconsistent')
        generators = codec.decode(case['cellular_comparison2_generators'], 153, 3)
        comparison2 = S.Matrix.hstack(*(S.Matrix(cover.deck(np.array(generators[:, j].tolist(), dtype=np.int64), 17, g).tolist())
                                       for j in range(3) for g in cover.G))
        if d2*comparison2 != first*resolution2:
            raise ValueError('cellular comparison does not lift the resolution')
        kappa = codec.decode(case['kappa_generators'], 125, 4)
        if S.Matrix(module['basis'].tolist())*kappa != (comparison2*resolution3)[:, [0, 9, 18, 27]]:
            raise ValueError('wrong canonical cellular class')
        kappa = S.Matrix.vstack(*(kappa[:, j] for j in range(4)))
        delta2, delta3, _ = matrices([S.Matrix(x.tolist()) for x in module['ops']])
        if delta3*kappa != S.zeros(625, 1):
            raise ValueError('cellular class is not an integer cocycle')
        dual = digits([case['cohomology_dual_mod9']], 1, 500)
        if any(int(x) % 9 for x in dual*delta2) or (dual*kappa)[0] % 9 != 1:
            raise ValueError('cohomology dual does not detect the canonical generator')
        values = case.get('class_values_mod9')
        if values != [3, 0, 0, 3]:
            raise ValueError('wrong boundary-to-cellular class coefficients')
        boundary = S.Matrix(module['boundary'].tolist())
        included = S.Matrix.vstack(*(boundary*representatives[21*j:21*(j+1), :] for j in range(4)))
        fillings = digits(case['class_fillings_mod9_rows'], 375, 4)
        if any(int(x) % 9 for x in delta2*fillings-included+kappa*S.Matrix([values])):
            raise ValueError('boundary class comparison filling failed')
        if [int(x) % 9 for x in dual*included] != values:
            raise ValueError('boundary class comparison dual failed')
        results.append({'parameter': parameter, 'cellular_class_exact_order': 9,
                        'integer_boundary_H3': [3, 3, 3], 'basis_class_images_mod9': values[:3],
                        'native_fiber_gamma_image_mod9': values[-1],
                        'integer_cocycles_not_just_finite_cocycles_checked': True,
                        'primal_fillings_and_duals_checked': True})
    return results


def main():
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    witness = json.loads(Path(__file__).with_name('matsumoto_cellular_extension_witness.json').read_text())
    result = replay(witness, surface, modules)
    cases = []
    bad = deepcopy(witness)
    source_boundary = S.Matrix(source_model.integer_data(0, surface)['boundary_matrix'].tolist())
    generator_index = next(i for i in range(153) if any(source_boundary[:, i]))
    generators = codec.decode(bad['cases'][0]['cellular_comparison2_generators'], 153, 3)
    generators[generator_index, 0] += 1
    bad['cases'][0]['cellular_comparison2_generators'] = sparse(generators)
    cases.append(bad)
    bad = deepcopy(witness)
    delta2, _, _ = matrices([S.Matrix(x.tolist()) for x in modules[0]['ops']])
    filling_index = next(i for i in range(375) if any(int(x) % 9 for x in delta2[:, i]))
    original = bad['cases'][0]['class_fillings_mod9_rows'][filling_index]
    bad['cases'][0]['class_fillings_mod9_rows'][filling_index] = str((int(original[0])+1) % 9)+original[1:]
    cases.append(bad)
    bad = deepcopy(witness)
    bad['cases'][0]['class_values_mod9'][-1] = 0
    cases.append(bad)
    bad = deepcopy(witness)
    data = bad['boundary']['integral_cocycle_basis']
    for entry in data['entries']:
        if entry[1] == 0:
            entry[2] *= 3
    cases.append(bad)
    bad = deepcopy(witness)
    reps = codec.decode(bad['boundary']['cohomology_representatives'], 84, 3)
    reps[0, 0] += 3  # Mod9 cocycle, but NOT an integer cocycle: d sends it to9*fiber.
    bad['boundary']['cohomology_representatives'] = sparse(reps)
    cases.append(bad)
    bad = deepcopy(witness)
    bad['boundary']['following_minor_rows'][0] = bad['boundary']['following_minor_rows'][1]
    cases.append(bad)
    bad = deepcopy(witness)
    bad['cases'][0]['cohomology_dual_mod9'] = 'x'+bad['cases'][0]['cohomology_dual_mod9'][1:]
    cases.append(bad)
    for control, bad in enumerate(cases):
        try:
            replay(bad, surface, modules)
        except ValueError:
            pass
        else:
            raise AssertionError(f'false cellular or integral-cocycle certificate accepted: control{control}')
    print(json.dumps({'schema': 'matsumoto-cellular-extension-replay/v1', 'results': result,
                      'producer_or_cohomology_Smith_affine_solver_used_at_this_layer': False,
                      'negative_controls_passed': len(cases),
                      'remaining_generator_units_mod9': [1, 4, 7],
                      'scope': 'boundary forces 3*kappa; full kappa orbit and geometry not settled'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
