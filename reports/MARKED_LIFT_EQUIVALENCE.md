# The point-push discrepancy is pure-Hurwitz trivial

## Result

The reconstructed Baykur--Korkmaz two-boundary lift and the symmetric
Matsumoto two-boundary lift define the same marked Lefschetz-fibration
factorization under the standard equivalence relation. An explicit exact
certificate carries the Baykur--Korkmaz endpoint to the Matsumoto endpoint by

```text
12 inverse Hurwitz moves.
```

No global conjugation, boundary-component permutation, or framing conjugation
is used. The equivalence already holds in the boundary-fixing hyperelliptic subgroup

```text
B_6 ~= SMod(Sigma_2^2) < Mod_partial(Sigma_2^2).
```

Consequently, the previously computed four-component point-push tuple is real
data for a fixed ordered presentation, but it is not an invariant of the
marked fibration or of the associated two-base-point pencil.

The earlier exhaustive depth-6 search and this upper path now give the honest
metric bracket `7 <= d <= 12`. No exact distance is claimed.

## The exact block identity

Let

```text
A = (B_0, B_1, B_2, c_L),
H = product(A).
```

Faithful Artin equality in raw `B_6` verifies

```text
H = Delta,
H^2 = z = (12345)^6,
M = A A,
R = A (H A H^-1).
```

Here `Delta` is the Garside half twist and `H A H^-1` means simultaneous
conjugation of all four factors. Thus the four nontrivial discrepancies have
the uniform form

```text
kappa_(4+j) = H A_j H^-1 A_j^-1 = [H,A_j],       j=0,1,2,3.
```

For the separating factor this recovers

```text
kappa_7 = [H,c_L] = c_R c_L^-1
        = (sigma_5 sigma_4)^6 (sigma_2 sigma_1)^-6.
```

So the point-push tuple is not an unexplained choice of four kernel elements:
it is precisely the commutator tuple produced by conjugating the second copy
of the Matsumoto half-factorization by its own product.

## The replayable pure-Hurwitz equivalence

For every `m`-factor word `F` with product `H`, the full twist in the Hurwitz
braid group on the factor positions acts by simultaneous conjugation:

```text
(sigma_1 ... sigma_(m-1))^m(F) = H F H^-1.
```

Apply this identity only to the second four-factor block of `M=A A`. With
zero-based positions in the full eight-factor list,

```text
4,5,6,  4,5,6,  4,5,6,  4,5,6
```

gives

```text
A A  --12 forward Hurwitz moves-->  A (H A H^-1) = R.
```

Reversing this path gives the stored direction from `R` to `M`, using inverse
Hurwitz moves at

```text
6,5,4,  6,5,4,  6,5,4,  6,5,4.
```

Every operation, zero-based position, before-state, after-state, total product,
and checker result is in the
[12-step replay certificate](../certificates/baykur_korkmaz_matsumoto_marked_equivalence.json).
The accompanying
[deterministic audit](../search/baykur_korkmaz_matsumoto_marked_equivalence.json)
regenerates the block decomposition and rejects altered conclusions.

## General Hurwitz-full-twist lemma

The mechanism is not special to genus two.

> **Lemma.** Let `A=(a_1,...,a_m)` be a factorization in a group and let
> `H=product(A)`. Then the forward Hurwitz positions
> `(0,1,...,m-2)` repeated `m` times carry `A` to `H A H^-1`.
> Consequently, `A A` and `A(H A H^-1)` are related by `m(m-1)` pure
> Hurwitz moves supported on the second block.

This is the standard action of the central full twist in the braid group on
the factor positions. It follows directly by iterating the displayed forward
Hurwitz rule. Notice that no centrality assumption on `H^2` and no global
conjugation are needed.

There is also a capping-extension version. If `pi:E->G` is a homomorphism and
`pi(H)` is central, then `A A` and `A(H A H^-1)` become factorwise identical
under `pi`; their relative elements are the kernel commutators `[H,a_j]`.
This apparently noncentral kernel cocycle is nevertheless pure-Hurwitz
trivial by the lemma. The present
Baykur--Korkmaz/Matsumoto pair is the first audited example in this repository.

## Transformation laws for the relative tuple

Let aligned lifts satisfy

```text
R_i = kappa_i M_i,
kappa_i = R_i M_i^-1,
```

and write `{}^g k = g k g^-1`. For a simultaneous forward Hurwitz move on
`a=M_i`, `b=M_(i+1)`, direct multiplication gives

```text
kappa_i'     = kappa_i * {}^a(kappa_(i+1))
                         * {}^(a b a^-1)(kappa_i^-1),
kappa_(i+1)' = kappa_i.
```

For the inverse Hurwitz move,

```text
kappa_i'     = kappa_(i+1),
kappa_(i+1)' = {}^(b^-1)(kappa_(i+1)^-1 * kappa_i
                         * {}^a(kappa_(i+1))).
```

For simultaneous global conjugation by `phi`,

```text
kappa_i' = phi kappa_i phi^-1.
```

The audit checks the two Hurwitz formulas at every one of the seven adjacent
positions using faithful raw-`B_6` equality, and checks the global formula with
`phi=H`.

For the remaining standard operations:

- Relabeling the two sections is represented by the deck involution swapping
  the two boundary components. It centralizes the lifted `B_6` image, so it
  fixes this tuple. More importantly, the displayed equivalence does not need
  this operation.
- Baykur--Hayano's framing conjugation changes an individual lift by a boundary
  twist. Their paper observes that this operation is unnecessary for a pure
  multisection, because interior Dehn twists commute with boundary twists. All
  eight factors here are interior Dehn twists, so framing conjugation acts
  trivially.

## Candidate-invariant audit

The explicit raw-group equivalence is a decisive falsification: any function
proved invariant under Hurwitz moves must take the same
value on `R` and `M`. The cheaper candidates fail as follows.

| candidate | exact outcome |
|---|---|
| closed `H_1(Sigma_2)` / symplectic action | already identical factorwise |
| `B_6` abelianization | every `kappa_i` has exponent sum zero; factor exponent profiles agree |
| conjugacy classes of factors | agree, since the second `R` block is `H A H^-1` |
| subgroup generated by the factors | equal, since `H=product(A)` lies in the subgroup generated by `A` |
| point-push `F_5` abelianization | initially nonzero, hence not preserved by the equivalence |
| relative `H_1(Sigma_2^2)` | initially distinguishes three factors, but six exact forward Hurwitz moves at `4,4,5,4,4,5` erase it factorwise |
| products, commutators, and cocycle classes | the complete tuple lies in the stabilizer orbit of the trivial tuple |
| lower-central, nilpotent, pure-braid, configuration-space, or functorial cohomology quotients | the replay maps to an equivalence in every such quotient, so none can separate this pair while remaining invariant under the allowed moves |

The last statement does not say that these quotients are useless for other
factorizations. It says only that they cannot distinguish two endpoints already
connected in the source group.

## Mathematical interpretation and literature boundary

Baykur--Hayano prove that marked Lefschetz fibrations are classified by Hurwitz
moves and global conjugation in the marked mapping class group, and that the
framing move is redundant for a disjoint union of sections
([arXiv:1504.03051](https://arxiv.org/abs/1504.03051)). Their theorem turns the
raw `B_6` replay above into an equivalence of the marked two-section
factorizations. Baykur--Korkmaz only describe their word as *a lift* of
Matsumoto's factorization
([arXiv:1510.00089](https://arxiv.org/abs/1510.00089)), while Hamada studies
multiple section-bearing lifts of the same fibration
([arXiv:1610.08458](https://arxiv.org/abs/1610.08458)).

The standard classification theorem and Hurwitz-full-twist mechanism are not
new. The project contribution is the explicit recognition
`R=A(H A H^-1)`, its strict 12-operation replay, and the boundary-kernel audit.
No literature-novelty claim is made for the universal mechanism. Its behavior
on other published calculations is assessed in the
[block-transport survey](PUBLISHED_BLOCK_TRANSPORT_SURVEY.md).

## Consequence for the research queue

The strongest valid conclusion is a useful negative result:

> **Pure-Hurwitz equivalence theorem (`exact_external`).** The reconstructed
> Baykur--Korkmaz and symmetric Matsumoto two-boundary factorizations are
> pure-Hurwitz equivalent in the boundary-fixing `B_6` subgroup by twelve
> Hurwitz moves. Hence their noncentral
> point-push discrepancy is presentation-level and does not distinguish their
> marked section data.

The point-push tuple cannot supply an invariant for the `W_1W_4` versus
`W_2W_3` comparison. That pair has since been resolved independently by
equal-product block transport: `W_4W_1 ~ W_2W_3` in 77 pure Hurwitz moves,
and the displayed `W_1W_4` ordering in 210 moves. See
[`SUBSTITUTION_TRANSPORT_EQUIVALENCE.md`](SUBSTITUTION_TRANSPORT_EQUIVALENCE.md).
