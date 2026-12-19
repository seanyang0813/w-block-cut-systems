"""Independent compact norm-line replay on the original target lattice.

Build each rational projection directly from two actual cycles and the
source pairing, without the producer's splitting, inverse or affine solver.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path

import numpy as np
import sympy as S

import matsumoto_cellular_extension_replay as cellular
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_cover as cover
import matsumoto_normalization_replay as normal


def at_three(matrix, modulus=None):
    if any(int(x.q) % 3 == 0 for x in matrix):
        raise ValueError('matrix is not integral at three')
    if modulus is None:
        return None
    return S.Matrix([[int(x.p)*pow(int(x.q), -1, modulus) % modulus for x in row]
                     for row in matrix.tolist()])


def replay(witness, module, h, extension):
    if witness.get('schema') != 'matsumoto-cellular-local-norm-line-probe/v1' or witness.get('parameter') != -3:
        raise ValueError('wrong norm-line schema or target')
    if witness.get('normalized_determinant') != '(-5+3*zeta)/7 on one labelled factor':
        raise ValueError('wrong principal unit generator')
    cases = witness.get('results')
    if not isinstance(cases, list) or [x.get('character') for x in cases] != [[1, 0], [0, 1], [1, 1], [1, 2]]:
        raise ValueError('wrong labelled character lines')
    gram = S.Matrix(module['form'].tolist())
    boundary = S.Matrix(module['boundary'].tolist())
    kappa = normal.decode(extension['kappa_generators'], 125, 4)
    flat = S.Matrix.vstack(*(kappa[:, j] for j in range(4)))
    delta2, _, _ = cellular.matrices([S.Matrix(x.tolist()) for x in module['ops']])
    dual = cellular.digits([extension['cohomology_dual_mod9']], 1, 500)
    zeta = S.Matrix([[0, -1], [1, -1]])
    eta = S.eye(2)*S.Rational(-5, 7)+zeta*S.Rational(3, 7)
    eta_inverse = S.eye(2)*S.Rational(-8, 7)-zeta*S.Rational(3, 7)
    if eta*eta_inverse != S.eye(2):
        raise ValueError('principal norm-one unit inverse failed')
    results = []
    for case in cases:
        line = normal.decode(case['norm_line_generators'], 125, 2)
        a, b = case['character']
        for g, op in zip(cover.G, module['ops']):
            if S.Matrix(op.tolist())*line != line*zeta**((a*g[0]+b*g[1]) % 3):
                raise ValueError('norm line has the wrong actual deck character')
        small_gram = line.T*gram*line
        if not small_gram.det():
            raise ValueError('degenerate norm line')
        rows = small_gram.inv()*line.T*gram
        if rows*line != S.eye(2) or rows*boundary != S.zeros(2, 21):
            raise ValueError('projection does not retain the native radical')
        projection = line*rows
        at_three(h.inv()*projection*h)
        matrix = S.eye(125)+line*(eta-S.eye(2))*rows
        inverse = S.eye(125)+line*(eta_inverse-S.eye(2))*rows
        if matrix*inverse != S.eye(125) or inverse*matrix != S.eye(125):
            raise ValueError('norm-line inverse failed')
        if matrix.T*gram*matrix != gram or matrix*boundary != boundary:
            raise ValueError('actual form or native boundary not preserved')
        for op in module['ops']:
            if matrix*S.Matrix(op.tolist()) != S.Matrix(op.tolist())*matrix:
                raise ValueError('actual norm-line map not G-equivariant')
        at_three(matrix)
        at_three(inverse)
        if case.get('globally_integral') != all(x.q == 1 for x in matrix):
            raise ValueError('false global-integrality label')
        image = S.Matrix.vstack(*((matrix*kappa)[:, j] for j in range(4)))
        image9 = at_three(image, 9)
        filling = cellular.digits(case['kappa_filling_mod9_rows'], 375, 1)
        if any(int(x) % 9 for x in delta2*filling-image9+flat):
            raise ValueError('cellular-class filling failed')
        if int((dual*image9)[0]) % 9 != 1 or case.get('cellular_unit_mod9') != 1:
            raise ValueError('cellular generator not fixed')
        results.append({'character': case['character'], 'actual_paired_native_boundary_Z3_map': True,
                        'normalized_projection_integral_at_three': True, 'cellular_unit_mod9': 1,
                        'is_global_integer_matrix': all(x.q == 1 for x in matrix)})
    return results


def main():
    base = Path(__file__).parent
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    extension = json.loads((base/'matsumoto_cellular_extension_witness.json').read_text())
    cellular.replay(extension, surface, modules)
    normalized = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    order = json.loads((base/'c3x3_conductor_witness.json').read_text())
    normal_data = normal.normalization(normalized['cases'][1], modules[1]['ops'],
                                       np.array(order['inverse_numerator_denominator9'], dtype=np.int64), 125)
    witness = json.loads((base/'matsumoto_cellular_norm_line_witness.json').read_text())
    result = replay(witness, modules[1], normal_data['basis'], extension['cases'][1])
    cases = []
    bad = deepcopy(witness)
    bad['results'][0]['character'] = [2, 0]
    cases.append(bad)
    bad = deepcopy(witness)
    line = normal.decode(bad['results'][0]['norm_line_generators'], 125, 2)
    line[0, 0] += 1
    bad['results'][0]['norm_line_generators'] = cellular.sparse(line)
    cases.append(bad)
    bad = deepcopy(witness)
    delta2, _, _ = cellular.matrices([S.Matrix(x.tolist()) for x in modules[1]['ops']])
    index = next(i for i in range(375) if any(int(x) % 9 for x in delta2[:, i]))
    old = bad['results'][0]['kappa_filling_mod9_rows'][index]
    bad['results'][0]['kappa_filling_mod9_rows'][index] = str((int(old)+1) % 9)
    cases.append(bad)
    bad = deepcopy(witness)
    bad['results'][0]['globally_integral'] = True
    cases.append(bad)
    bad = deepcopy(witness)
    bad['normalized_determinant'] = '1'
    cases.append(bad)
    for bad in cases:
        try:
            replay(bad, modules[1], normal_data['basis'], extension['cases'][1])
        except ValueError:
            pass
        else:
            raise AssertionError('false principal correction accepted')
    print(json.dumps({'schema': 'matsumoto-cellular-norm-line-replay/v1', 'results': result,
                      'negative_controls_passed': len(cases),
                      'producer_splitting_inverse_or_affine_solver_used_at_this_layer': False,
                      'scope': 'four actual local generators fix kappa; whole principal family uses ordinary procyclic proof'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
