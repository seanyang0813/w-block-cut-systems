# Strongest stabilization attack: an explicit known-work competitor

Status: decisive. The competitor proves the exact primary theorem and forces
Verdict A. This report separates the published algebra from the elementary
new synthesis used to phrase the embedded corollary.

## 1. Why generic common overstabilization is not enough by itself

A first attempt is to take several fibrations \(P_i\), apply Auroux or EHKT
until all \(P_i\# n_iU\) become isomorphic, and retain the stabilizing
interfaces. This can produce many Level-B presentations, but several gaps
remain:

1. a stabilization theorem does not normally say that the chosen interfaces
   are respected by its final isomorphism;
2. the universal stabilizer need not be fiber-sum indecomposable;
3. the resulting displayed presentations need not be complete; and
4. a large automorphism group could in principle identify equal-cardinality
   interface systems.

Common over-stabilization, without more data, therefore stops short of the
primary theorem. The correct hostile attack is stronger and simpler: use a
published local relation whose two sides are already products of explicitly
indecomposable genus-two blocks.

## 2. Collision-free notation for Auroux's blocks

Auroux's notation \(W_0,W_1\) conflicts with the Baykur--Korkmaz W-blocks.
In this report write

\[
U_0:=W_0^{\mathrm{Aur}},
\qquad
U_1:=W_1^{\mathrm{Aur}}.
\]

From Auroux's definitions:

- \(U_0=(T)^2\) is a positive factorization of the identity in
  \(\operatorname{Map}_2\) with \(20\) nonseparating factors;
- \(U_1=(\zeta_1\zeta_2\zeta_3\zeta_4\zeta_5)^6\) is a positive
  factorization of the identity with \(30\) nonseparating factors; and
- Lemma 8 proves, by elementary Hurwitz equivalence,

\[
U_1^2\sim_HU_0^3. \tag{2.1}
\]

**Dependency:** standard theorem with exact citation --
[Auroux, definitions and Lemma 8](https://arxiv.org/abs/math/0204285).

## 3. Both building blocks are fiber-sum indecomposable

For any nontrivial genus-two Lefschetz fibration of type \((n,s)\), the
Baykur--Korkmaz constraints are

\[
n+2s\equiv0\pmod {10},\qquad
2n-s\ge3,\qquad
n+7s\ge20. \tag{3.1}
\]

If an all-nonseparating fibration splits nontrivially, each summand is also
all-nonseparating and has \(n_i\ge20\) by the last inequality.

- \(U_0\) has type \((20,0)\), so no split \(20=n_1+n_2\) with
  \(n_1,n_2\ge20\) exists.
- \(U_1\) has type \((30,0)\), so no split \(30=n_1+n_2\) with
  \(n_1,n_2\ge20\) exists.

Hence both are fiber-sum indecomposable. Baykur--Korkmaz Proposition 9 also
states the \((20,0)\) case directly, and Park explicitly notes that the
\((20,0)\) and \((30,0)\) examples cannot split through a nonexistent
\((10,0)\) summand.

**Dependency:** direct calculation from a standard theorem with exact
citation --
[Baykur--Korkmaz, Lemma 5](https://arxiv.org/html/1510.00089v2#S2.SS3).

## 4. Iterating the published relation

Fix \(m\ge1\). For \(0\le r\le m\), define the literal block factorization

\[
A_{m,r}=U_1^{\,2(m-r)}U_0^{\,3r}. \tag{4.1}
\]

Starting with \(A_{m,0}=U_1^{2m}\), apply (2.1) independently to \(r\)
adjacent pairs of \(U_1\)-blocks. This gives

\[
A_{m,0}\sim_HA_{m,1}\sim_H\cdots\sim_HA_{m,m}. \tag{4.2}
\]

Auroux defines \(\sim_H\) using elementary Hurwitz moves; no global
conjugation is hidden in (4.2). Thus all \(A_{m,r}\) describe one
genus-two Lefschetz fibration up to isomorphism. Let one representative be

\[
f_m:X_m\longrightarrow S^2.
\]

**Dependency:** direct formal iteration of the published relation plus the
standard monodromy/fibration correspondence.

## 5. The complete embedded systems

The word (4.1) contains

\[
L_{m,r}=2(m-r)+3r=2m+r \tag{5.1}
\]

identity-factorization blocks. Regard the concatenation as the indicated
iterated untwisted fiber sum and cut at every block boundary. It gives a
complete splitting system

\[
\mathcal C_{m,r}
\]

with \(L_{m,r}\) capped summands and therefore

\[
|\mathcal C_{m,r}|=L_{m,r}-1=2m+r-1 \tag{5.2}
\]

connected splitting hypersurfaces. Completeness follows from the
indecomposability of \(U_0,U_1\).

For each \(r\), choose a fibration isomorphism from the fibration described
by \(A_{m,r}\) to the fixed representative \((X_m,f_m)\), and push
\(\mathcal C_{m,r}\) forward. This proves that all the systems exist inside
one fixed total space. The systems for different \(r\) need not be mutually
disjoint; the theorem never requires that.

**Dependency:** standard fiber-sum interpretation plus a direct construction.

## 6. Ambient inequivalence cannot be erased

Suppose an ambient self-diffeomorphism of \(X_m\) carries
\(\mathcal C_{m,r}\) to \(\mathcal C_{m,s}\) as unordered embedded unions. A
homeomorphism maps connected components bijectively, hence

\[
2m+r-1=|\mathcal C_{m,r}|
=|\mathcal C_{m,s}|=2m+s-1.
\]

Therefore \(r=s\). The argument works for every self-diffeomorphism, not
only orientation-preserving ones, and does not ask it to preserve the
fibration, a section, the gluing maps, or the decomposition tree. Large
automorphism groups cannot change component count.

**Dependency:** direct elementary topology.

## 7. Exact consequence

For fixed \(m\), the one genus-two Lefschetz fibration \(f_m:X_m\to S^2\)
contains \(m+1\) pairwise ambiently inequivalent complete fiber-sum splitting
systems into indecomposable Lefschetz fibrations. Given \(N\ge1\), take
\(m\ge N-1\). Thus

\[
\boxed{
\text{for arbitrarily large }N,\ 
\text{one genus-two Lefschetz fibration contains at least }N
\text{ such systems modulo }\operatorname{Diff}^+(X).}
\]

The logical chain is

\[
\underbrace{U_1^2\sim_HU_0^3}_{\text{Auroux 2003}}
\;+\;
\underbrace{U_0,U_1\text{ indecomposable}}_{\text{published genus-two constraints}}
\;+\;
\underbrace{|\mathcal C_{m,r}|=2m+r-1}_{\text{component count}}
\Longrightarrow
\text{the exact primary theorem}.
\]

This is enough for Verdict A even though the final embedded corollary does
not appear verbatim in Auroux's paper.

## 8. What the W family still adds mathematically

The competitor does **not** invalidate the W calculations. It shows that
their broad headline is not new. The W family has additional structure:

1. every displayed system has exactly \(2m\) terminal summands and
   \(2m-1\) interfaces, so component count cannot distinguish them;
2. ambient inequivalence is detected by the nonconstant intrinsic
   complement profile
   \(\{3^{m-r},4^r,14^r,15^{m-r}\}\);
3. the equivalence occurs in \(\Gamma_2^1\) and preserves a distinguished
   section of square \(-2m\); and
4. all literal products of the four W-blocks have the monoid classification
   \(\mathbb N^4/\langle e_1+e_4=e_2+e_3\rangle\).

None of these refinements follows from the quoted statement of Auroux's
Lemma 8. This audit does not convert that observation into a novelty claim:
their prior-art status and significance remain separate questions.

