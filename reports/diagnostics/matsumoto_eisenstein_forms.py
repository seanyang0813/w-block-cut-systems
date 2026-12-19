"""Extract the actual four normalized Hermitian lattices in global O-bases.

Research producer, not a global class or geometric equivalence checker.
Every proposed O-basis is required to give a unimodular integer basis.
The form convention is linear in the FIRST variable and B = Tr(h).
"""
from __future__ import annotations

import json
from math import gcd, lcm
from pathlib import Path
import sys

import numpy as np
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_normalization_replay as normal


def integral(matrix):
    if any(x.q != 1 for x in matrix):
        raise ValueError('nonintegral lattice coordinates')
    return S.Matrix([[int(x) for x in row] for row in matrix.tolist()])


def sparse(matrix):
    matrix = integral(matrix)
    if any(abs(x) >= 2**53 for x in matrix):
        raise OverflowError('certificate exceeds exact JSON integer bound')
    return {'rows': matrix.rows, 'cols': matrix.cols,
            'entries': [[i, j, int(matrix[i, j])] for i in range(matrix.rows)
                        for j in range(matrix.cols) if matrix[i, j]]}


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def multiply(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c-b*d


def norm(x):
    a, b = x
    return a*a-a*b+b*b


def nearest_quotient(x, y):
    """An exact Euclidean division in Z[zeta]; no floating point."""
    conjugate = (y[0]-y[1], -y[1])
    n = norm(y)
    a, b = multiply(x, conjugate)
    first, second = a//n, b//n
    candidates = [(u, v) for u in range(first-1, first+3)
                  for v in range(second-1, second+3)]
    result = min(candidates, key=lambda q: (norm(add(x, tuple(-t for t in multiply(q, y)))), q))
    remainder = add(x, tuple(-t for t in multiply(result, y)))
    if norm(remainder) >= n:
        raise ValueError('Eisenstein Euclidean division failed')
    return result


def o_basis(zeta):
    """Use O-column Euclid, then certify the result over Z by determinant."""
    size = zeta.rows
    assert size % 2 == 0 and zeta*zeta+zeta == -S.eye(size)
    rank = size//2
    selected = S.zeros(size, 0)
    for i in range(size):
        v = S.eye(size)[:, i]
        candidate = selected.row_join(v).row_join(zeta*v)
        if candidate.rank() > selected.cols:
            assert candidate.rank() == selected.cols+2
            selected = candidate
        if selected.cols == size:
            break
    assert selected.cols == size
    coordinates = selected.inv()
    denominator = lcm(*(int(x.q) for x in coordinates))
    values = [[(int(denominator*coordinates[2*i, j]),
                int(denominator*coordinates[2*i+1, j])) for j in range(size)]
              for i in range(rank)]
    vectors = [S.eye(size)[:, j] for j in range(size)]
    steps = 0
    for i in range(rank):
        nonzero = next(j for j in range(i, size) if norm(values[i][j]))
        for row in values:
            row[i], row[nonzero] = row[nonzero], row[i]
        vectors[i], vectors[nonzero] = vectors[nonzero], vectors[i]
        while True:
            j = next((j for j in range(i+1, size) if norm(values[i][j])), None)
            if j is None:
                break
            q = nearest_quotient(values[i][j], values[i][i])
            for row in values:
                product = multiply(q, row[i])
                row[j] = add(row[j], (-product[0], -product[1]))
            vectors[j] -= q[0]*vectors[i]+q[1]*zeta*vectors[i]
            if norm(values[i][j]):
                for row in values:
                    row[i], row[j] = row[j], row[i]
                vectors[i], vectors[j] = vectors[j], vectors[i]
            steps += 1
            if steps > 10000:
                raise ValueError('O-basis Euclid resource cap')
    vectors = vectors[:rank]
    # Euclidean column elimination can give a valid but needlessly large
    # O-basis. Reduce it using a positive definite, zeta-invariant auxiliary
    # metric. This changes NO Hermitian form and asserts no form isometry.
    positive = S.eye(size)+zeta.T*zeta+(zeta*zeta).T*(zeta*zeta)
    reductions = 0
    for sweep in range(1000):
        vectors.sort(key=lambda v: int((v.T*positive*v)[0]))
        changed = False
        for j in range(1, rank):
            for i in range(j-1, -1, -1):
                b = (vectors[j].T*positive*vectors[i])[0]
                bz = ((zeta*vectors[j]).T*positive*vectors[i])[0]
                first, second = (b-bz)/3, -(b+2*bz)/3
                length = (vectors[i].T*positive*vectors[i])[0]/2
                den = lcm(int(first.q), int(second.q), int(length.q))
                q = nearest_quotient((int(den*first), int(den*second)), (int(den*length), 0))
                proposal = vectors[j]-q[0]*vectors[i]-q[1]*zeta*vectors[i]
                if (proposal.T*positive*proposal)[0] < (vectors[j].T*positive*vectors[j])[0]:
                    vectors[j] = proposal
                    changed = True
                    reductions += 1
        if not changed:
            break
    else:
        raise ValueError('auxiliary O-basis size-reduction cap')
    basis = S.Matrix.hstack(*(column for v in vectors for column in (v, zeta*v)))
    if abs(basis.det()) != 1:
        raise ValueError('proposed O-basis is not the WHOLE integer lattice')
    return S.Matrix.hstack(*vectors), {'euclidean_steps': steps,
                                      'auxiliary_size_reductions': reductions,
                                      'initial_coordinate_denominator': denominator}


def quotient(module, certificate, boundary_h, q):
    data = normal.normalization(certificate, module['ops'], q, 125)
    marked = data['inverse']*S.Matrix(module['boundary'].tolist())*boundary_h
    boundary_coordinates = normal.decode(certificate['boundary_coordinate_matrix'], 21, 21)
    radical = integral(marked*boundary_coordinates.inv())
    chart = certificate['boundary_primitive_chart_rows']
    complement = [i for i in range(125) if i not in chart]
    section = S.eye(125)[:, complement]
    chart_inverse = radical[chart, :].inv()
    assert abs(radical[chart, :].det()) == 1
    projection = S.zeros(104, 125)
    for i, k in enumerate(complement):
        projection[i, k] = 1
    correction = -radical[complement, :]*chart_inverse
    for j, k in enumerate(chart):
        projection[:, k] = correction[:, j]
    assert projection*radical == S.zeros(104, 21)
    assert projection*section == S.eye(104)
    form = data['basis'].T*S.Matrix(module['form'].tolist())*data['basis']/81
    assert form*radical == S.zeros(125, 21)
    actions = [integral(projection*g*section) for g in data['actions']]
    return section.T*form*section, actions


def extract(module, certificate, boundary_h, q):
    form, actions = quotient(module, certificate, boundary_h, q)
    indices = (0, 1, 3, 5, 7)
    bases = [hermite_normal_form(integral(actions[i])) for i in indices]
    split = S.Matrix.hstack(*bases)
    if split.shape != (104, 104) or abs(split.det()) != 1:
        raise ValueError('component image lattices do not give a global Z-basis')
    inverse = split.inv()
    assert [b.cols for b in bases] == [8, 24, 24, 24, 24]
    components = []
    offset = 8
    for number, index in enumerate(indices[1:]):
        basis = bases[number+1]
        zeta = integral((inverse*actions[index+1]*basis)[offset:offset+24, :])
        assert basis*zeta == actions[index+1]*basis
        vectors, diagnostics = o_basis(zeta)
        embedded = basis*vectors
        trace = embedded.T*form*embedded
        trace_zeta = (actions[index+1]*embedded).T*form*embedded
        real, omega = (trace-trace_zeta)/3, -(trace+2*trace_zeta)/3
        assert real == real.T-omega.T and omega == -omega.T
        denominator = lcm(*(int(x.q) for matrix in (real, omega) for x in matrix))
        # The Q(zeta) determinant is computed using its regular representation.
        regular = (real.row_join(-omega)).col_join(omega.row_join(real-omega))
        determinant_norm = regular.det()
        scaled_regular = integral(denominator*regular)
        smith = smith_normal_form(scaled_regular, domain=S.ZZ)
        factors = [abs(int(smith[i, i])) for i in range(24)]
        residue_rank = len(normal.c.rref(np.array(integral(denominator*(real+omega)).tolist(), dtype=object))[1])
        components.append({'character': [[1, 0], [0, 1], [1, 1], [1, 2]][number],
                           'o_generators_in_quotient': sparse(embedded),
                           'hermitian_denominator': denominator,
                           'hermitian_real_numerator': sparse(denominator*real),
                           'hermitian_zeta_numerator': sparse(denominator*omega),
                           'determinant_norm': str(determinant_norm),
                           'scaled_hermitian_abelian_cokernel': [v for v in factors if v != 1],
                           'scaled_hermitian_rank_mod_lambda': residue_rank,
                           'scaled_diagonal_gcd': gcd(*(int(denominator*real[i, i]) for i in range(12))),
                           'largest_basis_coefficient': max(abs(int(x)) for x in embedded),
                           'diagnostics': diagnostics})
        offset += 24
    return {'parameter': certificate['parameter'], 'components': components,
            'trivial_component_basis': sparse(bases[0]),
            'trivial_component_gram_denominator9': sparse(9*bases[0].T*form*bases[0])}


def build():
    base = Path(__file__).parent
    order = json.loads((base/'c3x3_conductor_witness.json').read_text())
    q = np.array(order['inverse_numerator_denominator9'], dtype=np.int64)
    witness = json.loads((base/'matsumoto_global_normalization_witness.json').read_text())
    surface = surface_model.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    r_ops = normal.boundary_operators(modules[0])
    boundary = normal.normalization(witness['boundary_normalization'], r_ops, q, 21)
    cases = [extract(module, certificate, boundary['basis'], q)
             for module, certificate in zip(modules, witness['cases'])]
    return {'schema': 'matsumoto-normalized-eisenstein-forms/v1', 'cases': cases,
            'claim_status': 'exact_external: global O-bases and fractional Hermitian forms',
            'convention': 'linear first variable; zeta^2+zeta+1=0; B=Tr(h)',
            'scope': 'form extraction only; global isometry and conductor gluing not certified by this artifact'}


def main():
    value = build()
    if '--summary' in sys.argv:
        value = {'cases': [{'parameter': x['parameter'], 'components': [
            {key: c[key] for key in ('character', 'hermitian_denominator', 'determinant_norm',
                                    'scaled_hermitian_abelian_cokernel', 'scaled_diagonal_gcd',
                                    'scaled_hermitian_rank_mod_lambda',
                                    'largest_basis_coefficient', 'diagnostics')}
            for c in x['components']]} for x in value['cases']]}
    print(json.dumps(value, sort_keys=True, separators=(',', ':') if '--compact' in sys.argv else None,
                     indent=None if '--compact' in sys.argv else 2))


if __name__ == '__main__':
    main()
