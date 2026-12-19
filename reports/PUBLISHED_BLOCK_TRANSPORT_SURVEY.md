# Published block-transport survey

## Outcome

The block observation is reusable. It now resolves one source-level
26-factor comparison and compresses the Hurwitz bookkeeping in three separate
published families. Its reusable core is standard braid action, not a new
genus-two relation.

There are two mechanisms. For any ordered factorization

```text
F = (g_1,...,g_m),          H = g_1 ... g_m,
```

the full twist in the braid group on the **factor positions** acts by

```text
(sigma_1 ... sigma_(m-1))^m(F) = H F H^-1.
```

With the repository's zero-based forward-Hurwitz convention, the replay is

```text
(0,1,...,m-2) repeated m times,
```

so it uses `m(m-1)` elementary moves.  The same positions can be offset to
act on a contiguous block inside any longer factorization.  This is the clean
one-line mechanism behind the published rotation examples below.

The second mechanism is the equal-product block shuttle. If ordered blocks
`U,V` have the same product, then for every intervening block `P`,

```text
U P V  ~  V P U.
```

For lengths `k,n,m`, respectively, the deterministic replay uses
`n*m+k*m+m*(m-1)+k*n` elementary moves. This is the mechanism that resolves
the Baykur--Korkmaz substitution-location pair. It is closely aligned with
the standard central-factorization rules in Auroux's Lemma 6
([Geometry & Topology 9 (2005)](https://msp.org/gt/2005/9-1/gt-v9-n1-p06-p.pdf));
no novelty is claimed for the abstract group identity.

The exact results are:

| published calculation | structural replay | what is certified |
|---|---:|---|
| Sakallı--Van Horn-Morris rotation lemmas | 16 targets, `12`--`60` moves | complete textual braid-block statements |
| reconstructed Baykur--Korkmaz versus Matsumoto lift | `12` moves | complete raw-`B_6` comparison |
| Baykur--Korkmaz `W_4W_1` versus `W_2W_3` | `77` moves | complete source-level pure-Hurwitz equivalence |
| Baykur--Hamada Appendix A.1 | `6` moves | the first three displayed algebraic arrows |
| Baykur--Hamada Appendix A.2 | `22` moves | all three displayed algebraic arrows |

The last two rows deliberately stop before the papers' figure-based curve
relabelings and boundary slides.

## Exact, figure-free successes

### Baykur--Korkmaz versus Matsumoto

The exact raw-`B_6` decomposition is

```text
M = A A,
R = A (H A H^-1),
A = (B_0,B_1,B_2,c_L),
H = product(A)=Delta.
```

Apply the factor-position full twist only to the second copy of `A`.  This
gives

```text
M --forward Hurwitz at (4,5,6)^4--> R.
```

Thus the replay has 12 pure Hurwitz moves and uses no global conjugation,
boundary permutation, or framing move.  Reversing it gives the stored
certificate from `R` to `M`, at positions

```text
(6,5,4)^4.
```

Combined with the already closed depth-6 frontier, the currently certified
metric statement is

```text
7 <= d_pure-Hurwitz(M,R) <= 12.
```

No exact distance is claimed.  The
[ordered replay](../certificates/baykur_korkmaz_matsumoto_marked_equivalence.json)
and [regenerated audit](../search/baykur_korkmaz_matsumoto_marked_equivalence.json)
check the endpoint in faithful `B_6`.

### Baykur--Korkmaz substitution transport

Baykur--Korkmaz define four factorizations of `t_delta` and publish
`hat(W)_6=W_4W_1`. With

```text
R = B_0 B_1 B_2 c B_0 B_1 B_2,
P = e x_1 x_2 x_3 d,
Q = x_4,
x = t_c,
E = (t_c1,t_c2)^6,        product(E)=x,
```

the two 26-factor words are

```text
W_4 W_1 = R E P x Q,
W_2 W_3 = R x P E Q.
```

The equal-product shuttle with `(U,V)=(E,(x))` gives the one-line proof

```text
R E P x Q
  ~ R E x (x^-1 P x) Q
  ~ R x E (x^-1 P x) Q
  ~ R x P E Q.
```

The expanded replay has `5+12+60=77` pure Hurwitz moves. It uses no global
conjugation, no figure encoding, and no chain substitution during the path;
the published 2-chain equality is the input identifying `product(E)=x`.
The full report and ordered certificate are
[`SUBSTITUTION_TRANSPORT_EQUIVALENCE.md`](SUBSTITUTION_TRANSPORT_EQUIVALENCE.md)
and
[`baykur_korkmaz_w4w1_to_w2w3.json`](../certificates/baykur_korkmaz_w4w1_to_w2w3.json).

This proves an isomorphism of the corresponding genus-two fiber sums with
their `(-2)` sections distinguished. Neither the 77-move path nor the optional
210-move path from `W_1W_4` is claimed shortest. No prior statement of this
particular comparison was located, but that negative literature search remains
`conjecture`, not a novelty theorem.

### Sakalli--Van Horn-Morris rotations

Theorem 1.2 of Sakalli--Van Horn-Morris gives four literal standard-chain
words, and Lemmas 6.2, 8.2, 8.3, and 8.4 identify all their product-conjugated
rotations by pure Hurwitz moves
([arXiv:2303.01554v1](https://arxiv.org/abs/2303.01554v1)).  The universal
identity proves all four statements uniformly, before capping:

| family | faithful model | word | product-conjugation period | one universal replay |
|---|---:|---|---:|---:|
| `phi_1` | `B_5` | `1234` | 5 | 12 moves |
| `phi_2` | `B_5` | `11234` | 4 | 20 moves |
| `phi_3` | `B_6` | `12345` | 6 | 20 moves |
| `phi_4` | `B_6` | `112345` | 5 | 30 moves |

Exact Artin equality checks the period relations

```text
phi_1^5 = phi_2^4 = Delta_5^2,
phi_3^6 = phi_4^5 = Delta_6^2.
```

All 16 nontrivial rotation targets are regenerated.  Four representative
ordered certificates are stored as
`certificates/published_full_twist_phi*.json`.

This is a proof-complexity collapse, not a metric improvement.  For `phi_1`
and `phi_2`, the repository's exhaustive searches already find much shorter
geodesics: distances `3,5,5,3` and `5,6,5`.  The universal replay is valuable
because it proves every power and remains valid inside arbitrary prefix and
suffix blocks without a search.

That context stability subsumes the repeated uses in the paper where a
splitting produces a block `phi_i^k(phi_i)` inside a longer word.  Once the
block endpoints are textually fixed, the rest of the factorization need not be
encoded to replay the local Hurwitz path.

### Baykur--Hamada Appendix A

Appendix A of Baykur--Hamada, *Lefschetz fibrations with arbitrary signature*
([JEMS 26 (2024)](https://ems.press/content/serial-article-files/47810)),
contains two displayed comparisons with earlier pencils.

In A.1, the first three arrows simply rotate successive leading factors of the
second four-factor block to its right. Under this repository's convention the
complete positional replay is

```text
inverse at (4,5,6, 4,5, 4).
```

The six-move
[`A.1 certificate`](../certificates/published_baykur_hamada_appendix_a1.json)
reaches the three conjugates `B'_2,2,B'_1,2,B'_0,2` printed in the source in a
universal free group. The paper's following step uses a disjointness statement
and then identifies curves after pushing boundary components; those geometric
steps are not certified here.

In A.2, both six-factor halves undergo the same selective right rotations. All
three displayed arrows expand to the single 22-entry replay

```text
(0,1,2,3,4, 6,7,8,9,10,
 0,1,2,3,   6,7,8,9,
 1,2,       7,8),
```

using inverse moves. The
[`A.2 certificate`](../certificates/published_baykur_hamada_appendix_a2.json)
checks all six printed conjugates `A_i,A'_i` in a universal free group. The
subsequent relabeling and boundary slide remain figure-dependent inputs.

So these appendices support a precise, limited conclusion: their Hurwitz
algebra is generic positional block transport; the nontrivial topology lies in
the curve identifications that follow it.

## Partial match: Hamada's MCK lifts

Hamada's equations (7)--(10) introduce
`Delta=t_(B_0)...t_(B_(2h-1))`, compute its action on the curves `a_i,b_i`,
and then turn a long expression into a repeated square
([arXiv:1610.08458](https://arxiv.org/abs/1610.08458)).  Once those displayed
`Delta`-action identities are accepted, the final regrouping has the same
conjugation-through-a-block motif.

This does **not** collapse the hard part of Hamada's calculation.  The proof
that `Delta` is the relevant half twist and the identifications of
`Delta(a_i),Delta(b_i)` use Figures 9 and 10.  Those curves do not yet have an
independent exact encoding here, and Hamada's displayed word is not literally
an unchanged block acted on by the factor-position full twist.  This entry is
therefore labeled `assumption`, not an exact machine verification or a claimed
collapse.

Hamada's later Theorem 7 procedures do not have the simple signature.  They
mix lantern-bred section blocks and finish with a readjustment of the reference
fiber.  The present lemma alone neither proves nor disproves those
equivalences.

## Exact nonapplications

The same structural test does not solve the two long cross-family identities

```text
phi_1^10  versus  phi_2^8       (40 factors in B_5),
phi_3^6   versus  phi_4^5       (30 factors in B_6).
```

Their total products agree exactly, but equality of total products is not a
Hurwitz certificate.  Because those totals are central, the factor-position
full twist fixes each displayed long factorization rather than converting one
base block into the other.  A different relation or ordered replay is still
required.

Likewise, the two block lemmas do not replace:

- the 111-step reconstruction of Baykur--Korkmaz's suppressed `P_i` factors;
- Huang's chain, naturality, and terminal relations in Section 5;
- verifying lantern or chain relations themselves; or
- any figure-to-curve identification.

## Interpretation and novelty boundary

The mathematical identity is standard Hurwitz-braid action, and
Sakalli--Van Horn-Morris explicitly describe the rotation equivalence as
geometrically obvious before supplying direct moves.  No literature novelty
is claimed for the lemma.

What is useful in this branch is concrete:

1. a recognizer for product-conjugated factor blocks;
2. deterministic replay certificates generated without search;
3. a corrected 12-move pure-Hurwitz upper bound for the two boundary lifts;
4. a 77-move proof of the previously unclassified `W_4W_1` versus `W_2W_3`
   comparison;
5. exact positional replays for the algebraic parts of both Baykur--Hamada
   appendix comparisons;
6. an early rejection test that prevents expensive searches on universal
   Hurwitz-full-twist instances; and
7. an explicit list of where the mechanism stops because the blocks, not just
   their placement, change.

The observation does repeatedly collapse published Hurwitz bookkeeping. The
new mathematical leverage is not the abstract braid identity; it is recognizing
that a chain expansion can be transported between two different fiber-sum
summands. That recognition settles the 26-factor comparison without a search.

## Computational record

The deterministic machine-readable audit is
[`search/published_block_transport_audit.json`](../search/published_block_transport_audit.json).
It keeps exact checks separate from the conditional Hamada interpretation.
The generator is `scripts/generate_published_block_survey.py`; malformed or
altered audit data is rejected by exact regeneration tests.
