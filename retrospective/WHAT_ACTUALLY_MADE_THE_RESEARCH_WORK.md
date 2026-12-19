# What actually made the research work

## Executive answer

Neither project succeeded because the search engine became large enough.

The \(W\)-project succeeded when long words were replaced by a small block
monoid and then by an integer kernel.  Its geometric theorem succeeded when
presentation labels were replaced by an invariant of complement pieces.

The Matsumoto project succeeded in a different sense.  It did not find the
hoped-for second neck.  It succeeded when the gluing problem was organized by
stabilizers and forgetful maps, a bounded search was replaced by a local
centralizer invariant, and the residual point-push ambiguity was recognized as
section data irrelevant to the unsectioned seam. A later generated-subgroup
centralizer argument made the obstruction invariant under arbitrary changes of
fiber marking and classified the closed Torelli conjugators returning the
untwisted orbit.

The shared method was:

\[
\text{large explicit problem}
\longrightarrow
\text{small structural representation}
\longrightarrow
\text{conceptual proof or stopping theorem}.
\]

## 1. The three most important intellectual moves in the \(W_i\) project

### 1. Common-block decomposition

Recognizing

\[
W_1=PxQ,quad W_2=Rx,quad W_3=PEQ,quad W_4=RE,
\qquad \operatorname{prod}(E)=x
\]

was the primary breakthrough.  It turned a 77-move phenomenon into an
equal-product block shuttle.  The important act was choosing the right units,
not shortening the path.

### 2. Primitive integer-kernel matching

Computing

\[
\ker_{\mathbb Z}M=\mathbb Z(1,-1,-1,1)
\]

and observing that the local substitution realized its primitive generator
upgraded one relation to a complete classification.  This was the step from
“we can transform examples” to “we know every possible count-level
equivalence in the restricted monoid.”

### 3. Complement topology for the geometric upgrade

The cut-and-cap quantity

\[
e(P)-2b_0(\partial P)
\]

was an invariant of the embedded pair, not of the chosen monodromy
presentation.  It made the theorem survive arbitrary ambient diffeomorphisms
and converted algebraic nonuniqueness into embedded nonuniqueness.

## 2. The three most important intellectual moves in Matsumoto

### 1. Stabilizer and quotient-ladder formulation

Defining \(\mathcal A_F\) and the double quotient

\[
\mathcal A_F\backslash\Gamma_{2,1}/\mathcal A_F
\]

made “different gluing maps” into a precise classification problem.  The
ladder through the closed group and integral homology then reduced the live
ambiguity to pointed Torelli.

### 2. The factorwise centralizer invariant

The property that every factor commutes with
\(J=B_0B_1B_2c\) is preserved by each Hurwitz move.  This yielded an exact
obstruction for \(d\) and replaced the weakest form of evidence in the
project—failure to find a path—with a short unbounded proof.

### 3. Geometrizing the residual kernel

Recognizing \(k\) as a point push through its inner action on \(\pi_1\) made
the final decision possible.  Forgetting the marked point kills a point push,
and isotopy extension across the gluing collar preserves the native
unsectioned seam.  The unresolved algebraic membership question was therefore
shown not to control the requested geometric target.

## 3. What AI did unusually well

### Exact bookkeeping across long expressions

AI was effective at expanding local moves into hundreds of correctly indexed
steps, replaying them independently, and maintaining deterministic artifacts.
This made the 77-, 266-, and 930-move certificates trustworthy support rather
than manual liabilities.

### Rapid construction and comparison of representations

The project built and cross-calibrated braid actions, punctured-surface
mapping classes, homology matrices, pointed triangulations, surface-group
automorphisms, and finite nilpotent quotients.  AI handled the translation and
regression surface unusually well once the domains and kernels were specified.

### Exhaustive small-case falsification

Enumerating every \(W\)-word through length eight, all declared Xiao
frontiers, and complete finite quotient images was a good use of machine
strength.  These calculations found bugs and counterexamples without being
mistaken for the general proof.

### Mechanical requirement audits

Repeated comparison of the literal objective with files and tests exposed the
broken family precondition, missing artifacts, stale generated data, and
obsolete caveats.  AI was valuable as a relentless contract checker when the
contract was explicit.

### Producing theorem-shaped evidence

The best outputs were exact pushing loops, primitive kernels, collision
tables, and replay certificates—not unstructured logs.  AI could regenerate
and independently verify these at low marginal cost.

## 4. What required mathematical taste from literature or human steering

### Choosing the meaningful question

Computation alone favored nearby words and available searches.  Literature
and human direction shifted attention to whether the \(W\)-relation generated
a family, whether the family had an embedded consequence, and whether
equal-profile Matsumoto sums removed the easy obstruction.

### Knowing when a simple mechanism was standard

Auroux's work revealed that block transport was standard-level machinery.
Park showed that the numerical \((22,4)\) profiles were already visible.
Lee--Serván explained the point-push/section phenomenon.  These readings
determined significance and interpretation in a way exact computation could
not.

### Choosing the decisive representation

The machine could manipulate whatever model it was given.  The creative acts
were to try common blocks, form the invariant matrix, define the stabilizer,
test a centralizer, and inspect the complement.  Those choices required a view
of what structure might matter.

### Deciding to stop

Human steering repeatedly discouraged more brute-force neighboring search,
premature outreach tuning, and repeated novelty scoring.  The final Matsumoto
stop also required recognizing that an unresolved pointed question had become
irrelevant to the unsectioned target.

## 5. Where AI most nearly overclaimed

The closest calls were:

1. treating figure-dependent Huang endpoints as independently verified;
2. allowing a raw braid lower bound to sound like inequivalence;
3. calling the initial \((a,b,r)\) chart a complete family classification;
4. passing from different displayed profiles to ambiently different
   embeddings without a complement invariant;
5. using side \((n,s)\) where the classification required \((k,n,s)\);
6. inferring twist-stabilizer nonmembership from a separating-curve orbit;
7. inferring \(k\notin\mathcal A_F\) from \(k\notin M\);
8. applying a closed relation in the pointed group; and
9. allowing Lean verification of a certificate to sound like formalization of
   the geometry.

Every item was corrected before the final package, but several appeared in
intermediate summaries.  The common cause was an omitted type, kernel, or
quantifier.

## 6. Which verification layers actually increased confidence

### High value

- **Independent representations with different kernels.** These detected the
  hyperelliptic central ambiguity and the pointed-model error.
- **Independent certificate replay with corruption rejection.** This showed
  that stored paths were literal witnesses and not discovery-program claims.
- **Exact source locks and convention calibration.** These protected theorem
  identity rather than merely implementation correctness.
- **Complete finite computations with explicit scope.** The 216-state quotient
  and depth-three frontier closure established exact bounded statements.
- **Hostile counterexample search.** It found the missing boundary exponent
  and materially improved the proof.
- **Lean proof of the integer kernel.** It protected a stable, central finite
  lemma whose exact integrality mattered.

### Why they helped

Each high-value layer attacked a different failure mode: wrong encoding, wrong
move replay, wrong quotient, incomplete finite search, false converse, or
arithmetic error.  Multiple tools are useful when their error modes are
independent, not merely because there are many of them.

## 7. Which verification layers mainly increased workload

- The early generated Lean replay of all 77 moves verified a valid artifact
  but added little after the one-line block proof existed.
- Repeated full 3,017-job builds during rapidly changing exploratory phases
  were stronger than necessary; targeted tests would have sufficed until a
  milestone stabilized.
- Deeper bounded searches after a structural mechanism was plausible produced
  metrics but little theorem value.
- Repeated expert-note rendering and novelty searches before the statement
  stabilized created rework.
- Some duplicate models shared source transcriptions, so agreement did not
  discharge the geometry gate despite increasing test volume.

These layers were not useless.  Their value-to-cost ratio was lower because
they protected unstable or secondary claims.

## 8. When the projects should have changed direction earlier

### \(W\)-project

- After the first published rotation identities, the project should have
  searched for block-product mechanisms before more neighboring BFS.
- After the 77-move path, it should have formed the count matrix immediately
  rather than first inventing the incomplete \((a,b,r)\) family chart.
- Auroux and Baykur--Hayano should have been read before outreach packaging.
- The embedded question should have been formulated through complement pairs
  as soon as “different decomposition” became the goal.

### Matsumoto

- The full pointed/closed/Birman ladder should have been written before using
  a canned pointed model.
- The two separating-curve orbits should have been labeled only as a candidate
  reduction from the moment they were found.
- Once \(k\) was recognized as a point push, the unsectioned collar-isotopy
  consequence should have been checked before class-three subgroup work.

## 9. What an expert likely would have done differently

A specialist would probably have recognized several standard mechanisms
earlier:

- full-twist rotation of factor positions;
- equal-product factor transport;
- the distinction between generalized and pure Hurwitz equivalence;
- the Birman exact sequence as soon as a section point appeared;
- separating twists as homologically invisible; and
- point-push conjugation as section variation rather than new unmarked
  gluing.

An expert might also have asked sooner for the stabilizer/double-coset problem
and for a complement invariant of the embedded necks.

What the AI added was exhaustive literal verification, rapid testing of
candidate abstractions, and a complete machine-auditable evidence package.
The strongest workflow combines expert structural priors with AI's exact
bookkeeping and falsification capacity.

## 10. What the next AI agent should do differently from hour one

1. Initialize a versioned history or append-only decision log.
2. Read the problem-defining and equivalence-defining literature before coding.
3. Fill out the category and representation-ladder templates.
4. Source-lock every nontrivial input and isolate figure assumptions.
5. Search for common blocks and additive invariant matrices before BFS.
6. Define the actual stabilizer/orbit space whenever conjugation or gluing is
   present.
7. Give every search a falsification/witness contract and stop condition.
8. Seek a move-local invariant as soon as a negative search becomes relevant.
9. Translate every residual kernel element into geometry before deep subgroup
   enumeration.
10. Delay formalization and expert packaging until the theorem survives a
    hostile audit.

## 11. What makes a problem especially suitable for this workflow

The best candidates have several of these features:

- explicit constructions assembled from finitely many recurring blocks;
- equivalence generated by local, exactly checkable moves;
- additive invariants with a low-rank integer kernel;
- natural quotient or forgetful maps with meaningful kernels;
- a stabilizer/orbit formulation;
- small cases that can be exhaustively enumerated;
- exact faithful or kernel-audited representations;
- a chance to replace search by a normal form or move-local invariant;
- a geometric target whose complement carries computable intrinsic data; and
- a literature question about classification, uniqueness, decomposition, or
  rigidity rather than an isolated word identity.

The workflow is less suitable when source objects cannot be encoded reliably,
equivalence has no local generators or tractable invariants, finite
experiments cannot falsify meaningful hypotheses, or the target significance
is purely speculative.

## 12. Evidence that the workflow is failing and the project should stop

Stop or redesign when several of the following persist:

- search depth grows while no new invariant, relation, or counterexample
  appears;
- state canonicalization is unproved or model kernels are unknown;
- independent models disagree and the disagreement is not being isolated;
- the theorem statement changes mainly to match what current code can prove;
- all surviving distinctions vanish under the forgetful map to the target
  category;
- finite quotients repeatedly collide without narrowing the residual group;
- the only output is larger certificates for already understood mechanisms;
- literature shows the mechanism and application are standard and no new
  structural consequence remains;
- formalization dominates effort while the mathematical statement is still
  unstable;
- the project cannot state what a positive or negative computation would mean
  to a specialist; or
- the remaining uncertainty requires new geometric input that the current
  encodings cannot provide.

Stopping here is not failure.  Matsumoto's initial “structural Torelli
reduction only” endpoint explained why both natural candidate directions
could not deliver the intended ambient result.  The later exact normalizer
calculation strengthened that diagnosis by proving that the normalizer
contains no third closed Torelli direction outside the monodromy subgroup.
The final intrinsic-centralizer calculation went further: every closed
Torelli conjugator outside that subgroup gives a different Lefschetz-fibration
orbit, even after global conjugation, while still giving no second neck in the
untwisted fibration.

## Core principles

1. **Freeze the category before computing.** The pointed-model disagreement
   showed that exact work in the wrong quotient is still wrong.
2. **Compress syntax before expanding search.** The common-block rewrite made
   77 moves into one idea.
3. **Compute the full integer kernel of additive invariants.** This corrected
   the incomplete family chart and produced the \(W\)-classification.
4. **Replace global move search with generator-local invariants whenever
   possible.** The centralizer test settled \(d\) without a depth bound.
5. **Treat every quotient as one-way until its kernel is understood.** Homology
   and the 216-state quotient reduced questions but did not solve larger ones.
6. **Translate kernels into geometry.** Recognizing a point push revealed that
   the remaining distinction was section data, not a new ambient seam.
7. **Classify embeddings through intrinsic pair/complement data.** The
   cut-and-cap invariant upgraded presentations to ambient cut systems.
8. **Use computation for witnesses, falsification, and finite closure—not as a
   substitute for an unbounded proof.** The search artifacts were strongest
   when their scopes were explicit.
9. **Hostile-audit every converse and omitted coordinate.** The missing
   boundary exponent was found only by trying to break the theorem.
10. **Stop when further work cannot change the original verdict.** The final
    \(d/k\) dichotomy made arbitrary Torelli search irrelevant to the stated
    ambient problem.
