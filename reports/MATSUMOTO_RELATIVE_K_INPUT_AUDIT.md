# Audit of the relative first-k input

Date: 2026-10-22. Status: `exact_external` for the encoded integral
cellular-head identities; ordinary mathematics for the cohomology and
arithmetic implications. This is a targeted audit, not independent
certification of all source geometry or the global existence theorem.

## Outcome

No new gap was found in the examined torsion-detection, projective
correction, principal-determinant and deeper-patching steps of
[the relative two-type argument](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md).
The torsion bound already has an ordinary proof in
[the boundary two-stage report, Section 2](MATSUMOTO_BOUNDARY_TWO_STAGE_REDUCTION.md#2-integral-cohomology-proof);
it does **not** depend solely on the Smith-invariant cross-check.

The new verification contribution is a direct certificate of the exactness
hypotheses for BOTH encoded integral cellular heads. This is not a new
fibration theorem and does not remove the standing geometric input in
the working paper.

## 1. New direct integral check

With native G=C3 x C3 and Lambda=Z[G], the encoded complexes for s=0,-3
satisfy

\[
0\longrightarrow M_s\longrightarrow\Lambda^{17}
 \xrightarrow{D_2}\Lambda^4\xrightarrow{D_1}\Lambda
 \xrightarrow{\epsilon}\mathbb Z\longrightarrow0.
\]

The [witness](diagnostics/matsumoto_cellular_head_witness.json) supplies
integer inverses for an 8-by-8 minor of D1 and a 28-by-28 minor of D2.
The [separate replayer](diagnostics/matsumoto_cellular_head_replay.py)
reconstructs the source words and Fox boundaries, verifies every native
deck label, both inverse products, epsilon*D1=0, D1*D2=0, and the FULL
integer factorization

\[
D_2=D_2[:,J]\bigl(D_2[I,J]^{-1}D_2[I,:]\bigr).
\]

This bounds rank above and below and proves that the selected columns
generate the entire integer image. Their integer left inverse makes
that image primitive. The augmentation kernel has rank 8, so the D1
unit minor gives image(D1)=ker(epsilon). Likewise ker(D1) and the
primitive image(D2) have rank 28 and are equal. Thus M_s has integral
rank 125. These are integer, not residue-field, claims.

No rank, inverse, Smith, Hermite or cycle-coordinate solver is called by
the replayer. Its source-word/Fox routines remain disclosed shared
dependencies; it does not call the covered-surface Smith computation.
Discovery proposes pivots modulo three, but replay uses only directly
checked integer inverses and identities.

Eleven rejection controls pass. One changes a non-selected column by
another cycle: it preserves the integer chain square, primitive image,
rank and selected minors but fails group-ring equivariance. A genuinely
different valid ordering of the minor columns is accepted. The producer
regenerates the witness byte-identically. These checks do not identify
the encoded curves with geometric vanishing cycles.

## 2. Why the torsion bound is independent of Smith invariants

Dimension shifting through the free cellular head gives

\[
H^1(G;M)\cong H_1(G;\mathbb Z)=(C_3)^2,\quad
H^2(G;M)=0,\quad H^3(G;M)=C_9.
\]

For the first two identities, three Tate-cohomology shifts yield
Tate H^(-2)(G;Z) and Tate H^(-1)(G;Z). For the third, invariant
augmentation has image 9Z; the cellular extension is the image of 1
modulo 9. Homology long exact sequences also give

\[
\operatorname{Tor}(M_G)=H_3(G;\mathbb Z)=(C_3)^3.
\]

Integral Kunneth for C3 x C3 gives the last calculation: the two
degree-three cyclic terms and Tor(H1(C3),H1(C3)) each contribute C3.

The native boundary is Y=Sigma2 x S1; its circle acts trivially and its
surface action surjects onto G. Surface duality gives H^2(Sigma2;M)=M_G.
Inflation-restriction injects H^1(G;M) into H^1(Sigma2;M) with
torsion-free quotient. The product cochain splitting therefore gives

\[
\operatorname{Tor}H^2(Y;M)=(C_3)^5.
\]

Invariant rank 13 and twisted Euler characteristic also recover free
rank 289, but that rank is not needed for the exponent bound. The
relative exact sequence injects H^2(Y;M), because H^2(G;M)=0, with
quotient a subgroup of C9. Nine times any torsion element of
H^3(BG,Y;M) is thus in the injected torsion, killed by three. Its
torsion is 3-primary and killed by 27.

For this finitely generated group A, coefficient reduction has kernel
27A. If 27b is torsion then b is torsion, hence 27b=0. Reduction is
therefore injective on Tor(A). Fixing the native boundary inclusion
makes the actual relative-class difference rationally zero, by cover
evaluation and rational transfer. Thus it is torsion, and the saved
coefficient-27 fillings detect integral equality. This does not assert
that a finite filling itself lifts integrally.

## 3. Corrections checked against that bound

The following displayed ordinary arguments were examined, not inferred
from successful finite matrices.

- The boundary-exact lift T0 agrees with L81 modulo 81. Every summand
  in its nine-term average has that residue, so the average T is an
  integer map retaining the residue modulo nine. No global
  unimodularity of T is asserted.
- The quotient polar lift factors its difference from the identity
  through a free module, with its FIRST map killing the native boundary
  image. The relative free-coefficient lemma therefore applies; an
  arbitrary factorization through a free module would not suffice.
- The chosen norm-line maps are actual rational maps integral at three.
  The tested unit eta0 topologically generates the principal norm-one
  group, by the Cayley tripling formula. Their boundary-fixed relative
  differences are torsion detected modulo 27, so their stabilizer is
  closed. Generator invariance extends to the whole chosen family.
- Determinants are corrected to global roots BEFORE arbitrary-depth
  approximation. Only special-unitary groups and additive radical
  shears are approximated. The patch uses depth 27 times the conductor,
  includes two and all denominator primes, and passes through the
  original conductor inverse-image lattices. Arbitrary-depth
  full-unitary approximation is not assumed.
- The final difference is integral, torsion and 3-primary. Its vanishing
  after completion at three implies integral vanishing. Completion is
  flat, and the cochains have finite rank in the required degrees.

## 4. Scope still outstanding

This does not construct a global integer paired isometry, formally verify
strong approximation, independently encode all source curves, or identify
the canonical section disks geometrically. Those remain distinct inputs
or open strengthenings. The particular section-marked F3 map that fails
to lift modulo nine does not refute the unsectioned relative comparison
or prove every section-marked residue orbit obstructed.

Standing Input 1.1 is retained. No theorem statement, novelty claim or
smooth-total-space claim has been upgraded by this audit.

In the completed review manuscript, Input 1.1 has been reformulated as
explicit source/encoded-data hypotheses; the arithmetic existence proof
is included as Proposition 1.2 and Section 2. The norm-line projections are
only asserted integral on the normalized Z3 lattice, as needed locally.
This does not upgrade the geometric or source-verification boundary.

```bash
uv run python reports/diagnostics/matsumoto_cellular_head_certificate.py
uv run python reports/diagnostics/matsumoto_cellular_head_replay.py
```
