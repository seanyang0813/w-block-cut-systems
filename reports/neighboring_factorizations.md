# Neighboring genus-2 factorization search

This first text-only corpus uses the standard-chain formulas for `phi_1`
and `phi_2` in Sakalli--Van Horn-Morris (arXiv:2303.01554). No figure
encoding enters these computations. Search is in the faithful Artin braid
group `B_5`, before capping the boundary.

## phi1

- Word: `[1, 2, 3, 4]`
- Exact closed Hurwitz orbit: `125` states
- Simple orbit graph: radius `6`, diameter `7`
- Projection to transposition tuples: bijective `True`

| rotation exponent | exact distance | state geodesics | labeled sequences | lower frontier |
|---:|---:|---:|---:|:---:|
| 1 | 3 | 1 | 1 | closed through 2 |
| 2 | 5 | 5 | 20 | closed through 4 |
| 3 | 5 | 5 | 20 | closed through 4 |
| 4 | 3 | 1 | 1 | closed through 2 |

## phi2

- Word: `[1, 1, 2, 3, 4]`
- Exact closed Hurwitz orbit: `1024` states
- Simple orbit graph: radius `9`, diameter `12`
- Projection to transposition tuples: bijective `True`

| rotation exponent | exact distance | state geodesics | labeled sequences | lower frontier |
|---:|---:|---:|---:|:---:|
| 1 | 5 | 2 | 2 | closed through 4 |
| 2 | 6 | 8 | 16 | closed through 5 |
| 3 | 5 | 2 | 2 | closed through 4 |

## Matsumoto boundary-lift pilot

Korkmaz's textual `beta_k` formulas give all eight factors without a
figure transcription. Their product is the full twist in faithful `B_6`
and becomes the identity after passing to the closed genus-2 group.

- Exact type: `[6, 2]`; factor count: `8`
- Product equals the `B_6` full twist: `True`
- Closed total is identity: `True`
- The half-monodromy conjugate is distinct in `B_6` but identical after capping: `True` / `True`
- Pure-Hurwitz path through depth `6`: `False`; frontier fully closed: `True`

Thus this pilot certifies a pure-Hurwitz lower bound of at least
seven moves. Under generalized equivalence the endpoints are already
related by the global conjugation used to define the target, so this is
a metric benchmark rather than an inequivalence question.

## Baykur--Korkmaz `(6,2)` reconstruction

Baykur--Korkmaz suppress the six conjugates comprising `P_1` and
`P_2`. A deterministic replay starts from `(12345)^6`, uses 108
adjacent Hurwitz moves to expose the two chain blocks, applies two
registered 2-chain regroupings, and then applies their stated
conjugator `(454)^-1`.

- Replay steps: `111` (`42` forward, `66` inverse, two registered block relations, one global conjugation)
- Recovered suppressed factors: `6`
- Distinct in faithful `B_6`: `True`
- Factorwise identical to Matsumoto after capping: `True`
- Pure-Hurwitz path through depth `6`: `False`; frontier fully closed: `True`

This independently fills the algebraic gap left by the suppressed
`P_i` factors and verifies the paper's closed genus-2 identification.
The exact boundary-lift audit identifies the discrepancy as a
noncentral even point-pushing cocycle in the capping kernel. Both
totals are the same boundary multitwist and therefore encode two
sections of square `-1`. The separate marked-lift certificate proves
`M=A*A` and `R=A*(H*A*H^-1)` and replays `R` to `M` with twelve
inverse Hurwitz moves and no global conjugation. Thus the point-push
tuple is pure-Hurwitz trivial; the depth-6 closure and this replay give
the current bracket `7 <= d <= 12`.

## Interpretation

These are exact minimal-path classifications for the rotation claims in
the cited paper. The orbit projections are bijective, so this pilot is a
calibration against finite Hurwitz combinatorics rather than evidence of
a new mapping-class-group equivalence. The distance and geodesic-count
figures are candidate computational observations until a dedicated
literature review establishes novelty.
