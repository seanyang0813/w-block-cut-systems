# High-leverage techniques

These techniques earned their place by changing one of the two projects.  The
companion [`FAILURES_AND_NEAR_MISSES.md`](FAILURES_AND_NEAR_MISSES.md) records
what happened when they were absent or introduced late.

## 1. Literature-derived problem selection

### What happened

The next problem after the \(W\)-family was not chosen by enumerating nearby
words.  Baykur's decomposition question, Park's \((22,4)\) profile analysis,
Auroux's central-factor lemma, and the twisted Matsumoto-sum literature were
used to eliminate low-value directions.  The mixed
\((6,2)+(20,0)\) family collapsed structurally, while
\((12,4)=(6,2)+(6,2)\) survived because equal profiles removed the existing
Euler obstruction.

### Why it worked

Literature supplied the significance function.  Computation could rank
tractability, but only the papers revealed which distinction would answer an
actual uniqueness question and which identity was already standard.

### Reusable form

Before building an engine, extract from primary sources:

- the exact open or structural question;
- the smallest unresolved example;
- standard moves and invariants;
- known collapse mechanisms; and
- the category in which experts state uniqueness.

Then use computation only on candidates that survive those filters.

## 2. Source locking and convention freezing

### What happened

The original Huang equivalences remained conditional because essential curves
came from figures.  The \(W_4W_1\) comparison became unconditional at the
algebraic level because the Baykur--Korkmaz TeX supplied all four words and the
two-chain relation textually.  In Matsumoto, Korkmaz's braid formulas and the
one-boundary lift fixed the precise group before stabilizers were computed.

### Why it worked

It prevented exact downstream computation from laundering an uncertain
encoding into a theorem.  It also made it possible to distinguish a source
typo, a figure assumption, and a genuine group-theoretic discrepancy.

### Reusable form

Maintain an input ledger containing exact source location, version/hash,
transcription, convention, and independent checks.  Any figure-derived object
remains an assumption until its combinatorics is independently encoded.

## 3. Representation compression by common blocks

### What happened

Twenty-six Dehn-twist factors compressed to

\[
REPxQ\quad\text{and}\quad RxPEQ,
\qquad \operatorname{prod}(E)=x.
\]

The 77 moves were then an expansion of one equal-product shuttle.

### Why it worked

The original syntax hid repeated semantic units.  Common blocks exposed the
only difference between the constructions and made it possible to reason in a
small rewriting system.

### Reusable form

For every family of explicit constructions, compute and compare:

- maximal common prefixes and suffixes;
- repeated subwords and conjugate subwords;
- subblocks with equal products or equal invariants;
- central or normalizing products; and
- substitutions differing only in location.

Do this before searching the full local-move graph.

## 4. Integer-kernel reasoning

### What happened

The additive map from \(W\)-block counts to \((k,n,s)\) had primitive kernel

\[
\mathbb Z(1,-1,-1,1).
\]

The discovered local substitution realized exactly that direction.

### Why it worked

The kernel measured every count change invisible to the proposed invariants.
Matching its primitive generators with actual local moves proved that no
additional count-level ambiguity remained.  A necessary invariant became
complete on the restricted monoid.

### Reusable form

When objects are assembled from finitely many blocks:

1. write every additive invariant as a matrix;
2. compute its integer, not merely rational or modular, kernel;
3. saturate the lattice and identify primitive generators;
4. determine which generators are realizable by allowed moves; and
5. analyze the nonnegative boundary, where a lattice relation may fail to
   produce a legal rewrite.

## 5. Deterministic normal forms

### What happened

Once block order was irrelevant and the primitive relation was known, every
\(W\)-word could be sorted and reduced until one of two counts vanished.  The
result was unique, and the reduction emitted a literal Hurwitz certificate.

### Why it worked

Normal form replaced pairwise reachability with two independent reductions.
It simultaneously supplied a decision procedure, proof of sufficiency, and a
canonical test oracle for bounded falsification.

### Reusable form

For a proposed rewriting system, prove:

- termination via a well-founded measure;
- preservation of the declared invariant;
- confluence or direct uniqueness of irreducibles; and
- constructive expansion of each macro rewrite into allowed elementary
  moves.

Do not call a deterministic procedure a normal form until uniqueness is
proved.

## 6. Quotient and forgetful ladders

### What happened

Matsumoto was organized by

\[
B_6\longrightarrow\Gamma_{2,1}
\longrightarrow\Gamma_2
\longrightarrow\operatorname{Sp}(4,\mathbb Z).
\]

The symplectic image reduced the gluing problem to Torelli.  The first kernel
recorded point pushes/section data; the second retained separating twists and
other unmarked Torelli geometry.

### Why it worked

Each quotient cheaply eliminated impossible candidates, while its kernel
identified the *kind* of residual ambiguity.  The ladder also exposed invalid
inferences: equality downstairs does not lift automatically, and a distinction
upstairs may be irrelevant after forgetting structure.

### Reusable form

For every map \(G\to Q\), record:

- domain and codomain categories;
- kernel and geometric meaning;
- whether the representation is faithful on the relevant subset;
- claims that descend;
- claims that lift, with hypotheses; and
- one calibration element in the kernel.

## 7. Stabilizer and orbit formulation

### What happened

Defining

\[
\mathcal A_F=\{\phi:F^\phi\sim_HF\}
\]

turned Matsumoto gluing into

\[
\mathcal A_F\backslash\Gamma_{2,1}/\mathcal A_F.
\]

The subsequent distinction between the monodromy subgroup
\(M=\langle B_0,B_1,B_2,c\rangle\) and the full stabilizer
\(\mathcal A_F\) prevented a finite-quotient overclaim.

### Why it worked

It encoded exactly which changes of marking were geometrically inessential.
Without the stabilizer, conjugator search had no correct notion of duplicate
or residual class.

### Reusable form

For a classification problem with symmetry, define the acting group,
stabilizers, labels, and whether sides may be exchanged.  Derive the orbit or
double-coset set before enumerating representatives.

## 8. Move-local invariants

### What happened

The property “every factor lies in \(C(J)\)” was preserved by a single
Hurwitz move.  Its violation by \(F^d\) ruled out every path at once.

### Why it worked

The global equivalence relation was generated locally.  Proving invariance on
one generator replaced a potentially infinite reachability calculation.

### Reusable form

Given moves \(m_1,\ldots,m_r\), search for predicates \(P\) such that

\[
P(x)\Rightarrow P(m_i(x))
\]

for every generator and inverse.  Useful sources include centralizers,
normalizers, support, parity, preserved subobjects, local intersection data,
and componentwise subgroup membership.

### Intrinsic upgrade: generated subgroups

The fixed-\(J\) predicate excluded pure Hurwitz equivalence but was not
invariant under a global change of marking. The stronger object was the
subgroup generated by all factors. Hurwitz moves preserve it exactly, while
global conjugation conjugates it. Comparing conjugacy invariants of that
subgroup—here the order of its full centralizer—upgraded the obstruction to
generalized Hurwitz equivalence and produced an iff theorem on the entire
closed Torelli slice.

This is reusable whenever tuple moves are Nielsen-like: compute the generated
subobject first, then compare its center, centralizer, normalizer, finite
quotients, fixed sets, or representation type. A conjugacy invariant gives a
global obstruction; a feature tied to one named ambient element may not.

## 9. Geometry of kernels

### What happened

An opaque word became a point push after its action on the surface group was
recognized as inner conjugation.  That geometric name immediately explained
what the class changed and why it vanished after forgetting the section.

### Why it worked

“Lies in the kernel” is algebraic bookkeeping.  “Pushes this loop,” “twists
this boundary,” or “changes this framing” tells whether the original geometric
problem remembers the distinction.

### Reusable form

For residual kernel elements, compute their action on a richer object and
recognize standard geometry: inner automorphisms, transvections, twists,
slides, framing changes, gauge transformations, or isotopies.

## 10. Complement invariants for embedded objects

### What happened

Presentation data could be forgotten by an ambient diffeomorphism.  Cutting
along the embedded system produced components whose Euler characteristics and
boundary counts were intrinsic.  The expression

\[
e(P)-2b_0(\partial P)
\]

reconstructed capped summand Euler characteristics and distinguished the full
systems.

### Why it worked

The complement is functorial under diffeomorphisms of pairs.  It converted a
construction-dependent label into an invariant of the actual embedding.

### Reusable form

For embedded classification, inspect complement components, peripheral maps,
fundamental groups, homology and intersection pairings, signatures, ends, and
stabilizer actions.  Prove invariance without assuming that a chosen capping
or parametrization is preserved.

## 11. Independent exact models

### What happened

The sphere-plus-homology and Artin models cross-checked early algebra.  More
importantly, disagreement between closed and pointed models exposed an
incorrect relation and forced the section point to be modeled correctly.  A
second pointed outer-automorphism model then confirmed the repair.

### Why it worked

Redundancy did not merely increase confidence.  Different models had different
kernels, so disagreement localized a category mistake.

### Reusable form

Choose models with genuinely different implementations or mathematical
foundations.  For each, state the kernel.  Treat disagreement as a stop signal
and classify whether it comes from convention, encoding, quotient, or code
before continuing.

## 12. Claim-shaped computational artifacts

### What happened

The useful outputs were not terminal transcripts.  They were deterministic
objects answering exact questions: an ordered move certificate, a complete
frontier, an integer kernel, a pushing loop, a subgroup membership result, or
a collision table.  Independent replayers rejected tampering and stale
states.

### Why it worked

The artifact's schema mirrored the theorem's dependencies.  Discovery code
could be replaced or distrusted without losing the witness.

### Reusable form

Every artifact should declare canonical inputs, mathematical semantics,
algorithm, completeness bound, output witness, independent verification, and
claims it does not support.

## 13. Hostile audits

### What happened

The hostile audit found a false implication in the individual-neck proof,
produced an explicit counterexample, and repaired the theorem by restoring the
boundary exponent.  Completion audits also found stale generated artifacts
and obsolete caveats after apparently green runs.

### Why it worked

The audit attempted to falsify bridges and converses rather than merely rerun
positive examples.  It improved the theorem statement instead of only its
confidence score.

### Reusable form

Audit quantifiers, reverse implications, kernels, edge cases, category
changes, and the strongest natural counterexamples.  A theorem should survive
an adversary who knows exactly where its proof changes representation.

## 14. Expert-facing compression

### What happened

The eventual expert notes omitted search history and led with the common-block
proof or the precise geometric invariant.  They explicitly separated the
standard shuttle from the specialist questions about ambient cut systems and
relative sidewise equivalence.

### Why it worked

An expert can audit a small theorem and its critical bridge.  A large bundle
of certificates makes it harder to see which judgment is being requested.

### Reusable form

After the proof stabilizes, prepare:

1. the exact theorem;
2. the shortest conceptual proof;
3. one smallest nontrivial example;
4. a limitations paragraph; and
5. no more than three questions that genuinely require specialist judgment.

Machine evidence belongs in a secondary appendix or repository link.

## 15. Structural stopping gates

### What happened

The \(W\)-search stopped growing once a normal form existed.  Matsumoto ended
when the separating direction failed the same-fibration gate and the
point-push direction vanished under the forgetful map relevant to ambient
necks.

### Why it worked

It separated unfinished algebra from irrelevant algebra.  A residual open
question need not be solved if every possible answer has the same consequence
for the original target.

### Reusable form

Stop or redirect when:

- a local invariant or normal form has replaced search;
- the residual kernel generators have geometric interpretations;
- every natural candidate fails an upstream gate or vanishes downstream; or
- further computation cannot change the theorem-level decision.
