# Mathematical conventions and evidence scope

## Fixed conventions

- Ordered products are written and evaluated left-to-right as
  \(g_1g_2\cdots g_n\); mapping classes act on curves rightmost first.
- Conjugation is \(\phi g\phi^{-1}\).
- Forward Hurwitz is
  \((a,b)\mapsto(aba^{-1},a)\).
- Inverse Hurwitz is
  \((a,b)\mapsto(b,b^{-1}ab)\).
- Dehn twists are right-handed.
- “Pure Hurwitz equivalence” means elementary Hurwitz moves without
  simultaneous global conjugation.
- \(\Gamma_2^1\) fixes its one boundary component pointwise.

## Source lock

The W-block theorem uses the textual Baykur--Korkmaz definitions

\[
\begin{aligned}
W_1&=e\,x_1x_2x_3d\,c\,x_4,\\
W_2&=(B_0B_1B_2c)^2,\\
W_3&=e\,x_1x_2x_3d\,(c_1c_2)^6x_4,\\
W_4&=B_0B_1B_2c\,B_0B_1B_2(c_1c_2)^6,
\end{aligned}
\]

and the standard two-chain relation

\[
(t_{c_1}t_{c_2})^6=t_c.
\]

No theorem in this package depends on identifying curves by visual similarity
in a figure.

## Evidence levels

- **Formal:** Lean proves the abstract Hurwitz product-preservation kernel,
  computes the specialized free-group replay, and proves the integer-kernel
  calculation.
- **Exact external:** Python independently replays the certificates and checks
  equality in the universal presentation and a calibrated closed genus-two
  representation.
- **Bounded exhaustive:** every literal W-word of block length at most eight is
  enumerated. This supports falsification only.
- **Standard theorem:** the mapping-class factorization correspondence,
  section interpretation, two-chain relation, and published genus-two
  constraints are cited inputs.
- **Ordinary proof:** the equal-product shuttle, arbitrary-word induction,
  indecomposability calculation, and ambient complement invariant are written
  mathematical arguments.

## Claim boundaries

- A certificate is an ordered replay log, not merely two equal endpoint words.
- Every retained step records its zero-based position, before/after state,
  product, operation, and checker result.
- The actual closed representation is not homology-only; separating twists
  would be invisible to homology alone.
- The finite length-eight enumeration is not used to prove the infinite
  classification theorem.
- Lean does not formalize mapping class groups, Lefschetz fibrations,
  fiber-sum primeness, or ambient diffeomorphism.
- The embedded theorem is a lower bound on the displayed systems, not an
  exhaustive prime-decomposition theorem.
- The broad unboundedness phenomenon is known-work implied; novelty of the
  W-specific equal-cardinality refinement is unconfirmed.
