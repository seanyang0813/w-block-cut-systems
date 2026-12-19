# Stabilization and the exact prior-art boundary

## Verdict

The broad unboundedness theorem is already implied by known work. The
equal-cardinality W-block refinement remains mathematically valid, but this
repository does not claim that refinement is new.

## Auroux's decisive relation

Use \(U_0,U_1\) for Auroux's length-\(20\) and length-\(30\)
all-nonseparating genus-two identity factorizations, avoiding collision with
the Baykur--Korkmaz notation. Auroux proves

\[
U_1^2\sim_HU_0^3.
\]

For \(m\ge1\) and \(0\le r\le m\), let

\[
A_{m,r}=U_1^{2(m-r)}U_0^{3r}.
\]

Iterating the published relation shows that all \(A_{m,r}\) define one
genus-two Lefschetz fibration. The type-\((20,0)\) and type-\((30,0)\)
blocks are fiber-sum indecomposable by the standard genus-two constraints.
Cutting at every literal block boundary gives a complete system with

\[
2(m-r)+3r-1=2m+r-1
\]

connected interfaces. Any ambient self-diffeomorphism carrying one embedded
union to another preserves its number of connected components, so different
values of \(r\) give different ambient orbits.

Consequently, the exact broad statement follows from:

\[
\text{Auroux's relation}
+\text{ standard indecomposability}
+\text{ component-count invariance}.
\]

The final embedded corollary need not appear verbatim in the source for the
logical implication to defeat a novelty claim.

## What the W construction adds

The W family is not separated by component count:

- every displayed system has \(2m\) terminal summands;
- every displayed system has \(2m-1\) splitting hypersurfaces;
- the equivalence is proved in \(\Gamma_2^1\), preserving a section of square
  \(-2m\);
- the intrinsic complement Euler multiset — and more sharply the full
  vertex-weighted dual tree \(\mathcal T_2(\mathcal Y)\) in
  `06_dual_tree_exponential_nonuniqueness.md` — separates exponentially many
  ambient orbits even at fixed summand multiset, fixed interface count, and
  fixed dual graph \(P_{2m}\);
- individual-neck orbits are classified for all sorted `D_{m,r}` path cuts in
  `06_dual_tree_exponential_nonuniqueness.md` and refined across all literal
  W-block tree cuts (with complement-\(\pi_1\) separation beyond \((e,\sigma)\))
  in `07_single_neck_lattice_and_pi1_separation.md`; and
- all literal W-products are classified by the monoid
  \(\mathbb N^4/\langle e_1+e_4=e_2+e_3\rangle\).

These are the precise distinctions recorded by this repository. No exhaustive
classification of all (possibly non-W) decompositions of \(X_m\) and no
unconfirmed literature novelty are claimed.

## Sources

- [Auroux 2003](https://arxiv.org/abs/math/0204285), especially Lemma 8.
- [Baykur--Korkmaz](https://arxiv.org/abs/1510.00089v2), especially the
  genus-two type constraints.
