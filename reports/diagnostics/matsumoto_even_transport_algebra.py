"""Exact algebra supporting the cohomological even-transport argument.

Coordinate orbits give FULL integer bases of sesquilinear and Hermitian
forms, not a sampled collection of forms. This is not a certificate of
geometric homotopies; those follow from the ordinary cohomological lemma.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import sympy as S
from sympy.matrices.normalforms import smith_normal_form

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as surface_model
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_boundary_integral_split_replay as splitting
import matsumoto_mod3_boundary_replay as source_model
import matsumoto_boundary_twisted_cohomology as cohomology


def orbit_bases():
    actions = []
    for g in c.G:
        action = np.zeros((21, 21), dtype=np.int64)
        action[:18, :18] = c.deck(np.eye(18, dtype=np.int64), 2, g)
        action[18:, 18:] = np.eye(3, dtype=np.int64)
        actions.append(action)
    permutations = [np.argmax(action, axis=0).tolist() for action in actions]

    def orbits(symmetric):
        unseen = {(i, j) for i in range(21) for j in range(21)
                  if not symmetric or i <= j}
        result = []
        while unseen:
            i, j = min(unseen)
            orbit = {(p[i], p[j]) for p in permutations}
            if symmetric:
                orbit = {tuple(sorted(pair)) for pair in orbit}
            unseen.difference_update(orbit)
            result.append(sorted(orbit))
        return result

    ordered, unordered = orbits(False), orbits(True)
    sesquilinear = []
    for orbit in ordered:
        matrix = np.zeros((21, 21), dtype=np.int64)
        for i, j in orbit:
            matrix[i, j] = 1
        assert all(np.array_equal(action@matrix, matrix@action) for action in actions)
        sesquilinear.append(matrix)
    hermitian = []
    for orbit in unordered:
        matrix = np.zeros((21, 21), dtype=np.int64)
        for i, j in orbit:
            matrix[i, j] = matrix[j, i] = 1
        assert all(np.array_equal(action.T@matrix@action, matrix) for action in actions)
        hermitian.append(matrix)
    assert len(ordered) == 57 and len(unordered) == 31
    # Disjoint coordinate-orbit supports prove these are integral bases.
    assert sum(len(o) for o in ordered) == 21**2
    assert sum(len(o) for o in unordered) == 21*22//2
    symmetrization = S.zeros(31, 57)
    for j, matrix in enumerate(sesquilinear):
        symmetric = matrix+matrix.T
        coordinates = [int(symmetric[orbit[0]]) for orbit in unordered]
        assert np.array_equal(sum((v*h for v, h in zip(coordinates, hermitian)),
                                  np.zeros((21, 21), dtype=np.int64)), symmetric)
        symmetrization[:, j] = S.Matrix(coordinates)
    diagonal = smith_normal_form(symmetrization, domain=S.ZZ)
    factors = [abs(int(diagonal[i, i])) for i in range(31)]
    assert factors == [1]*26+[2]*5
    # Every weakly even basis generator has an EXPLICIT integral half.
    # Reverse ordered orbits are distinct off the diagonal since |G| is odd.
    for matrix, orbit in zip(hermitian, unordered):
        target = matrix*(2 if orbit[0][0] == orbit[0][1] else 1)
        half = next((q for q in sesquilinear if np.array_equal(q+q.T, target)), None)
        assert half is not None
    return actions, sesquilinear, factors


def main():
    actions, forms, factors = orbit_bases()
    surface = surface_model.covered_fiber()
    raw = [source_model.integer_data(s, surface)['raw_boundary'] for s in (0, -3)]
    witness = json.loads(Path(__file__).with_name('matsumoto_boundary_integral_split_witness.json').read_text())
    splitting.replay(witness, raw)
    frame = splitting.decode(witness['frame'])
    results = []
    for parameter in (0, -3):
        module = integer.source(parameter, surface)
        gd0, gd1 = cohomology.group_differentials(module)
        first, second = cohomology.invariants(gd0), cohomology.invariants(gd1)
        assert first['rank'] == 112 and first['torsion'] == [3, 3]
        assert second['rank'] == 138 and second['torsion'] == []
        # Positive finite-group cohomology is rationally zero; torsion of
        # coker(delta^1) is exactly H^2. Thus this proves H^2(G;M)=0.
        inclusion = integer.multiply(module['boundary'], frame)
        for form in forms:
            candidate = integer.multiply(inclusion, form)
            assert not np.any(integer.multiply(module['form'], candidate))
            assert all(np.array_equal(integer.multiply(op, candidate),
                                      integer.multiply(candidate, action))
                       for op, action in zip(module['ops'], actions))
        results.append({'parameter': parameter, 'H1_group_torsion': [3, 3],
                        'H2_group_zero': True, 'group_delta1_rank': 138,
                        'group_delta1_nonunit_Smith_factors': [],
                        'boundary_to_radical_generators_checked': len(forms),
                        'native_deck_labels_checked_per_generator': len(actions)})
    print(json.dumps({'schema': 'matsumoto-even-transport-algebra/v1',
                      'sesquilinear_integer_rank': 57, 'hermitian_integer_rank': 31,
                      'symmetrization_Smith_factors': factors,
                      'explicit_even_basis_halves_checked': 31,
                      'claim_status': 'exact_external integer algebra and Smith cohomology cross-check; homotopy realization is an ordinary proof',
                      'results': results,
                      'scope': 'no encoded geometric homotopies, no Lean geometry, and no smooth equivalence'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
