# Fiber-sum primeness of the four Baykur--Korkmaz (W)-blocks

Status: complete. Here “prime” means indecomposable as a nontrivial genus-two
Lefschetz fiber sum. It does not mean irreducible as a smooth four-manifold.

## 1. Source statements

The source-defined blocks have types

\[
W_1:(4,3),\qquad W_2:(6,2),\qquad
W_3:(16,2),\qquad W_4:(18,1).
\]

Baykur--Korkmaz, *Small Lefschetz fibrations and exotic 4-manifolds*,
[Lemma 5](https://arxiv.org/html/1510.00089v2#S2.SS3) gives the following
necessary conditions for every nontrivial genus-two Lefschetz fibration of
type ((n,s)):

\[
n+2s\equiv0\pmod {10},\qquad
2n-s\ge3,\qquad
n+7s\ge20.
\tag{1}
\]

Their [Proposition 9](https://arxiv.org/html/1510.00089v2#S3.SS4) states that
every genus-two fibration of type ((4,3),(6,2),(18,1)), or ((20,0)) is
indecomposable, and identifies its total space. It therefore directly covers
(W_1,W_2,W_4). It does not include type ((16,2)); their Remark 11 instead
discusses the homeomorphism type of their particular (W_3) total space.

For completeness, the uniform arithmetic proof below establishes
indecomposability of all four blocks from (1), including (W_3).

## 2. Additivity under fiber sum

If a genus-two fibration of type ((n,s)) decomposes as a nontrivial fiber
sum of fibrations of types ((n_1,s_1)) and ((n_2,s_2)), concatenation of
their monodromy factorizations gives

\[
(n,s)=(n_1+n_2,s_1+s_2).
\tag{2}
\]

Each summand is nontrivial, so each pair ((n_i,s_i)) satisfies (1). In
particular, each positive integer (n_i+2s_i) is a multiple of (10).

## 3. The types of weight (10)

Both (W_1) and (W_2) have

\[
n+2s=10.
\]

If either split nontrivially, (2) would express (10) as a sum of two
positive multiples of (10), which is impossible. Thus (W_1) and (W_2)
are indecomposable.

## 4. The types of weight (20)

Both (W_3) and (W_4) have

\[
n+2s=20.
\]

In a nontrivial split, each summand must therefore have weight exactly (10):

\[
n_i+2s_i=10.
\tag{3}
\]

Substituting (n_i=10-2s_i) into the third inequality of (1) yields

\[
n_i+7s_i=10+5s_i\ge20,
\]

so every summand would require (s_i\ge2).

For (W_4), equation (2) gives (s_1+s_2=1), contradicting
(s_1,s_2\ge2). For (W_3), it gives (s_1+s_2=2), again contradicting
(s_1,s_2\ge2). Hence both are indecomposable.

This also gives the explicit (W_3) check sometimes obscured by listing
cases. If one writes all possible weight-(10) side types with
(0\le s_i\le2), they are ((10,0),(8,1),(6,2)); the first two violate
(n+7s\ge20), and using ((6,2)) leaves a complementary ((10,0)), which
violates it.

## 5. Why binary indecomposability is enough

An iterated fiber-sum expression with three or more nontrivial leaves has a
top binary split: group one branch against the union of the remaining
branches. Therefore ruling out every nontrivial two-summand split rules out
all iterated decompositions.

We have proved:

> **Proposition.** Each (W_i), (1\le i\le4), is fiber-sum
> indecomposable. The assertion for (W_1,W_2,W_4) is also explicitly
> published in Baykur--Korkmaz Proposition 9. The assertion for (W_3)
> follows directly from their Lemma 5 necessary conditions.

## 6. Exact role in the (D_{m,r}) theorem

Every displayed word

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r}
\]

has (2m) native summand blocks. The proposition proves that cutting at all
(2m-1) native boundaries gives a complete system of (2m) prime
fiber-sum pieces. No claim is made that these are all prime decompositions of
the total fibration.

## 7. Computational cross-check

The repository function `admissible_proper_type_splits` enumerates all
nonnegative pairs satisfying (1), and the generated geometric audit records
an empty split list for each of the four (W_i)-types. This is a deterministic
arithmetic check of the proof, not its logical basis.
