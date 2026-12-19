"""Actual integral relative-k cocycles and a safe coefficient27 probe.

Discovery code. It may use a finite affine solver; independent replay is
required before promoting successful fillings to a verified comparison.
No boundary-relative homotopy or smooth equivalence follows here.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal
import matsumoto_mod3_boundary_replay as source_model
import matsumoto_boundary_annulus_replay as annulus
import matsumoto_boundary_first_average as average
import matsumoto_cellular_norm_line_replay as normline
import matsumoto_prime_power_core as finite_solver


def resolution():
    eye, zero = np.eye(9, dtype=np.int64), np.zeros((9, 9), dtype=np.int64)
    x, y = (c.deck(eye, 1, g) for g in ((1, 0), (0, 1)))
    u, v, nx, ny = x-eye, y-eye, eye+x+x@x, eye+y+y@y
    result = [None, np.hstack((u, v)),
              np.block([[nx, -v, zero], [zero, u, ny]]),
              np.block([[u, v, zero, zero], [zero, nx, -ny, zero], [zero, zero, u, v]]),
              np.block([[nx, -v, zero, zero, zero], [zero, u, ny, zero, zero],
                        [zero, zero, nx, -v, zero], [zero, zero, zero, u, ny]])]
    for degree in range(2, 5):
        assert not np.any(result[degree-1]@result[degree])
    return result


def regular_extension(generators):
    blocks = generators.shape[0]//9
    return np.hstack([np.hstack([c.deck(generators[:, j:j+1], blocks, g) for g in c.G])
                      for j in range(generators.shape[1])])


def module_extension(generators, module):
    return np.hstack([np.hstack([integer.multiply(op, generators[:, j:j+1]) for op in module['ops']])
                      for j in range(generators.shape[1])])


def integral_lift(boundary, rhs):
    columns, rows = c.rref(boundary)[1], c.rref(boundary.T)[1]
    minor = S.Matrix(boundary[np.ix_(rows, columns)].tolist())
    if abs(minor.det()) != 1:
        raise ValueError('required chain-filling minor is not a unit')
    identities = list(range(0, rhs.shape[1], 9))
    selected = minor.inv()*S.Matrix(rhs[np.ix_(rows, identities)].tolist())
    if any(x.q != 1 or abs(x) >= 2**63 for x in selected):
        raise ValueError('nonintegral or oversized chain filling')
    generators = np.zeros((boundary.shape[1], len(identities)), dtype=np.int64)
    generators[columns] = np.array(selected.tolist(), dtype=np.int64)
    result = regular_extension(generators)
    if not np.array_equal(integer.multiply(boundary, result), rhs):
        raise ValueError('integral equivariant chain-filling equation failed')
    return result


def coefficient_matrix(chain, module):
    """Precomposition on Hom_Lambda(-,M), with the native left action."""
    inputs, outputs = chain.shape[0]//9, chain.shape[1]//9
    result = np.zeros((125*outputs, 125*inputs), dtype=np.int64)
    for i in range(inputs):
        for j in range(outputs):
            result[125*j:125*j+125, 125*i:125*i+125] = sum(
                (int(chain[9*i+k, 9*j])*op for k, op in enumerate(module['ops'])),
                np.zeros((125, 125), dtype=np.int64))
    return result


def common_boundary(surface):
    d1, face = c.boundaries((c.RELATOR,), surface_model.RHO_F)
    dy2 = np.block([[face, np.zeros((36, 36), dtype=np.int64)],
                   [np.zeros((9, 9), dtype=np.int64), d1]])
    dy3 = np.vstack((np.zeros((9, 9), dtype=np.int64), face))
    p = resolution()
    q1 = np.zeros((18, 45), dtype=np.int64)
    q1[:9, 9:18] = np.eye(9, dtype=np.int64)
    q1[9:, 18:27] = np.eye(9, dtype=np.int64)
    q1[:9, 27:36] = np.eye(9, dtype=np.int64)
    q1[9:, 27:36] = c.deck(np.eye(9, dtype=np.int64), 1, (1, 0))
    assert np.array_equal(p[1]@q1, np.hstack((d1, np.zeros((9, 9), dtype=np.int64))))
    q2 = integral_lift(p[2], q1@dy2)
    assert not np.any(q2[:, 9:]) and not np.any(q2@dy3)
    return {'resolution': p, 'dy2': dy2, 'dy3': dy3, 'q1': q1, 'q2': q2}


def relative_class(parameter, module, case, annulus_case, surface, boundary):
    raw = source_model.integer_data(parameter, surface)
    d2 = raw['boundary_matrix']
    a1 = np.zeros((36, 18), dtype=np.int64)
    a1[9:18, :9] = np.eye(9, dtype=np.int64)
    a1[18:27, 9:] = np.eye(9, dtype=np.int64)
    lifts = normal.decode(case['cellular_comparison2_generators'], 153, 3)
    a2 = regular_extension(np.array(lifts.tolist(), dtype=np.int64))
    if not np.array_equal(integer.multiply(d2, a2), a1@boundary['resolution'][2]):
        raise ValueError('source cellular comparison square failed')
    i1 = np.hstack((np.eye(36, dtype=np.int64), np.zeros((36, 9), dtype=np.int64)))
    h1 = integral_lift(d2, i1-a1@boundary['q1'])
    mixed = module_extension(np.array(annulus_case['mixed_generator_images'], dtype=np.int64), module)
    i2 = np.zeros((153, 45), dtype=np.int64)
    i2[144:, :9] = np.eye(9, dtype=np.int64)
    i2[:, 9:] = integer.multiply(module['basis'], mixed)
    assert np.array_equal(integer.multiply(d2, i2), i1@boundary['dy2'])
    assert not np.any(integer.multiply(i2, boundary['dy3']))
    phi = integer.multiply(a2, boundary['q2'])+integer.multiply(h1, boundary['dy2'])-i2
    if np.any(integer.multiply(d2, phi)) or np.any(integer.multiply(phi, boundary['dy3'])):
        raise ValueError('relative boundary cochain is not an INTEGER cocycle')
    coordinates = phi[module['free']]
    if not np.array_equal(integer.multiply(module['basis'], coordinates), phi):
        raise ValueError('relative cocycle is not in the whole integer cycle lattice')
    kappa = np.array(normal.decode(case['kappa_generators'], 125, 4).tolist(), dtype=np.int64)
    actual_kappa = integer.multiply(a2, boundary['resolution'][3])[np.ix_(module['free'], [0, 9, 18, 27])]
    if not np.array_equal(kappa, actual_kappa):
        raise ValueError('relative cocycle does not use the canonical integer generator')
    delta3 = coefficient_matrix(boundary['resolution'][4], module)
    if np.any(integer.multiply(delta3, kappa.T.reshape(-1, 1))):
        raise ValueError('absolute component is not an integer cocycle')
    return {'kappa': kappa, 'phi': coordinates[:, [0, 9, 18, 27, 36]],
            'h1_generators': h1[:, [0, 9, 18, 27, 36]]}


def actual_norm_lines(module, witness):
    gram = S.Matrix(module['form'].tolist())
    eta = S.Matrix([[-S.Rational(5, 7), -S.Rational(3, 7)],
                    [S.Rational(3, 7), -S.Rational(8, 7)]])
    result = []
    for case in witness['results']:
        line = normal.decode(case['norm_line_generators'], 125, 2)
        small = line.T*gram*line
        q = S.eye(125)+line*(eta-S.eye(2))*small.inv()*line.T*gram
        result.append((case['character'], np.array(normline.at_three(q, 27).tolist(), dtype=np.int64)))
    return result


def build(progress=False):
    base = Path(__file__).parent
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    annulus_witness = json.loads((base/'matsumoto_boundary_annulus_witness.json').read_text())
    annulus.replay(annulus_witness, surface, modules)
    cellular = json.loads((base/'matsumoto_cellular_extension_witness.json').read_text())
    boundary = common_boundary(surface)
    classes = [relative_class(s, m, cc, ac, surface, boundary)
               for s, m, cc, ac in zip((0, -3), modules, cellular['cases'], annulus_witness['cases'])]
    if progress:
        print('integral relative cocycles and all source chain squares PASS', file=sys.stderr, flush=True)
    original = json.loads((base/'matsumoto_mod81_native_boundary_paired_witness.json').read_text())
    normalization = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    t = average.first_average(modules, original, normalization)
    maps = [('first-average', t % 27, classes[0])]
    for character, q in actual_norm_lines(modules[1], json.loads((base/'matsumoto_cellular_norm_line_witness.json').read_text())):
        maps.append(('norm-line-'+str(character), q, classes[1]))
    delta = coefficient_matrix(boundary['resolution'][3], modules[1])
    pullback = coefficient_matrix(boundary['q2'][:, :9], modules[1])
    dy1 = coefficient_matrix(boundary['dy2'], modules[1])
    surface_delta = dy1[:125, :500]
    cross_delta = dy1[125:, 500:]
    system = np.block([[delta, np.zeros((500, 500), dtype=np.int64)], [pullback, -surface_delta]]) % 27
    right_surface, right_cross = [], []
    for name, matrix, source in maps:
        k = (matrix@source['kappa']-classes[1]['kappa']) % 27
        f = (matrix@source['phi']-classes[1]['phi']) % 27
        right_surface.append(np.vstack((k.T.reshape(-1, 1), f[:, :1])))
        right_cross.append(f[:, 1:].T.reshape(-1, 1))
    surface_rhs, cross_rhs = np.hstack(right_surface), np.hstack(right_cross)
    surface_filling, surface_details = finite_solver.affine(system, surface_rhs, 27)
    if progress:
        print('relative surface system: '+str(surface_details), file=sys.stderr, flush=True)
    cross_filling, cross_details = finite_solver.affine(-cross_delta % 27, cross_rhs, 27)
    if progress:
        print('relative cross system: '+str(cross_details), file=sys.stderr, flush=True)
    results = []
    for i, (name, _, _) in enumerate(maps):
        result = {'map': name, 'modulus': 27,
                  'relative_surface_filling_exists': surface_filling is not None,
                  'relative_cross_filling_exists': cross_filling is not None}
        if surface_filling is not None:
            result['surface_filling'] = surface_filling[:, i].tolist()
        if cross_filling is not None:
            result['cross_filling'] = cross_filling[:, i].tolist()
        results.append(result)
    return {'schema': 'matsumoto-relative-cellular-probe/v1', 'modulus': 27,
            'resolution': 'cyclic tensor, degree n ordered x-degree n-j and y-degree j',
            'source_bindings': {name: hashlib.sha256((base/name).read_bytes()).hexdigest() for name in (
                'matsumoto_boundary_annulus_witness.json', 'matsumoto_cellular_extension_witness.json',
                'matsumoto_cellular_norm_line_witness.json', 'matsumoto_mod81_native_boundary_paired_witness.json',
                'matsumoto_global_normalization_witness.json')},
            'first_average_sha256': hashlib.sha256(json.dumps(t.tolist(), separators=(',', ':')).encode('ascii')).hexdigest(),
            'q2_generators': boundary['q2'][:, [0, 9, 18, 27, 36]].tolist(),
            'classes': [{'parameter': s, 'phi_generators': cc['phi'].tolist(),
                         'h1_generators': cc['h1_generators'].tolist()} for s, cc in zip((0, -3), classes)],
            'results': results, 'surface_solver': surface_details, 'cross_solver': cross_details,
            'claim_status': 'discovery with exact integer source cocycles; independent replay required',
            'scope': 'relative-k comparison only, not full boundary homotopy or smooth equivalence'}


def main():
    result = build(progress='--summary' in sys.argv)
    if '--summary' in sys.argv:
        result = {**{key: result[key] for key in ('schema', 'surface_solver', 'cross_solver', 'claim_status', 'scope')},
                  'results': [{key: value for key, value in item.items() if not key.endswith('_filling')}
                              for item in result['results']]}
    print(json.dumps(result, sort_keys=True,
                     separators=(',', ':') if '--compact' in sys.argv else None,
                     indent=None if '--compact' in sys.argv else 2))


if __name__ == '__main__':
    main()
