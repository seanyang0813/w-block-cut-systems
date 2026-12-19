# Chronology of the Matsumoto gluing and Torelli project

## Evidence basis

This chronology uses the final Matsumoto reports, the versioned audit and
tests, and the timestamped session milestones listed in
[`EVIDENCE_INDEX.md`](EVIDENCE_INDEX.md).  The dated root research log ended
just before most of this branch, so the session record is essential for the
actual order of discovery.

## A. Why Matsumoto was selected

The \(W\)-family had produced inequivalent complete cut systems by assigning
different Euler characteristics to their capped pieces.  That mechanism was
powerful but conceptually easy: the summand profiles themselves were already
different.

A geography audit of decomposable genus-two fibrations with symplectic
Kodaira dimension one showed that the smallest unresolved profile was

\[
(12,4)=(6,2)+(6,2).
\]

Both sides are Matsumoto blocks.  Equal summand profiles erase the
cut-and-cap Euler obstruction, so any nonuniqueness would have to live in the
fibration structure, gluing class, or embedded seam rather than in visibly
different complement pieces.  This made the Matsumoto self-sum the cleanest
test of the main weakness left by the first project.

The choice was literature-directed rather than merely adjacent.  The mixed
\((6,2)+(20,0)\) candidate had already collapsed under Auroux's
central-factor lemma, while published twisted Matsumoto sums showed that
gluing maps could affect fundamental groups and rim-torus data.  The latter
made gluing sensitivity plausible without already answering the fixed-total
embedded-neck question.

## B. The gluing problem became a double-coset problem

Let

\[
F=(B_0B_1B_2c)^2
\]

be the one-section Matsumoto factorization and define its factorization
stabilizer

\[
\mathcal A_F
=\{\phi\in\Gamma_{2,1}:F^\phi\sim_HF\}.
\]

For a labeled, section-preserving, fibration-preserving self-sum, changing the
marking on the left or right summand changes the gluing map by left or right
multiplication by \(\mathcal A_F\).  The native gluing classification is
therefore

\[
\mathcal A_F\backslash\Gamma_{2,1}/\mathcal A_F.
\]

This abstraction was not the starting point.  It emerged after the earlier
\(W\)-project had separated word equivalence, summand automorphisms, gluing,
and ambient necks.  Once introduced, it turned “try conjugating one block”
into a concrete stabilizer-and-orbit problem and made clear that a visible
monodromy subgroup was only a lower bound for the actual stabilizer.

## C. The quotient-and-obstruction ladder

The investigation proceeded through

\[
\Gamma_{2,1}
\xrightarrow{\text{forget }p}
\Gamma_2
\xrightarrow{\rho}
\operatorname{Sp}(4,\mathbb Z).
\]

### Integral homology

The exact symplectic calculation proved

\[
\rho(\mathcal A_F)
=\operatorname{Stab}_{\operatorname{Sp}(4,\mathbb Z)}
\{(x,y,x,y):x,y\in\mathbb Z\}.
\]

Every element of this symplectic stabilizer was realized by a genuine Hurwitz
self-equivalence.  Consequently, any gluing with the same free first-homology
rank as the untwisted sum could be reduced to a Torelli representative.

This was a reduction, not a solution.  Homology forgets separating twists and
all point-pushing data.

### Closed versus pointed mapping classes

Forgetting the section point has Birman kernel

\[
\operatorname{Push}\pi_1(\Sigma_2,p).
\]

These elements may change the section while becoming trivial as unmarked
mapping classes.  The kernel of the symplectic representation on the closed
group is the Torelli group, containing separating twists that remain
geometrically nontrivial after the point is forgotten.

After choosing the genus-two splitting, the pointed Torelli group has the
semidirect form

\[
\mathcal I_{2,1}
\cong\pi_1(\Sigma_2)\rtimes\mathcal I_2.
\]

Thus the residual problem had two canonical directions: point pushes and
closed separating twists.  The correct residual quotient was

\[
(H\backslash\mathcal I_{2,1}/H)/P,
\qquad
H=\mathcal A_F\cap\mathcal I_{2,1},
\quad P=\rho(\mathcal A_F),
\]

not merely a double quotient by the closed Torelli group.

## D. The model disagreement

The most important engineering interruption occurred after a separating
candidate had survived bounded search.  The closed genus-two model killed a
word that an exact once-pointed flipper model distinguished.  Both seemed, at
first, to satisfy the same advertised presentation relations.

Continuing search at that moment would have been unsafe: any stabilizer or
nonmembership claim would have depended on an unexamined map between the raw
braid, pointed, and closed categories.

The initial geometric suspicion was that the canned punctured model placed the
puncture at a Weierstrass point, whereas the chosen section point comes from a
cap center over an unbranched point.  Direct calibration then isolated the
precise algebraic issue.  For

\[
q_p:B_6\longrightarrow\Gamma_{2,1}
\]

with \(z=(12345)^6\) and \(r=1234554321\), the pointed model satisfies

\[
q_p(z)=1,\qquad q_p(r^2)=1,
\qquad q_p([r,\sigma_1])\ne1.
\]

The commutator and the closed three-chain relator die only after forgetting
the marked point.  The pointed group is therefore genuinely intermediate
between raw \(B_6\) and the closed genus-two quotient.  The apparent
contradiction came from assuming a closed relation already vanished
pointedly.

The fix was not merely verbal.  The section point was represented explicitly,
all stabilizer certificates were replayed in the corrected pointed model, and
an independent outer-automorphism model built from the branched-cover surface
group was added.  The two pointed models agreed.  Earlier raw and closed
computations that had not used the false relation survived; pointed
interpretations were rerun.

This episode shows why independent models are valuable even when they
disagree.  Agreement increases confidence; disagreement can reveal that the
objects were living in different categories.

## E. Separating-curve orbit refinement and its logical limit

The finite permutation normalizer has two orbits on genus-two separating
curves, of sizes four and six.  The known Matsumoto separating factor

\[
c=(21)^6
\]

and the middle two-chain twist

\[
d=(43)^6
\]

lie in different orbits.  This drastically reduced the separating-twist
search: one representative from the second orbit became the natural test of
whether the visible stabilizer already controlled the full Torelli layer.

But the orbit statement had a strict logical limit.  It proved that no known
stabilizer element sends the curve of \(c\) to the curve of \(d\).  In
particular, a statement such as

\[
d\notin\mathcal A_F\cdot c
\]

does **not** imply that the Dehn twist \(t_d\) is outside
\(\mathcal A_F\).  Orbit membership of curves and membership of a mapping
class in a stabilizer are different questions.  The session explicitly
paused at this boundary instead of promoting the two-orbit calculation.

## F. Bounded search was replaced by a move-local invariant

Exact searches through factor-word length eight and Hurwitz depth eight did
not find the required equivalence for \(d\), but those were only bounded
negatives.  Nilpotent quotient tests were also too weak: some placed \(d\)
inside the projected monodromy subgroup.

The decisive theorem came from a new representation of the factorization,
not deeper search.  Put

\[
J=B_0B_1B_2c
\]

after forgetting the section point.  Exact closed mapping-class computation
shows \(J^2=1\) and every factor of \(F\) lies in \(C(J)\).

The property

\[
\text{every factor lies in }C(J)
\]

is preserved by one forward or inverse Hurwitz move.  If \(a,b\in C(J)\),
then \(aba^{-1}\), \(a\), \(b\), and \(b^{-1}ab\) remain in \(C(J)\).

For \(F^d\), the exact factorwise pattern is

\[
(\mathrm{true},\mathrm{false},\mathrm{false},\mathrm{false})^2.
\]

Therefore

\[
d\notin\mathcal A_F,
\qquad F^d\not\sim_HF,
\qquad FF^d\not\sim_HFF.
\]

This is the clearest reusable lesson from the branch: an invariant checked on
one local move replaced an open-ended global graph search with a short proof.

## G. Recognizing point pushes through \(\pi_1\)

The other canonical residual element was

\[
k=[r,t_1].
\]

Its mapping-class word was opaque.  In the independent surface-group model,
its action on every generator had the form

\[
x\longmapsto vxv^{-1}
\]

with

\[
v=x_2x_1^{-1}.
\]

This identified \(k\) geometrically as the point push along that loop.  The
same method proved the exact identities

\[
[J,f_i]=\operatorname{Push}(v_i^{-1})
\]

for the four Matsumoto vanishing loops.  Equality was checked in the closed
surface group by a symmetrized Dehn algorithm, not just after abelianization.

Several quotient computations then had sharply limited meanings:

- the vanishing-cycle quotient showed that the pushing loop of \(k\) was not
  in the normal closure generated by the four certified pushes;
- a complete 216-state class-two Magnus outer quotient modulo three proved
  \(k\notin M=\langle B_0,B_1,B_2,c\rangle\);
- neither statement proved \(k\notin\mathcal A_F\), because
  \(M\subsetneq\mathcal A_F\) was not excluded.

Recognizing an inner automorphism did more than refine subgroup membership.  A
point push becomes isotopic to the identity after the section point is
forgotten.  Extending that isotopy across a fiber-boundary collar gives a
fiber-preserving diffeomorphism carrying the native seam to itself.  Thus the
residual class could change section-splicing data but not the unsectioned
ambient neck.

## H. Why the branch stopped

The two canonical residual directions failed for opposite structural reasons:

- \(d\) was nontrivial enough to change the unmarked gluing, but the exact
  centralizer invariant showed that it failed the same-fibration gate.
- \(k\) remained a legitimate pointed stabilizer question, but it vanished
  under the forgetful map relevant to the unsectioned ambient neck.

At that point a search over arbitrary Torelli words had lost its motivation.
One could still ask whether \(k\in\mathcal A_F\), but either answer would concern
section data, not the requested ambient seam.  The final verdict was therefore
**structural Torelli reduction only**: neither a positive same-profile
ambient-nonuniqueness theorem nor a full rigidity theorem.

This is a reusable stopping criterion.  Stop when the natural generators of
the residual kernel have been interpreted and each is shown either to fail an
upstream existence gate or to disappear under the downstream forgetful map.
More search is then activity without leverage unless a new invariant or a new
geometric target is supplied.

## Literature timing

The source papers by Korkmaz and Baykur--Korkmaz were read early enough to
lock the factorization and section lift.  Auroux supplied the stabilizer/gluing
mechanism, and Hamada warned that alternative section lifts were separate
data.

The structural papers on the Birman sequence, Birman--Hilden theory, and the
genus-two Torelli group were read only after the pointed-model disagreement.
Reading them before implementing the pointed model would likely have prevented
the mistaken relation and made the two residual kernel directions explicit
earlier.

Lee--Serván was read late in the \(k\)-branch.  Their point-push treatment of
sections made clear that point-push conjugations can live inside one untwisted
self-sum.  Had that geometric interpretation been applied immediately after
\(k\) was recognized, the costly class-three quotient attempt and some
subgroup-normalizer work could have been skipped.  Those computations still
produced the useful theorem \(k\notin M\), but they were no longer necessary
for the ambient-neck objective.

## I. Closed-normalizer completion

A later source-driven calculation strengthened the stopping criterion.  The
half monodromy \(J\) is the elliptic deck involution for a double cover of a
twice-marked torus.  Kapari's centralizer generators and Ghaswala's
liftable-group presentation reduce the quotient-torus kernel to three normal
generators.  Exact five-chain identities place all three in the Matsumoto
monodromy subgroup \(H\), proving

\[
H=\ker\lambda,\qquad
N_{\Gamma_2}(H)=C_{\Gamma_2}(J),\qquad
N_{\Gamma_2}(H)\cap\mathcal I_2=H\cap\mathcal I_2.
\]

The center step required correcting an initially overstrong identification:
\(H/\langle J\rangle\) is the index-four liftable subgroup of the full torus
Birman kernel, not the whole kernel.  Its center is nevertheless trivial
because it is finite index in \(C_2*C_2*C_2\).  Thus the requested closed
normalizer candidate list is exactly empty.  This completion does not change
the earlier geometric outcome; it proves that no untested Torelli normalizer
direction was left behind.

## J. Intrinsic global-conjugation completion

The earlier obstruction for \(d\) fixed the elliptic involution \(J\), so by
itself it excluded pure Hurwitz equivalence but not a simultaneous change of
fiber marking.  The final step replaced that factorwise property by the
subgroup generated by all factors, which Hurwitz moves preserve intrinsically.
The quotient-torus calculation gives

\[
C_{\Gamma_2}(H)=\langle J,D\rangle\cong C_2^2.
\]

For \(\phi\in\mathcal I_2\setminus H\), the normalizer theorem says that
\(\phi\) does not centralize \(J\). Torelli homology prevents
\(\phi J\phi^{-1}\) from becoming any of \(1,D,JD\), so

\[
C_{\Gamma_2}(\langle H,\phi H\phi^{-1}\rangle)=\langle D\rangle.
\]

Centralizer order is invariant under conjugacy of generated subgroups. This
proves the exact untwisted-orbit classification

\[
FF^\phi\sim_{H,\mathrm{conj}}FF
\iff \phi\in H\cap\mathcal I_2.
\]

The result closes arbitrary global conjugation for \(d\) and all other closed
Torelli conjugators at once. It still does not compare the underlying smooth
four-manifolds or produce two necks in one fixed fibration.
