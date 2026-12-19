# Expert brief: Baykur--Korkmaz substitution transport and embedded decompositions

Status date: 2026-08-22. Mathematical validity and novelty are kept separate.
The full audits are
[CURRENT_THEOREM_HOSTILE_AUDIT.md](CURRENT_THEOREM_HOSTILE_AUDIT.md),
[EMBEDDED_DECOMPOSITION_LITERATURE_MAP.md](EMBEDDED_DECOMPOSITION_LITERATURE_MAP.md),
and [NOVELTY_BOUNDARY.md](NOVELTY_BOUNDARY.md).

## 1. Strongest current theorem

Let \(W_1,\ldots,W_4\in\Gamma_2^1\) be the literal source-defined
Baykur--Korkmaz positive factorizations of \(t_\delta\). Two arbitrary finite
literal products of these blocks are pure-Hurwitz equivalent if and only if
their count vectors have the same

\[
k=\sum_i a_i,\qquad
n=4a_1+6a_2+16a_3+18a_4,\qquad
s=3a_1+2a_2+2a_3+a_4.
\]

Equivalently, their generated Hurwitz monoid is

\[
\mathbb N^4/\langle e_1+e_4=e_2+e_3\rangle.
\]

For every \(m\geq1\), the \(m+1\) words

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r},
\qquad 0\leq r\leq m,
\]

are pure-Hurwitz equivalent in \(\Gamma_2^1\), factor
\(t_\delta^{2m}\), and have type \((22m,4m)\). They therefore describe one
fixed sectioned genus-two Lefschetz fibration
\((X_m,f_m,S_m)\), with \(S_m^2=-2m\).

Retaining the native boundaries between the \(2m\) blocks gives complete
prime fiber-sum cut systems \(\mathcal Y_{m,r}\). These systems are pairwise
inequivalent under arbitrary ambient diffeomorphisms of \(X_m\), even after
forgetting \(f_m\) and \(S_m\). Consequently

\[
d_{\mathrm{emb}}(X_m,f_m,S_m)\geq m+1.
\]

This is a lower bound, not a classification of every prime decomposition.
The algebraic theorem is exact-external, with a formally checked
integer-kernel component and replayable certificates. The geometric upgrade
uses explicitly recorded published inputs about the blocks and
marked-monodromy correspondence.

## 2. Shortest conceptual proof

Write

\[
W_1=PxQ,\qquad W_2=Rx,\qquad W_3=PEQ,\qquad W_4=RE,
\]

where \(x=t_c\) and \(E=(t_{c_1}t_{c_2})^6\) has
\(\operatorname{prod}(E)=x\). The standard equal-product shuttle says that
blocks with equal products can pass across an intervening block by elementary
Hurwitz moves, without global conjugation. Hence

\[
\boxed R\,\boxed E\,\boxed P\,\boxed x\,\boxed Q
\ \sim_H\
\boxed R\,\boxed x\,\boxed P\,\boxed E\,\boxed Q,
\]

or

\[
W_4W_1\sim_HW_2W_3.
\]

The same five-box argument is rendered in
[substitution_transport.svg](substitution_transport.svg); the diagram is
schematic and does not replace the source-curve audit.

All \(W_i\) have the central product \(t_\delta\), so whole \(W\)-blocks may
also be reordered. Repeating the one substitution proves the \(D_{m,r}\)
family. The invariant matrix has primitive integer kernel
\(\mathbb Z(1,-1,-1,1)\); nonnegativity gives the unique normal form and the
if-and-only-if arbitrary-product theorem.

For the ambient result, let \(P_v\) be a complement component of a complete
neck system and \(d_v=b_0(\partial P_v)\). Capping by
\(\Sigma_2\times D^2\) gives the intrinsic pair invariant

\[
e(P_v)-2d_v.
\]

For \(\mathcal Y_{m,r}\) its multiset is

\[
\{3^{m-r},4^r,14^r,15^{m-r}\}.
\]

The multiplicity of \(4\) recovers \(r\), so no ambient diffeomorphism can
carry \(\mathcal Y_{m,r}\) to \(\mathcal Y_{m,r'}\) for \(r\ne r'\).

## 3. Exact individual-neck refinement

There are \((m+1)(2m-1)\) displayed neck occurrences across the \(m+1\)
systems. Exactly

\[
(m+1)^2-2
\]

ambient-diffeomorphism orbits occur. Within each fixed
\(\mathcal Y_{m,r}\), all \(2m-1\) necks are pairwise inequivalent.

Necessity is detected by the unordered capped-side pairs
\(\{(e_L,\sigma_L),(e_R,\sigma_R)\}\), which recover the two aggregate
\((n,s)\)-types. The only collisions are common literal \(W_1^j\) prefixes
and common literal \(W_4^j\) suffixes, \(1\leq j<m\). In those cases the
boundary exponent \(k\) also agrees on both sides, and the arbitrary-W theorem
can be applied separately on the two critical-value disks. The resulting
section-preserving fibration isomorphism fixes the separating circle and
carries one native neck to the other.

The \(k\)-check is essential: equal \((n,s)\) does not generally determine the
boundary product. For example, \(W_3^3\) and \(W_2^2W_4^2\) both have
\((n,s)=(48,6)\), but have boundary powers \(3\) and \(4\).

## 4. Closest prior literature

- [Baykur--Korkmaz](https://arxiv.org/abs/1510.00089v2) define the four blocks,
  establish their summand data and indecomposability, and publish
  \(\widehat W_6=W_4W_1\). They do not state the transport relation or
  arbitrary-product classification.
- [Auroux](https://arxiv.org/abs/math/0204285v1) contains the standard
  central-factor transport mechanism; his stable-classification work and
  later chart stabilization establish broad nonuniqueness phenomena.
- [Baykur--Hayano](https://arxiv.org/abs/1504.03051v2) give the marked
  factorization/isomorphism correspondence used for the sectioned lift.
- [Park](https://arxiv.org/abs/1507.04041v2) already lists the two numerical
  type-\((22,4)\) profiles, but does not realize both in the present fibration.
- [Baykur](https://arxiv.org/abs/1407.5351v3) studies uniqueness only at the
  coarser level of diffeomorphism types of summands.

The local shuttle is standard. The strongest potentially new content is the
explicit unbounded genus-two ambient cut-system theorem and the exact
displayed-neck orbit formula. A focused search did not locate either, but
absence from search is not proof of novelty.

## 5. What is definitely not claimed

- The displayed \(m+1\) systems are not proved to exhaust all prime
  decompositions of \(X_m\).
- No one fixed 4-manifold is proved to contain infinitely many such systems.
- The theorem does not classify arbitrary conjugated \(W_i\)-blocks, gluing
  double cosets, or all embedded copies of \(\Sigma_2\times S^1\).
- It does not answer Baykur's \(\kappa=1\) Problem 9; the \(X_m\) have
  \(\kappa=2\).
- Park's \(Z(2)\) is not \(W_3\), and the \(Z(1)\)-versus-\(W_4\) comparison
  remains behind an independent six-curve geometry audit.
- The 77-move certificate verifies the local relation but is not its
  conceptual proof and is not claimed shortest.

## 6. Serious novelty uncertainty

Stable nonuniqueness of Lefschetz-fibration decompositions is known. It is
unclear whether experts already regard unboundedly many **prime** profiles, or
their transported embedded cut systems, as an immediate folklore consequence.
It is also possible that \(W_4W_1\sim_HW_2W_3\) has been used informally
without being written. The correct current label for the ambient theorem and
individual-neck formula is therefore “plausibly new; expert confirmation
required.”

## 7. Questions for Baykur and Hayano

1. Is the relation \(W_4W_1\sim_HW_2W_3\), its literal-W monoid
   classification, or an unbounded prime-decomposition consequence already
   known under different notation or as folklore from stabilization?
2. In the marked-monodromy correspondence, do you agree that sidewise pure
   Hurwitz moves supported in the two complementary critical-value disks give
   an isomorphism relative to the splitting circle, and that the resulting
   ambient cut-system and displayed-neck orbit statements are genuinely
   stronger than comparison of capped summand profiles?
