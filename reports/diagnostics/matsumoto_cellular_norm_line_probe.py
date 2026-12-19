"""Actual local paired norm-line automorphisms and their cellular action.

Exact rational matrices with denominators prime to3 define genuine Z3 maps.
This is a local probe, NOT a global integral automorphism certificate.
"""
from __future__ import annotations

import json
from math import lcm
from pathlib import Path
import sys

import numpy as np
import sympy as S

import matsumoto_cellular_extension_replay as cellular
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal
import matsumoto_prime_power_core as finite_solver


def regular(real, zeta):
    result = S.zeros(24)
    for i in range(12):
        for j in range(12):
            a, b = real[i, j], zeta[i, j]
            result[2*i, 2*j], result[2*i, 2*j+1] = a, -b
            result[2*i+1, 2*j], result[2*i+1, 2*j+1] = b, a-b
    return result


def residue(matrix, modulus=9):
    if any(int(x.q) % 3 == 0 for x in matrix):
        raise ValueError('rational matrix is not integral at three')
    return np.array([[int(x.p)*pow(int(x.q), -1, modulus) % modulus for x in row]
                     for row in matrix.tolist()], dtype=np.int64)


def build():
    base = Path(__file__).parent
    normalized = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    forms = json.loads((base/'matsumoto_eisenstein_forms_witness.json').read_text())['cases'][1]
    extension = json.loads((base/'matsumoto_cellular_extension_witness.json').read_text())['cases'][1]
    order = json.loads((base/'c3x3_conductor_witness.json').read_text())
    q = np.array(order['inverse_numerator_denominator9'], dtype=np.int64)
    surface = surface_model.covered_fiber()
    module = integer.source(-3, surface)
    certificate = normalized['cases'][1]
    normal_m = normal.normalization(certificate, module['ops'], q, 125)
    boundary_h = normal.decode(normalized['boundary_normalization']['nine_times_normalized_basis'], 21, 21)
    marked = normal_m['inverse']*S.Matrix(module['boundary'].tolist())*boundary_h
    boundary_coordinates = normal.decode(certificate['boundary_coordinate_matrix'], 21, 21)
    radical = marked*boundary_coordinates.inv()
    complement = [i for i in range(125) if i not in certificate['boundary_primitive_chart_rows']]
    section = S.eye(125)[:, complement]
    trivial = normal.decode(forms['trivial_component_basis'], 104, 8)
    columns = [radical, normal_m['actions'][0]*section*trivial]
    for component, index in zip(forms['components'], (1, 3, 5, 7)):
        vectors = normal.decode(component['o_generators_in_quotient'], 104, 12)
        lifts = normal_m['actions'][index]*section*vectors
        images = normal_m['actions'][index+1]*lifts
        columns.extend(column for j in range(12) for column in (lifts[:, j], images[:, j]))
    splitting = S.Matrix.hstack(*columns)
    assert all(x.q == 1 for x in splitting) and abs(splitting.det()) == 1
    source_change = normal_m['basis']*splitting
    source_inverse = source_change.inv()
    kappa = normal.decode(extension['kappa_generators'], 125, 4)
    kappa_flat = S.Matrix.vstack(*(kappa[:, j] for j in range(4)))
    dual = cellular.digits([extension['cohomology_dual_mod9']], 1, 500)
    delta, _, _ = cellular.matrices([S.Matrix(x.tolist()) for x in module['ops']])
    gram = S.Matrix(module['form'].tolist())
    boundary = S.Matrix(module['boundary'].tolist())
    results = []
    for number, component in enumerate(forms['components']):
        real = normal.decode(component['hermitian_real_numerator'], 12, 12)
        zeta = normal.decode(component['hermitian_zeta_numerator'], 12, 12)
        index = next(i for i in range(12) if real[i, i] % 3)
        p, r = S.zeros(12), S.zeros(12)
        for j in range(12):
            p[index, j], r[index, j] = real[j, index]/real[index, index], zeta[j, index]/real[index, index]
        a, b = S.Rational(-5, 7), S.Rational(3, 7)
        first = S.eye(12)+(a-1)*p-b*r
        second = (a-1)*r+b*p-b*r
        unitary = S.eye(125)
        offset = 29+24*number
        unitary[offset:offset+24, offset:offset+24] = regular(first, second)
        matrix = source_change*unitary*source_inverse
        line = source_change[:, offset+2*index:offset+2*index+2]
        projection_rows = (line.T*gram*line).inv()*line.T*gram
        change = S.Matrix([[a-1, -b], [b, a-b-1]])
        assert matrix == S.eye(125)+line*change*projection_rows
        normalized_projection = normal_m['inverse']*line*projection_rows*normal_m['basis']
        residue(normalized_projection)
        inverse = matrix.inv()
        assert matrix.T*gram*matrix == gram and matrix*boundary == boundary
        assert matrix*inverse == inverse*matrix == S.eye(125)
        assert all(matrix*S.Matrix(op.tolist()) == S.Matrix(op.tolist())*matrix for op in module['ops'])
        reduced, back = residue(matrix), residue(inverse)
        assert np.array_equal(integer.multiply(reduced, back) % 9, np.eye(125, dtype=np.int64))
        image = S.Matrix.vstack(*((matrix*kappa)[:, j] for j in range(4)))
        coefficient = int((dual*S.Matrix(residue(image).tolist()))[0]) % 9
        rhs = (residue(image)-coefficient*np.array((kappa_flat % 9).tolist(), dtype=np.int64)) % 9
        filling, details = finite_solver.affine(np.array((delta % 9).tolist(), dtype=np.int64), rhs, 9)
        assert filling is not None
        assert all(x.q == 1 and abs(x) < 2**53 for x in line)
        results.append({'character': component['character'], 'cellular_unit_mod9': coefficient,
                        'norm_line_generators': cellular.sparse(line),
                        'kappa_filling_mod9_rows': [''.join(str(int(x)) for x in row) for row in filling.tolist()],
                        'exact_rational_paired_native_boundary_checks': True,
                        'three_integral_matrix_and_inverse': True,
                        'globally_integral': all(x.q == 1 for x in matrix),
                        'filling_ranks': details['unit_ranks']})
    return {'schema': 'matsumoto-cellular-local-norm-line-probe/v1',
                      'parameter': -3, 'normalized_determinant': '(-5+3*zeta)/7 on one labelled factor',
                      'results': results, 'scope': 'actual Z3 paired maps fixing kappa; not global integer maps'}


def main():
    witness = build()
    if '--summary' in sys.argv:
        witness = {'parameter': -3, 'results': [{k: v for k, v in row.items() if k not in (
            'norm_line_generators', 'kappa_filling_mod9_rows')} for row in witness['results']]}
    print(json.dumps(witness, indent=None if '--compact' in sys.argv else 2,
                     separators=(',', ':') if '--compact' in sys.argv else None, sort_keys=True))


if __name__ == '__main__':
    main()
