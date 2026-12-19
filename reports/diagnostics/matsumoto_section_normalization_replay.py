"""Replay normalized section inputs using only direct identities at this layer.

No new normalization/anchor producer, O-coordinate solve, inverse, Smith,
isometry search or strong-approximation algorithm is imported. The earlier
exact source constructor and versioned old O-bases are shared inputs.
The local/global existence proof is ordinary mathematics, not this replay.
"""
from __future__ import annotations

from copy import deepcopy
from itertools import product
import json
from pathlib import Path

import sympy as S

import matsumoto_covered_fiber_pairing as p
import matsumoto_integer_cycle_coordinates as z
from matsumoto_section_lattice_replay import decode, augmentation_action, GROUP


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pair_multiply(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def conjugate(x):
    return x[0]-x[1], -x[1]


def inner(x, y, real, omega):
    row = x[0].T, x[1].T
    out = pair_multiply(pair_multiply(row, (real, omega)), conjugate(y))
    return out[0][0], out[1][0]


def rank_mod3(matrix):
    a = [[int(v) % 3 for v in row] for row in matrix.tolist()]
    rank = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        factor = a[rank][col]
        a[rank] = [v*factor % 3 for v in a[rank]]
        for i in range(rank+1, len(a)):
            factor = a[i][col]
            a[i] = [(x-factor*y) % 3 for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def local_symmetry_control(anchor, real, omega):
    a, b = anchor
    v = -b, a-b  # zeta*u, equal norm but the minus denominator is nonunit.
    uv = inner(anchor, v, real, omega)
    plus, minus = (-2+uv[0], uv[1]), (-2-uv[0], -uv[1])
    norm = lambda x: x[0]**2-x[0]*x[1]+x[1]**2
    require(norm(plus) % 3 != 0 and norm(minus) % 3 == 0, 'wrong unit branch of rank-one symmetry')
    w = a+v[0], b+v[1]
    r = pair_multiply((real, omega), conjugate(w))
    outer = pair_multiply(w, (r[0].T, r[1].T))
    inverse_plus = tuple(x/norm(plus) for x in conjugate(plus))
    t = pair_multiply(inverse_plus, outer)
    t = t[0]-S.eye(12), t[1]
    inverse_bar = tuple(x/norm(plus) for x in plus)
    back = pair_multiply(inverse_bar, outer)
    back = back[0]-S.eye(12), back[1]
    require(pair_multiply(t, back) == pair_multiply(back, t) == (S.eye(12), S.zeros(12)), 'rank-one inverse failed')
    require(pair_multiply(t, anchor) == v, 'rank-one symmetry has wrong endpoint')
    require(pair_multiply(pair_multiply((t[0].T, t[1].T), (real, omega)), conjugate(t)) ==
            (real, omega), 'rank-one symmetry is not unitary')
    require(all(int(x.q) % 3 != 0 for matrix in t+back for x in matrix), 'rank-one symmetry is not integral at three')


def replay(witness, modules, old):
    normal, forms, marking, order = old
    require(witness.get('schema') == 'matsumoto-normalized-section-anchors/v1', 'wrong normalized-section schema')
    require(isinstance(witness.get('cases'), list) and len(witness['cases']) == 2, 'wrong number of actual pieces')
    hr = decode(normal['boundary_normalization']['nine_times_normalized_basis'], 21, 21)
    q = S.Matrix(order['inverse_numerator_denominator9'])
    results = []
    fixed_forms = []
    for pos, (parameter, case, module) in enumerate(zip((0, -3), witness['cases'], modules)):
        require(type(case.get('parameter')) is int and case['parameter'] == parameter, 'wrong actual parameter')
        cert = normal['cases'][pos]
        h = decode(cert['nine_times_normalized_basis'], 125, 125)
        j = S.Matrix(module['boundary'].tolist())
        rc = decode(cert['boundary_coordinate_matrix'], 21, 21)
        radical = decode(case['saturated_radical'], 125, 21)
        chart = cert['boundary_primitive_chart_rows']
        ri = decode(case['radical_chart_inverse'], 21, 21)
        require(radical[chart, :]*ri == ri*radical[chart, :] == S.eye(21), 'radical chart inverse failed')
        require(h*radical*rc == j*hr, 'actual normalized saturated radical failed')
        complement = [i for i in range(125) if i not in chart]
        section = S.eye(125)[:, complement]
        w = decode(marking['cases'][pos]['adjoint_lifts'], 125, 8)
        require(len(case.get('components', [])) == 4, 'wrong character count')
        summaries = []
        for idx, (character, component) in enumerate(zip(((1, 0), (0, 1), (1, 1), (1, 2)), case['components'])):
            require(component.get('character') == list(character) and
                    all(type(v) is int for v in component['character']), 'character labels changed')
            generator = next(i for i, g in enumerate(GROUP[1:])
                             if (character[0]*g[0]+character[1]*g[1]) % 3 == 1)
            group = GROUP[generator+1]
            require(component['source_group_element'] == list(group) and
                    all(type(v) is int for v in component['source_group_element']), 'source generator changed')
            coefficients = component['anchor_O_coefficients']
            require(isinstance(coefficients, list) and len(coefficients) == 12 and
                    all(isinstance(pair, list) and len(pair) == 2 and
                        all(type(v) is int and abs(v) < 2**53 for v in pair) for pair in coefficients), 'invalid integral O-anchor')
            a, b = S.Matrix([pair[0] for pair in coefficients]), S.Matrix([pair[1] for pair in coefficients])
            corrections = component['radical_correction']
            require(isinstance(corrections, list) and len(corrections) == 21 and
                    all(type(v) is int and abs(v) < 2**53 for v in corrections), 'invalid radical correction')
            op = S.Matrix(module['ops'][GROUP.index(group)].tolist())
            vectors = decode(forms['cases'][pos]['components'][idx]['o_generators_in_quotient'], 104, 12)
            raw_u9 = h*section*vectors*a+op*h*section*vectors*b
            numerator = sum((q[k, 1+2*idx]*augmentation_action(g) for k, g in enumerate(GROUP)), S.zeros(8))
            require(w*numerator[:, generator]-(S.eye(125)-op)*raw_u9 ==
                    h*radical*S.Matrix(corrections), 'anchor does not encode the actual section adjoint')
            real = decode(forms['cases'][pos]['components'][idx]['hermitian_real_numerator'], 12, 12)
            omega = decode(forms['cases'][pos]['components'][idx]['hermitian_zeta_numerator'], 12, 12)
            require(inner((a, b), (a, b), real, omega) == (-2, 0), 'wrong actual saturated norm')
            require(rank_mod3(real+omega) == 8, 'wrong local unit Jordan rank')
            require(any((int(x)+int(y)) % 3 for x, y in zip(a, b)), 'anchor is divisible by lambda')
            local_symmetry_control((a, b), real, omega)
            summaries.append({'character': list(character), 'section_generator_lambda_content': 1,
                              'saturated_scaled_norm': -2, 'scaled_residue_rank_mod_lambda': 8,
                              'actual_unit_branch_symmetry_checked': True})
        mu = S.Matrix(module['basis'][144:, :].tolist())
        trivial_mu = S.ones(1, 9)*mu*h/9
        require(all(v.q == 1 for v in trivial_mu), 'normalized trivial evaluation is not integral')
        row = case['saturated_radical_trivial_mu_row']
        require(isinstance(row, list) and len(row) == 21 and all(type(v) is int for v in row) and
                row == [-3]+[0]*20 and trivial_mu*radical == S.Matrix([row]), 'wrong saturated radical section image')
        fixed_radical_coordinates = case['trivial_radical_generator_coordinates']
        require(isinstance(fixed_radical_coordinates, list) and len(fixed_radical_coordinates) == 21 and
                all(type(v) is int for v in fixed_radical_coordinates), 'invalid fixed radical generator')
        fixed_radical = radical*S.Matrix(fixed_radical_coordinates)
        require((trivial_mu*fixed_radical)[0] == -3, 'wrong fixed radical correction image')
        for operator in module['ops']:
            require(S.Matrix(operator.tolist())*h*fixed_radical == h*fixed_radical,
                    'radical correction vector is not fixed')
        fixed = decode(forms['cases'][pos]['trivial_component_basis'], 104, 8)
        beta = case['fixed_quotient_mu_row']
        require(isinstance(beta, list) and len(beta) == 8 and all(type(v) is int for v in beta) and
                beta == [0]*7+[1] and trivial_mu*section*fixed == S.Matrix([beta]), 'fixed C3 section residue changed')
        fixed_forms.append(decode(forms['cases'][pos]['trivial_component_gram_denominator9'], 8, 8))
        for component in forms['cases'][pos]['components']:
            vectors = decode(component['o_generators_in_quotient'], 104, 12)
            require(all(v.q == 1 and int(v) % 3 == 0 for v in trivial_mu*section*vectors),
                    'C3 residue is not confined to the fixed quotient')
        results.append({'parameter': parameter, 'components': summaries,
                        'saturated_radical_trivial_mu_image': '3Z', 'fixed_C3_residue': beta})
    require(fixed_forms[0] == fixed_forms[1], 'fixed quotient frames do not have the same form')
    # Complete F4 trace check supports, but does not prove, the ordinary
    # unramified dyadic Hensel argument.
    traces = [(2*a-b) % 2 for a, b in product(range(2), repeat=2)]
    require(set(traces) == {0, 1}, 'unramified dyadic residue trace is not onto')
    return {'cases': results, 'F4_to_F2_trace_onto': True,
            'local_or_global_existence_mechanically_proved': False,
            'original_order_conductor_descent_proved': False}


def main():
    base = Path(__file__).parent
    witness = json.loads((base/'matsumoto_section_normalization_witness.json').read_text())
    old = tuple(json.loads((base/name).read_text()) for name in (
        'matsumoto_global_normalization_witness.json', 'matsumoto_eisenstein_forms_witness.json',
        'matsumoto_section_lattice_witness.json', 'c3x3_conductor_witness.json'))
    surface = p.covered_fiber()
    modules = [z.source(s, surface) for s in (0, -3)]
    result = replay(witness, modules, old)
    bad_cases = []
    bad = deepcopy(witness); bad['schema'] = 'unknown'; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['parameter'] = False; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['components'][0]['anchor_O_coefficients'][0][0] = 0.5; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['components'][0]['radical_correction'][0] += 1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['fixed_quotient_mu_row'][-1] = 0; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['saturated_radical_trivial_mu_row'][0] = -1; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['radical_chart_inverse']['entries'] = []; bad_cases.append(bad)
    bad = deepcopy(witness); bad['cases'][0]['trivial_radical_generator_coordinates'] = [0]*21; bad_cases.append(bad)
    # Multiply the anchor by zeta: the norm and primitivity survive but the
    # ACTUAL labelled section anchor changes. This must fail the identity.
    bad = deepcopy(witness)
    coefficients = bad['cases'][0]['components'][0]['anchor_O_coefficients']
    bad['cases'][0]['components'][0]['anchor_O_coefficients'] = [[-b, a-b] for a, b in coefficients]
    bad_cases.append(bad)
    for bad in bad_cases:
        try:
            replay(bad, modules, old)
        except ValueError:
            pass
        else:
            raise AssertionError('invalid normalized section witness accepted')
    print(json.dumps({'schema': 'matsumoto-normalized-section-replay/v1', 'result': result,
                      'negative_controls_passed': len(bad_cases),
                      'new_anchor_producer_or_coordinate_inverse_solver_imported': False,
                      'shared_earlier_exact_source_constructor': True}, sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
