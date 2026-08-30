# Baykur--Korkmaz W-block products and embedded cut systems

This repository is a focused proof and verification package for four
source-defined genus-two Lefschetz-fibration factorizations
\(W_1,W_2,W_3,W_4\). It contains:

- a conventional proof of the equal-product shuttle
  \(W_4W_1\sim_H W_2W_3\);
- a classification of arbitrary finite literal W-products;
- an equal-cardinality family of complete fiber-sum splitting systems;
- replayable Hurwitz certificates and independent verification code; and
- formal checks of the Hurwitz replay kernel and integer-kernel calculation.

Status: the algebraic proofs and computational checks are complete. The
mapping-class/fibration correspondence and embedded-system argument are
ordinary mathematical proofs using the cited standard results; Lean does not
formalize the geometric theorem. Novelty of the W-specific
equal-cardinality refinement is not claimed.

## Main statements

Let

\[
W_1=PxQ,\qquad W_2=Rx,\qquad W_3=PEQ,\qquad W_4=RE,
\]

where \(\operatorname{prod}(E)=x\) is the source two-chain relation and every
\(W_i\) has product \(t_\delta\in\Gamma_2^1\).

The equal-product block shuttle gives

\[
W_4W_1=REP xQ\sim_HRxPEQ=W_2W_3
\]

by pure Hurwitz moves, without global conjugation. For a count vector
\(A=(a_1,a_2,a_3,a_4)\), put

\[
\begin{aligned}
k(A)&=a_1+a_2+a_3+a_4,\\
n(A)&=4a_1+6a_2+16a_3+18a_4,\\
s(A)&=3a_1+2a_2+2a_3+a_4.
\end{aligned}
\]

For literal products of these four fixed blocks,

\[
W(A)\sim_HW(B)
\iff
(k,n,s)(A)=(k,n,s)(B).
\]

The integer kernel is

\[
\ker_{\mathbb Z}
\begin{pmatrix}
1&1&1&1\\
4&6&16&18\\
3&2&2&1
\end{pmatrix}
=\mathbb Z(1,-1,-1,1),
\]

so the generated Hurwitz monoid is

\[
\mathbb N^4/\langle e_1+e_4=e_2+e_3\rangle.
\]

For \(m\ge1\) and \(0\le r\le m\), define

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r}.
\]

All \(D_{m,r}\) describe one sectioned genus-two Lefschetz fibration
\((X_m,f_m,S_m)\). Their native complete splitting systems all have exactly
\(2m\) indecomposable summands and \(2m-1\) interfaces. They are nevertheless
pairwise inequivalent under arbitrary orientation-preserving
self-diffeomorphisms of \(X_m\), because the intrinsic complement invariant is

\[
\mathcal E(\mathcal Y_{m,r})
=\{3^{m-r},4^r,14^r,15^{m-r}\}.
\]

This is a lower bound for the displayed systems, not a classification of all
prime decompositions of \(X_m\).

## Important prior-art boundary

The broader statement “one genus-two Lefschetz fibration can have arbitrarily
many ambiently inequivalent complete indecomposable splitting systems” is
already implied by Auroux's published relation
\(U_1^2\sim_HU_0^3\). Iterating that relation gives systems with different
numbers of connected interfaces, so component count already separates their
ambient orbits.

The contribution isolated here is therefore the more structured W-block
phenomenon: equal-cardinality systems, a section-preserving lift, a complete
literal-block monoid classification, and a nontrivial complement-profile
obstruction. See [the stabilization boundary](docs/05_stabilization_boundary.md).

## Read the proof

1. [Definitions and equivalence relation](docs/01_definitions.md)
2. [Source-locked W-blocks and indecomposability](docs/02_W_blocks.md)
3. [Equal-product shuttle and same-fibration proof](docs/03_same_fibration_proof.md)
4. [Embedded-system invariant](docs/04_embedded_system_invariant.md)
5. [Prior-art and stabilization boundary](docs/05_stabilization_boundary.md)
6. [Conventions and evidence scope](docs/MATHEMATICAL_SPEC.md)

## Reproduce the checks

Prerequisites are Python 3.11, [uv](https://docs.astral.sh/uv/), and
[elan/Lake](https://lean-lang.org/lean4/doc/quickstart.html). Dependencies are
pinned.

```bash
uv sync --locked
lake exe cache get
make check
```

The Python verification command can also be run alone:

```bash
uv run python -m huang_hurwitz.package_verify
```

It regenerates and independently replays every retained certificate, checks
the raw artifact hashes, calibrates the exact closed genus-two representation,
regenerates the exhaustive literal-word audit through eight blocks, and
rechecks the finite geometric tables.

| artifact | role | moves |
|---|---|---:|
| [universal shuttle](certificates/baykur_korkmaz_w4w1_to_w2w3.json) | \(W_4W_1\to W_2W_3\) from \(\operatorname{prod}(E)=x\) | 77 |
| [closed genus-two replay](certificates/w_block_actual_closed_w4w1_to_w2w3.json) | independent capped mapping-class representation | 77 |
| [three-block example](certificates/w_block_w1w2w4_to_w2_2w3.json) | \(W_1W_2W_4\to W_2^2W_3\) | 266 |
| [stress example](certificates/w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json) | \(W_1^2W_2W_4^2\to W_2^3W_3^2\) | 930 |

The exhaustive finite audit checks all 87,381 literal W-words of block length
at most eight, with no state cap or canonicalization, and finds exactly 285
move components matching the 285 \((k,n,s)\) classes. This is a falsification
check, not the proof of the infinite classification theorem.

## Formal-verification scope

- `Huang/CertificateKernel.lean` proves abstract product preservation for
  elementary Hurwitz replay.
- `Huang/Generated/SubstitutionTransport.lean` computes the specialized
  77-move replay in a free group.
- `Huang/WBlockFamily.lean` proves the primitive integer-kernel calculation.

The historical `Huang` namespace is retained so that these extracted formal
artifacts remain directly comparable with their originating verification
project.

## Primary sources

- R. İ. Baykur and M. Korkmaz,
  [*Small Lefschetz fibrations and exotic 4-manifolds*](https://arxiv.org/abs/1510.00089v2).
- M. Korkmaz,
  [*Noncomplex smooth 4-manifolds with Lefschetz fibrations*](https://arxiv.org/abs/math/0103135).
- D. Auroux,
  [*Fiber sums of genus 2 Lefschetz fibrations*](https://arxiv.org/abs/math/0204285).
- R. İ. Baykur and K. Hayano,
  [*Hurwitz equivalence for Lefschetz fibrations and their multisections*](https://arxiv.org/abs/1504.03051v2).

## License

MIT. The mathematical source papers retain their respective copyrights.
