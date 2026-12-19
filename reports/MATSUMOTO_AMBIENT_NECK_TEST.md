# Ambient-neck gate for the Matsumoto self-sum

## Verdict of this phase

No candidate from the natural Torelli tests produces two ambiently distinct
prime \((6,2)+(6,2)\) necks in one fixed fibration.

The two branches fail for different reasons:

\[
\begin{array}{c|c|c}
\text{candidate}&\text{same-fibration gate}&\text{native-neck consequence}\\
\hline
d=(t_4t_3)^6&FF^d\not\sim_{H,\mathrm{conj}}FF&\text{gate not reached}\\
k=[r,t_1]&\text{identical after forgetting }p&
\text{same unsectioned neck}
\end{array}
\]

The second line is not merely a failure to distinguish the neck. It follows
from a general collar-isotopy argument.

## 1. Point-push gluing collapse

Let \((Y_1,F_1)\) and \((Y_2,F_2)\) be the complements of regular fiber
neighborhoods in two Lefschetz fibrations. Fix the normal-circle/framing
part of a fiber-sum gluing, and let its fiber part be represented by

\[
\phi\in\Gamma_{g,1}=\operatorname{Mod}(\Sigma_g,p).
\]

Suppose \(\tau\) lies in the Birman kernel

\[
\operatorname{Push}\pi_1(\Sigma_g,p)
=\ker(\Gamma_{g,1}\longrightarrow\Gamma_g).
\]

Then the unmarked diffeomorphisms represented by \(\phi\) and \(\phi\tau\)
are isotopic. Choose an isotopy \(h_t\) between their fiber parts. On a
collar \(\Sigma_g\times S^1\times[0,1]\) of one boundary, use \(h_t\) in
the fiber coordinate and the identity in the other coordinates. Isotopy
extension gives a diffeomorphism between the two glued four-manifolds which
is the identity away from the collar and carries

\[
\Sigma_g\times S^1\times\{0\}
\]

to the corresponding gluing seam.

Therefore:

> **Point-push neck lemma.** Under fixed normal framing, two sectioned
> fiber-sum gluings whose pointed fiber maps differ by a Birman point push
> have ambiently equivalent native necks after the section is forgotten.
> The equivalence can be chosen fiber-preserving and collar-supported.

This is stronger than the arbitrary-ambient-diffeomorphism equivalence
required by the project.

## 2. What can still change

The isotopy above need not keep the marked point \(p\) fixed. Its trace
changes how the two chosen summand sections are joined through the collar.
Thus the pointed gluing class can change even though the unsectioned gluing
and embedded seam do not.

Lee--Serván's construction makes exactly this distinction explicit. Their
factorizations

\[
F\,F^{P_\gamma^n}
\]

describe sections obtained by point-push modification inside one untwisted
self-sum. Depending on the monodromy subgroup, these sections may or may not
be isomorphic as sectioned fibrations. In either case the construction does
not supply a new unsectioned native neck.

For the repository candidate

\[
k=[1234554321,t_1],
\]

the exact closed-surface checker identifies the pushing loop as

\[
\gamma_k=x_2x_1^{-1}.
\]

Consequently the point-push neck lemma applies directly. Whether
\(k\in\mathcal A_F\) remains a legitimate question about the chosen
section, but it is no longer a gate for ambient neck nonuniqueness.

## 3. The separating-twist branch

The separating twist

\[
d=(t_4t_3)^6
\]

survives after forgetting the marked point and represents a rigorously
nontrivial relative gluing class. The factorwise centralizer invariant first
proves

\[
F^d\not\sim_HF,
\qquad
FF^d\not\sim_HFF
\]

by pure Hurwitz moves, even when moves are allowed across the displayed
splitting boundary. The intrinsic generated-subgroup centralizer calculation
strengthens this to

\[
FF^d\not\sim_{H,\mathrm{conj}}FF,
\]

so the twisted and untwisted words describe nonisomorphic genus-two
Lefschetz fibrations. Thus the project has no identification placing the two
native presentations inside one fixed sectioned fibration, and an
ambient-neck comparison for \(d\) is not undertaken.

The calculation does not rule out a diffeomorphism between the underlying
four-manifolds after the fibrations are forgotten. That weaker possibility
would not by itself identify two necks in one fixed fibration.

## 4. Why no complement invariant was computed

The requested order of attack was to compute complement groups, peripheral
maps, and finer relative invariants only after a same-fibration candidate
appeared. No such candidate survives:

* \(d\) changes the unmarked gluing but fails the full
  Hurwitz-plus-global-conjugation gate;
* every point push, including \(k\), is absorbed by an isotopy of the
  unmarked gluing and preserves the native seam up to a collar-supported
  diffeomorphism.

Computing gauge-theoretic or complement invariants at this stage would not
address a pair of necks known to lie in the same fixed fibration.

## 5. Scope

The point-push neck lemma is a rigidity statement for the Birman-kernel
part of the pointed gluing parameter. It is **not** a classification of all
prime \((6,2)+(6,2)\) decompositions of the Matsumoto self-sum, and the
negative result for the single separating twist \(d\) is not a full
double-coset rigidity theorem.

Accordingly this phase supports the final verdict **structural Torelli
reduction only**.
