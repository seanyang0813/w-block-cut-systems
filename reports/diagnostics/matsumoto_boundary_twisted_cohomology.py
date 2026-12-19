"""Exact twisted cohomology of the actual product boundary.

Smith INVARIANTS ONLY are computational cross-checks, not a solver-free
certificate of an actual boundary comparison. Ordinary proofs justify the
torsion and restriction kernel separately. No geometric map is constructed.
"""
from __future__ import annotations

import json

import sympy as S
from sympy.matrices.normalforms import smith_normal_form

import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_mod3_cover as cover


def invariants(matrix):
    diagonal = smith_normal_form(matrix, domain=S.ZZ)
    values = [abs(int(diagonal[i, i])) for i in range(min(diagonal.shape)) if diagonal[i, i]]
    return {'rank': len(values), 'torsion': [v for v in values if v != 1],
            'cokernel_free_rank': matrix.rows-len(values)}


def surface_differentials(module):
    operators = [S.Matrix(x.tolist()) for x in module['ops']]
    identity = S.eye(125)
    d0 = S.Matrix.vstack(*(operators[cover.G.index(g)]-identity for g in surface_model.RHO_F))
    _, face = cover.boundaries((cover.RELATOR,), surface_model.RHO_F)
    fox = [sum((int(face[9*i+j, 0])*operators[j] for j in range(9)), S.zeros(125)) for i in range(4)]
    d1 = S.Matrix.hstack(*fox)
    if d1*d0 != S.zeros(125):
        raise ValueError('twisted surface differential does not square to zero')
    return d0, d1


def group_differentials(module):
    """Low cyclic-tensor cochains; no large Smith change-of-basis matrices."""
    identity, zero = S.eye(125), S.zeros(125)
    x = S.Matrix(module['ops'][cover.G.index((1, 0))].tolist())
    y = S.Matrix(module['ops'][cover.G.index((0, 1))].tolist())
    if x**3 != identity or y**3 != identity or x*y != y*x:
        raise ValueError('the native operators do not represent C3 squared')
    u, v = x-identity, y-identity
    nx, ny = identity+x+x*x, identity+y+y*y
    d0 = S.Matrix.vstack(u, v)
    d1 = S.Matrix.vstack(S.Matrix.hstack(nx, zero),
                         S.Matrix.hstack(-v, u),
                         S.Matrix.hstack(zero, ny))
    d2 = S.Matrix.vstack(S.Matrix.hstack(u, zero, zero),
                         S.Matrix.hstack(v, nx, zero),
                         S.Matrix.hstack(zero, -ny, u),
                         S.Matrix.hstack(zero, zero, v))
    if d1*d0 != S.zeros(375, 125) or d2*d1 != S.zeros(500, 250):
        raise ValueError('the group-cochain differential does not square to zero')
    return d0, d1


def main():
    surface = surface_model.covered_fiber()
    results = []
    for parameter in (0, -3):
        module = integer.source(parameter, surface)
        gd0, gd1 = group_differentials(module)
        group_h1, group_h2 = invariants(gd0), invariants(gd1)
        # Finite-group cohomology with a Z-free coefficient module is
        # rationally zero in positive degrees. Torsion of H^(i+1) equals
        # torsion of coker(delta^i), since the remaining image is Z-free.
        assert group_h1['rank'] == 112 and group_h1['torsion'] == [3, 3]
        assert group_h2['rank'] == 138 and group_h2['torsion'] == []
        d0, d1 = surface_differentials(module)
        h1, h2 = invariants(d0), invariants(d1)
        # H1 is ker(d1)/im(d0). Its torsion is that of coker(d0),
        # since the quotient by H1 is the FREE group im(d1).
        h1_free = 500-h1['rank']-h2['rank']
        augmentation = S.Matrix.hstack(*(S.Matrix(module['ops'][cover.G.index(g)].tolist())-S.eye(125)
                                         for g in ((1, 0), (0, 1))))
        coinvariants = invariants(augmentation)
        assert h2 == coinvariants
        assert h1['torsion'] == [3, 3] and h2['torsion'] == [3, 3, 3]
        assert h1_free == 276 and h2['cokernel_free_rank'] == 13
        results.append({'parameter': parameter, 'H1_surface_free_rank': h1_free,
                        'H1_group_free_rank': 0, 'H1_group_torsion': group_h1['torsion'],
                        'H2_group_free_rank': 0, 'H2_group_torsion': group_h2['torsion'],
                        'H1_surface_torsion': h1['torsion'],
                        'H2_surface_free_rank': h2['cokernel_free_rank'], 'H2_surface_torsion': h2['torsion'],
                        'H2_boundary_free_rank': h1_free+h2['cokernel_free_rank'],
                        'H2_boundary_torsion': sorted(h1['torsion']+h2['torsion']),
                        'surface_H2_equals_native_coinvariants_checked': True,
                        'product_circle_acts_trivially': True,
                        'restriction_kernel_torsion': [3]*5,
                        'restriction_kernel_order': 243})
    print(json.dumps({'schema': 'matsumoto-boundary-twisted-cohomology/v1', 'results': results,
                      'claim_status': 'exact_external cross-check with Smith invariant solver; ordinary kernel proof separate',
                      'scope': 'cohomology cross-check only; neither an actual boundary difference nor its automorphism translation subgroup is computed'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
