# Failures and near misses

This audit records real episodes, including claims that were corrected before
the final reports.  Each entry ends with a preventive rule that can be reused
in a future project.

## 1. Wasted or low-value work

### Search before block compression

The early project invested heavily in exact Hurwitz search: shortest paths,
frontier closures, global-conjugator balls, and neighboring rotation orbits.
This work calibrated the engine and produced valid metric results, but most of
it did not explain the later \(W\)-theorem.  Once

\[
W_1=PxQ,quad W_2=Rx,quad W_3=PEQ,quad W_4=RE
\]

was visible, the relevant 26-factor problem became a one-line block argument.

**Preventive rule.** Before increasing a local-move search radius, print the
longest common prefixes, suffixes, conjugate blocks, and equal-product
subblocks of every source word.

### Boundary-sensitive lower bounds after the distinction was absorbable

A depth-six raw-\(B_6\) search produced a legitimate lower bound for the
Baykur--Korkmaz/Matsumoto lift comparison.  Soon afterward, a factor-position
full twist gave a twelve-move pure-Hurwitz path.  The lower bound remained a
metric fact but lost most mathematical significance.

**Preventive rule.** Before deepening a move search, test standard actions of
the product of a block: cyclic rotation, factor-position full twists, and
whole-block transport.

### Formalizing the 77-step replay before the theorem stabilized

The generated Lean replay was sound and useful, but it protected a long
certificate before the broader classification and geometric meaning were
known.  By contrast, formalizing the eventual integer-kernel lemma directly
protected a stable conceptual bottleneck.

**Preventive rule.** Formalize early only reusable infrastructure.  Formalize
a project theorem after its statement and category have survived at least one
hostile audit.

### Premature outreach packaging

Polished short summary notes were produced
while the arbitrary-word and embedded-decomposition theorems were still
developing.  They were not mathematically harmful, but they consumed attention
and quickly became conceptually outdated.

**Preventive rule.** Do not polish outreach while the main theorem statement,
equivalence relation, or novelty boundary is still changing.  First compress
the proof to a stable claim ledger.

### Naive class-three enumeration in Matsumoto

After class-two quotients failed to obstruct \(k\), a naive degree-three
polynomial quotient exceeded \(10^5\) states and became slow.  It was stopped
without mathematical conclusion.  Exactness did not make it strategically
useful.

**Preventive rule.** Put a mathematical decision criterion and a state/time
budget on every finite quotient.  If closure volume grows without sharpening
the target implication, redesign the quotient instead of optimizing the
enumerator.

## 2. Premature or overbroad claims

### Treating the first \((a,b,r)\) chart as a classification

The initial family report described a useful parametrized subfamily and
several valid certificates.  It was briefly summarized as if it classified
all \(W\)-words.  A later requirement audit exposed a broken precondition and
showed that the correct complete invariant was \((k,n,s)\).

**Preventive rule.** For every proposed complete invariant, solve the equality
equations over the full ambient lattice and compare its entire integer kernel
with the proposed moves.  A coordinate chart on examples is not a
classification.

### Numerical equality as geometric identity

Park's \((16,2)\) block and \(W_3\) have the same numerical type, but their
fundamental groups differ.  Earlier reasoning could have treated matching
types as matching summands.

**Preventive rule.** Record which category each invariant classifies.
Numerical geography is a filter, never an identity theorem unless a separate
classification result says so.

### From distinct summand profiles to distinct embedded systems

The first geometric family statement established different displayed
profiles, not automatically different ambient embeddings.  The upgrade
required the intrinsic cut-and-cap complement invariant.

**Preventive rule.** To claim embedded inequivalence, construct an invariant
of the embedded pair or its complement; do not cite presentation labels that
an ambient diffeomorphism is free to forget.

### From equal \((n,s)\) to sidewise equivalence

The first individual-neck converse silently omitted the boundary exponent.
The counterexample

\[
W_3^3\quad\text{versus}\quad W_2^2W_4^2
\]

has equal \((n,s)=(48,6)\) but different \(k\).  The final theorem survived
only after checking full \((k,n,s)\) for every actual collision.

**Preventive rule.** Whenever sufficiency invokes a theorem with invariant
tuple \(I\), verify every coordinate of \(I\) at the invocation site.  Do not
replace it with a projected tuple merely because the projection was enough for
necessity.

### From a curve orbit to stabilizer membership

The two separating-curve orbits showed that no stabilizer element conjugates
the curve of \(c\) to the curve of \(d\).  That did not show that the twist
about \(d\) was outside \(\mathcal A_F\).

**Preventive rule.** Write the type of every object in an orbit statement.
An orbit of curves, an orbit of twists, and membership of a mapping class in a
factorization stabilizer are three different predicates.

### From \(k\notin M\) to \(k\notin\mathcal A_F\)

The complete 216-state quotient proved

\[
k\notin M=\langle B_0,B_1,B_2,c\rangle.
\]

It did not prove \(k\notin\mathcal A_F\), because the factorization stabilizer
can contain self-equivalences not generated by its displayed factors.

**Preventive rule.** Every subgroup nonmembership result must name the exact
subgroup.  Before reusing it, display all inclusions and mark which are known
equalities versus lower bounds.

### From no bounded path to inequivalence

Both projects generated closed bounded frontiers.  In one case a short path
was found later by a structural identity.  In the other, the exact
centralizer obstruction eventually replaced the depth bound.

**Preventive rule.** Phrase a negative search only as a theorem about the
declared finite graph and cost bound.  Reserve “inequivalent” for an invariant,
normal form, complete orbit computation, or other unbounded proof.

## 3. Category mistakes and near mistakes

### Raw braid, sphere, closed genus-two, and pointed genus-two groups

Raw \(B_6\), \(\operatorname{Mod}(S_{0,6})\),
\(\Gamma_2\), and \(\Gamma_{2,1}\) impose different relations.  Several
early comparisons risked using inequality in a larger group as inequality in
a quotient or using a closed relation in the pointed group.

**Preventive rule.** Put every representation in a commutative diagram before
using it.  For each arrow, state its kernel and one explicit element detected
upstairs but killed downstairs.

### The wrong puncture/section model

The apparent disagreement between the closed checker and a canned pointed
model exposed that the actual capped section point had not been modeled
carefully.  The relation \([r,\sigma_1]\) survives with that point marked and
dies only after forgetting it.

**Preventive rule.** Marked points need provenance, not merely cardinality.
Record whether a point is a branch point, cap center, boundary component,
puncture, or free marked point, and calibrate the forgetful map explicitly.

### Pure Hurwitz versus fibration isomorphism

Pure Hurwitz is sufficient for the section-preserving identifications used in
the \(W\)-family.  The converse generally permits global conjugation, and
multisections can introduce further framing moves.

**Preventive rule.** List the generators of the declared equivalence relation
and an explicit list of operations that are *not* allowed.  Never use the word
“equivalent” without a subscript or prose definition in a proof ledger.

### Fibration automorphisms versus ambient diffeomorphisms

A fibration automorphism carrying a neck is stronger than an arbitrary
ambient diffeomorphism.  Conversely, different monodromy presentations do not
automatically define different embedded seams.

**Preventive rule.** For every geometric upgrade, write the exact functor that
forgets structure and check whether the proposed invariant survives in the
target category.

### Pointed gluing versus unsectioned seam

The point-push candidate remained algebraically interesting in
\(\Gamma_{2,1}\), but became isotopic to the identity in \(\Gamma_2\).  Without
the collar-isotopy argument it could have been misreported as an ambient neck
distinction.

**Preventive rule.** After identifying a kernel element, ask what geometric
datum the kernel records and whether the original problem remembers that
datum.

## 4. Literature mistakes

### Standard transport was read after rediscovery

Auroux's central-factor and transport mechanisms were consulted only after
several block identities had been discovered computationally.  A specialist
would likely have recognized the factor-position full twist and equal-product
transport much earlier.

**Preventive rule.** When a short identity appears surprisingly general,
pause immediately for a mechanism-level literature search before producing a
family or outreach claim.

### Marked-fibration correspondence was read after algebra

Baykur--Hayano supplied the exact bridge between marked factorizations and
section-preserving fibrations.  Reading it earlier would have prevented vague
language about what pure Hurwitz equivalence geometrically preserved.

**Preventive rule.** Read the classification theorem for the target geometric
objects before interpreting an algebraic certificate.

### Park and Baykur were read after the profile theorem

Park already listed the two possible numerical \((22,4)\) profiles, while
Baykur's work fixed the relevant uniqueness question.  The later reading did
not invalidate the ambient result, but it changed which part was meaningful.

**Preventive rule.** Once a construction yields a numerical pattern, search
the literature for that exact tuple and decomposition profile before treating
the pattern as insight.

### Birman/point-push literature was read after model construction

Brendle--Margalit and Birman--Hilden theory would have highlighted the
one-point/two-point and cap-center distinctions before the computational model
disagreed.  Lee--Serván would have clarified earlier that point pushes encode
section data inside an untwisted sum.

**Preventive rule.** Entering a new kernel is entering a new mathematical
layer.  Read its structural theorem and geometric interpretation before
enumerating its words.

## 5. AI-specific failure modes observed

| tendency | episode | why it is dangerous | preventive control |
|---|---|---|---|
| Keep searching because an engine exists | deeper raw-braid and Torelli searches | computational momentum substitutes for a mathematical decision | require each search to name the hypothesis it can falsify or witness it can produce |
| Generalize immediately after one pattern | first \((a,b,r)\) family claim | examples supported a chart that did not cover the whole monoid | compute the full kernel and construct adversarial count vectors first |
| Overrate machine verification | early emphasis on 77 moves and Lean replay | the machine checked a path, not source geometry, significance, or the eventual theorem | put formal scope beside every machine result |
| Assume a representation is faithful in the needed category | pointed-model contradiction | exact computation in the wrong quotient remains wrong for the theorem | maintain a kernel ledger and calibration witnesses |
| Treat silence as evidence | bounded searches for \(d\), conjugators, and neighboring words | nonappearance depends on a bound and move set | emit frontier certificates with bounded labels; seek a structural invariant |
| Confuse a visible subgroup with the true stabilizer | \(k\notin M\) | a correct finite quotient almost became a stronger false claim | type every subgroup and prove equality before substituting one for another |
| Polish too early | outreach PDFs before the theorem stabilized | presentation work locked attention onto a weaker claim | impose a “statement stable after hostile audit” packaging gate |
| Repeat novelty checks instead of reading for structure | several mid-project searches | novelty scoring displaced understanding of mechanisms and categories | use literature first for definitions/mechanisms; perform novelty audit once the exact theorem is stable |

## 6. Process failure: history was not versioned

The directory was never initialized as a Git repository.  Deterministic
artifacts preserved mathematical states, but reconstructing the research
sequence required an external session transcript and file times.  A future
agent would have had an easier audit with small commits or append-only decision
records.

**Preventive rule.** At project start, establish a versioned history or an
append-only decision log with timestamps, superseded claims, and reasons for
direction changes.  Reproducible final artifacts do not preserve research
judgment by themselves.

