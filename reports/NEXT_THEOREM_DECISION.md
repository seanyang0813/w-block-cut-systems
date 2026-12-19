# Decision on the next theorem

Decision date: 2026-08-22. This ranking uses the hostile audit, the exact
equivalence-relation map, the focused primary-source literature audit, and the
two deterministic small-case screens. It ranks mathematical payoff rather
than ease of producing another certificate.

## 1. What the two small cases decide

### The type-\((22,4)\) case

For \(X_1\), the total weight is

\[
n+7s=22+7\cdot4=50.
\]

Every nontrivial genus-two summand has weight at least \(20\). Hence every
nontrivial prime fiber-sum decomposition of the fixed fibration has exactly
two summands. The genus-two congruences and inequalities leave exactly

\[
(4,3)+(18,1),\qquad (6,2)+(16,2).
\]

All four pieces are automatically indecomposable by the same weight bound.
Thus the two displayed profiles are numerically exhaustive. This does **not**
prove that there are exactly two ambient neck orbits: a single profile can
contain different summand fibrations, gluing classes, or embeddings.

This is the precise point at which geography stops helping. Proceeding to
\(m=2\) would only enlarge a gap for which \(m=1\) has supplied no mechanism.

### The Kodaira-dimension-one case

A decomposable genus-two \(\kappa=1\) fibration has exactly two prime summands,
and its total type forces one of the three profiles

\[
\begin{array}{c|c}
(12,4)&(6,2)+(6,2)\\
(26,2)&(6,2)+(20,0)\\
(40,0)&(20,0)+(20,0).
\end{array}
\]

Baykur--Korkmaz fix the smooth total-space diffeomorphism type of each allowed
summand type. Therefore the genus-two specialization of Baykur's Problem 9 is
rigid at its stated, coarse level of summand diffeomorphism profiles. Any new
genus-two phenomenon must be finer: different summand fibrations, gluings, or
embedded necks with the same profile.

The naive mixed test \(W_2W_5^\phi\) is screened out, conditional only on the
standard source-chain identification for \(W_5\). Auroux's central-factor
lemma makes \(W_5\) fully invariant under conjugation, so the conjugation can
be removed by moves confined to the \(W_5\) side. The native cut is preserved,
and the corresponding ordinary double-coset set is a singleton. The smallest
case that survives is therefore the homogeneous Matsumoto self-sum

\[
W_2(W_2)^\phi,
\qquad (n,s)=(12,4).
\]

[Akhmedov--Monden](https://arxiv.org/abs/1509.01853v3) confirm that twisted
Matsumoto sums are genuinely sensitive to gluing maps and connect such changes
to fundamental groups and rim tori. They do not classify the gluings or find
two necks in one fixed fibration.

The deterministic evidence is
[next_theorem_small_case_audit.json](../search/next_theorem_small_case_audit.json).

## 2. Ranking

| rank | direction | difficulty | novelty likelihood | importance if solved | decision |
|---:|---|---|---|---|---|
| 1 | \(\kappa=1\) same-profile decomposition nonuniqueness | very high | high | very high | **primary** |
| 2 | exhaustive classification of all prime cut systems of \(X_m\) | extreme | high | very high | **secondary, beginning only with \(m=1\)** |
| 3 | gluing-map/double-coset classification | high | medium-high | high | required first layer of the primary goal |
| 4 | stabilizer groups of necks or factorizations | high | medium-high | high as infrastructure | required input, not the endpoint |
| 5 | extend the solvable W-monoid mechanism to another family | medium | uncertain | medium unless it has a new geometric consequence | wait for a source-driven substitution square |
| 6 | further clean or formalize the displayed-neck theorem | low-medium | low | medium as publication assurance | finish only as packaging |

## 3. Direction 1: same-profile \(\kappa=1\) nonuniqueness

**Exact theorem to target.** Find \(\phi,\psi\in\Gamma_2^1\) such that the
sectioned fibrations represented by

\[
F_\phi=W_2(W_2)^\phi,
\qquad
F_\psi=W_2(W_2)^\psi
\]

are isomorphic, while after transporting both native splitting circles into
one fixed fibration their necks are not equivalent under ambient
\(\operatorname{Diff}(X)\). Equivalently, construct two same-profile prime
decompositions of one genus-two \(\kappa=1\) fibration that remain distinct
after forgetting the fibration. If this is false, the equally meaningful
fallback theorem is a rigidity classification showing that every such native
Matsumoto self-sum neck lies in one orbit.

**Why specialists would care.** This isolates the only form of genus-two
nonuniqueness left after type-profile rigidity. A positive theorem would be a
strict embedded refinement of Baykur's question; a negative theorem would
explain why genus two is rigid even though gluing maps can alter related
constructions.

**Closest prior work.** Baykur formulates uniqueness only up to smooth types of
summands. Auroux proves central-factor invariance for selected universal
blocks. Akhmedov--Monden use twisted Matsumoto self-sums and gluing-sensitive
fundamental groups. Lee--Serván provide the analogous automorphism-orbit
language for sections. None of these sources supplies a fixed-total neck
classification.

**Missing mathematical ingredient.** One needs both a classification of the
Matsumoto factorization's automorphism image and an ambient invariant that
survives when the two capped sides have identical \((6,2)\) data. A gluing
double coset distinguishes fibered presentations, but it is not by itself an
invariant under arbitrary diffeomorphisms of the total 4-manifold.

**Smallest test case.** The untwisted Matsumoto self-sum and twists by one
standard mapping-class generator. Candidate pairs must first be shown to give
the same sectioned total fibration; examples with different fundamental groups
are useful calibration but do not answer the question.

**Likely invariant.** The first layer is the double coset of the gluing class.
For ambient inequivalence, the promising data are the fundamental group of
each cut-open complement with its peripheral maps, the rim-torus lattice and
its embedding in homology, and the stabilizer of the splitting class under
the total-space automorphism group.

**Use of current machinery.** The exact genus-two hyperelliptic representation
can compute candidate stabilizers, conjugated words, local certificates, and
fundamental-group presentations. It can falsify proposed finite descriptions.
A bounded Hurwitz search cannot certify non-equivalence or ambient
inequivalence.

**Estimated difficulty.** Very high. The hard step is not finding different
gluing maps; it is finding a collision in the total fibration class and then
proving that the two internal necks do not collide under the larger ambient
diffeomorphism group.

**Novelty likelihood.** High but unconfirmed. Twisted sums are well known;
same-profile embedded-neck orbits in one fixed genus-two fibration were not
located.

**Expected subfield importance.** Very high. It would either give the first
sharp genus-two refinement of the \(\kappa=1\) uniqueness problem found in
this audit or establish a substantive rigidity boundary.

## 4. Direction 2: exhaustive prime cut systems of \(X_m\)

**Exact theorem to target.** First prove

\[
\#\operatorname{Dec}_{\mathrm{prime}}(X_1,f_1)/
\operatorname{Diff}(X_1)=2,
\]

where the set consists of fiber-sum cut systems compatible with the fixed
genus-two fibration. Only after that should one target

\[
\#\operatorname{Dec}_{\mathrm{prime}}(X_m,f_m)/
\operatorname{Diff}(X_m)=m+1.
\]

**Why specialists would care.** The present theorem is an unbounded lower
bound. Exhaustiveness would turn an explicit construction into a true prime
decomposition classification and would be the strongest possible conclusion
about this family.

**Closest prior work.** Park exhausts numerical summand profiles in selected
small genus-two examples; Baykur uses geography and gauge theory to constrain
smooth summand types. Neither paper classifies all monodromy splittings,
gluing classes, or ambient necks.

**Missing mathematical ingredient.** For \(m=1\), one must classify every
positive-factorization split of the fixed monodromy into the two allowed
profiles, classify the relevant small summand fibrations, and control their
gluing and automorphism double cosets. Geography and total-space
Seiberg--Witten invariants alone cannot distinguish same-profile cuts.

**Smallest test case.** \(X_1\). The arithmetic screen already proves there
are only two numerical profiles. \(m=2\) is deliberately deferred.

**Likely invariant.** A complete monodromy-subfactorization invariant,
supplemented by the diffeomorphism type of the cut-open pair and peripheral
fundamental-group data. The existing Euler multiset detects the two profiles
but cannot prove uniqueness inside either profile.

**Use of current machinery.** It can compare any finite source-locked list of
candidate splits and verify certificates. It cannot enumerate all positive
factorizations without a theorem reducing the curve universe to a finite
complete list.

**Estimated difficulty.** Extreme, even for \(m=1\). It asks for a global
classification, not a local relation.

**Novelty likelihood.** High. No corresponding exhaustive embedded
classification was found.

**Expected subfield importance.** Very high. A proof for arbitrary \(m\) would
be the killer theorem; a proof for \(m=1\) would already be a serious result
if the equivalence relation is stated precisely.

## 5. Direction 3: gluing-map and double-coset classification

**Exact theorem to target.** For a sectioned factorization \(F\), define

\[
\mathcal A_F=
\{\phi\in\Gamma_2^1: F^\phi\sim_HF\}.
\]

Prove the precise labeled two-summand correspondence between
fibration-preserving native-cut equivalence classes and

\[
\mathcal A_A\backslash\Gamma_2^1/\mathcal A_B,
\]

including the changes needed when the sides can be exchanged. Then compute
the quotient, or a complete effective invariant for it, when \(A=B=W_2\).

**Why specialists would care.** It fills the missing middle between monodromy
factorizations and embedded splitting circles, and gives a reusable language
for same-profile questions.

**Closest prior work.** Fiber-sum gluing dependence is standard; Auroux
identifies fully invariant blocks; Baykur--Hayano classify marked fibrations by
generalized Hurwitz equivalence. No explicit Matsumoto double-coset
classification was found.

**Missing mathematical ingredient.** Exact computation of \(\mathcal A_{W_2}\)
and proof that the proposed double-coset relation matches the stated labeled,
section-preserving geometric equivalence. Ambient \(\operatorname{Diff}(X)\)
requires an additional quotient or invariant.

**Smallest test case.** \(W_2(W_2)^\phi\), first modulo a finite quotient such
as the homological or six-point permutation action, then in the faithful
mapping-class representation.

**Likely invariant.** Double cosets detected successively by permutation,
symplectic, monodromy-subgroup, and peripheral fundamental-group data.

**Use of current machinery.** Strong for exact finite-quotient screens,
candidate representatives, and certificate replay; weak for proving that an
infinite double-coset list is complete.

**Estimated difficulty.** High.

**Novelty likelihood.** Medium-high for an explicit Matsumoto computation;
the abstract double-coset principle is standard.

**Expected subfield importance.** High as a structural tool, especially if it
feeds the primary \(\kappa=1\) theorem.

## 6. Direction 4: stabilizer groups

**Exact theorem to target.** Compute a finite presentation or a provably
complete generating set for \(\mathcal A_{W_2}\), and identify it with the
restriction image of the section-preserving fibration automorphism group on a
regular fiber. A later extension could compute stabilizers of displayed
W-family complete cut systems.

**Why specialists would care.** Exact automorphism groups of concrete
Lefschetz fibrations are useful independently and control both section and
neck orbit problems.

**Closest prior work.** Baykur--Hayano provide the monodromy equivalence
framework; Lee--Serván use automorphism actions and marked monodromy subgroups
to classify sections. The geometric model of Matsumoto's fibration supplies
visible symmetries but not the requested complete group in the sources checked.

**Missing mathematical ingredient.** A completeness proof converting all
Hurwitz self-equivalences into a finite group description. A list of discovered
symmetries is only a subgroup.

**Smallest test case.** The eight-factor Matsumoto word \(W_2\).

**Likely invariant.** The normalizer of its vanishing-cycle/monodromy subgroup,
refined by the Hurwitz orbit and the boundary/section lift.

**Use of current machinery.** Good for generating and verifying candidate
self-equivalences and for exact quotient images; bounded conjugator balls do
not prove completeness.

**Estimated difficulty.** High.

**Novelty likelihood.** Medium-high.

**Expected subfield importance.** High as enabling infrastructure, moderate as
a standalone result unless the group has unexpected structure.

## 7. Direction 5: another solvable substitution monoid

**Exact theorem to target.** Find a source-locked quadruple \(A,B,C,D\) of
indecomposable blocks with central products and a conceptual substitution
square \(AD\sim_HBC\). Prove a saturated count-monoid normal form and derive a
geometric consequence not already visible from standard stabilization.

**Why specialists would care.** Repetition across genuinely different
constructions could turn the W observation into a useful structural method.

**Closest prior work.** Equal-product transport, lantern and chain
substitutions, and stable factorization exchanges are standard. Many published
long calculations likely contain local instances.

**Missing mathematical ingredient.** A literature-motivated family for which
the opposite summand pairs are geometrically distinct and the integer kernel
has a complete nonnegative normal form.

**Smallest test case.** One textual substitution square with all curves
algebraically specified. Figure-only candidates remain behind the geometry
gate.

**Likely invariant.** The count-matrix kernel together with capped summand
Euler characteristic, fundamental group, or canonical class.

**Use of current machinery.** Excellent once a precise square is identified.

**Estimated difficulty.** Medium algebraically; potentially high geometrically.

**Novelty likelihood.** Uncertain. Another formal infinite family would have
low value without a new geometric conclusion.

**Expected subfield importance.** Medium, rising to high only if the mechanism
collapses several published manipulations or reaches new geography.

## 8. Direction 6: clean the displayed-neck theorem

**Exact theorem to target.** Package the Relative Sidewise Hurwitz Lemma and
the complete collision calculation into a formal orbit-bijection theorem for
all displayed occurrences, optionally formalizing the arithmetic in Lean.

**Why specialists would care.** It makes the strongest current result easier
to trust and cite.

**Closest prior work.** The support-locality of Hurwitz moves is conventional;
no exact displayed-neck formula was found.

**Missing mathematical ingredient.** None substantial after the hostile audit.
The remaining work is proof presentation and formal assurance.

**Smallest test case.** \(m=2\), where nine displayed occurrences yield seven
orbits.

**Likely invariant.** The unordered capped-side \((e,\sigma)\) pair plus the
full side \((k,n,s)\) check for collisions.

**Use of current machinery.** Complete for regeneration and finite
falsification; Lean could formalize the symbolic count.

**Estimated difficulty.** Low-medium.

**Novelty likelihood.** Low as a separate theorem beyond the result already
proved.

**Expected subfield importance.** Medium as publication assurance, low as a
new research direction.

## 9. Primary goal and secondary beam

### Primary next goal

> **Classify native necks in the type-\((12,4)\) Matsumoto self-sum well enough
> to prove either same-profile \(\kappa=1\) nonuniqueness or a genuine rigidity
> theorem.**

The first work package is not a blind Hurwitz search:

1. source-lock the sectioned \(W_2\) model and the allowed gluing group;
2. define and prove the stabilizer/double-coset correspondence at the
   fibration-preserving level;
3. compute rigorous lower and upper bounds for \(\mathcal A_{W_2}\);
4. use peripheral fundamental groups and rim-torus data to select gluing maps;
5. search only for candidates predicted to collide as total fibrations;
6. turn any candidate distinction into an ambient invariant before claiming
   inequivalent necks.

Success is either a positive fixed-total example or a complete rigidity
classification. A depth-bounded negative search is neither.

### Secondary beam

> **Attempt the complete \(m=1\) classification for the type-\((22,4)\)
> fibration, and do not advance to \(m=2\) without a profile-to-orbit
> mechanism.**

The first milestone is a theorem classifying the small summand
factorizations—not another enumeration of literal W words. Park's six
figure-only curves remain an independent geometry task; matching numerical
types cannot bypass it.

## 10. Why the other choices are deferred

The displayed-neck theorem is already mathematically clean. A second solvable
monoid would be useful only after the literature exposes a geometrically
meaningful substitution square. Stabilizers and double cosets are undertaken
as necessary layers of the primary theorem, not mistaken for the desired
ambient conclusion. Broad neighboring-word search remains paused.
