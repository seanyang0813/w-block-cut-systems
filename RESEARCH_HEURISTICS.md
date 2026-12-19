# Decision heuristics for AI-assisted mathematical research

These rules are operational shortcuts derived from the two project
chronologies.  Each rule names the episode that earned it.

## 1. When to search

Search when at least one successful outcome would be mathematically useful:

| search purpose | acceptable output | episode |
|---|---|---|
| Find a counterexample | smallest exact witness invalidating a conjecture | \(W_3^3\) versus \(W_2^2W_4^2\) exposed missing \(k\) |
| Find a local relation | explicit path that suggests a reusable rewrite | 77-move path led to equal-product transport |
| Calibrate a representation | known relation/orbit with exact expected answer | Xiao geodesics and classical rotation orbits |
| Produce a certificate | complete ordered witness independently replayable | Huang and \(W\)-block paths |
| Close a declared finite quotient | exact subgroup/orbit membership | 216-state class-two outer quotient |
| Falsify a proposed normal form | exhaustive small cases compared with symbolic prediction | all \(W\)-words through length eight |

Do not start a search whose only useful outcome is “nothing appeared.”

### Search launch questions

Before execution, answer:

1. What exact claim does a hit prove?
2. What exact bounded claim does a miss prove?
3. Is the state key canonical in the declared category?
4. Is pruning completeness-preserving?
5. What result will cause us to stop rather than deepen the run?

If these answers are absent, the search is not yet a research action.

## 2. When to stop searching

Stop immediately when one of the following occurs:

- A predicate preserved by each local move separates the endpoints.
  - **Episode:** factorwise membership in \(C(J)\) settled the \(d\)-branch.
- A terminating unique normal form decides equivalence.
  - **Episode:** the \(W\)-normal form replaced pairwise reachability.
- A standard block action explains the path.
  - **Episode:** a factor-position full twist replaced deeper raw-\(B_6\)
    search.
- The residual kernel element has been interpreted and vanishes in the target
  category.
  - **Episode:** point pushes changed section data but not unsectioned necks.
- The finite image grows without sharpening the required implication.
  - **Episode:** naive class-three enumeration was stopped above \(10^5\)
    states.
- Every natural candidate fails an upstream gate or a downstream relevance
  gate.
  - **Episode:** the \(d/k\) dichotomy ended Matsumoto.

Increasing a depth bound is not progress unless a theorem depends on that
specific bound.

## 3. When to change representation

Change representation when:

- expressions are long but visibly repetitive;
- two exact models disagree;
- the current quotient kills the suspected distinction;
- search states grow faster than mathematical understanding;
- a finite list of building blocks has additive invariants; or
- residual elements lie in a named kernel with known geometry.

### Preferred changes

1. raw syntax \(\to\) common blocks;
2. objects \(\to\) count vectors/invariant matrix;
3. equivalence \(\to\) stabilizer/orbit/double coset;
4. global reachability \(\to\) move-local invariant;
5. kernel word \(\to\) action on a richer object;
6. embedded presentation \(\to\) complement topology.

These are exactly the changes that produced the main theorems in the two
projects.

## 4. When to trust a representation

Trust it for a claim only after recording:

- exact domain and codomain;
- kernel or restricted faithfulness theorem;
- convention calibration;
- at least one positive and one kernel-sensitive test;
- agreement with an independent model where practical; and
- the claim class it is permitted to certify.

**Episode:** flipper on \(S_{0,6}\) needed integral homology to distinguish
the hyperelliptic involution.  The once-pointed Matsumoto model needed an
explicit test showing \([r,\sigma_1]\ne1\) before forgetting the point.

Exact arithmetic is not the same as faithful representation.

## 5. When to compute an invariant matrix

Do it as soon as all three conditions hold:

1. objects are assembled from finitely many named blocks;
2. several invariants add under assembly; and
3. a local replacement changes block counts.

Then compute:

- rank over \(\mathbb Q\);
- full integer kernel;
- Smith/Hermite normal form;
- primitive and saturated generators;
- nonnegative feasibility of each direction; and
- whether the local moves realize all generators.

**Episode:** this procedure upgraded the \(W\)-relation to a complete monoid
presentation and exposed the inadequacy of the earlier \((a,b,r)\) chart.

## 6. When an invariant is only necessary

Assume an invariant is necessary until sufficiency is separately proved.

Warning signs:

- it is a projection of the invariant used by the classification theorem;
- it lives in homology and the problem includes Torelli phenomena;
- it records numerical type but not marked/boundary data;
- equal values can occur in different representation kernels;
- the proof of sufficiency needs a relative-support statement; or
- it detects a visible subgroup rather than the full stabilizer.

**Episodes:** \((n,s)\) omitted \(k\); homology omitted separating twists and
point pushes; \(k\notin M\) did not decide \(k\in\mathcal A_F\).

## 7. When to formalize

Formalize when all are true:

- the statement is stable after a hostile audit;
- the formal objects match the mathematical category;
- the lemma is finite/algebraic enough to encode without replacing the
  original theorem by a surrogate; and
- future regressions would be materially costly.

Good targets from these projects:

- generic Hurwitz product preservation;
- deterministic replay semantics;
- the primitive integer-kernel calculation.

Poor early targets:

- speculative geometric interpretations;
- long certificates whose conceptual role is unsettled;
- claims depending on unresolved figure encodings;
- ambient diffeomorphism arguments not yet reduced to formal topology.

**Episode:** formalizing the integer kernel protected the final classifier;
the early 77-move Lean replay was correct but did not advance the conceptual
theorem or geometry.

## 8. When to read more literature

Pause computation and read when:

- significance is unclear;
- terminology or equivalence conventions change;
- a surprisingly short general identity appears;
- the project enters a new kernel or geometric layer;
- a numerical pattern resembles a known geography constraint;
- a “new” mechanism looks folklore-level; or
- the proof is stable enough to search for its exact statement.

**Episodes:** Auroux should have been read when block transport first appeared;
Baykur--Hayano when algebra was translated to sectioned fibrations;
Birman--Hilden and Brendle--Margalit before pointed modeling; Lee--Serván as
soon as \(k\) was recognized as a point push.

Read for mathematical structure first.  Run a separate novelty audit only
after the theorem is stable.

## 9. When to ask an expert

Ask after the problem has been compressed enough that the expert can inspect
the exact uncertainty quickly.

Good expert questions concern:

- a geometric bridge whose hypotheses are convention-sensitive;
- whether a mechanism is known folklore;
- whether the theorem addresses the literature's intended equivalence
  relation;
- a converse not settled by exact computation; or
- which adjacent problem has genuine subfield importance.

Do not ask an expert to inspect hundreds of moves before showing the block
lemma or to infer the claim from a repository dump.

**Episode:** the useful Huang question was the relative sidewise-Hurwitz
converse, not whether all 77 elementary moves replayed.

## 10. When to attack embedded objects through complements

Prefer complement data when the equivalence is allowed to forget how an
embedding was constructed.

Candidate data:

- component count and adjacency;
- Euler characteristic and signature;
- fundamental group with peripheral maps;
- homology and intersection forms;
- normal bundle/framing;
- canonical classes or gauge-theoretic data; and
- induced subgroup embeddings.

Prove the invariant directly for diffeomorphisms of pairs.  A formal capping
construction may explain a formula without being preserved by the
diffeomorphism.

**Episode:** \(e(P)-2b_0(\partial P)\) was intrinsic even though no chosen cap
had to extend across the ambient diffeomorphism.

## 11. When to declare a branch structurally resolved

A branch may be resolved without answering every algebraic subquestion if:

1. the remaining ambiguity is completely located in a kernel;
2. canonical generators/directions of that kernel have been interpreted;
3. each direction either violates a necessary upstream condition or becomes
   trivial after the target forgetful map; and
4. no remaining answer can alter the requested geometric verdict.

**Episode:** \(k\in\mathcal A_F\) remains open, but either answer leaves the
unsectioned native neck unchanged.  Continuing solely to decide membership
would have changed the research question.

## 12. Quick decision table

| situation | next action |
|---|---|
| Long exact words, repeated source constructions | factor into common blocks |
| Finite named blocks plus additive invariants | compute the integer kernel |
| Many pairwise comparisons | seek a normal form |
| Locally generated equivalence | search for move-local predicates |
| Symmetry/conjugation dominates | define stabilizers and orbit/double-coset space |
| Coarse quotient leaves ambiguity | identify and geometrize the kernel |
| Two exact models disagree | stop; audit categories, kernels, and conventions |
| Bounded search misses | report the bound; seek an invariant |
| Embedded objects under arbitrary equivalence | study complements |
| Proof crosses a forgetful map | test whether the distinction survives |
| Result seems unexpectedly easy | read mechanism-level literature |
| Theorem stable | hostile audit, then formalize/package |
| More computation cannot affect target verdict | stop or choose a new question |

## 13. Red-flag phrases

Pause and demand evidence whenever a draft says:

- “obviously the same curve”;
- “the representation is exact,” without naming its kernel;
- “no path exists,” after a bounded search;
- “therefore inequivalent,” after a quotient collision or miss;
- “same invariants, hence equivalent,” without a completeness theorem;
- “this subgroup is the stabilizer,” without an upper bound;
- “same fibration,” when only products or homology agree;
- “different decomposition,” when only presentation labels differ;
- “formally verified,” when only a certificate kernel is formalized; or
- “new,” based only on unsuccessful keyword search.

Each phrase corresponds to a near miss in one of the two projects.

