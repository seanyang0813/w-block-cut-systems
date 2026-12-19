# Empirical playbook for AI-assisted mathematical research

## How to use this document

This playbook was derived from two concrete projects, not assembled from
generic research advice.  Before applying it, read:

1. [`retrospective/W_BLOCK_PROJECT_CHRONOLOGY.md`](retrospective/W_BLOCK_PROJECT_CHRONOLOGY.md);
2. [`retrospective/MATSUMOTO_PROJECT_CHRONOLOGY.md`](retrospective/MATSUMOTO_PROJECT_CHRONOLOGY.md);
3. [`retrospective/FAILURES_AND_NEAR_MISSES.md`](retrospective/FAILURES_AND_NEAR_MISSES.md); and
4. [`retrospective/HIGH_LEVERAGE_TECHNIQUES.md`](retrospective/HIGH_LEVERAGE_TECHNIQUES.md).

The playbook is a sequence of gates.  A project may loop backward when a model
disagrees, a proof changes category, or literature changes the question.  The
stages are not a promise that every problem has a computational solution.

## Evidence vocabulary

Every claim should have exactly one current status:

| status | meaning |
|---|---|
| human proof | a conventional proof with explicit hypotheses |
| formal proof | checked in a named proof assistant, with the formalized statement identified |
| exact deterministic computation | complete finite calculation or exact replay for declared inputs |
| bounded experiment | finite search or enumeration used for discovery/falsification |
| external theorem | a cited result with matched hypotheses |
| assumption | an input not independently discharged |
| conjecture | a mathematical statement not yet proved |

Status is monotone only when new evidence justifies an upgrade.  Repetition,
test count, or confidence language does not upgrade it.

---

# Stage 1 — Choose the problem by reading first

## Objective

Select a problem whose solution would close an actual structural gap, not
merely exercise an available engine.

## Procedure

1. Identify the exact question as stated by specialists.
2. Locate the closest positive examples, negative results, and standard
   collapse mechanisms.
3. Write why the question matters in the category used by the literature.
4. Identify the smallest unresolved case.
5. List what a positive result, a rigidity result, and a structural reduction
   would each mean.
6. Estimate which part is conceptual and which part is finite verification.
7. Reject candidates whose only attraction is ease of brute-force encoding.

Use [`templates/LITERATURE_MAP.md`](templates/LITERATURE_MAP.md) and
[`templates/PROJECT_START.md`](templates/PROJECT_START.md).

## Empirical basis

The \(W_2W_5^\phi\) direction looked natural computationally but collapsed by
Auroux's lemma.  Reading Baykur, Park, and the twisted Matsumoto-sum literature
instead selected the equal-profile \((12,4)\) self-sum, where the existing
Euler obstruction genuinely disappeared.  Conversely, reading Auroux only
after rediscovering block transport caused unnecessary searches and inflated
the apparent novelty of the mechanism.

## Exit gate

Do not proceed until the project start note contains:

- one exact literature-grounded question;
- one smallest test case;
- a declared success/fallback/negative verdict space; and
- a reason the result would matter beyond producing a certificate.

---

# Stage 2 — Freeze the category and equivalence relation

## Objective

Make it impossible to prove the right-looking statement about the wrong
objects.

## Procedure

Specify:

- objects and all marked, oriented, framed, labeled, or boundary data;
- multiplication/action conventions;
- the exact generators of equivalence;
- operations explicitly excluded;
- the acting group and stabilizers;
- source versions and encoding assumptions; and
- the geometric category ultimately being classified.

Draw implications between word equality, local-move equivalence, isomorphism,
presentation equivalence, and ambient equivalence.  Omit unsupported reverse
arrows.

Use [`templates/CATEGORY_AND_EQUIVALENCE.md`](templates/CATEGORY_AND_EQUIVALENCE.md).

## Empirical basis

The original Huang curve encodings remained assumptions because the figures
did not determine combinatorial isotopy classes by appearance.  In Matsumoto,
the pointed model disagreed with the closed model because a relation killed
after forgetting the point had been assumed pointedly.  The twelve-level
equivalence map later prevented pure Hurwitz, fibration isomorphism, and
ambient neck equivalence from being conflated.

## Exit gate

At least one adversarial reader should be able to answer:

1. What exactly are two objects?
2. What moves declare them equivalent?
3. What data may an equivalence forget?
4. Which source inputs remain assumptions?

If any answer depends on “the usual convention,” the category is not frozen.

---

# Stage 3 — Find the right representation

## Objective

Represent the problem so that important structure becomes small without
forgetting the distinction under study.

## 3A. Compress syntax into semantic blocks

For explicit constructions, seek common prefixes/suffixes, repeated blocks,
conjugate blocks, central products, and equal-product substitutions.  Name the
smallest useful units before optimizing raw words.

**Empirical basis.** The 26-factor \(W\)-problem became the five-block pattern
\(REPxQ\leftrightarrow RxPEQ\).  That representation change created the proof.

## 3B. Draw the representation ladder

For every homomorphism or forgetful map, record:

| item | required entry |
|---|---|
| map | exact domain, codomain, and formula |
| kernel | proved description or explicit limitation |
| meaning | geometry/information forgotten |
| faithfulness | global, restricted, or absent |
| valid use | claims certified in the codomain |
| invalid lift | conclusions that cannot be pulled back |
| calibration | explicit nontrivial test element |

Use [`templates/REPRESENTATION_LADDER.md`](templates/REPRESENTATION_LADDER.md).

**Empirical basis.** Sphere data needed homology to recover the hyperelliptic
central bit.  The Matsumoto ladder separated point pushing from closed
Torelli.  The model disagreement was resolved only by identifying the exact
kernel of the pointed-to-closed map.

## 3C. Form additive invariant matrices

When objects are assembled from finitely many blocks, put all additive
invariants into an integer matrix.  Compute Smith or Hermite data, the
primitive integer kernel, saturation, and the legal nonnegative moves.

**Empirical basis.** The \((k,n,s)\) matrix showed that the single discovered
\(W\)-relation generated every invisible count direction.  The earlier
\((a,b,r)\) chart failed precisely because this full calculation had not yet
been made.

## Empirical basis

All three representation changes were decisive in the source projects:
common blocks exposed the equal-product shuttle; the representation ladder
located the hyperelliptic and point-pushing kernels; and the integer matrix
turned one local relation into a complete restricted classification.  The
major near-errors likewise occurred when one of these three audits was
missing.

## Exit gate

The representation stage ends only when:

- each model's kernel is documented;
- at least one independent calibration passes;
- common-block and additive structures have been inspected; and
- the target distinction is known to survive in at least one chosen model.

---

# Stage 4 — Explore cheaply and adversarially

## Objective

Use computation to generate hypotheses, witnesses, and counterexamples—not to
replace an unbounded proof.

## Appropriate exploratory tasks

- enumerate the smallest objects;
- search for short local relations;
- find alternative paths and certificates;
- compute quotient images;
- test proposed invariants for collisions;
- search for minimal counterexamples;
- compare normal-form predictions with finite data; and
- measure the size of a finite state space before committing to it.

Every search must declare:

- move set and cost;
- exact state representation;
- canonicalization and why it is safe;
- pruning and completeness implications;
- depth/state/time limits; and
- what a hit or miss would prove.

## Empirical basis

The Xiao search found all twelve depth-four geodesics and a valid frontier
closure.  The \(W\) length-eight enumeration falsified candidate
classifications before proof.  But raw \(B_6\) and Torelli search failures did
not prove inequivalence, and one later collapsed under a twelve-move structural
identity.

## Exit gate

Exploration should produce at least one of:

- a concrete counterexample;
- a candidate local relation;
- a candidate invariant;
- a complete finite quotient computation; or
- a replayable witness.

If repeated runs only increase a bound, return to Stage 3 or stop.

---

# Stage 5 — Search for structural compression

## Objective

Replace a large space of examples by a small exact mathematical object.

## Compression checklist

Ask, in order:

1. Is there a common-block or substitution-square description?
2. Do block products centralize or normalize something?
3. What is the full integer kernel of the additive invariants?
4. Can every primitive kernel direction be realized locally?
5. Is there a terminating, unique normal form?
6. What is the stabilizer of the base object?
7. Is the classification naturally an orbit or double-coset problem?
8. Does a property preserved by each generator separate the candidates?
9. Can a residual kernel element be named geometrically?
10. For embedded objects, is there a complement invariant?

## Empirical basis

The \(W\)-project was solved by questions 1, 3, 4, 5, and 10.  Matsumoto was
reduced by questions 6--9.  In both projects, the decisive step changed the
object being reasoned about; it was not a faster implementation of the old
search.

## Exit gate

A proposed compression must state:

- its precise domain of validity;
- a proof that it preserves the original equivalence;
- all information it forgets; and
- a counterexample or limitation outside its domain.

---

# Stage 6 — Replace search with proof

## Objective

Turn the discovered structure into an unbounded mathematical argument.

## Preferred proof patterns

### Local relation plus kernel

1. prove the local move;
2. prove it realizes a primitive kernel generator;
3. show all equivalent count vectors differ by those generators; and
4. handle nonnegative boundary cases constructively.

### Normal form

1. define a well-founded reduction;
2. prove every step is allowed;
3. prove termination;
4. prove invariant preservation; and
5. prove uniqueness of irreducibles.

### Move-local obstruction

1. define a predicate on states or components;
2. verify it under every move generator and inverse;
3. show it holds at one endpoint and fails at the other.

### Quotient obstruction

1. define an exact homomorphism;
2. name the precise subgroup/orbit tested;
3. completely compute or prove the relevant image statement;
4. state explicitly what larger group remains unresolved.

## Empirical basis

The integer-kernel proof replaced 87,381 examples.  The centralizer predicate
replaced depth-eight search.  Conversely, \(k\notin M\) was kept separate from
the unresolved \(k\in\mathcal A_F\) because the quotient proof named only
\(M\).

## Exit gate

Delete every sentence of the form “the search suggests” from the theorem
proof.  Retain search only in a separate falsification or certificate section.

---

# Stage 7 — Translate back to the original category

## Objective

Determine whether the algebraic distinction still exists after restoring—or
forgetting—the geometry in the original question.

## Procedure

For every arrow

\[
\text{encoding}\to\text{algebra}\to\text{geometric object}
\to\text{embedded or moduli object},
\]

record the theorem used, its hypotheses, and whether the arrow is one-way.

Ask:

- Does the equivalence preserve markings, sections, framings, or labels?
- Does a global conjugation change only the reference marking?
- Is a chosen decomposition preserved relative to its separator?
- Does the kernel element change geometry or only auxiliary data?
- Can an arbitrary ambient equivalence forget the proposed invariant?
- Is there an invariant of the complement or pair rather than the
  presentation?

## Empirical basis

Pure Hurwitz gave one sectioned \(W\)-fibration, but the ambient theorem
required cut-and-cap complement data.  In Matsumoto, the point-push candidate
was nontrivial pointedly but vanished in the unsectioned category; the collar
isotopy closed the branch regardless of unresolved stabilizer membership.

## Exit gate

The geometric conclusion must name its category in the theorem statement.
If the bridge is standard but not formalized, label it as an external theorem
or ordinary proof—not as machine verification.

---

# Stage 8 — Conduct a hostile audit

## Objective

Try to destroy the strongest statement before packaging it.

## Audit targets

1. missing hypotheses and quantifier changes;
2. forward implications silently used backward;
3. projected invariants used as complete invariants;
4. category changes and untracked kernels;
5. faithfulness assumptions;
6. subgroup equality versus inclusion;
7. boundary, empty, minimal, and symmetry cases;
8. source/figure assumptions;
9. stale generated evidence; and
10. claims broader than the implementation or proof domain.

Construct explicit counterexamples wherever possible.  Use
[`templates/HOSTILE_AUDIT.md`](templates/HOSTILE_AUDIT.md).

## Empirical basis

The hostile audit found the missing \(k\)-coordinate in the individual-neck
proof.  The model disagreement exposed a false pointed relation.  Completion
checks found stale artifacts and obsolete claims even after test suites had
passed.

## Exit gate

Every audit finding must be classified as:

- theorem survives;
- theorem survives after correction;
- theorem is weakened;
- theorem is false; or
- evidence remains insufficient.

“No issue found” is not enough; list the adversarial cases actually tested.

---

# Stage 9 — Read the literature again for the exact theorem

## Objective

Separate known mechanisms, known special cases, plausible folklore, and the
actual contribution after the theorem is stable.

## Procedure

1. Decompose the theorem into ingredients.
2. Search for each mechanism and the exact combined statement.
3. Compare hypotheses, equivalence relations, and geometric categories.
4. Check whether numerical versions or weaker existence results are already
   known.
5. Record evidence both for and against novelty.
6. Do not infer novelty from failed text search.

Use [`templates/NOVELTY_AUDIT.md`](templates/NOVELTY_AUDIT.md).

## Empirical basis

Auroux made the shuttle standard-level; Park already had the numerical
profiles; Baykur--Hayano supplied the marked-fibration bridge; Lee--Serván
clarified point pushes as section data.  None of these facts was visible from
certificate search alone, and each changed the interpretation without
invalidating the verified algebra.

## Exit gate

The report must distinguish:

- standard ingredients;
- the exact application;
- the strongest theorem not located;
- novelty still requiring expert judgment; and
- significance independent of novelty.

---

# Stage 10 — Compress for expert audit and preserve the history

## Objective

Make the mathematical judgment cheap for a specialist while keeping the full
provenance available.

## Expert package

Prepare:

1. a precise theorem in the expert's terminology;
2. the shortest conceptual proof;
3. the smallest explicit example;
4. an exact scope/limitations paragraph;
5. a secondary verification note; and
6. at most three questions that require specialist expertise.

Use [`templates/EXPERT_BRIEF.md`](templates/EXPERT_BRIEF.md).

## Preservation package

Retain:

- source locks and assumptions;
- the category and representation ladders;
- claim ledger;
- deterministic artifacts and independent verifier;
- hostile and novelty audits;
- chronological retrospective, including superseded claims; and
- reasons for stopping or changing direction.

Use [`templates/PROJECT_RETROSPECTIVE.md`](templates/PROJECT_RETROSPECTIVE.md).

## Empirical basis

The expert-facing mathematics eventually fit into a block diagram and a short
complement argument.  The long certificates remained useful as reassurance,
not as the selling point.  However, early packaging before the theorem
stabilized created rework, and the absence of Git history made the present
retrospective unnecessarily difficult.

## Exit gate

A new reader should be able to determine within minutes:

- what is proved;
- why it is true;
- what is computationally checked;
- what remains assumed or open;
- why the result matters; and
- which past mistakes the next session should not repeat.

---

# Project-level stopping rule

Continue only if the next action can change one of:

- the exact theorem statement;
- a proof dependency;
- the category in which the result holds;
- the geometric interpretation;
- a real literature comparison; or
- the reproducibility of a material claim.

Stop or redirect when additional work merely increases search depth,
certificate volume, formal build size, or presentation polish without changing
one of those items.
