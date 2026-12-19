# Bridge audit: full two-boundary stabilizer and the cubic-blind family

Date: 2026-10-21. This is a mathematical dependency audit, not an
independent specialist endorsement or a Lean proof. The theorem is in
[the full report](MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md).

The [subsequent primary-source rigidity audit](MATSUMOTO_MARKED_CENTRALIZER_RIGIDITY.md)
isolates the general any-finite-mark version of Gates 2--3, checks the
subsurface-injectivity hypothesis, supplies a marked Teichmuller proof
for Gate 5, and records the exact full boundary centralizer Z^2. The
original Birman--Hilden theorem's closed-surface statement and its 2017
erratum are explicitly separated from the marked adaptation.

## Gates that the finite artifact does not prove

1. **Keep the correct marked group.** Cap boundary circles but retain
   BOTH centers. Work in the orientation-preserving group permitting
   their exchange when taking centralizers. The deck involution swaps
   these points and is absent from the pure subgroup. Closed capping
   alone would leave the larger Klein four and destroy the argument.

2. **Irreducibility cannot be read from a drawing.** An invariant
   multicurve gives a centralizing positive multitwist. Finite closed
   centralizer forces every component to cap inessentially. With two
   marks only a curve enclosing both is possible. The source factors
   are essential after closed capping, hence lie in its complement.
   Inclusion of that one-boundary complement is injective: the only
   kernel after forgetting one mark is the boundary twist, and the
   second mark makes it an infinite-order point push. A positive
   identity there contradicts right veering. This is the actual
   argument, not an unproved Alexander-system encoding.
   Paris--Rolfsen Corollary 4.2(iii) independently gives the exact
   inclusion criterion: the complementary disk contains at least two
   marks. With more marks, forget those remaining in the boundary
   complement before applying ordinary right veering.

3. **No invisible centralizer kernel.** A nonidentity periodic class
   cannot cap to identity on a closed genus-two surface: use a periodic
   representative and its negative Lefschetz number. An infinite
   pseudo-Anosov cannot commute with a twist; an infinite reducible
   centralizer element would have an invariant canonical reduction
   system. Irreducibility excludes it. This uses standard
   Nielsen--Thurston/periodic-realization theory, not word sampling.

4. **Eliminate both elliptic alternatives.** The finite source check
   proves that +/-A_J exchange the two homology planes of the known
   separating curve c. A pure marked centralizer element preserves c
   and a marked point lying off it, so cannot exchange the components.
   If the marked centralizer had order four, its permutation-kernel
   element would be precisely such an elliptic alternative. Do NOT
   assume the raw half-product is itself central.

5. **Symmetric representatives are a real input.** The centralizer of
   the finite deck class has symmetric representatives in this
   hyperbolic marked-surface setting. Birman--Hilden with the extra
   nonbranch marked point identifies its pure part with B_6/<z>.
   The boundary capping kernel is Z^2. These facts give B_6 times the
   boundary lattice, NOT equality of B_6 with the whole boundary group.
   The previously proved braid normalizer/stabilizer theorem then
   supplies the positive direction for the full stabilizer.

6. **The source push criterion is not a quotient heuristic.** The
   full outer free-group action is faithful on the two-pointed object;
   its kernel from the boundary group is the boundary-twist lattice.
   Exact innerness of the deck commutator is therefore a full-source
   criterion, conditional on the ordinary theorem, not a cubic test.
   The inner test reconstructs a possible conjugator and checks every
   basis image, with a completeness proof. It is not a word ball.

7. **Do not infer normal closure or all section classes.** P_B passes
   but P_(h1 B h1^-1) fails the exact symmetry test. Thus the stabilizer
   intersection is nonnormal in P. For the separate cubic-blind word,
   cyclic Dehn reduction proves every nonzero closed power survives.
   Centralizers of the two-block joins then have orders two and one.
   This separates zero from nonzero only, not all nonzero parameters.

## What is source-locked or machine checked

- Literal braid and source-push words, the exact -2 framing correction,
  every forward/inverse based image and the connecting arc.
- The length-40 word and all its cyclic length-five windows, with a
  fixed length-eight surface relator satisfying C'(1/6).
- Actual full cubic equality of the two fourfold commutators, using
  independently composed groupoid states rather than their homology.
- The standard-chain plane, its unit symplectic restriction, and both
  elliptic side-exchange matrices.
- Exact full outer-deck commutation controls, including a nonnormality
  counterexample and strict malformed-data rejection.

The source-dependent closed centralizer, positive-kernel generation,
marked-surface theory and sectioned monodromy correspondence remain
ordinary mathematical dependencies. No geometric conclusion is inferred
merely from a successful finite replay. Full two-block classification,
all sections, arbitrary ambient four-manifold inequivalence and a full
Lean formalization remain outside the result. Specialist review of
Gates 2--5 is the most important remaining publication gate.

Final computational checks: 49 new targeted tests and all 1,413 parent
tests passed; all explicit non-search deterministic targets and the
3,017-job Lean build passed. This supports the stated finite source
controls, not a formal verification of Gates 2--5.
