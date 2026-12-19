# Additional-section classes invisible to every factor's integral homology

Date: 2026-10-20. Ordinary source-dependent proofs (`exact_external`),
with independent actual-groupoid and integral-module checks. Specialist
review remains outstanding. No novelty claim or complete Lean theorem.
The separately delivered publication snapshot is unchanged.

## 1. Two displayed families, one fixed sectioned fibration

Let Q1,Q2 be the actual framed second-boundary pushes along the exact
based loops a1,a2 from the
[calibrated groupoid construction](MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md#2-an-actual-framed-push-not-a-guessed-homology-matrix).
Set

$$P=Q_1,\qquad R=[Q_1,Q_2],\qquad
Z_n=FF^{P^n},\quad Y_n=FF^{R^n},\qquad n\in\mathbb Z.$$

Here F=(B0,B1,B2,c)^2 is the source-locked Matsumoto factorization in
the two-boundary group. The based pushing loop of R is [a1,a2]; its
capping is identity and its ordinary integral homology action on the
rank-five boundary fiber is **exactly identity**.

> **Theorem.** The following invariant completely classifies the union
> of these two displayed families under Hurwitz moves and arbitrary
> two-boundary global conjugation, including boundary permutations:
>
> $$I(Z_0)=I(Y_0)=(0,0),\qquad
> I(Z_n)=(3,|n|),\quad I(Y_n)=(2,|n|)\quad(n\ne0).$$
>
> In particular, Y_m is equivalent to Y_n exactly when |m|=|n|, and
> no nonzero Y_m is equivalent to any nonzero Z_n. Positive equivalences
> preserve both individual section labels.

Every Y_n has the **same ordered factor-by-factor integral homology
matrices as FF**, even before capping. This is stronger than equality
of the generated homology group or of capped homological monodromy.
Nevertheless the displayed sectioned fibrations are pairwise inequivalent
for n>=0.
This concerns H1 of the fiber; no equality of the additional sections'
classes in H2(X) is asserted.

All Z_n and Y_n cap literally to F1 F1 and have product
t_delta+^2 t_delta-^2 and type (12,4). Hence they give additional sections
of square -2 on one fixed oriented sectioned Matsumoto self-sum.
The new family is not a relabeling of the previous family, but the
underlying one-section/unsectioned fibration is unchanged. This is a
classification of the displayed union, not of all section choices or
arbitrary ambient four-manifold embeddings. Base and fiber orientations
are preserved throughout.

## 2. An actual commutator, with framing and capping checked

The model retains a based automorphism and the connecting-arc image,
so it does not lose the second boundary framing. The four multiplications
Q1,Q2,Q1^-1,Q2^-1 are replayed with complete forward, inverse and arc
states. Exact substitution recovers [a1,a2], literal cap identity and
identity integral linear action. Geometric realization is the retained
bounded DNB input and its elementary two-boundary framing-correction
argument, not a claim that an arbitrary unipotent matrix is realizable.

Write N=F5/gamma3(F5) and

$$\mathcal U=\ker(\operatorname{Out}(N)\to GL_5(\mathbb Z))
\cong\operatorname{Hom}(\mathbb Z^5,\Lambda^2\mathbb Z^5)
/\{v\wedge-\}\cong\mathbb Z^{45}.$$

This is the intrinsic integral outer-IA lattice from the
[integral kernel proof](MATSUMOTO_SECTION_PUSH_POWER_CLASSIFICATION.md#2-the-integral-lattice-that-retains-the-power-of-two).
It embeds primitively in rational logarithmic coordinates. The entire
automorphism extension is not assumed to split integrally.

The source image is (H,0), H=<A0,A1,A2>, while R has image (I,S), with
S an explicit nonzero integral element of U. Thus R^n=(I,nS) in this
quotient for every integer n. Since R acts trivially on integral H1,
each conjugated source factor has the same integral matrix as before;
this proves the all-parameter homology assertion without sampling powers.
Separating twists being invisible in H1 does not invalidate the negative
result: it is detected in this natural nonabelian quotient of the actual
fiber group, not in homology alone.

## 3. The complete two-dimensional augmentation module

Let rho(h)S=(Lambda^2 h)S h^-1, reduced modulo inner wedge maps, and set

$$D_R=\operatorname{span}_{\mathbb Z}\{S-\rho(h)S:h\in H\}.$$

Put u=S-rho(A1)S and v=S-rho(A2)S. Exact substitution gives
S-rho(A0)S=0 and an actual integral basis

$$D_R=\mathbb Z u\oplus\mathbb Z v. \tag{1}$$

Here are the source actions on that basis, with columns the images:

$$\rho(A_0)=\begin{pmatrix}-1&-2\\2&3\end{pmatrix},\quad
\rho(A_1)=\begin{pmatrix}1&-2\\0&1\end{pmatrix},\quad
\rho(A_2)=\begin{pmatrix}1&0\\2&1\end{pmatrix}. \tag{2}$$

All have determinant one, so the integral span is invariant under
generators and inverses. The cocycle identity D_hk=D_h+rho(h)D_k then
puts every source difference in this span; conversely u,v are seed
differences, proving equality in (1), not just containment. The
two-column minor at flattened coordinates 0,2 has determinant -2,
which proves independence over Q. This is **not** a saturation claim
for its embedding in U. Moreover u has coefficient 1 at wedge row
(1,2), input a3, so cont(D_R)=1.

Let K^Y_n be the generated monodromy image in Out(N). Original source
elements are (h,0); conjugated source elements range over
(h,n(S-rho(h)S)). Multiplying by (h^-1,0) produces every translation
seed. Thus, with both containments exactly as in the earlier kernel lemma,

$$K^Y_n=nD_R\rtimes H,\qquad
K^Y_n\cap\mathcal U=nD_R. \tag{3}$$

Therefore, for n nonzero, its intrinsic rank/content pair is (2,|n|).
For n=0 it is (0,0). Rank and coordinate content are preserved by any
ambient conjugation, since the action on U is integral unimodular.

The sufficiency |m|=|n| is the actual mapping-class sign symmetry:
global conjugation by R^-n followed by central-product block exchange.
It retains the two labels. It is an ordinary all-parameter argument,
not a claim that a new Hurwitz log was emitted for every exponent.

**General IA-conjugation criterion.** The calculation does not require
this particular S. If a central-product tuple has source class-two image
(H,0), an actual conjugator has image (I,S), and D_H(S) is nonzero in
the intrinsic integral outer-IA lattice, the entire two-block kernel is
nD_H(S). Its content is c|n|, where the fixed c=cont(D_H(S)) is positive.
Thus absolute exponent is necessary, and central-product sign symmetry
makes it sufficient. Only the additional geometric cap-identity input
turns this into section data on one fixed fibration. This is a general
algebraic criterion, not an assertion that every source admits such an
actual conjugator.

## 4. Why this is not merely another parametrization of the old family

For P, let T be its outer central coordinate and write
p=T-rho(A1)T, q=T-rho(A2)T, w=rho(A0)p. The complete integral
augmentation module has basis (p,q,w), with source actions

$$\begin{pmatrix}0&-1&-1\\0&1&0\\1&1&2\end{pmatrix},\quad
\begin{pmatrix}1&-2&-4\\0&1&0\\0&0&1\end{pmatrix},\quad
\begin{pmatrix}1&0&0\\2&1&-2\\0&0&1\end{pmatrix}. \tag{4}$$

The basis vectors have explicit seed/orbit origins, the three-column
minor at flattened coordinates 0,2,5 has determinant -12, and all
source seed coordinates and generator/inverse actions are integral.
The same lower- and upper-containment argument proves this is the
whole integral module. Consequently K^Z_n intersect U has rank three
for every nonzero n. This proves the cross-family inequivalence under
every allowed ambient conjugator, not just in a preferred marking.

An additional exact rank computation gives rank five for the combined
five-vector span, so these two modules have zero rational intersection
in the fixed marking. Neither the rank difference nor this direct-sum
observation classifies mixed words P^a R^b. No such claim is made.

Together (3), the earlier exact content theorem, and sign symmetry give
the complete invariant stated in Section 1 for this displayed union.

## 5. Geometric scope and verification

The [sectioned-monodromy correspondence](https://arxiv.org/abs/1504.03051)
and literal one-boundary capping identify the underlying sectioned
fibration. Transport the additional sections through those identifications.
An isomorphism identifying two resulting section pairs would induce the
generalized Hurwitz equivalence excluded by rank/content. The invariant
is natural under boundary permutations, so forgetting their labels
does not remove the obstruction. There is no conclusion about arbitrary
ambient diffeomorphisms that need not preserve the fibration, nor about
different underlying four-manifolds.

Run `make matsumoto-commutator-section`. The
[audit](../search/matsumoto_commutator_section.json) hashes both prerequisite
audits and contains four actual groupoid multiplication steps, exact
commutator images and pushing loop, the integral outer-IA vector, orbit
basis origins, nonzero minors and every source generator/inverse action.
The [independent checker](../scripts/verify_matsumoto_commutator_section.py)
uses only standard-library rational Gaussian elimination, unlike the
producer's SymPy module computation, and reconstructs the prior independent
tuple-groupoid/Magnus model. Seed containment, origin membership and
integral stability certify the full modules, not just sampled or mod-p ranks.

The geometric identification and all-parameter kernel deductions are
ordinary proofs. The data are groupoid/matrix/module audits, not expanded
Hurwitz certificates or a full Lean formalization. This work does not
classify all sections, arbitrary factorwise lifts or mixed two-parameter
words, and makes no novelty claim. The new feature relative to the
previous result is exact classification of section data with completely
unchanged factorwise integral homological monodromy.

### Completed checks

The **37 new targeted tests** passed in 26.43s, including corrupted
groupoid operations, positions, inverse/arc states, provenance hashes,
basis origins, minors, action matrices, denominators and scope claims.
The full Python suite passed **686 tests in 301.10s**. All explicit
non-search artifact/certificate targets, including the new commutator
target, passed, followed by the complete **3,017-job Lean build**.
Lean does not formalize the new geometric or whole-kernel arguments.
Historical favorable-extension regeneration is reproduction only and
does not restore the withdrawn total-space theorem.

The module ranks are not inferred from the initial mod-three screen:
the exact orbit origins, seed coordinates, integral actions of every
source generator/inverse and nonzero minors supply both containments
and independence. The separately delivered publication manifest/ZIP
and the older nested Git repository's complete dirty status are unchanged.
No public release, correspondence or remote write occurred.
