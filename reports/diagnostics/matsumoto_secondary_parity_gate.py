"""Exact controls for parity removal and a failed secondary shortcut.

These are finite field/integer cross-checks of an ordinary argument, not
a certificate of the even secondary orbit or a geometric equivalence.
"""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

import matsumoto_mod3_cover as c
import matsumoto_covered_fiber_pairing as a
import matsumoto_integer_cycle_coordinates as integer
import matsumoto_boundary_integral_split_replay as splitting
import matsumoto_mod3_boundary_replay as source_model


def main():
    surface = a.covered_fiber()
    modules = [integer.source(s, surface) for s in (0, -3)]
    raw = [source_model.integer_data(s, surface)['raw_boundary'] for s in (0, -3)]
    witness = json.loads(Path(__file__).with_name('matsumoto_boundary_integral_split_witness.json').read_text())
    splitting.replay(witness, raw)
    characters = np.zeros((5, 21), dtype=np.int64)
    characters[0, :9], characters[1, 9:18] = 1, 1
    characters[2:, 18:] = np.eye(3, dtype=np.int64)
    # An INTEGER identity minor proves rank five also over F2; a rank
    # calculation over the unrelated field F3 would not suffice here.
    assert np.array_equal(characters[:, [0, 9, 18, 19, 20]], np.eye(5, dtype=np.int64))
    for g in c.G:
        action = np.zeros((21, 21), dtype=np.int64)
        action[:18, :18] = c.deck(np.eye(18, dtype=np.int64), 2, g)
        action[18:, 18:] = np.eye(3, dtype=np.int64)
        assert np.array_equal(characters@action, characters)
    augmentation_basis = np.vstack((-np.ones((1, 8), dtype=np.int64), np.eye(8, dtype=np.int64)))
    augmentation_ops = [c.deck(augmentation_basis, 1, g)[1:] for g in c.G]
    assert all(np.array_equal(augmentation_basis@op, c.deck(augmentation_basis, 1, g))
               for g, op in zip(c.G, augmentation_ops))
    augmentation_fixed = 8-len(c.rref(np.vstack([augmentation_ops[c.G.index(g)]-np.eye(8, dtype=np.int64)
                                                for g in ((1, 0), (0, 1))]))[1])
    assert augmentation_fixed == 1
    results = []
    for parameter, module in zip((0, -3), modules):
        vector = sum(module['ops'])[:, :1]
        assert all(np.array_equal(integer.multiply(op, vector), vector) for op in module['ops'])
        norm = int(integer.multiply(integer.multiply(vector.T, module['form']), vector)[0, 0])
        assert norm == -729 and norm % 2 == 1
        assert np.array_equal(norm*(characters[:, [0, 9, 18, 19, 20]]**2) % 2, np.eye(5, dtype=np.int64))
        group_ring_norm = [int(integer.multiply(integer.multiply(vector.T, module['form']),
                                               integer.multiply(op, vector))[0, 0]) for op in module['ops']]
        assert group_ring_norm == [-729]*9
        dual = [module['ops'][c.G.index(((-g[0]) % 3, (-g[1]) % 3))].T for g in c.G]
        homology_fixed = 125-len(c.rref(np.vstack([module['ops'][c.G.index(g)]-np.eye(125, dtype=np.int64)
                                                  for g in ((1, 0), (0, 1))]))[1])
        dual_fixed = 125-len(c.rref(np.vstack([dual[c.G.index(g)]-np.eye(125, dtype=np.int64)
                                             for g in ((1, 0), (0, 1))]))[1])
        assert homology_fixed == 15 and dual_fixed == 16 and augmentation_fixed+13 == 14
        results.append({'parameter': parameter, 'odd_fixed_vector': 'sum_g rho(g) e_0',
                        'integer_norm': norm, 'group_ring_norm_coefficients': group_ring_norm,
                        'native_deck_labels_checked': 9,
                        'all_five_parity_characters_have_integral_invariant_lifts': True,
                        'theorem9_4_module_is': 'H_2(B;Lambda)=M, NOT its cohomological dual',
                        'homology_fixed_dimension_mod3': homology_fixed,
                        'dual_fixed_dimension_mod3': dual_fixed,
                        'augmentation_plus_13_free_fixed_dimension_mod3': augmentation_fixed+13,
                        'finite_even_realization_module_hypothesis_fails': True})
    print(json.dumps({'schema': 'matsumoto-secondary-parity-gate/v1', 'results': results,
                      'parity_character_dimension': 5,
                      'claim_status': 'exact_external integer and finite-field controls; geometric realization is an ordinary published-theorem application',
                      'scope': 'parity can be removed; no claim that the remaining even secondary form is geometrically removable'},
                     sort_keys=True, indent=2))


if __name__ == '__main__':
    main()
