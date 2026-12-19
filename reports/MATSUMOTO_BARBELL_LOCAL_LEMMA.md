# The Matsumoto barbell-extension lemma

> **Superseding correction, 2026-09-06:** the barbell extension's required
> fixed proper transverse disks contradict Budney--Gabai's cocore variation.
> The extension and unstabilized total-space conclusion below are historical,
> not current proved results. The closed monodromy classification is separate.
> See [the independent correctness audit](MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md).

## Conventions and source lock

Products act on curves rightmost first, and every Dehn twist below is
right-handed.  Let

\[
Y=(S^2\times T^2)\mathbin{\#}4\overline{\mathbb {CP}}^{2}
\]

carry Matsumoto's genus-two Lefschetz fibration, let \(\Sigma\subset Y\) be
a fixed regular fibre, and write \(E_1,\ldots,E_4\) for the four disjoint
\((-1)\)-sections supplied by Hamada's type-IIA four-boundary lift.  In the
source five-chain convention put

\[
\delta=\partial N(c_3\cup c_4),\qquad
d=t_\delta=(t_4t_3)^6.
\]

The geometric inputs are the following source-locked statements.

1. Hamada's type-IIA relation in
   \(\operatorname{Mod}(\Sigma_2^4)\) is
   \[
   t_{B_{0,1}}t_{B_{1,1}}t_{B_{2,1}}t_{C_1}
   t_{B_{0,2}}t_{B_{1,2}}t_{B_{2,2}}t_{C_2}
   =t_{\delta_1}t_{\delta_2}t_{\delta_3}t_{\delta_4}.
   \]
   It gives four pairwise disjoint \((-1)\)-sections \(E_i\).  The locked
   arXiv source archive is `tmp/current_goal_sources/hamada_2016.eprint`,
   SHA-256
   `b08d817c59108a4115f7394bb0f8e4312bf7f4e1ededa0c6982e03ebc35029e9`.

2. Baykur--Hamada move the second \(B_0\) past the remainder of its block and
   obtain
   \[
   B'_{0,2}=t_{C_2}^{-1}t_{B_{2,2}}^{-1}t_{B_{1,2}}^{-1}(B_{0,2}),
   \]
   with \(B_{0,1}\cap B'_{0,2}=\varnothing\).  Their printed mod-two classes,
   together with the exact partial-cap calculation, imply that
   \[
   B_{0,1},\ B'_{0,2},\ \delta_1,\ \delta_2
   \quad\hbox{bound a }\Sigma_0^4.                 \tag{1}
   \]
   The complementary component is \(\Sigma_1^4\) and contains
   \(\delta_3,\delta_4\).  The locked source archive is
   `tmp/current_goal_sources/baykur_hamada_2024/source.tar`, SHA-256
   `5e4ba3f535b291363c9f881fa10fb5efa7794318083d640a77ab0b8a7eaafcd4`.

3. Niu's Section 2.1, especially Definition 2.1, Definition 2.5, and
   Proposition 2.6, constructs the standard barbell map
   \(\beta\in\operatorname{Diff}^+(\mathcal B,\partial\mathcal B)\) on
   \[
   \mathcal B=(S^2\times D^2)\mathbin{\natural}(S^2\times D^2).
   \]
   It can be parameterized by coordinates \((t,y,z)\) so that
   \[
   \beta(t,y,z)=(t,y,\beta_{t,y}(z)),               \tag{2}
   \]
   and its central \(t=y=0\) slice is a twice-punctured disk on which the
   restriction is the point push shown as three boundary twists.  The locked
   thesis is `tmp/matsumoto_extension_sources/niu_2024.pdf`, SHA-256
   `ffcc472b98dc3db36728131cfcc20f482afddbad73127c3d5e4fc8ae1f1fbf54`.

The last source does **not** literally assert that an open neighborhood of
four chosen polar disks is fixed.  That relative statement is proved below;
it is not inferred from the phrase "the twists become trivial."

## Relative normal form for the model barbell

Orient the model central pair of pants \(P_0\), label its outer boundary
\(a_0\) and its two inner boundaries \(a_+,a_-\), and orient the bar from the
\(+\)-cuff to the \(-\)-cuff.  Choose the generator of the barbell mapping
class for which the outer arrow in Niu's Figure 2.10 is positive.  Then

\[
\boxed{
 [\beta|_{P_0}]=t_{a_0}t_{a_+}^{-1}t_{a_-}^{-1}.
}                                                       \tag{3}
\]

There are two checks on (3).  The arrows in Niu's figure give one outer
twist and two oppositely directed inner twists.  Independently,
Budney--Gabai describe the barbell map on
\(\mathcal B_{1,1}^2\) as the three boundary twists whose signs agree with
the boundary orientations.  The outer boundary orientation of a planar
pair of pants is opposite to both inner boundary orientations.  Reversing
the oriented bar replaces (3) by its inverse.

We need a relative form of this model.

**Relative-collar lemma.**  The representative \(\beta\) may be chosen so
that all of the following hold simultaneously.

1. It is compactly supported in the interior of \(\mathcal B\).
2. It fixes both cuff spheres pointwise and is the identity on a prescribed
   smaller tubular neighborhood of each cuff, except that on \(P_0\) the
   three twist annuli realizing (3) remain outside still smaller boundary
   collars.
3. It is the identity on neighborhoods of two prescribed small transverse
   disks at regular off-equatorial points of each cuff.
4. Along \(P_0\), its induced map on the oriented normal two-plane bundle is
   the identity.

**Proof.**  In the based-ball definition, the first complementary ball is
carried around a loop of *parameterized* ball embeddings and returns to the
inclusion; the second ball is avoided.  Isotopy extension can therefore be
chosen so that its time-one map fixes both balls, and hence both cuff
spheres, pointwise.  Along a fixed cuff the normal derivative is a map

\[
S^2\longrightarrow \operatorname{GL}^+(2,\mathbb R)\simeq S^1.
\]

It is null-homotopic because \([S^2,S^1]=0\).  The relative tubular
neighborhood theorem, applied to this null-homotopy, isotopes the map
relative to the cuff to the identity on a smaller cuff neighborhood.  The
two cuffs are disjoint, so this is done simultaneously.  Boundary twists on
\(P_0\) can be supported in annuli disjoint from arbitrarily small collars
of \(a_+,a_-\), so the isotopy does not change (3).  Four small transverse
disks chosen inside the straightened cuff neighborhoods are consequently
fixed on open neighborhoods, not merely setwise.

Niu arranges the defining path away from \(\partial\mathcal B\); ordinary
collar straightening therefore gives (1).  Finally, (2) has derivative, in
normal/tangent block form along \(P_0\),

\[
D\beta=
\begin{pmatrix}
I_2&0\\ *&D_z\beta_{0,0}
\end{pmatrix}.
\]

Thus the quotient map on the normal bundle is \(I_2\).  Rescaling the
normal variables in (2) straightens the germ to the product of
\(\beta|_{P_0}\) with the identity normal map.  This proves (4) and the
lemma. \(\square\)

The four fixed disks in this lemma are called the *inactive polar disks*.
"Polar" only records that their centers lie off the equators used by
\(P_0\); the proof does not place them at a degenerating \(y=\pm1\) level.
The annuli carrying the twists in (3) are the *active collars*.

## Matsumoto barbell-extension lemma

**Lemma.**  There is an orientation-preserving diffeomorphism

\[
\Phi:(Y,\Sigma)\longrightarrow(Y,\Sigma)
\]

which is product-framed near \(\Sigma\) and satisfies

\[
\boxed{\Phi|_\Sigma=t_\delta=d.}                    \tag{4}
\]

**Proof.**  Cap all four boundary components in (1).  The planar component
becomes the unique annulus from \(B_{0,1}\) to \(B'_{0,2}\).  Use the
Baykur--Hamada Hurwitz transport to make the corresponding critical values
cyclically adjacent.  Two disjoint vanishing paths, their Lefschetz
thimbles, and this annular isotopy form an embedded matching sphere

\[
R=D_1\cup_{B_0}D_2.
\]

The two thimbles are embedded and have disjoint interiors.  The annulus in
(1) contains precisely the cap centers \(p_1,p_2\), so \(R\) meets
\(E_1,E_2\) once each and misses \(E_3,E_4\).  Arrange the two crossings at
different annular parameters and choose the reference fibre \(\Sigma\)
between them.  Then \(D_i\) meets only \(E_i\), away from \(\Sigma\), and
each \(D_i\) has Lefschetz relative framing \(-1\) along \(B_0\).

Orient \(E_i\) so that \(D_i\cdot E_i=+1\), and resolve this single
intersection.  The resulting surface

\[
\widehat D_i=D_i\mathbin{\natural}E_i
\]

is still a disk: an interior connected sum of a disk with a sphere does not
change genus or boundary.  With \(n\) the normal to \(B_0\) in \(\Sigma\),
viewed as a boundary normal field for \(D_i\), its full integral relative
Euler number is

\[
e(\nu\widehat D_i,n)
=(-1)+(-1)+2(+1)=0.                                \tag{5}
\]

The resolutions occur in disjoint balls, so
\(\widehat R=\widehat D_1\cup_{B_0}\widehat D_2\) is an embedded sphere.
As a second framing check,

\[
\widehat R^{2}
=R^2+E_1^2+E_2^2+2|R\cap E_1|+2|R\cap E_2|
=-2-1-1+2+2=0.                                    \tag{6}
\]

Thus the old matching sphere has defect \(-1\) on each hemisphere, or
\(-2\) in total.  Each section resolution contributes exactly \(+1\) to
its hemisphere, giving the two required relative-zero caps—not merely a
parity correction.

Equation (5) says more than (6): the prescribed field \(n\) extends over
both hemispheres.  Opposite small push-offs of \(\widehat R\) along this
field give disjoint, framed, square-zero spheres \(S_+,S_-\).  Their clean
intersections with \(\Sigma\) are the two parallel curves
\(B_0^+,B_0^-\).  Because each resolved disk contains the former section's
intersection with the reference fibre, each cuff also meets \(\Sigma\)
transversely in two points.  These are four isolated disk germs in total.

The exact quotient calculation gives \(i(B_0,\delta)=0\).  The curve
\(B_0\) is nonseparating in the one-holed torus on one side of \(\delta\),
so cutting that side along \(B_0\) gives a pair of pants

\[
\partial P=\delta\sqcup B_0^+\sqcup B_0^- .        \tag{7}
\]

Choose an embedded arc \(a\subset P\) from \(B_0^+\) to \(B_0^-\), with
interior disjoint from \(\partial P\), and give it the framing induced by
the oriented normal bundle of \(P\subset Y\).  The interior of the bar lies
in \(P\); it has no unintended transverse crossing with \(\Sigma\).  A
small neighborhood of \(S_+\cup a\cup S_-\) is the standard thickened
barbell.  The relative-zero statements (5) identify its active central
slice with \(P\).  Move the four isolated transverse intersections, by
disjoint local ambient isotopies away from \(P\), into the four inactive
disk neighborhoods from the relative-collar lemma.  No genus,
self-intersection, or relative framing changes in this relocation.

Implant the positive model map.  It preserves \(\Sigma\): on \(P\) it is
the three-twist map, on the four inactive disks it is pointwise the
identity, and outside the barbell neighborhood it is the identity.  By (3),
its exact restriction is

\[
\beta_Y|_\Sigma
=t_\delta t_{B_0^+}^{-1}t_{B_0^-}^{-1}
=t_\delta t_{B_0}^{-2}.                            \tag{8}
\]

There is no conjugate curve and no hidden power in (8): the outer boundary
appears once, and both inner boundaries are parallel to the source-locked
\(B_0\).  Moreover, the quotient check identifies the outer curve with
\(\partial N(c_3\cup c_4)\), so its twist is exactly \(d=(t_4t_3)^6\).

Finally, local monodromy around the \(B_0\) critical value has a
product-framed ambient extension \(M_{B_0}\) over \((Y,\Sigma)\).  To see
the framing explicitly, trivialize the oriented normal planes to the moving
fibres along the based loop in the base and use relative isotopy extension;
the trivialization can be chosen to close because every oriented two-plane
bundle over \(S^1\) is trivial.  Hence near \(\Sigma\),

\[
M_{B_0}(x,z)=(t_{B_0}(x),z).
\]

Since \(B_0\cap\delta=\varnothing\), the factors commute on \(\Sigma\).
Set

\[
\Phi=M_{B_0}^{2}\circ\beta_Y.
\]

Then \(\Phi\) is orientation preserving, is product-framed near \(\Sigma\),
and

\[
\Phi|_\Sigma=t_{B_0}^2(t_\delta t_{B_0}^{-2})=t_\delta=d.
\]

This proves (4). \(\square\)

## Immediate consequence

The set

\[
E=\{n\in\mathbb Z:d^n\text{ extends over }(Y,\Sigma)\}
\]

is a subgroup of \(\mathbb Z\).  The lemma gives \(1\in E\), while powers
and inverses of \(\Phi\) realize every integer.  Therefore

\[
\boxed{E=\mathbb Z.}
\]
