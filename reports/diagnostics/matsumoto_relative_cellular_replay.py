"""Independent relative-k replay: integer sources first, then fillings.

No relative producer, cochain-system builder or affine solver is imported.
Fillings are evaluated as actual group-ring maps on the mapping cone.
Shared audited source/surface primitives retain their known dependencies.
"""
from __future__ import annotations

from copy import deepcopy
import hashlib
import json
from pathlib import Path

import numpy as np
import sympy as S

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal
import matsumoto_mod3_boundary_replay as source_model
import matsumoto_boundary_annulus_replay as annulus
import matsumoto_mod81_paired_replay as paired


def integral(value, rows, columns):
    if (not isinstance(value, list) or len(value) != rows or
            any(not isinstance(row, list) or len(row) != columns or
                any(type(x) is not int or abs(x) >= 2**53 for x in row) for row in value)):
        raise ValueError('malformed integral cone matrix')
    return np.array(value, dtype=np.int64)


def digits(value, length):
    if not isinstance(value, list) or len(value) != length or any(type(x) is not int or not 0 <= x < 27 for x in value):
        raise ValueError('malformed coefficient27 filling')
    return np.array(value, dtype=np.int64)


def regular(generators):
    return np.hstack([np.hstack([c.deck(generators[:, j:j+1], generators.shape[0]//9, g) for g in c.G])
                      for j in range(generators.shape[1])])


def equivariant(generators, module):
    return np.hstack([np.hstack([integer.multiply(op, generators[:, j:j+1]) for op in module['ops']])
                      for j in range(generators.shape[1])])


def at_three(matrix):
    if any(int(x.q) % 3 == 0 for x in matrix):
        raise ValueError('actual rational map is not integral at three')
    return np.array([[int(x.p)*pow(int(x.q), -1, 27) % 27 for x in row]
                     for row in matrix.tolist()], dtype=np.int64)


def exact_first_average(modules, original, normalization):
    m0, m1 = modules
    finite = [{'ops': [x % 81 for x in m['ops']], 'form': m['form'] % 81,
               'boundary': m['boundary'] % 81} for m in modules]
    paired.replay(original, finite[0], finite[1])
    residue = paired.decode(original['matrix_rows'])
    p0 = np.array(normal.decode(normalization['cases'][0]['source_boundary_left_inverse'], 21, 125).tolist(), dtype=np.int64)
    if not np.array_equal(integer.multiply(p0, m0['boundary']), np.eye(21, dtype=np.int64)):
        raise ValueError('source boundary left inverse failed')
    lift = integer.multiply(m1['boundary'], p0)+integer.multiply(residue, np.eye(125, dtype=np.int64)-integer.multiply(m0['boundary'], p0))
    if np.any((lift-residue) % 81):
        raise ValueError('boundary-exact first lift changed the residue')
    terms = [integer.multiply(integer.multiply(m1['ops'][c.G.index(((-g[0]) % 3, (-g[1]) % 3))], lift), op)
             for g, op in zip(c.G, m0['ops'])]
    if 9*max(int(np.max(np.abs(x))) for x in terms) >= 2**63:
        raise OverflowError('average sum requires arbitrary precision')
    numerator = sum(terms, np.zeros((125, 125), dtype=np.int64))
    if np.any(numerator % 9):
        raise ValueError('actual first average is not integral')
    result = numerator//9
    if np.any((result-residue) % 9) or len(c.rref(result)[1]) != 125:
        raise ValueError('wrong first-average residue or local determinant')
    if not np.array_equal(integer.multiply(result, m0['boundary']), m1['boundary']):
        raise ValueError('actual first average fails the native boundary')
    for op0, op1 in zip(m0['ops'], m1['ops']):
        if not np.array_equal(integer.multiply(result, op0), integer.multiply(op1, result)):
            raise ValueError('actual averaged deck equation failed')
    defect = integer.multiply(integer.multiply(result.T, m1['form']), result)-m0['form']
    if np.any(defect % 9):
        raise ValueError('actual first-average pairing defect is not divisible by nine')
    return result


def norm_line_maps(module, witness):
    gram, mark = S.Matrix(module['form'].tolist()), S.Matrix(module['boundary'].tolist())
    zeta = S.Matrix([[0, -1], [1, -1]])
    eta = -S.Rational(5, 7)*S.eye(2)+S.Rational(3, 7)*zeta
    result = []
    if [x.get('character') for x in witness['results']] != [[1, 0], [0, 1], [1, 1], [1, 2]]:
        raise ValueError('wrong labelled principal norm-line inputs')
    for case in witness['results']:
        line = normal.decode(case['norm_line_generators'], 125, 2)
        char = case['character']
        for g, op in zip(c.G, module['ops']):
            if S.Matrix(op.tolist())*line != line*zeta**((char[0]*g[0]+char[1]*g[1]) % 3):
                raise ValueError('actual norm line has the wrong deck character')
        small = line.T*gram*line
        if not small.det() or eta.T*small*eta != small or eta*zeta != zeta*eta:
            raise ValueError('actual norm-line unit is not unitary')
        rows = small.inv()*line.T*gram
        if rows*mark != S.zeros(2, 21):
            raise ValueError('norm-line correction does not fix the native radical')
        q = S.eye(125)+line*(eta-S.eye(2))*rows
        qi = S.eye(125)+line*(eta.inv()-S.eye(2))*rows
        reduced, reduced_inverse = at_three(q), at_three(qi)
        if not np.array_equal(reduced@reduced_inverse % 27, np.eye(125, dtype=np.int64)):
            raise ValueError('actual 3-integral norm-line inverse failed')
        result.append(('norm-line-'+str(char), reduced, 1))
    return result


def prepare():
    base = Path(__file__).parent
    surface = a.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    annulus_w = json.loads((base/'matsumoto_boundary_annulus_witness.json').read_text())
    annulus.replay(annulus_w, surface, modules)
    cellular = json.loads((base/'matsumoto_cellular_extension_witness.json').read_text())
    eye, zero = np.eye(9, dtype=np.int64), np.zeros((9, 9), dtype=np.int64)
    x, y = c.deck(eye, 1, (1, 0)), c.deck(eye, 1, (0, 1))
    u, v, nx, ny = x-eye, y-eye, eye+x+x@x, eye+y+y@y
    p1 = np.hstack((u, v))
    p2 = np.block([[nx, -v, zero], [zero, u, ny]])
    p3 = np.block([[u, v, zero, zero], [zero, nx, -ny, zero], [zero, zero, u, v]])
    p4 = np.block([[nx, -v, zero, zero, zero], [zero, u, ny, zero, zero],
                   [zero, zero, nx, -v, zero], [zero, zero, zero, u, ny]])
    if np.any(p1@p2) or np.any(p2@p3) or np.any(p3@p4):
        raise ValueError('cyclic resolution chain square failed')
    d1, face = c.boundaries((c.RELATOR,), a.RHO_F)
    dy2 = np.block([[face, np.zeros((36, 36), dtype=np.int64)], [zero, d1]])
    dy3 = np.vstack((zero, face))
    q1 = np.zeros((18, 45), dtype=np.int64)
    q1[:, 9:18], q1[:, 18:27], q1[:, 27:36] = np.vstack((eye, zero)), np.vstack((zero, eye)), np.vstack((eye, x))
    if not np.array_equal(p1@q1, np.hstack((d1, zero))):
        raise ValueError('native boundary-to-BG one-skeleton failed')
    original = json.loads((base/'matsumoto_mod81_native_boundary_paired_witness.json').read_text())
    normalized = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    first = exact_first_average(modules, original, normalized)
    maps = [('first-average', first % 27, 0)]+norm_line_maps(modules[1], json.loads((base/'matsumoto_cellular_norm_line_witness.json').read_text()))
    return {'base': base, 'surface': surface, 'modules': modules, 'annulus': annulus_w,
            'cellular': cellular, 'p2': p2, 'p3': p3, 'p4': p4,
            'dy2': dy2, 'dy3': dy3, 'q1': q1, 'maps': maps,
            'first_hash': hashlib.sha256(json.dumps(first.tolist(), separators=(',', ':')).encode('ascii')).hexdigest()}


def replay(witness, data):
    if witness.get('schema') != 'matsumoto-relative-cellular-probe/v1' or witness.get('modulus') != 27:
        raise ValueError('wrong relative schema or safe modulus')
    if witness.get('resolution') != 'cyclic tensor, degree n ordered x-degree n-j and y-degree j':
        raise ValueError('wrong relative resolution convention')
    if witness.get('first_average_sha256') != data['first_hash']:
        raise ValueError('wrong actual first-average binding')
    bindings = witness.get('source_bindings')
    files = ('matsumoto_boundary_annulus_witness.json', 'matsumoto_cellular_extension_witness.json',
             'matsumoto_cellular_norm_line_witness.json', 'matsumoto_mod81_native_boundary_paired_witness.json',
             'matsumoto_global_normalization_witness.json')
    if not isinstance(bindings, dict) or set(bindings) != set(files):
        raise ValueError('wrong relative input bindings')
    for name in files:
        if bindings[name] != hashlib.sha256((data['base']/name).read_bytes()).hexdigest():
            raise ValueError('relative input changed')
    q2 = regular(integral(witness.get('q2_generators'), 27, 5))
    if not np.array_equal(data['p2']@q2, data['q1']@data['dy2']) or np.any(q2[:, 9:]) or np.any(q2@data['dy3']):
        raise ValueError('integral boundary resolution comparison failed')
    cases = witness.get('classes')
    if (not isinstance(cases, list) or len(cases) != 2 or
            any(not isinstance(x, dict) or type(x.get('parameter')) is not int for x in cases) or
            [x.get('parameter') for x in cases] != [0, -3]):
        raise ValueError('wrong relative source classes')
    classes = []
    for i, case in enumerate(cases):
        module = data['modules'][i]
        d2 = source_model.integer_data(case['parameter'], data['surface'])['boundary_matrix']
        a1 = np.zeros((36, 18), dtype=np.int64)
        a1[9:18, :9], a1[18:27, 9:] = np.eye(9, dtype=np.int64), np.eye(9, dtype=np.int64)
        a2 = regular(np.array(normal.decode(data['cellular']['cases'][i]['cellular_comparison2_generators'], 153, 3).tolist(), dtype=np.int64))
        if not np.array_equal(integer.multiply(d2, a2), a1@data['p2']):
            raise ValueError('integral canonical source comparison failed')
        h1 = regular(integral(case.get('h1_generators'), 153, 5))
        i1 = np.hstack((np.eye(36, dtype=np.int64), np.zeros((36, 9), dtype=np.int64)))
        if not np.array_equal(integer.multiply(d2, h1), i1-a1@data['q1']):
            raise ValueError('integral one-skeleton homotopy failed')
        i2 = np.zeros((153, 45), dtype=np.int64)
        i2[144:, :9] = np.eye(9, dtype=np.int64)
        source_v = np.array(data['annulus']['cases'][i]['mixed_generator_images'], dtype=np.int64)
        i2[:, 9:] = integer.multiply(module['basis'], equivariant(source_v, module))
        if not np.array_equal(integer.multiply(d2, i2), i1@data['dy2']) or np.any(integer.multiply(i2, data['dy3'])):
            raise ValueError('actual integral boundary chain map failed')
        phi = equivariant(integral(case.get('phi_generators'), 125, 5), module)
        raw = integer.multiply(module['basis'], phi)
        expected = integer.multiply(a2, q2)+integer.multiply(h1, data['dy2'])-i2
        if not np.array_equal(raw, expected) or np.any(integer.multiply(d2, raw)) or np.any(integer.multiply(raw, data['dy3'])):
            raise ValueError('relative source is not the specified INTEGER cocycle')
        kappa = equivariant(np.array(normal.decode(data['cellular']['cases'][i]['kappa_generators'], 125, 4).tolist(), dtype=np.int64), module)
        if not np.array_equal(integer.multiply(module['basis'], kappa), integer.multiply(a2, data['p3'])) or np.any(integer.multiply(kappa, data['p4'])):
            raise ValueError('relative class has the wrong canonical integer absolute component')
        classes.append({'kappa': kappa % 27, 'phi': phi % 27})
    results = witness.get('results')
    if not isinstance(results, list) or len(results) != 5 or [x.get('map') for x in results] != [x[0] for x in data['maps']]:
        raise ValueError('wrong actual comparison maps or order')
    checks = []
    target = classes[1]
    for result, (name, matrix, index) in zip(results, data['maps']):
        if result.get('modulus') != 27 or result.get('relative_surface_filling_exists') is not True or result.get('relative_cross_filling_exists') is not True:
            raise ValueError('relative positive filling is not asserted')
        filling = digits(result.get('surface_filling'), 875)
        beta = equivariant(filling[:375].reshape(3, 125).T, data['modules'][1]) % 27
        psi = np.column_stack((filling[375:].reshape(4, 125).T, digits(result.get('cross_filling'), 125)))
        psi = equivariant(psi, data['modules'][1]) % 27
        source = classes[index]
        if np.any((integer.multiply(beta, data['p3'])-integer.multiply(matrix, source['kappa'])+target['kappa']) % 27):
            raise ValueError('actual relative absolute-component filling failed')
        if np.any((integer.multiply(beta, q2)-integer.multiply(psi, data['dy2'])-integer.multiply(matrix, source['phi'])+target['phi']) % 27):
            raise ValueError('actual relative boundary-component filling failed')
        checks.append({'map': name, 'modulus': 27, 'both_cone_components_checked': True,
                       'integer_source_cocycles_checked_before_reduction': True})
    return checks


def main():
    base = Path(__file__).parent
    witness = json.loads((base/'matsumoto_relative_cellular_witness.json').read_text())
    data = prepare()
    checks = replay(witness, data)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unregistered'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['modulus'] = 9; bad_cases.append(bad)
    bad = deepcopy(witness); bad['q2_generators'] = []; bad_cases.append(bad)
    bad = deepcopy(witness); bad['classes'][0]['phi_generators'][0][0] += 27; bad_cases.append(bad)
    column = None
    for i in range(375):
        unit = np.zeros((125, 3), dtype=np.int64); unit[i % 125, i//125] = 1
        if np.any(equivariant(unit, data['modules'][1])@data['p3'] % 27):
            column = i; break
    assert column is not None
    bad = deepcopy(witness); bad['results'][0]['surface_filling'][column] = (bad['results'][0]['surface_filling'][column]+1) % 27; bad_cases.append(bad)
    eye = np.eye(125, dtype=np.int64)
    column = next(i for i in range(125) if any(np.any((op[:, i]-eye[:, i]) % 27) for op in data['modules'][1]['ops']))
    bad = deepcopy(witness); bad['results'][0]['cross_filling'][column] = (bad['results'][0]['cross_filling'][column]+1) % 27; bad_cases.append(bad)
    bad = deepcopy(witness); bad['results'][1]['map'] = 'unregistered'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['classes'][0]['h1_generators'][0][0] += 1; bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad, data)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid relative-class witness accepted')
    print(json.dumps({'schema': 'matsumoto-relative-cellular-replay/v1', 'checks': checks,
                      'negative_controls_passed': len(bad_cases), 'producer_or_affine_solver_imported': False,
                      'scope': 'actual integral cocycles and finite cone identities; detection/global/geometric arguments are ordinary proofs'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
