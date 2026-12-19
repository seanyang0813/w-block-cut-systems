# Relative sidewise Hurwitz moves and a preserved fiber-sum neck

Status: exact algebraic lemma, with the geometric realization reduced to the
standard marked-monodromy construction. This report does not address novelty.
Conventions are those of
[MATHEMATICAL_SPEC.md](../docs/MATHEMATICAL_SPEC.md): ordered products are
written left-to-right, and no global conjugation is included in the symbol
`~_H` below.

## 1. Algebraic statement

Write

\[
A=(a_1,\ldots,a_u),\qquad B=(b_1,\ldots,b_v)
\]

for ordered factorizations in a group (G), and let (AB) denote their
concatenation. A forward elementary Hurwitz move is

\[
(x,y)\longmapsto(xyx^{-1},x),
\]

and an inverse move is

\[
(x,y)\longmapsto(y,y^{-1}xy).
\]

Both preserve the ordered product of the affected pair.

> **Algebraic sidewise-replay lemma.** Suppose (A\sim_H A') and
> (B\sim_H B') by elementary Hurwitz moves only. Then
> 
> \[
> AB\sim_H A'B'
> \]
> 
> by a sequence in which no elementary move uses one factor from the
> (A)-interval and one factor from the (B)-interval.

### Proof

Replay the moves (A\to A') at their original zero-based positions. Hurwitz
moves preserve length, so the cut remains after position (u-1). Replay the
moves (B\to B') after adding (u) to every position. Every affected pair
lies wholly on one side of the cut. This gives (A'B') and proves the claim.

No centrality assumption and no separately imposed equality of products is
needed for this algebraic statement: pure Hurwitz equivalence already implies

\[
\operatorname{prod}(A)=\operatorname{prod}(A'),\qquad
\operatorname{prod}(B)=\operatorname{prod}(B').
\]

The central boundary-twist hypothesis enters only when the two intervals are
interpreted as sectioned Lefschetz-fibration summands.

## 2. Relative geometric statement

Let (delta) be the boundary of (Sigma_g^1), with (g\ge2). Assume that
(A,A',B,B') are positive Dehn-twist factorizations in
(Gamma_g^1) satisfying

\[
\begin{aligned}
\operatorname{prod}(A)&=\operatorname{prod}(A')=t_\delta^p,\\
\operatorname{prod}(B)&=\operatorname{prod}(B')=t_\delta^q,
\end{aligned}
\]

and that (A\sim_HA') and (B\sim_HB') by elementary pure Hurwitz moves.
Because (t_\delta) is central, (AB) and (A'B') both factor
(t_\delta^{p+q}). They therefore define genus-(g) Lefschetz fibrations
over (S^2) with a distinguished section of square (-(p+q)).

Choose a circle (C\subset S^2) separating the critical values belonging to
the first and second factor intervals. Its inverse image is the native
fiber-sum neck

\[
Y_C=f^{-1}(C)\cong\Sigma_g\times S^1.
\]

> **Relative Sidewise Hurwitz Lemma.** Under the hypotheses above, the
> sectioned fibrations associated with (AB) and (A'B') are isomorphic by
> an isomorphism carrying (Y_C) to the corresponding native neck. The base
> diffeomorphism can be chosen to be the identity on a collar of (C). The
> isomorphism preserves the distinguished section and its intersection with
> the neck. No global conjugation and no Hurwitz move crossing (C) is used.

### Proof

Place the critical values for (A) and (B) in the interiors of the two
disks bounded by (C), and choose the distinguished paths compatibly with
the concatenation (AB). An elementary Hurwitz move is realized by a
half-twist interchanging two adjacent critical values. For the replay
sequence above, the half-twists for (A) can be supported in the interior of
the (A)-disk, and those for (B) in the interior of the (B)-disk. Every
such base diffeomorphism is the identity on a fixed annular collar of (C).

The usual monodromy construction of the fibration isomorphism is local over
these supporting disks: match the regular fibers using the unchanged marking,
then extend across the Lefschetz critical neighborhoods whose vanishing
cycles are related by the elementary move. Over the collar of (C), neither
the base map nor the marked monodromy has changed. After fixing the common
collar trivialization, the total-space isomorphism can consequently be chosen
fiber-preserving there. In particular, it carries the inverse image of (C)
to the inverse image of (C).

All factors lie in (Gamma_g^1) and fix the distinguished boundary
pointwise. Thus the same local construction preserves the section obtained
from that boundary marking. Equality of the side products as the literal
powers (t_\delta^p) and (t_\delta^q), rather than equality only after
capping the boundary, matches the normal framing of the section on each side.
This proves the relative sectioned statement.

## 3. Relation to the standard correspondence

Baykur and Hayano prove that Hurwitz-equivalent marked monodromy
factorizations characterize isomorphic Lefschetz fibrations with
multisections; their proof constructs the total-space diffeomorphism by
matching the complement of critical-value disks and extending over the local
critical models. See [Theorem 3.1 and its proof](https://arxiv.org/html/1504.03051v2#S3.SS1)
and the [framed-group discussion and Corollary 3.8](https://arxiv.org/html/1504.03051v2#S3.SS2).
They also observe that the additional framing-conjugation move is unnecessary
for pure multisections, hence for a disjoint union of sections.

The prescribed-circle statement above is not quoted as a separate theorem of
Baykur--Hayano. It is the support-localized version of their construction:
all elementary path changes occur in the two chosen disks, so the intervening
collar is left alone.

## 4. What the lemma does and does not prove

The conclusion is exactly what the individual-neck classification needs:
sidewise pure-Hurwitz equivalences in (Gamma_g^1) yield an isomorphism of
sectioned fibrations carrying the selected native neck.

It does not assert any of the following:

- equality of capped ((n,s))-types implies relative equivalence;
- arbitrary independent global conjugations on the two sides glue
  compatibly;
- the induced map is pointwise the identity on the neck;
- the gluing map has been classified up to a mapping-class double coset;
- every embedded fiber-sum neck arises from a displayed block boundary.

For a stronger pointwise OUTER-boundary statement with an unchanged
based fiber marking and a chosen pointed boundary trivialization, see
the separate [boundary-gauge normalization](RELATIVE_PRIME_NECK_BOUNDARY_ACTION.md#2-the-extra-boundary-normalization-argument).
It uses the additional $\pi_1\operatorname{Diff}_0(\Sigma_g,p)=0$
argument; pointwise identity is not inferred merely from preservation
of a selected neck in the lemma above.

For the (W)-block application, the missing algebraic input is therefore the
full equality of side data ((k,n,s)), where (k) is the boundary-twist
exponent. Once that equality is checked, the arbitrary-(W) theorem supplies
the pure sidewise Hurwitz sequences and this lemma preserves the selected
neck.

## 5. Evidence boundary

- The index-shifted replay argument is `exact_external` and is also directly
  checkable by the repository certificate machinery.
- The marked factorization/fibration correspondence is a published theorem.
- The relative support statement is an ordinary geometric proof obtained by
  retaining the supports in that construction; it is not claimed to have
  been formalized in Lean.
- No conclusion here depends on a bounded search or on the 77-move
  certificate.
