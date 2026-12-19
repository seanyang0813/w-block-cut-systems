# Publication-hardened Matsumoto extension theorem

> **Superseding correction, 2026-09-06:** the barbell extension's required
> fixed proper transverse disks contradict Budney--Gabai's cocore variation.
> The extension and unstabilized total-space conclusion below are historical,
> not current proved results. The closed monodromy classification is separate.
> See [the independent correctness audit](MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md).

**Verdict: `A. PUBLICATION_HARDENED`.**  The previously vulnerable
"inactive polar collar" step is replaced by a relative cuff-neighborhood
argument.  The resulting map has exact restriction \(t_\delta\) and a
product normal action, so the fiber-sum gluing calculation is valid for every
positive and negative exponent.

This report concerns the geometric extension theorem only.  It imports the
already-proved classification

\[
W_m\sim_{H,\mathrm{conj}}W_n\quad\Longleftrightarrow\quad |m|=|n|
\]

and does not re-run the Mess/normalizer proof.

## 1. The three conclusions

### Theorem A (extension)

Let

\[
Y=(S^2\times T^2)\mathbin{\#}4\overline{\mathbb {CP}}^{2}
\]

with its Matsumoto genus-two regular fibre \(\Sigma\).  In the fixed
five-chain convention let

\[
\delta=\partial N(c_3\cup c_4),\qquad
d=(t_4t_3)^6=t_\delta.
\]

There is an orientation-preserving diffeomorphism of pairs

\[
\Phi:(Y,\Sigma)\longrightarrow(Y,\Sigma)
\]

whose germ along \(\Sigma\) is isotopic through pair germs to

\[
(x,z)\longmapsto(d(x),z),\qquad (x,z)\in\Sigma\times D^2.          \tag{1}
\]

In particular \(\Phi|_\Sigma=d\), with exponent \(+1\).  Consequently

\[
E=\{n\in\mathbb Z:d^n\text{ extends over }(Y,\Sigma)\}=\mathbb Z.
\]

The sign is fixed by orienting the model bar so that the outer arrow in
Niu's central slice is a positive twist.  Reversing that bar gives the
inverse extension.

### Theorem B (fixed total space)

Give \(\nu\Sigma\) its oriented product framing and define

\[
X_n=Y_1^\circ\cup_{g_n}Y_2^\circ,\qquad
g_n(x,e^{i\theta})=(d^n(x),e^{-i\theta}),          \tag{2}
\]

where \(Y_i^\circ=Y_i\setminus\operatorname{int}\nu\Sigma_i\).  Then

\[
\boxed{X_n\cong^+X_0\cong^+E(1,1)\quad\text{for every }n\in\mathbb Z.}
\]

Here \(E(1,1)\) means the relatively minimal elliptic surface over \(T^2\)
with holomorphic Euler characteristic one and no multiple fibres,
equivalently \(E(1)\#_{T^2}(T^2\times T^2)\).  The identification of \(X_0\)
with this manifold is the source-locked branched-cover calculation already
recorded in
[`MATSUMOTO_TOTAL_SPACE_FRONTIER.md`](MATSUMOTO_TOTAL_SPACE_FRONTIER.md),
Section 2.2; it is not re-proved here.

### Theorem C (combined fibration statement)

Let \(F=(B_0B_1B_2c)^2\) and \(W_n=F F^{d^n}\).  Theorem B and the
previous classification together show that the single smooth four-manifold
\(E(1,1)\) supports the explicit family

\[
W_0,W_1,W_2,\ldots
\]

of pairwise nonisomorphic oriented genus-two Lefschetz fibrations.  The
diffeomorphisms in Theorem B are unmarked: they are not asserted to preserve
the displayed fibrations, sections, fiber-sum necks, or gluing coordinates.

## 2. Geometry reconstructed from the sources

Let \(A=[\{*\}\times T^2]\), let
\(B=[S^2\times\{*\}]\), and let \(E_i\) denote the exceptional classes.  In
the ordered basis \((A,B,E_1,E_2,E_3,E_4)\),

\[
A\cdot B=1,\quad E_i^2=-1,\quad
[\Sigma]=2A+B-E_1-E_2-E_3-E_4.                    \tag{3}
\]

Thus \(\Sigma^2=0\), \(K_Y\cdot\Sigma=2\), and \(\Sigma\cdot B=2\).
The standard sphere ruling \(Y\to T^2\) therefore presents \(\Sigma\) as a
two-fold branched cover of \(T^2\), while the Matsumoto map
\(f:Y\to S^2\) has \(\Sigma\) as its genus-two fibre.  Hamada's type-IIA
lift gives four disjoint exceptional sections of \(f\), denoted by the same
\(E_i\).

The source-locked type-IIA word is

\[
t_{B_{0,1}}t_{B_{1,1}}t_{B_{2,1}}t_{C_1}
t_{B_{0,2}}t_{B_{1,2}}t_{B_{2,2}}t_{C_2}
=t_{\delta_1}t_{\delta_2}t_{\delta_3}t_{\delta_4}. \tag{4}
\]

Baykur--Hamada's displayed Hurwitz transport replaces the last \(B_0\) by

\[
B'_{0,2}=t_{C_2}^{-1}t_{B_{2,2}}^{-1}t_{B_{1,2}}^{-1}(B_{0,2})       \tag{5}
\]

and states that \(B_{0,1}\) and \(B'_{0,2}\) are disjoint.  Their mod-two
classes differ by \(\delta_1+\delta_2\).  There are two complementary
two-boundary subsets with that class.  An exact faithful \(B_6\) calculation
shows that (5) is not equal to \(B_{0,1}\) after capping only
\(\delta_3,\delta_4\), but is equal after capping all four boundaries.  It
therefore selects, without reading a curve equality from a figure,

\[
Q=\Sigma_0^4,\qquad
\partial Q=B_{0,1}\sqcup B'_{0,2}\sqcup\delta_1\sqcup\delta_2.       \tag{6}
\]

After all four caps, \(Q\) becomes an annulus between the two closed
\(B_0\)-curves.  Joining the corresponding Lefschetz thimbles through this
annulus gives the transported \(B_0\) matching sphere \(R\).  Its thimble
halves are denoted \(D_1,D_2\).  The annulus contains exactly the cap centers
\(p_1,p_2\), so \(R\) meets precisely the two sections \(E_1,E_2\), once
each.

This notation distinguishes two planar surfaces which were easy to conflate:

- \(Q\) is the four-holed sphere in the type-IIA *punctured fibre*;
- \(P\) below is the pair of pants in the closed regular fibre that becomes
  the active central slice of the barbell.

The target separating curve is the boundary of the two-chain neighborhood,
\(\delta=\partial N(c_3\cup c_4)\).  Exact hyperelliptic quotient
coordinates verify \(i(B_0,\delta)=0\).  The \(B_0\)-curve lies in one
once-punctured-torus component of \(\Sigma\setminus\delta\), and cutting
that torus along \(B_0\) gives

\[
P\cong\Sigma_0^3,\qquad
\partial P=\delta\sqcup B_0^+\sqcup B_0^-.          \tag{7}
\]

## 3. Exact Niu input and hypothesis checklist

The exact local source is Weizhe Niu, *Mapping class groups of 4-manifolds
via barbell diffeomorphisms, Budney--Gabai invariants and handle structures*,
PhD thesis, University of Glasgow, Section 2.1 (2024), especially Definition
2.1, Definition 2.5, and Proposition 2.6.  The locked PDF has SHA-256
`ffcc472b98dc3db36728131cfcc20f482afddbad73127c3d5e4fc8ae1f1fbf54`.

Niu defines the thickened barbell

\[
\mathcal B=(S^2\times D^2)\mathbin{\natural}(S^2\times D^2)
\]

and a boundary-fixing diffeomorphism \(\beta\).  Proposition 2.6 states that
\(\mathcal B\) can be parameterized so that \(\beta\) preserves both the
\(t\)- and \(y\)-levels, every \((t,y)\)-slice is acted on by at most three
disjoint Dehn twists, and those twists become trivial toward the parameter
ends.  At \(t=y=0\), Niu identifies the restriction to the twice-punctured
disk as a point push represented by the three arrows of Figure 2.10.

The signs are independently fixed by Budney--Gabai's description of the
two-dimensional model: the three signs follow the boundary orientations.
With the outer twist chosen positive,

\[
\beta|_{P_0}=t_{a_0}t_{a_+}^{-1}t_{a_-}^{-1}.       \tag{8}
\]

| Item | Required local datum | Matsumoto realization | Verification |
|---|---|---|---|
| N1 | Oriented four-dimensional \((2,2)\)-barbell | Neighborhood of two disjoint square-zero cuffs \(S_+,S_-\) and a framed bar | Equations (9)--(11) below; tubular-neighborhood theorem |
| N2 | Trivial integral cuff framings | Each cuff is a push-off of the resolved sphere \(\widehat R\) | \(\widehat R^2=0\), and a framing of an oriented square-zero sphere is unique since \([S^2,SO(2)]=0\) |
| N3 | A framed embedded bar | Arc \(a\subset P\) from \(B_0^+\) to \(B_0^-\) | Interior embedded in \(P\); normal framing induced from \(P\subset Y\) |
| N4 | Central twice-punctured disk | The pair of pants \(P\) in (7) | Relative zero on both matching hemispheres identifies the central slice |
| N5 | Boundary-relative local map | Niu's path is arranged away from \(\partial\mathcal B\) | Choose a compactly supported representative and extend by identity |
| N6 | Extra components of \(\Sigma\cap\mathcal B\) fixed | Four transverse disk germs, two per cuff | Relative cuff-neighborhood straightening makes open neighborhoods pointwise fixed |
| N7 | Correct mapping class on \(P\) | \(a_0=\delta\), \(a_\pm=B_0^\pm\) | Equation (8), giving exactly (12) below |
| N8 | Trivial framed normal action on \(\Sigma\) | Ordered normal coordinates \((t,y)\) | Niu's form \((t,y,z)\mapsto(t,y,\beta_{t,y}(z))\), followed by normal rescaling |

The required N6 statement is not a quotation from Proposition 2.6.  Its
proof is included in Section 5 and in the standalone lemma report.

## 4. Two integral framing calculations

Choose the matching annulus parametrization so that its crossings with
\(E_1,E_2\) occur at distinct parameters, and take \(\Sigma\) between them.
Then \(D_i\) meets only \(E_i\).  Let \(n\) be the vector normal to \(B_0\)
inside \(\Sigma\), viewed as the boundary normal field for each matching
disk.  A positive Lefschetz thimble has relative framing \(-1\), hence

\[
e(\nu D_i,n)=-1.                                   \tag{9}
\]

Orient the section sphere so that \(D_i\cdot E_i=+1\), and resolve the
intersection.  The completed disk \(\widehat D_i=D_i\natural E_i\) has

\[
\boxed{
e(\nu\widehat D_i,n)=-1-1+2=0
}                                                   \tag{10}
\]

for each \(i=1,2\).  This is the first check and is the one that controls
the *prescribed* equatorial framing.

For the independent closed-surface check, the matching sphere has square
\(-2\), each section has square \(-1\), and both resolutions have positive
local intersection.  Therefore

\[
\boxed{
\widehat R^2=-2-1-1+2+2=0.
}                                                   \tag{11}
\]

Equations (10) and (11) identify the old defect and its correction as full
integers.  Before resolution the defect is \((-1,-1)\), total \(-2\).
Each exceptional section changes one hemisphere by \(+1\), yielding
\((0,0)\), total zero.  No parity, Fox-chain value, or unframed handle
relation is being used as a surrogate.

## 5. Embeddedness, disjointness, and the inactive collars

The two vanishing paths have disjoint interiors, and the transported curves
are disjoint by the cited Baykur--Hamada statement.  Hence the thimbles and
the annular trace form an embedded sphere.  The section crossings are
separated by the choice of reference fibre.  The sections are pairwise
disjoint, so the two resolutions take place in disjoint four-balls.  An
interior connected sum of a disk with a sphere is a disk; consequently no
genus is added.  The boundary \(B_0\), the other matching disk, and the
reference fibre are untouched during each resolution.

The relative-zero fields in (10) extend over the completed hemispheres.
Opposite small push-offs give two disjoint cuffs \(S_+,S_-\).  Each cuff
meets \(\Sigma\) cleanly in one of \(B_0^+,B_0^-\) and transversely at two
additional points.  Choose the bar arc in the interior of \(P\), away from
those four points.  A sufficiently small regular neighborhood then meets
\(\Sigma\) in exactly

\[
P\ \sqcup\ K_+^N\sqcup K_+^S\sqcup K_-^N\sqcup K_-^S,              \tag{12}
\]

where each \(K\) is a small transverse disk.

The four \(K\)'s are the **inactive polar disks**.  They can be moved through
disjoint off-equatorial arcs on the cuffs before fixing the regular
neighborhood.  They are not placed at the singular limiting levels
\(y=\pm1\).  The **active collars** are the three annuli in \(P\) supporting
the boundary twists.

Here is the relative argument that closes the former gap.  Niu's barbell is
obtained by isotopy extension of a based loop of a parameterized
complementary ball which avoids the other ball.  Its time-one map can be
chosen to fix both balls and hence both cuff spheres pointwise.  On a cuff,
the normal derivative is a map

\[
S^2\to GL^+(2,\mathbb R)\simeq S^1,
\]

which is null-homotopic.  Relative tubular-neighborhood straightening makes
the representative literally the identity on a smaller neighborhood of
each cuff.  The twist annuli in \(P\) are moved outside still smaller
boundary collars, so their mapping classes do not change.  Put the four
disks \(K\) inside these straightened neighborhoods.  They are then fixed
pointwise on open four-dimensional neighborhoods.  In particular:

- no inactive disk is merely setwise preserved;
- no inactive disk contributes a boundary twist;
- the section resolutions do not change the collar framing, because (10)
  is computed after the resolutions; and
- compact support away from \(\partial\mathcal B\) makes extension by the
  identity smooth.

This proof is deliberately stronger than the invalid shortcut
"the twists become trivial as \(y\to\pm1\), therefore a fixed open collar
exists."

## 6. Exact restriction and normal action

Orient the bar so that the outer component of (8) is positive.  Under the
adapted implantation,

\[
a_0=\delta,\qquad a_+=B_0^+,\qquad a_-=B_0^-.
\]

Both inner curves are isotopic to \(B_0\) in the closed fibre.  Therefore the
implanted map \(\beta_Y\) satisfies

\[
\boxed{
\beta_Y|_\Sigma=t_\delta t_{B_0}^{-2}.
}                                                   \tag{13}
\]

The exponent of \(t_\delta\) is exactly \(+1\); it is neither a square nor a
conjugate.  Exact sphere-braid coordinates independently verify that the
outer curve is the support of \((t_4t_3)^6\) and is disjoint from \(B_0\).

The local formula

\[
(t,y,z)\longmapsto(t,y,\beta_{t,y}(z))
\]

has identity map on the normal quotient along \(P\).  Its differential has
block form

\[
\begin{pmatrix}I_2&0\\ *&D\beta_{0,0}\end{pmatrix}.
\]

Replacing the tangent family \(\beta_{t,y}\) by
\(\beta_{s t,s y}\) in a smaller tubular neighborhood straightens the germ
to the product of (13) with \(I_{D^2}\).  On the four inactive disks the map
is already the identity on an open neighborhood, and outside the barbell it
is the identity.

The local monodromy \(t_{B_0}\) also has a product-framed ambient extension
\(M_{B_0}\).  Parallel transport gives an isotopy of fibre embeddings;
choose a closing trivialization of the oriented normal two-planes along the
base loop and apply relative isotopy extension.  Thus

\[
M_{B_0}(x,z)=(t_{B_0}(x),z)
\]

near \(\Sigma\).  Since \(B_0\cap\delta=\varnothing\), define

\[
\Phi=M_{B_0}^{2}\circ\beta_Y.
\]

Then

\[
\Phi|_\Sigma=t_{B_0}^2t_\delta t_{B_0}^{-2}=t_\delta=d,             \tag{14}
\]

and (1) holds.  This proves Theorem A.

## 7. The fiber-sum gluing calculation

The map in (2) reverses the oriented normal circle and hence has the correct
boundary orientation for a fiber sum.  Let
\(\widehat\Phi(x,e^{i\theta})=(d(x),e^{i\theta})\) denote the boundary germ
from (1).  Define a map on the two disjoint exteriors by

\[
\Psi_n|_{Y_1^\circ}=\Phi^n,\qquad
\Psi_n|_{Y_2^\circ}=\operatorname{id}.
\]

For every \(n\in\mathbb Z\), including negative \(n\),

\[
g_0\circ\widehat\Phi^{n}(x,e^{i\theta})
=(d^n(x),e^{-i\theta})
=g_n(x,e^{i\theta}).                               \tag{15}
\]

Thus the two piecewise maps agree on the equivalence relation defining the
quotient and descend to an orientation-preserving diffeomorphism
\(\Psi_n:X_n\to X_0\).  Equation (15) proves direct cancellation to the
identity gluing, not only a symmetry \(X_n\cong X_{-n}\).  Importing the
locked \(X_0\cong E(1,1)\) identification proves Theorem B.

## 8. Source locks

| Source | Exact use | Local lock |
|---|---|---|
| Hamada, *Sections of the Matsumoto--Cadavid--Korkmaz Lefschetz fibration*, arXiv:1610.08458 | Type-IIA four-boundary word and four disjoint \((-1)\)-sections | `tmp/current_goal_sources/hamada_2016.eprint`, SHA-256 `b08d817c...35029e9` |
| Baykur--Hamada, *Lefschetz fibrations with arbitrary signature*, arXiv:2010.11916 | Formula (5), published disjointness, and boundary mod-two classes | `tmp/current_goal_sources/baykur_hamada_2024/source.tar`, SHA-256 `5e4ba3f5...eaafcd4` |
| Baykur, *Small symplectic Calabi--Yau surfaces and exotic 4-manifolds via genus-3 pencils*, arXiv:1511.05951 | Capping \(\delta_3,\delta_4\) sends \(B_{j,i}\) to \(B_j\) | `tmp/current_goal_sources/baykur_2022.eprint`, SHA-256 `c2486471...9f017` |
| Niu, Glasgow PhD thesis, Section 2.1, Definitions 2.1/2.5 and Proposition 2.6 | Boundary-relative barbell, central point push, and \((t,y)\)-level normal form | `tmp/matsumoto_extension_sources/niu_2024.pdf`, SHA-256 `ffcc472b...fbf54` |
| Budney--Gabai, *Knotted 3-balls in \(S^4\)*, arXiv:1912.09029, Construction in Section 5 | Based-ball model, cuff framing, and inverse under orientation reversal | `tmp/matsumoto_hardening_sources/budney_gabai_1912.09029.eprint`, SHA-256 `79fe6de8...0434` |
| Budney--Gabai, *On the automorphism groups of hyperbolic manifolds*, arXiv:2303.05010, barbell section | Boundary-orientation sign rule for the twice-punctured-disk model | `tmp/matsumoto_hardening_sources/budney_gabai_2303.05010.eprint`, SHA-256 `61b3b537...fb4a` |

The ellipses in the table are display abbreviations only; full hashes appear
in the source-lock files and the standalone lemma.

## 9. Evidence boundary and remaining scope

The exact braid/mapping-class computations certify the source words, the
partial-versus-full cap distinction, the boundary subset \(\{\delta_1,
\delta_2\}\), and the curve disjointness/support calculation.  The newly
recorded integer audit checks the exponent vector

\[
(\delta,B_0^+,B_0^-)=(1,-1,-1),\qquad
(1,-1,-1)+(0,1,1)=(1,0,0),
\]

and the boundary composition (15).

The existence and embeddedness of the matching sphere, the local section
resolutions, the relative tubular-neighborhood straightening, and the
implantation into \(Y\) are ordinary geometric proofs.  They are not Lean
theorems and are not certified by a test count.

No claim is made here that \(\Phi\) preserves the standard ruling, a
symplectic form, the four original sections, or a displayed fiber-sum neck.
Earlier exact obstructions in fact rule out a standard-ruling-preserving and
a symplectic representative.  No novelty priority or stronger family is
asserted in this hardening report.

The standalone 2--4 page argument is
[`MATSUMOTO_BARBELL_LOCAL_LEMMA.md`](MATSUMOTO_BARBELL_LOCAL_LEMMA.md), and
the adversarial checks are in
[`MATSUMOTO_EXTENSION_HOSTILE_AUDIT.md`](MATSUMOTO_EXTENSION_HOSTILE_AUDIT.md).
