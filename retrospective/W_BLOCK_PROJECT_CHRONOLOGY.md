# Chronology of the Huang and Baykur--Korkmaz \(W\)-block project

## Evidence basis

This reconstruction uses the dated [`RESEARCH_LOG.md`](../RESEARCH_LOG.md),
the source and representation audits, surviving certificates, generated
artifacts, tests, and the timestamped session milestones indexed in
[`EVIDENCE_INDEX.md`](EVIDENCE_INDEX.md).  It deliberately retains wrong turns
that the final theorem report no longer displays.

## A. Initial problem: independently check Huang

The workspace began on 2026-08-20 as a verifier for Evan Huang's *Equivalent
genus-2 factorizations of type \((4,3)\)*.  The immediate targets were the
Baykur--Korkmaz, Xiao, and Hamada length-seven factorizations and the displayed
Hurwitz equivalences among them.  At that point the difficult part appeared to
be a mixture of:

- decoding quotient curves and branch-point motions from Huang's figures;
- choosing consistent right-handed half-twist and Dehn-twist conventions;
- distinguishing equality on \(S_{0,6}\) from equality in
  \(\operatorname{Mod}(\Sigma_2)\);
- replaying Huang's long word manipulations without silently simplifying; and
- determining whether the Xiao-to-Hamada path was minimal.

The first source audit immediately found two transcription hazards.  The red
diamonds were branch points, not non-branch points, and the downstairs curves
\(z,z',z''\) were not the upstairs curve \(Z=\phi(x_3)\).  Those corrections
were small in prose but large in consequence: they showed that visual
similarity was not a safe curve encoder.

The unresolved geometry gate was therefore recorded explicitly in
[`data/geometric_assumptions.json`](../data/geometric_assumptions.json).  It
includes page orientation, the point at infinity, all six branch-point labels,
over/under routing, lift conventions, and the full ambient braid underlying
Huang's Figure 6.  The two final Huang equivalence certificates remained
conditional on this gate.  This was the first important discipline of the
project: exact algebra downstream did not erase uncertainty upstream.

## B. Early computational approach

### Representation stack

The first substantial work built a layered exact representation rather than a
single black-box checker:

1. **flipper `SB_6`** represented mapping classes of the six-punctured sphere
   by exact triangulation/lamination data.
2. A dependency-free **faithful Artin action** represented raw braid words as
   automorphisms of a free group.
3. An exact **integral homology action** supplied the central bit lost by the
   sphere quotient: the hyperelliptic involution acts as \(-I\).
4. The paired sphere and homology data gave the closed genus-two equality
   model used for factor checks and search.
5. A representation-independent certificate kernel replayed named relations
   and elementary moves and rejected malformed positions, states, or
   relations.

[`docs/REPRESENTATION_COMPARISON.md`](../docs/REPRESENTATION_COMPARISON.md)
records what each layer proves and, crucially, what its kernel forgets.  Raw
\(B_6\) inequality is not sphere inequality; sphere equality alone is not
genus-two equality; and homology alone cannot see separating twists.

### Certificates and bounded search

By 2026-08-21, all 24 transitions in Huang's Section 5 replayed.  Complete
certificates gave a five-operation Baykur--Korkmaz-to-Hamada path and a
four-operation Xiao-to-Hamada path, conditional only on the declared curve
encodings.  A deterministic bidirectional breadth-first search then found:

- no Xiao-to-Hamada path of declared cost at most three;
- exactly twelve geodesics of cost four; and
- an alternative shortest path not identical to the entered proof.

The frontier-closure artifact recorded the full finite move set, every layer,
state and edge counts, and absence of truncation.  This was a legitimate exact
metric theorem **conditional on the endpoints**, but it did not independently
discharge the figure encodings.

This early search work was valuable for three reasons: it tested the engine,
found an alternative proof, and forced exact certificate semantics.  It would
have been dangerous to mistake it for the main mathematics because the
geometric inputs were still assumed and because a shortest path explains very
little about why an equivalence exists.

### The boundary-lift detour

The next pilot reconstructed the Baykur--Korkmaz type-\((6,2)\) factorization
from textual source words and compared it with Matsumoto's factorization.
Initially, a closed depth-six frontier in raw \(B_6\) gave only a lower bound
of seven.  The factorwise discrepancy was then identified as a noncentral
point-pushing cocycle in the capping kernel.  That looked geometrically
interesting.

The interpretation did not survive the correct equivalence relation.  Once
the four-factor half monodromy \(H\) was isolated, a factor-position full twist
gave a twelve-move pure-Hurwitz equivalence in raw \(B_6\).  The earlier
boundary discrepancy was presentation-level data, not an inequivalence.  This
episode foreshadowed both later projects: inspect the kernel, but also test
whether the allowed local moves already absorb it.

## C. Compression breakthrough: the 77 moves became one idea

The decisive change occurred on 2026-08-21 while testing whether the block
observation simplified other published calculations.  The initial block
identity handled rotations of a factorization by its total product.  When the
deferred type-\((22,4)\) pair was written from the Baykur--Korkmaz source, a
larger pattern appeared.

Set

\[
P=e x_1x_2x_3d,\qquad Q=x_4,
\qquad R=B_0B_1B_2cB_0B_1B_2,
\]

and

\[
x=t_c,\qquad E=(t_{c_1}t_{c_2})^6.
\]

The source gives \(\operatorname{prod}(E)=x\), and the four long words become

\[
W_1=PxQ,\qquad W_2=Rx,
\qquad W_3=PEQ,\qquad W_4=RE.
\]

Thus

\[
W_4W_1=REP xQ,
\qquad
W_2W_3=RxPEQ.
\]

The universal lemma

\[
\operatorname{prod}(U)=\operatorname{prod}(V)
\quad\Longrightarrow\quad
UPV\sim_HVPU
\]

shuttles \(E\) and \(x\) around the middle block \(P\).  It expands to 77
elementary moves, but the conceptual proof is the one-line transport

\[
REP xQ\sim RxPEQ.
\]

This was the major representation change.  Before it, the object was a
26-factor path in a huge move graph.  After it, the object was a five-symbol
block word with one equal-product relation.  The 77-move certificate remained
valuable as a replayable specialization; it ceased to be the proof one would
show a mathematician.

The source audit mattered just as much as the algebra: Baykur--Korkmaz state
the same curve \(c\) in all four words and the two-chain equality
\((t_{c_1}t_{c_2})^6=t_c\) textually.  This particular result therefore
bypassed Huang's unresolved figure gate.

## D. From one relation to a complete classification

### An early overreach

The first family report tried to organize words by a fixed \((a,b,r)\) chart.
It produced real three- and four-summand certificates, but it was not a
complete coordinate system for arbitrary \(W\)-words.  Its constructor also
contained an impossible precondition and a bounded-audit comprehension bug.
The session briefly described the family as classified before these defects
were exposed by checking the literal objective against the implementation.

This is an important near miss: a parametrization that works on the intended
examples is not automatically a complete invariant of the ambient monoid.

### Count vectors and the correct invariant

Once every central-product \(W_i\)-block could be exchanged with every other,
ordering disappeared.  A literal word was reduced to a count vector

\[
a=(a_1,a_2,a_3,a_4)\in\mathbb N^4.
\]

The additive invariant map was

\[
M=
\begin{pmatrix}
1&1&1&1\\
4&6&16&18\\
3&2&2&1
\end{pmatrix},
\qquad
Ma=(k,n,s)^T,
\]

where \(k\) is block count/boundary exponent and \((n,s)\) counts
nonseparating and separating twists.  Exact integer arithmetic gives

\[
\ker_{\mathbb Z}M
=\mathbb Z(1,-1,-1,1).
\]

That primitive direction is exactly the count change induced by

\[
W_1W_4\sim_HW_2W_3.
\]

This was the second major creative step.  The local relation supplied
sufficiency only after someone asked whether it generated the entire integer
kernel.  Once the answer was yes, the remaining induction was routine.

### Deterministic normal form

After sorting blocks, repeatedly replace one \(W_2W_3\) pair by
\(W_1W_4\) until either the \(W_2\)- or \(W_3\)-count is zero.  The primitive
kernel calculation proves uniqueness.  Every sort and substitution expands
to elementary Hurwitz moves, so normalization produces a certificate rather
than merely a canonical label.

This yielded the exact restricted classification

\[
F\sim_HG
\quad\Longleftrightarrow\quad
(k,n,s)(F)=(k,n,s)(G)
\]

for literal products of the four source-locked blocks.  It does not classify
arbitrary genus-two factorizations or independently conjugated blocks.

The 87,381-word audit through length eight was deliberately used as
falsification evidence.  The theorem is the block exchange, primitive kernel,
and normal-form proof.  Lean formalized the integer-kernel statement only
after that statement had stabilized.

## E. From algebra to embedded geometry

The first geometric consequence was conservative.  For

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r},
\qquad0\le r\le m,
\]

all words are pure-Hurwitz equivalent in \(\Gamma_2^1\), hence describe one
section-preserving genus-two Lefschetz fibration.  Their displayed block
boundaries give \(2m\) indecomposable summands with different type profiles.

Several logically distinct bridges had to be separated:

1. a word relation in \(\Gamma_2^1\);
2. pure-Hurwitz equivalence;
3. isomorphism of a fibration with its distinguished section;
4. equivalence of a **chosen** fiber-sum presentation;
5. equivalence of an embedded neck or complete cut system; and
6. equivalence under an arbitrary diffeomorphism that need preserve none of
   the fibration data.

The project initially had only items 1--3 and a list of summand profiles.  The
ambient theorem became rigorous only after cutting along the full neck system.
For a complementary component \(P_v\) with \(d_v\) boundary components,

\[
e(P_v)-2d_v
\]

is intrinsic to the embedded pair and equals the Euler characteristic of the
formally capped summand.  Therefore

\[
\mathcal E(\mathcal Y_{m,r})
=\{3^{m-r},4^r,14^r,15^{m-r}\}
\]

is preserved by an arbitrary ambient diffeomorphism and recovers \(r\).
This changed “different displayed profiles” into “different ambient orbits of
complete embedded cut systems.”  It still proves a lower bound, not an
exhaustive classification of all decompositions.

## F. The individual-neck theorem and its correction

The next question was whether individual neck occurrences could also be
classified.  Cutting along one neck and formally capping its two sides gives
an unordered pair of \((e,\sigma)\)-data and hence aggregate side types
\((n,s)\).  An arithmetic collision analysis suggested exactly

\[
(m+1)^2-2
\]

ambient orbits among the displayed occurrences.

The first proof draft used an invalid implication:

\[
\text{equal side }(n,s)
\quad\Longrightarrow\quad
\text{sidewise Hurwitz equivalence}.
\]

The hostile audit found the counterexample

\[
W_3^3:(k,n,s)=(3,48,6),
\qquad
W_2^2W_4^2:(k,n,s)=(4,48,6).
\]

The same capped type does not determine the boundary exponent.  The theorem
survived only because every collision occurring in the displayed family also
has equal full \((k,n,s)\)-data on each side.  The proof was repaired by an
explicit four-region collision calculation and a Relative Sidewise Hurwitz
Lemma whose moves stay away from the chosen splitting circle.

This correction is a model lesson about invariant sufficiency: an invariant
can be complete on one restricted family but incomplete on the larger space
silently invoked by a proof.

## G. Literature interaction, in the order it actually occurred

The project was not literature-first enough.

- Huang was read at the beginning because his theorem defined the initial
  task.
- Korkmaz and Baykur--Korkmaz were read when the source words and suppressed
  factors became necessary.
- Sakallı--Van Horn-Morris was read during the neighboring-factorization pilot;
  this showed that several rotation identities were classical Hurwitz-number
  calibrations rather than new mathematics.
- Auroux's central-factor transport lemma was read only after the block
  mechanism had been rediscovered.  Reading it earlier would have demoted
  several search problems sooner and focused attention on the genuinely new
  question: whether a local transport generates a complete restricted monoid.
- Baykur--Hayano was used only during the geometric upgrade.  Reading the
  marked-factorization correspondence earlier would have forced the
  pure-Hurwitz/global-conjugation/section distinctions before geometric claims
  were drafted.
- Baykur and Park were read after the family theorem.  Park already listed the
  same two numerical \((22,4)\) split profiles.  This did not contain the
  simultaneous realization or ambient theorem, but it changed the
  interpretation and prevented numerical geography from being sold as the
  contribution.

The ordering also caused two practical inefficiencies: outreach packaging was
started while the broader theorem was still moving, and novelty checks were
repeated before the correct theorem statement was stable.  Literature would
not have produced the integer-kernel classification automatically, but earlier
reading would have separated folklore transport from the high-value
classification and embedded-complement steps much sooner.

## What was creative and what became routine

The genuinely creative moves were:

1. choosing the common blocks \(P,Q,R,x,E\);
2. asking whether the local relation spans the full integer kernel; and
3. finding an invariant of the complement that survives forgetting the
   fibration.

After those choices, certificate expansion, normalization, short-word
enumeration, and Lean verification were important engineering but largely
routine.  The project succeeded when computation stopped being the object of
study and became support for a much smaller mathematical structure.

