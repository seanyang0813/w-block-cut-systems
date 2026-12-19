# Bounded bidirectional search report

All hashes use the full exact `(flipper identify, integral homology)`
factor keys. SHA-256 values below are only compact report digests.

## xiao_nontrivial_hurwitz_segment

- Found: `True`
- Depth: `3`; bound: `<= 3`
- Minimality certified: `True`
- Shortest state paths: `3` (exact: `True`; all emitted: `True`)
- Shortest labeled move sequences: `3` (all emitted: `True`)
- Exhausted within bound: `False`
- Visited: `105` forward + `13` backward states
- Generated edges: `168`
- Operations: `[{"kind":"forward_hurwitz","index":3},{"kind":"inverse_hurwitz","index":0},{"kind":"inverse_hurwitz","index":1}]`

One labeled operation representative per shortest state path:

1. `[{"kind":"forward_hurwitz","index":3},{"kind":"inverse_hurwitz","index":0},{"kind":"inverse_hurwitz","index":1}]`
2. `[{"kind":"inverse_hurwitz","index":0},{"kind":"forward_hurwitz","index":3},{"kind":"inverse_hurwitz","index":1}]`
3. `[{"kind":"inverse_hurwitz","index":0},{"kind":"inverse_hurwitz","index":1},{"kind":"forward_hurwitz","index":3}]`

## xiao_to_hamada_shorter_than_paper

- Found: `False`
- Depth: `None`; bound: `<= 3`
- Minimality certified: `False`
- Shortest state paths: `0` (exact: `True`; all emitted: `True`)
- Shortest labeled move sequences: `0` (all emitted: `True`)
- Exhausted within bound: `True`
- Visited: `195` forward + `19` backward states
- Generated edges: `360`
- Operations: `[]`

## xiao_to_hamada_full_baseline

- Found: `True`
- Depth: `4`; bound: `<= 4`
- Minimality certified: `True`
- Shortest state paths: `12` (exact: `True`; all emitted: `True`)
- Shortest labeled move sequences: `12` (all emitted: `True`)
- Exhausted within bound: `False`
- Visited: `195` forward + `195` backward states
- Generated edges: `684`
- Operations: `[{"kind":"cyclic_permutation","amount":6},{"kind":"forward_hurwitz","index":4},{"kind":"inverse_hurwitz","index":1},{"kind":"inverse_hurwitz","index":2}]`

One labeled operation representative per shortest state path:

1. `[{"kind":"cyclic_permutation","amount":6},{"kind":"forward_hurwitz","index":4},{"kind":"inverse_hurwitz","index":1},{"kind":"inverse_hurwitz","index":2}]`
2. `[{"kind":"cyclic_permutation","amount":6},{"kind":"inverse_hurwitz","index":1},{"kind":"forward_hurwitz","index":4},{"kind":"inverse_hurwitz","index":2}]`
3. `[{"kind":"cyclic_permutation","amount":6},{"kind":"inverse_hurwitz","index":1},{"kind":"inverse_hurwitz","index":2},{"kind":"forward_hurwitz","index":4}]`
4. `[{"kind":"forward_hurwitz","index":3},{"kind":"cyclic_permutation","amount":6},{"kind":"inverse_hurwitz","index":1},{"kind":"inverse_hurwitz","index":2}]`
5. `[{"kind":"forward_hurwitz","index":3},{"kind":"inverse_hurwitz","index":0},{"kind":"cyclic_permutation","amount":6},{"kind":"inverse_hurwitz","index":2}]`
6. `[{"kind":"forward_hurwitz","index":3},{"kind":"inverse_hurwitz","index":0},{"kind":"inverse_hurwitz","index":1},{"kind":"cyclic_permutation","amount":6}]`
7. `[{"kind":"inverse_hurwitz","index":0},{"kind":"cyclic_permutation","amount":6},{"kind":"forward_hurwitz","index":4},{"kind":"inverse_hurwitz","index":2}]`
8. `[{"kind":"inverse_hurwitz","index":0},{"kind":"cyclic_permutation","amount":6},{"kind":"inverse_hurwitz","index":2},{"kind":"forward_hurwitz","index":4}]`
9. `[{"kind":"inverse_hurwitz","index":0},{"kind":"forward_hurwitz","index":3},{"kind":"cyclic_permutation","amount":6},{"kind":"inverse_hurwitz","index":2}]`
10. `[{"kind":"inverse_hurwitz","index":0},{"kind":"forward_hurwitz","index":3},{"kind":"inverse_hurwitz","index":1},{"kind":"cyclic_permutation","amount":6}]`
11. `[{"kind":"inverse_hurwitz","index":0},{"kind":"inverse_hurwitz","index":1},{"kind":"cyclic_permutation","amount":6},{"kind":"forward_hurwitz","index":4}]`
12. `[{"kind":"inverse_hurwitz","index":0},{"kind":"inverse_hurwitz","index":1},{"kind":"forward_hurwitz","index":3},{"kind":"cyclic_permutation","amount":6}]`

## bk_global_conjugator_sweep

Tested exactly `6` listed conjugator words, then
searched to depth 4 using every forward/inverse Hurwitz move and every
nonzero cyclic rotation amount.

Useful distinct candidates: `['huang_phi']`.
Alternative to Huang found: `False`.

- `identity` `[]`: found=False
- `huang_phi` `[-1, -1, 5]`: found=True
- `huang_phi_times_iota` `[-1, -1, 5, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4, 1, 2, 3, 4]`: same global action as huang_phi
- `phi_inverse` `[-5, 1, 1]`: found=False
- `t1^-2_t5^-1` `[-1, -1, -5]`: found=False
- `t1^2_t5` `[1, 1, 5]`: found=False
