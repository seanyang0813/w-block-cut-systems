"""Direct replay of global O-bases and actual fractional Hermitian forms.

Does not import the producer or use Hermite/Smith/Euclid/LLL at this layer.
Shared source and normalization checkers retain their disclosed dependencies.
No assertion about global conductor-gluing or geometric realization is made.
"""
from __future__ import annotations

from copy import deepcopy
import json
from math import gcd
from pathlib import Path

import numpy as np
import sympy as S

import c3x3_conductor_replay as order_checker
import matsumoto_covered_fiber_pairing as source_surface
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal


def signature(matrix):
    """Exact symmetric elimination, including isotropic 2x2 pivots."""
    if matrix != matrix.T:
        raise ValueError('signature input not symmetric')
    matrix = matrix.copy()
    positive = negative = 0
    while matrix.rows:
        pivot = next((i for i in range(matrix.rows) if matrix[i, i]), None)
        if pivot is not None:
            value = matrix[pivot, pivot]
            positive += int(bool(value > 0))
            negative += int(bool(value < 0))
            rest = [i for i in range(matrix.rows) if i != pivot]
            vector = matrix[rest, pivot]
            matrix = matrix[rest, rest]-vector*vector.T/value
        else:
            pair = next(((i, j) for i in range(matrix.rows) for j in range(i+1, matrix.rows)
                         if matrix[i, j]), None)
            if pair is None:
                return positive, negative, matrix.rows
            rest = [i for i in range(matrix.rows) if i not in pair]
            cross = matrix[rest, list(pair)]
            matrix = matrix[rest, rest]-cross*matrix[list(pair), list(pair)].inv()*cross.T
            positive += 1
            negative += 1
    return positive, negative, 0


def pair_product(left, right):
    a, b = left
    c, d = right
    return a*c-b*d, a*d+b*c-b*d


def standard_model():
    """Check the proposed common model; actual isometry is an ordinary proof."""
    real, zeta = S.diag(*([-1]*8+[0]*4)), S.zeros(12)
    for i in (8, 10):
        real[i, i+1], real[i+1, i] = 1, 2
        zeta[i, i+1], zeta[i+1, i] = -1, 1
    regular = (real.row_join(-zeta)).col_join(zeta.row_join(real-zeta))
    trace = S.zeros(24)
    for i in range(12):
        for j in range(12):
            trace[2*i, 2*j] = trace[2*i+1, 2*j+1] = 2*real[i, j]-zeta[i, j]
            trace[2*i+1, 2*j] = -real[i, j]-zeta[i, j]
            trace[2*i, 2*j+1] = -real[i, j]+2*zeta[i, j]
    assert regular.det() == 81 and signature(trace) == (4, 20, 0)
    assert order_checker.rank_mod3((real+zeta).tolist()) == 8
    assert all(x.q == 1 for x in 3*regular.inv())
    return {'scaled_form': '-I8 orthogonal H_lambda orthogonal H_lambda',
            'scaled_determinant': 9, 'signature': [2, 10], 'rank_mod_lambda': 8,
            'actual_global_standardization_is_ordinary_proof_not_matrix_certificate': True}


def conjugate(value):
    a, b = value
    return a-b, -b


def scalar_product(scalar, value):
    a, b = scalar
    c, d = value
    return a*c-b*d, a*d+b*c-b*d


def quasi_reflection_controls(real, zeta):
    """Exact support for the ordinary local determinant-correction lemma."""
    index = next((i for i in range(12) if real[i, i] % 3), None)
    if index is None:
        raise ValueError('no actual 3-adic unit-norm basis vector')
    length = real[index, index]
    p, q = S.zeros(12), S.zeros(12)
    for j in range(12):
        p[index, j], q[index, j] = real[j, index]/length, zeta[j, index]/length
    if pair_product((p, q), (p, q)) != (p, q):
        raise ValueError('norm-line projection not idempotent')
    if pair_product((p.T, q.T), (real, zeta)) != pair_product((real, zeta), conjugate((p, q))):
        raise ValueError('norm-line projection not self-adjoint')
    if any(int(x.q) % 3 == 0 for matrix in (p, q) for x in matrix):
        raise ValueError('projection not integral at three')
    roots = [(s*a, s*b) for s in (-1, 1) for a, b in ((1, 0), (0, 1), (-1, -1))]
    cayley = []
    for t in (3, 9, 27):
        # tau=1+2*zeta has square -3.  (1+t*tau)/(1-t*tau).
        cayley.append((S.Rational(1-3*t*t+2*t, 1+3*t*t), S.Rational(4*t, 1+3*t*t)))
    for a, b in roots+cayley:
        u, v = scalar_product((a-1, b), (p, q))
        u += S.eye(12)
        image = pair_product(pair_product((u.T, v.T), (real, zeta)), conjugate((u, v)))
        if image != (real, zeta):
            raise ValueError('quasi-reflection does not preserve the Hermitian form')
        # P is an idempotent of rank one over E; R=I+(delta-1)P
        # therefore has determinant delta. Check its actual line action too.
        if u[index, index] != a or v[index, index] != b:
            raise ValueError('wrong determinant-line action')
    # The conductor-level lemma must NOT be generalized to all levels.
    # The first Cayley determinant has lambda-distance exactly3 to1,
    # and less than5 to EVERY global norm-one unit. Thus it cannot be
    # the determinant reduction of a global automorphism modulo lambda^5.
    a, b = cayley[0]
    distances = []
    for c, d in roots:
        x, y = a-c, b-d
        value = S.Rational(x*x-x*y+y*y)
        numerator, denominator = int(value.p), int(value.q)
        exponent = 0
        while numerator % 3 == 0:
            numerator //= 3
            exponent += 1
        while denominator % 3 == 0:
            denominator //= 3
            exponent -= 1
        distances.append(exponent)
    if max(distances) != 3 or any(v >= 5 for v in distances):
        raise ValueError('false arbitrary-depth approximation control')
    return {'unit_norm_basis_index': index, 'scaled_unit_norm': int(length),
            'exact_quasi_reflection_controls': len(roots)+len(cayley),
            'global_unitary_surjectivity_mod_lambda5_is_false': True,
            'congruence_det_surjectivity_is_ordinary_proof_not_finite_test': True}


def quotient(module, certificate, boundary_h, q):
    data = normal.normalization(certificate, module['ops'], q, 125)
    marked = data['inverse']*S.Matrix(module['boundary'].tolist())*boundary_h
    boundary_coordinates = normal.decode(certificate['boundary_coordinate_matrix'], 21, 21)
    radical = marked*boundary_coordinates.inv()
    chart = certificate['boundary_primitive_chart_rows']
    complement = [i for i in range(125) if i not in chart]
    basis = radical.row_join(S.eye(125)[:, complement])
    if any(x.q != 1 for x in basis) or abs(basis.det()) != 1:
        raise ValueError('saturated-boundary quotient not a global integer basis')
    inverse = basis.inv()
    form = basis.T*data['basis'].T*S.Matrix(module['form'].tolist())*data['basis']*basis/81
    if form[:21, :] != S.zeros(21, 125) or form[:, :21] != S.zeros(125, 21):
        raise ValueError('boundary not the paired radical')
    actions = [(inverse*g*basis)[21:, 21:] for g in data['actions']]
    if any(x.q != 1 for action in actions for x in action):
        raise ValueError('quotient maximal-order action is not integral')
    return form[21:, 21:], actions


def replay(witness, modules, normalized, q, boundary_h):
    if witness.get('schema') != 'matsumoto-normalized-eisenstein-forms/v1':
        raise ValueError('wrong Hermitian form schema')
    if witness.get('convention') != 'linear first variable; zeta^2+zeta+1=0; B=Tr(h)':
        raise ValueError('wrong Hermitian convention')
    cases = witness.get('cases')
    if not isinstance(cases, list) or [x.get('parameter') for x in cases] != [0, -3]:
        raise ValueError('wrong parameters')
    results = []
    for case, module, certificate in zip(cases, modules, normalized['cases']):
        form, actions = quotient(module, certificate, boundary_h, q)
        trivial = normal.decode(case['trivial_component_basis'], 104, 8)
        if actions[0]*trivial != trivial:
            raise ValueError('wrong trivial character basis')
        if normal.decode(case['trivial_component_gram_denominator9'], 8, 8) != 9*trivial.T*form*trivial:
            raise ValueError('wrong fixed component Gram matrix')
        columns = [trivial]
        components = case.get('components')
        characters = [[1, 0], [0, 1], [1, 1], [1, 2]]
        if not isinstance(components, list) or [x.get('character') for x in components] != characters:
            raise ValueError('wrong labelled character factors')
        summaries = []
        for component, index in zip(components, (1, 3, 5, 7)):
            vectors = normal.decode(component['o_generators_in_quotient'], 104, 12)
            images = actions[index+1]*vectors
            if actions[index]*vectors != vectors or actions[index+1]*images+images+vectors != S.zeros(104, 12):
                raise ValueError('wrong Eisenstein module generators')
            columns.extend(column for j in range(12) for column in (vectors[:, j], images[:, j]))
            denominator = component.get('hermitian_denominator')
            if type(denominator) is not int or denominator != 9:
                raise ValueError('wrong fractional-form denominator')
            real = normal.decode(component['hermitian_real_numerator'], 12, 12)
            zeta = normal.decode(component['hermitian_zeta_numerator'], 12, 12)
            if real != real.T-zeta.T or zeta != -zeta.T:
                raise ValueError('not a Hermitian matrix')
            if (2*real-zeta)/denominator != vectors.T*form*vectors:
                raise ValueError('trace-form equation failed')
            if (-real-zeta)/denominator != images.T*form*vectors:
                raise ValueError('zeta trace-form equation failed')
            pair_basis = S.Matrix.hstack(*(column for j in range(12) for column in (vectors[:, j], images[:, j])))
            if signature(pair_basis.T*form*pair_basis) != (4, 20, 0):
                raise ValueError('wrong actual Hermitian signature')
            regular = (real.row_join(-zeta)).col_join(zeta.row_join(real-zeta))
            determinant = regular.det()
            if determinant != 81 or component.get('determinant_norm') != str(S.Rational(81, 9**24)):
                raise ValueError('wrong Hermitian determinant norm')
            if any(x.q != 1 for x in 3*regular.inv()) or order_checker.rank_mod3(regular.tolist()) != 20:
                raise ValueError('wrong scaled Hermitian cokernel')
            if component.get('scaled_hermitian_abelian_cokernel') != [3]*4:
                raise ValueError('wrong encoded scaled cokernel')
            residue_rank = order_checker.rank_mod3((real+zeta).tolist())
            if component.get('scaled_hermitian_rank_mod_lambda') != residue_rank:
                raise ValueError('wrong Hermitian residue rank')
            if component.get('scaled_diagonal_gcd') != gcd(*(int(real[i, i]) for i in range(12))):
                raise ValueError('wrong scaled norm-generator gcd')
            if component.get('largest_basis_coefficient') != max(abs(int(x)) for x in vectors):
                raise ValueError('wrong basis coefficient bound')
            local_control = quasi_reflection_controls(real, zeta)
            summaries.append({'character': component['character'], 'O_rank': 12, 'signature': [2, 10],
                              'form_denominator': denominator, 'scaled_determinant': 9,
                              'scaled_Z_cokernel': [3]*4, 'scaled_rank_mod_lambda': residue_rank,
                              'both_trace_inversion_equations_checked': True,
                              'local_determinant_input': local_control})
        total = S.Matrix.hstack(*columns)
        if total.shape != (104, 104) or abs(total.det()) != 1:
            raise ValueError('O-generators span only a proper sublattice or rational space')
        results.append({'parameter': case['parameter'], 'whole_global_integer_basis_checked': True,
                        'components': summaries})
    return results


def main():
    base = Path(__file__).parent
    order = json.loads((base/'c3x3_conductor_witness.json').read_text())
    order_checker.replay(order)
    q = np.array(order['inverse_numerator_denominator9'], dtype=np.int64)
    normalized = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    surface = source_surface.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    normal.replay(normalized, modules, q)
    boundary = normal.normalization(normalized['boundary_normalization'], normal.boundary_operators(modules[0]), q, 21)
    witness = json.loads((base/'matsumoto_eisenstein_forms_witness.json').read_text())
    results = replay(witness, modules, normalized, q, boundary['basis'])
    cases = []
    bad = deepcopy(witness)
    bad['cases'][0]['components'][0]['hermitian_real_numerator']['entries'][0][2] += 1
    cases.append(bad)
    bad = deepcopy(witness)
    for entry in bad['cases'][0]['components'][0]['o_generators_in_quotient']['entries']:
        if entry[1] == 0:
            entry[2] *= 3
    cases.append(bad)
    bad = deepcopy(witness)
    bad['cases'][0]['components'][0]['character'] = [2, 0]
    cases.append(bad)
    bad = deepcopy(witness)
    bad['cases'][0]['components'][0]['hermitian_denominator'] = 0
    cases.append(bad)
    bad = deepcopy(witness)
    for entry in bad['cases'][0]['trivial_component_basis']['entries']:
        if entry[1] == 0:
            entry[2] *= 3
    for entry in bad['cases'][0]['trivial_component_gram_denominator9']['entries']:
        entry[2] *= 3**(int(entry[0] == 0)+int(entry[1] == 0))
    cases.append(bad)
    for bad in cases:
        try:
            replay(bad, modules, normalized, q, boundary['basis'])
        except ValueError:
            pass
        else:
            raise AssertionError('false global O-basis/form accepted')
    first = witness['cases'][0]['components'][0]
    real = normal.decode(first['hermitian_real_numerator'], 12, 12)
    zeta = normal.decode(first['hermitian_zeta_numerator'], 12, 12)
    try:
        quasi_reflection_controls(3*real, 3*zeta)
    except ValueError:
        pass
    else:
        raise AssertionError('missing local unit-norm hypothesis accepted')
    print(json.dumps({'schema': 'matsumoto-eisenstein-forms-replay/v1', 'results': results,
                      'standard_model_control': standard_model(),
                      'producer_Hermite_Smith_Euclid_LLL_used_at_this_layer': False,
                      'negative_controls_passed': len(cases)+1,
                      'scope': 'exact global O-bases and forms; not conductor-gluing or geometry'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()
