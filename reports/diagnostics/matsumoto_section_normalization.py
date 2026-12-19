"""Propose actual normalized section anchors and their radical corrections.

Source constructors and existing O-bases are disclosed dependencies. The
new coordinate solve is NOT used by the separate direct-identity replayer.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

import sympy as S

import matsumoto_covered_fiber_pairing as p
import matsumoto_integer_cycle_coordinates as z
from matsumoto_section_lattice_replay import decode, encode, augmentation_action, GROUP


def build():
    base = Path(__file__).parent
    normal = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    forms = json.loads((base/'matsumoto_eisenstein_forms_witness.json').read_text())
    marking = json.loads((base/'matsumoto_section_lattice_witness.json').read_text())
    order = json.loads((base/'c3x3_conductor_witness.json').read_text())
    q = S.Matrix(order['inverse_numerator_denominator9'])
    hr = decode(normal['boundary_normalization']['nine_times_normalized_basis'], 21, 21)
    surface = p.covered_fiber()
    cases = []
    for pos, parameter in enumerate((0, -3)):
        module = z.source(parameter, surface)
        cert = normal['cases'][pos]
        h = decode(cert['nine_times_normalized_basis'], 125, 125)
        hi = h.inv(method='DM')
        j = S.Matrix(module['boundary'].tolist())
        rc = decode(cert['boundary_coordinate_matrix'], 21, 21)
        radical = hi*j*hr*rc.inv()
        chart = cert['boundary_primitive_chart_rows']
        ri = radical[chart, :].inv()
        complement = [i for i in range(125) if i not in chart]
        section = S.eye(125)[:, complement]
        projection = S.zeros(104, 125)
        for i, column in enumerate(complement):
            projection[i, column] = 1
        correction = -radical[complement, :]*ri
        for i, column in enumerate(chart):
            projection[:, column] = correction[:, i]
        w = decode(marking['cases'][pos]['adjoint_lifts'], 125, 8)
        normalized_w = projection*9*hi*w
        components = []
        for idx, character in enumerate(((1, 0), (0, 1), (1, 1), (1, 2))):
            numerator = sum((q[k, 1+2*idx]*augmentation_action(g)
                             for k, g in enumerate(GROUP)), S.zeros(8))
            generator = next(i for i, g in enumerate(GROUP[1:])
                             if (character[0]*g[0]+character[1]*g[1]) % 3 == 1)
            group = GROUP[generator+1]
            op = S.Matrix(module['ops'][GROUP.index(group)].tolist())
            vectors = decode(forms['cases'][pos]['components'][idx]['o_generators_in_quotient'], 104, 12)
            zeta = projection*hi*op*h*section
            pair_basis = S.Matrix.hstack(*(column for i in range(12)
                                          for column in (vectors[:, i], zeta*vectors[:, i])))
            rows = list(pair_basis.T.rref()[1])
            value = normalized_w*numerator[:, generator]/9
            coords = pair_basis[rows, :].inv()*value[rows, :]
            assert pair_basis*coords == value
            # 1/(1-zeta)=(2+zeta)/3. All divisions are exact integers.
            anchor = [[(2*coords[2*i]-coords[2*i+1])/3,
                       (coords[2*i]+coords[2*i+1])/3] for i in range(12)]
            assert all(v.q == 1 and abs(v) < 2**53 for pair in anchor for v in pair)
            a = S.Matrix([pair[0] for pair in anchor])
            b = S.Matrix([pair[1] for pair in anchor])
            raw_u9 = h*section*vectors*a+op*h*section*vectors*b
            defect = w*numerator[:, generator]-(S.eye(125)-op)*raw_u9
            radical_coefficients = ri*(hi*defect)[chart, :]
            assert all(v.q == 1 and abs(v) < 2**53 for v in radical_coefficients)
            assert h*radical*radical_coefficients == defect
            components.append({'character': list(character), 'source_group_element': list(group),
                               'anchor_O_coefficients': [[int(v) for v in pair] for pair in anchor],
                               'radical_correction': [int(v) for v in radical_coefficients]})
        mu = S.Matrix(module['basis'][144:, :].tolist())
        trivial_mu = S.ones(1, 9)*mu*h/9
        fixed = decode(forms['cases'][pos]['trivial_component_basis'], 104, 8)
        fixed_radical = hi*sum((S.Matrix(op.tolist())*h*radical[:, 0]
                               for op in module['ops']), S.zeros(125, 1))/9
        fixed_radical_coordinates = ri*fixed_radical[chart, :]
        assert radical*fixed_radical_coordinates == fixed_radical
        assert all(v.q == 1 for v in fixed_radical_coordinates)
        cases.append({'parameter': parameter, 'saturated_radical': encode(radical),
                      'radical_chart_inverse': encode(ri), 'components': components,
                      'saturated_radical_trivial_mu_row': [int(v) for v in trivial_mu*radical],
                      'trivial_radical_generator_coordinates': [int(v) for v in fixed_radical_coordinates],
                      'fixed_quotient_mu_row': [int(v) for v in trivial_mu*section*fixed]})
    return {'schema': 'matsumoto-normalized-section-anchors/v1', 'cases': cases,
            'scope': 'actual anchors, saturation and fixed residue inputs; no original conductor descent or geometry'}


def main():
    value = build()
    print(json.dumps(value, sort_keys=True, indent=None if '--compact' in sys.argv else 2,
                     separators=(',', ':') if '--compact' in sys.argv else None))


if __name__ == '__main__':
    main()
