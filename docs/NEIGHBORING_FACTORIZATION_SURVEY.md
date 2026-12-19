# Neighboring genus-2 factorization survey

## Purpose

This is the candidate queue beyond Huang's three type `(4,3)`
factorizations. A candidate enters the exact search only when both endpoints
have literal algebraic factor lists in a fixed convention. A drawing, a curve
name without a word, or equality only after an unspecified lift is not enough.

The ranking favors:

1. two independent textual encodings;
2. a faithful exact group model before quotienting away boundary or marked-point
   data;
3. factor counts small enough for complete frontiers; and
4. a question not already answered by the source paper.

## Completed text-only pilots

### Sakalli--Van Horn-Morris rotation families

Source: Sumeyra Sakalli and Jeremy Van Horn-Morris, *Singular fibers in
algebraic fibrations of genus 2 and their monodromy factorizations*,
[arXiv:2303.01554](https://arxiv.org/abs/2303.01554). The downloaded source
archive had SHA-256
`270ba28498c8bb5752dadb597bf6884b145d54b6ee74a014e67b4dc404d0e9a8`.

Theorem 1.2 gives the literal standard-chain words

```text
phi_1 = t_1 t_2 t_3 t_4
phi_2 = t_1 t_1 t_2 t_3 t_4.
```

Lemmas 6.2 and 8.3 state that the geometric rotations, written
`phi_i^k(phi_i)`, are Hurwitz equivalent to the displayed factorization using
Hurwitz moves alone. We encode the target as simultaneous conjugation of every
factor by the `k`th power of the total word. The search is in faithful `B_5`,
not only after capping the boundary.

Exact results under unit-cost adjacent forward/inverse Hurwitz moves are:

| family | rotation exponents | exact distances | state-geodesic counts | labeled move-sequence counts |
|---|---|---|---|---|
| `phi_1` | `1,2,3,4` | `3,5,5,3` | `1,5,5,1` | `1,20,20,1` |
| `phi_2` | `1,2,3` | `5,6,5` | `2,8,2` | `2,16,2` |

The two counts differ when forward and inverse moves across commuting factors
give the same graph edge. A state geodesic is a canonical vertex sequence;
labeled sequences additionally distinguish those move labels. Every strict
lower bound has a regenerated frontier-closure commitment in
`search/neighboring_factorizations.json`. Every geodesic is materialized, and
a replay certificate for one deterministic representative of each class is in
`certificates/neighbor_phi*_rotation_*.json`.

The entire `phi_1` orbit closes at 125 exact braid-factorization states. Its
simple Hurwitz graph has radius 6 and diameter 7. The `phi_2` orbit closes at
1024 states, with radius 9 and diameter 12. Projection to ordered transposition
tuples is bijective for both orbits, and every declared edge commutes with this
projection.

This bijection is important for interpretation. The 125-state `phi_1` orbit is
the classical Hurwitz graph of reduced transposition factorizations of a
5-cycle; the cardinality `5^3` is classical, and radius 6 is known. Thus this
family is a clean independent calibration, not a new mapping-class-group
equivalence. The 1024-state `phi_2` cardinality is also the classical genus-zero
Hurwitz number for a transitive five-transposition factorization of cycle type
`(4,1)`. The exact rotation distances, geodesic counts, and orbit-graph metrics
are computational observations whose novelty has not yet been established; a
targeted search located general enumeration and Hurwitz-graph results, but no
source stating these particular metric tables.

The comparison points used for that assessment are the classical Hurwitz
formula as summarized in Theo Douvropoulos, *Hurwitz numbers for reflection
groups III: Uniform formulae*,
[DOI 10.1112/jlms.70102](https://doi.org/10.1112/jlms.70102), and Yuval
Khachatryan-Raziel, *On the center of the Hurwitz graph*,
[arXiv:1508.02620](https://arxiv.org/abs/1508.02620). They establish the
enumerative and general graph-theoretic context, not the distance/geodesic
tables emitted here.

### Matsumoto type `(6,2)` boundary lift

Source: Mustafa Korkmaz, *Noncomplex smooth 4-manifolds with Lefschetz
fibrations*, [arXiv:math/0103135](https://arxiv.org/abs/math/0103135). The
downloaded source archive had SHA-256
`2d8a6af46aa043ab51fc49cd0a3d4dd29c54917b902e71f170bd900033afcc42`.

Specializing Korkmaz's textual `beta_k` formulas to `g=2` gives, in `B_6`,

```text
q_0 = 1234             B_0 = q_0 5 q_0^-1
q_1 = 1123             B_1 = q_1 4 q_1^-1
q_2 = 2112             B_2 = q_2 3 q_2^-1
c   = (21)^6
M   = (B_0 B_1 B_2 c)^2.
```

These formulas require no figure transcription. Exact Artin equality verifies
that `product(M)` is the full twist in `B_6`; the independent faithful closed
genus-2 model verifies that it becomes the identity with homology action `I_4`.

Let `H=B_0 B_1 B_2 c`. The list `H M H^-1` (simultaneous factor
conjugation) is distinct from `M` in `B_6`, while the two lists become identical
after capping to the closed genus-2 group because `H` becomes the central
hyperelliptic involution. A complete pure-Hurwitz search through depth 6 finds
no path, so the boundary-sensitive distance is at least 7. This is only a
bounded lower bound, not an inequivalence statement. The state cap was not
reached; the closure artifact is embedded in
`search/neighboring_factorizations.json`.

### Baykur--Korkmaz type `(6,2)` reconstruction

Source: R. Inanc Baykur and Mustafa Korkmaz, *Small Lefschetz fibrations
and exotic 4-manifolds*,
[arXiv:1510.00089v2](https://arxiv.org/abs/1510.00089v2). The downloaded
source archive had SHA-256
`676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39`.

Section 3.1 starts from the textual five-chain word

```text
(12345)^6 = P_1 (12)^6 P_2 (45)^6
```

but suppresses the six factors in `P_1,P_2`, saying only that each is a
conjugate of `3`. The repository now supplies the missing witness. A stable
factor partition uses 108 replayed adjacent Hurwitz moves to expose the two
chain blocks while tracking the origin and an explicit conjugator for every
factor. Two relations from the versioned registry
`huang-hurwitz/neighbor-block-relation-registry/v1` then replace the chain
blocks by the separating factors `c,c'`. The final operation is the source's
stated global conjugation by `(454)^-1`. Every step records its exact position,
input and output states, product check, and checker result in
`certificates/baykur_korkmaz_matsumoto_rewrite.json`.

In faithful `B_6`, the reconstructed source-conjugated list is distinct from
Korkmaz's symmetric Matsumoto list, although both totals are the full twist.
In the independent closed genus-2 model the two ordered factor lists are
factorwise identical, verifying Baykur--Korkmaz's stated capped
identification. Complete pure-Hurwitz frontiers through depth 6 contain 987
states on each side, generate 3836 labeled edges, and do not meet. Thus this
particular pair of boundary lifts also has distance at least 7. This is not an
inequivalence statement, and it is not a second closed genus-2 factorization:
the capped lists are already identical.

The pair is in fact pure-Hurwitz equivalent. A separate exact certificate
carries the reconstructed lift to Matsumoto with twelve inverse Hurwitz moves
and no simultaneous conjugation. Together with the depth-6 closure, this gives
the current certified bracket `7 <= d <= 12`; no exact distance is claimed.

### Exact boundary-lift interpretation

The follow-up audit identifies the map, its kernel, and the factorwise
difference. In the chosen chain coordinates,

```text
q : B_6 ~= SMod(Sigma_2^2) -> Mod(Sigma_2)=H_2
```

is the branched-cover lift followed by capping both boundary components and
forgetting their cap centers. For `r=1234554321` and `z=(12345)^6`, the
Birman--Hilden presentation gives

```text
ker(q) = normal_closure(r^2, z, [sigma_1,r]).
```

If `R` is the reconstructed endpoint, `M` is the Matsumoto endpoint, and
`kappa_i=R_i M_i^-1`, then `kappa_0,...,kappa_3` are identities in raw `B_6`.
The other four are nontrivial, noncentral even point pushes in `ker(q)`. The
most transparent component is

```text
kappa_7 = (sigma_5 sigma_4)^6 (sigma_2 sigma_1)^-6
        = t_(c_R) t_(c_L)^-1,
```

where the two genus-one separating curves are distinct relative to the two
boundary components but become isotopic after capping. Both complete totals
are already the same raw braid `z`, which lifts to
`t_delta+ t_delta-`. Thus the two words carry the same two `(-1)` section
self-intersections. For a fixed ordered presentation the distinction is
noncentral section-position data, not a central/boundary-twist discrepancy.
It is nevertheless pure-Hurwitz trivial: with
`A=(B_0,B_1,B_2,c_L)` and `H=product(A)=Delta`, exact raw-braid equality gives
`M=A*A` and `R=A*(H*A*H^-1)`. The factor-position Hurwitz full twist on the
second copy of `A` identifies them in twelve moves without global conjugation
or swapping the boundary components. The full
exact tuple and completed interpretation are in
[`search/baykur_korkmaz_matsumoto_boundary_lift.json`](../search/baykur_korkmaz_matsumoto_boundary_lift.json)
and the
[`marked-lift equivalence report`](../reports/MARKED_LIFT_EQUIVALENCE.md).

## Ranked next candidates

| rank | pair or family | factors | exact input status | research value / obstacle |
|---:|---|---:|---|---|
| resolved | substitution-location pair `W_1 W_4` versus `W_2 W_3`, both type `(22,4)` | 26 | completely textual modulo the standard published 2-chain relation | Pure-Hurwitz equivalent by a 210-move certificate; the sharper published ordering `W_4W_1` has a 77-move structural proof. No metric minimum is claimed. |
| 1 | Nakamura's type `(10,10)` factorization | 20 | explicit named conjugates and lantern substitution; several named curves remain figure-dependent | High topological value, but geometry discharge and a search architecture exploiting blocks are prerequisites. |
| benchmark | `phi_1^10` versus `phi_2^8` | 40 | completely textual in `B_5` | The source explicitly states Hurwitz equivalence. Useful only as a certificate/scaling benchmark, not an open target. |
| benchmark | `phi_3^6` versus `phi_4^5` | 30 | completely textual in `B_6` | The source explicitly states Hurwitz equivalence. Same benchmark role with six branch points. |

Here `W_1` is a type `(4,3)` word, `W_2` is Matsumoto's type `(6,2)`
word, `W_3` is obtained from `W_1` by one 2-chain expansion, and `W_4`
is obtained from `W_2` by the same kind of expansion. Consequently
`W_1 W_4` and `W_2 W_3` both have type `(22,4)` and 26 factors, but this
numerical coincidence alone does not imply Hurwitz equivalence. The actual
proof uses the equal-product block shuttle on the literal decomposition

```text
W_4W_1=R E P x Q,        W_2W_3=R x P E Q,
product(E)=x.
```

See
[`SUBSTITUTION_TRANSPORT_EQUIVALENCE.md`](../reports/SUBSTITUTION_TRANSPORT_EQUIVALENCE.md).

## Novelty boundary

The repository currently supports the following claims:

- `exact_external`: all displayed standard-chain and Korkmaz `beta_k` input
  words, subject only to the explicitly stated convention alignment;
- `bounded_search`: the seven exact rotation distances and geodesic counts,
  because their strict lower frontiers close and an upper path replays;
- `bounded_search`: Matsumoto's boundary-lift distance is greater than 6;
- `exact_external`: all six suppressed Baykur--Korkmaz `P_i` factors are
  recovered by a replayable certificate, and the stated identification with
  Matsumoto holds factorwise after capping;
- `exact_external`: the factorwise discrepancy is an explicitly regenerated
  noncentral even point-push cocycle in the capping kernel; both raw totals are
  the same boundary multitwist and both section-square lists are `(-1,-1)`;
- `exact_external`: the reconstructed and Matsumoto lifts are related by
  twelve pure Hurwitz moves in raw `B_6`; the point-push tuple is therefore
  not even a pure-Hurwitz invariant;
- `bounded_search`: the reconstructed Baykur--Korkmaz and Matsumoto boundary
  lifts have pure-Hurwitz distance greater than 6 in `B_6`;
- `exact_external`: both completed finite braid orbits project bijectively to
  their finite transposition-factorization orbits.
- `exact_external`: `W_4W_1` and `W_2W_3` are pure-Hurwitz equivalent by a
  77-move ordered replay in the universal one-relator group; `W_1W_4` and
  `W_2W_3` have a 210-move replay;
- `conjecture`: no prior statement of the 26-factor comparison was located.
  This negative search is not a proof of literature novelty.

It does **not** claim that any of these numerical classifications is absent
from the literature. The reconstructed Baykur--Korkmaz/Matsumoto pair is now
proved equivalent under pure Hurwitz equivalence, and the larger
substitution-location pair is now also resolved by a structural certificate.

## Search-engine bottleneck exposed by the pilot

The `phi_1` and `phi_2` orbits close in small finite quotients. The two
Matsumoto pure-Hurwitz pilots do not close in the tested depth: their raw
distinctions lie in point-pushing data killed by capping. For each depth-6
comparison, the two exact frontiers contain 987 states apiece and jointly
generate 3836 declared edges. At greater depths, the current faithful Artin
action spends most of its time canonicalizing long conjugated free-group words.
These are now search-engine benchmarks, not open marked-fibration questions:
the half-monodromy pilot is equivalent by its defining global conjugation, and
the reconstructed pair has the explicit 12-operation pure-Hurwitz equivalence.
A deeper pure-Hurwitz search is therefore not a research priority.

The broader structural test is documented in
[`reports/PUBLISHED_BLOCK_TRANSPORT_SURVEY.md`](../reports/PUBLISHED_BLOCK_TRANSPORT_SURVEY.md).
It verifies all four Sakalli--Van Horn-Morris rotation families by the
factor-position full-twist identity, while recording the Hamada and
cross-family cases where that identity does not discharge the geometric or
algebraic work.
