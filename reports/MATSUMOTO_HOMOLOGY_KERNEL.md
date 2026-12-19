# The homology kernel of the Matsumoto pair

> **Supersession note (2026-09-03).**  Sections 8.3--8.4 below record the
> discovery-stage barbell argument.  The authoritative positive extension
> proof is now
> [`MATSUMOTO_EXTENSION_HARDENED.md`](MATSUMOTO_EXTENSION_HARDENED.md), with
> the local proof isolated in
> [`MATSUMOTO_BARBELL_LOCAL_LEMMA.md`](MATSUMOTO_BARBELL_LOCAL_LEMMA.md).
> It fixes the surface restriction exactly as
> \(t_\delta t_{B_0}^{-2}\) and obtains pointwise-fixed inactive disk
> neighborhoods by relative cuff straightening, not from endpoint behavior.
> The obstruction and kernel calculations in this report are unchanged.

**Status: `PROVED_E_EQUALS_Z`.**  Literal ruling containment is false, but a
different ruling-changing construction determines the full extension
subgroup:

\[
 E=\mathbb Z.
\]

The positive generator is realized by a section-completed Niu barbell.  A
source-locked transported $B_0$ matching sphere meets exactly two of Hamada's
four exceptional sections; resolving one into each hemisphere changes both
relative cap framings from $-1$ to $0$.  The earlier kernel reductions remain
useful: they show that this extension is neither ruling-preserving nor
symplectic and explain why it is absent from the fixed thimble-chain model.

The extension subgroup

\[
 E=\{m\in\mathbb Z:t_\delta^m\text{ extends over the Matsumoto pair}\}
\]

is determined in Section 8.  A tempting *argument* that an unrelated lifted
barbell becomes trivial after blow-up still fails: an exceptional
$(-1)$-sphere kills the minimal ruled Dax detector, but Shevchishin's blow-up
invariance supplies a different nontriviality proof.  Section 4 keeps these
two logically separate facts explicit.  Independently, the extension
constructed in Section 8 cannot be represented by a pair symplectomorphism.

## 1. The pair and the restriction map

Put

\[
 Y=(S^2\times T^2)\#4\overline{\mathbb{CP}}^{\,2}
\]

and let $\Sigma\subset Y$ be a regular fibre of Matsumoto's genus-two
Lefschetz fibration.  After a normal framing, its exterior is

\[
 M=Y\setminus\operatorname{int}\nu\Sigma,
 \qquad \partial M\cong\Sigma\times S^1.
\]

The surface restriction of a pair map gives

\[
 \operatorname{res}_\Sigma:\pi_0\operatorname{Diff}^+(Y,\Sigma)
 \longrightarrow\operatorname{Mod}(\Sigma).
\]

This report tracks this unmarked surface mapping class.  A map fixing a
neighbourhood of $\Sigma$ gives an exterior map with literally trivial
boundary action; a map with restriction merely isotopic to the identity may
still carry a separate normal-framing class.  None of the conclusions below
silently identifies those two statements.

Use the basis

\[
 (A,B,E_1,E_2,E_3,E_4),
 \qquad A\cdot B=1,\quad E_i^2=-1,
\]

where $B$ is the sphere-ruling fibre.  The source-locked classes are

\[
 [\Sigma]=2A+B-E_1-E_2-E_3-E_4,
 \qquad K_Y=-2A+E_1+E_2+E_3+E_4.                 \tag{1.1}
\]

Thus $\Sigma^2=0$, $K_Y\cdot\Sigma=2$, and $\Sigma\cdot B=2$.  The
standard singular ruling restricts to a connected double cover

\[
 q:\Sigma_2\longrightarrow T^2
\]

with two branch points.  Its deck involution is the exact Matsumoto word

\[
 J=B_0B_1B_2c.                                    \tag{1.2}
\]

The target is the separating twist

\[
 d=t_\delta=(t_4t_3)^6.                           \tag{1.3}
\]

The exact six-punctured-sphere calculation gives

\[
 i(\delta,J\delta)=2,                              \tag{1.4}
\]

so $d^m$ does not commute with $J$ for any $m\ne0$.

## 2. Direct cancellation of the full $D_4$ homology action

The earlier exponent-$12$ argument can be strengthened: taking a twelfth
power is unnecessary.

Consider the four classes

\[
 \begin{aligned}
 \alpha_1&=E_1-E_2,&
 \alpha_2&=E_2-E_3,\\
 \alpha_3&=E_3-E_4,&
 \alpha_4&=B-E_1-E_2.
 \end{aligned}                                    \tag{2.1}
\]

Their Gram matrix is

\[
 (\alpha_i\cdot\alpha_j)=
 \begin{pmatrix}
 -2&1&0&0\\
 1&-2&1&1\\
 0&1&-2&0\\
 0&1&0&-2
 \end{pmatrix},                                   \tag{2.2}
\]

and every $\alpha_i$ is orthogonal to $[\Sigma]$.

### Geometric representatives

Choose the exceptional spheres transverse to $\Sigma$.  For
$E_i-E_j$, reverse the orientation of the second sphere and tube the two
oppositely signed intersection points along an arc in $\Sigma$, pushing the
tube slightly into the normal circle bundle.  The result is an embedded
sphere disjoint from $\Sigma$ in class $E_i-E_j$.

For $B-E_1-E_2$, choose a regular ruling fibre disjoint from the exceptional
spheres.  Its two positive intersections with $\Sigma$ can be paired with
the negative intersections of $-E_1$ and $-E_2$ by two disjoint arcs in
$\Sigma$.  Tubing along those arcs gives an embedded sphere, again disjoint
from $\Sigma$, in class $B-E_1-E_2$.  The homology calculation in (2.2)
checks the normal Euler number $-2$ in each case.

A sphere twist about such a $(-2)$-sphere is supported off $\Sigma$ and acts
on homology by

\[
 r_\alpha(x)=x+(x\cdot\alpha)\alpha.               \tag{2.3}
\]

The four reflections generate $W(D_4)$.  Independent integral enumeration
gives order $192$ and element-order distribution

\[
 1^1,\quad2^{43},\quad3^{32},\quad4^{84},\quad6^{32}.
\]

The previous lattice argument proves that the homology action of every pair
extension of $d^m$ lies in this same $W(D_4)$.  Composing with inverse twists
from (2.1) therefore cancels that action while fixing a neighbourhood of
$\Sigma$.  We obtain:

> **Proposition 2.1 (boundary-neutral $D_4$ cancellation).** If $d^m$
> extends, then it extends by a pair map acting trivially on $H_2(Y)$.
> The exponent remains $m$, rather than becoming $12m$.

## 3. The absolute homology kernel and its pair-compatible factors

Shevchishin's Theorem 3 gives, for a fourfold blow-up of an irrational ruled
surface, the absolute decomposition

\[
 \Gamma_{\mathrm{lor}}(Y)
 =\bigl(\Gamma_\bullet(Y)\rtimes
       \overline{\operatorname{Map}}(T^2,4)\bigr)
       \rtimes W(D_4),                              \tag{3.1}
\]

with

\[
 \Gamma_\bullet(Y)=
 \Gamma_\square(Y)\rtimes H^1(T^2;\mathbb Z/2).   \tag{3.2}
\]

Here $\Gamma_\square$ is Shevchishin's explicitly named “black box”: the
isotopy classes which are homotopically trivial and have vanishing secondary
Stiefel--Whitney class.  It acts simply transitively on the components of the
space of symplectic forms in a fixed cohomology class.  It is not known here
to be trivial.  Recent Dax/barbell results show that the analogous kernel is
very large on the *minimal* ruled surface, but Section 4 explains why their
displayed detector does not survive the exceptional-sphere indeterminacy on
this blow-up.

For a putative $d^m$ extension, the induced map on $\pi_1(Y)$ is the
identity.  Indeed, $H_1(\Sigma)\to H_1(Y)\cong\mathbb Z^2$ is onto and $d$
is Torelli.  Once the $W(D_4)$ action is removed, the remaining non-black-box
absolute factors are

\[
 H^1(T^2;\mathbb Z/2)\cong(\mathbb Z/2)^2,
 \qquad
 H_1(T^2;\mathbb Z)^4/H_1(T^2;\mathbb Z)_{\rm diag}
 \cong\mathbb Z^6.                                 \tag{3.3}
\]

Both have ruling-preserving pair representatives whose unmarked restriction
to $\Sigma$ is trivial.

* For a point-shift coordinate, move the relevant blow-up centre around a
  loop in the base.  The centre lies on the blown-down bisection.  If the
  chosen base loop has an open lift, append a meridian of one branch value;
  this is null-homotopic after the branch value is restored but changes the
  sheet monodromy, so the resulting loop lifts closed through the chosen
  point of the bisection.  Lift the base isotopy fibrewise, preserving the
  bisection, and blow up equivariantly.  On the proper transform its endpoint
  is a point-push and hence is the identity after the marked blow-up point is
  forgotten.  The simultaneous diagonal motion is isotopy-trivial, giving
  exactly the quotient in (3.3).

* A secondary class is represented over a base loop by a full $2\pi$
  rotation of each sphere fibre about the axis through the unordered pair of
  bisection points.  This represents the generator of
  $\pi_1(SO(3))=\mathbb Z/2$, preserves the ruling, and fixes the bisection
  pointwise.  The construction is unchanged if the two sheets exchange.

Consequently, composing with these representatives reduces every
homology-trivial $d^m$ extension to one whose **absolute** class lies in
$\Gamma_\square(Y)$, without changing its unmarked surface restriction.

## 4. Literal ruling containment is false

Put

\[
 K=\ker\bigl(\pi_0\operatorname{Diff}^+(Y,\Sigma)
       \longrightarrow O(H_2(Y))\bigr).
\]

The standard self-referential barbell does give elements of $K$ outside the
ruling-preserving subgroup, but its nontriviality after blow-up must be proved
using symplectic-form components rather than by carrying the minimal Dax
number across the blow-up.

### 4.1 A relative implantation on the minimal pair

Blow down the four exceptional spheres.  The image
$\bar\Sigma\subset X_0=S^2\times T^2$ is a bisection in class $2A+B$.
Choose a regular ruling fibre $S_0$ away from the four blow-up values.  It
meets $\bar\Sigma$ in two points $p_+$ and $p_-$.  Choose a third point

\[
 b\in S_0\setminus\bar\Sigma
\]

and a section $T_0$ through $b$, with its single intersection with
$\bar\Sigma$ away from the construction.  Let $S_1=\partial D$ be a small
nullhomologous sphere and let $\gamma$ be a self-referential bar from $b$ to
$S_1$ with associated nontrivial loop
$g\in\pi_1(X_0)=\mathbb Z^2$.  The complement map
$\pi_1(X_0\setminus\bar\Sigma)\to\pi_1(X_0)$ is onto, so the interior of
$\gamma$, $D$, and $S_1$ can be chosen disjoint from $\bar\Sigma$ and from
the future blow-up centres.

There is one point here that cannot be replaced by generic disjointness: the
essential cuff $S_0$ necessarily meets the bisection.  Use Niu's
level-preserving model instead.  Parameterize the first cuff so that $p_+$
and $p_-$ lie in the two inactive polar caps, while $b$ lies in the active
equatorial disk.  Proposition 2.6 makes the model literally trivial near the
polar levels after choosing its planar null-homotopies relative to their
endpoints.  The bar and the second cuff can be chosen away from
$\bar\Sigma$, and the support can then be shrunk away from $\bar\Sigma$
except at the two inactive caps.  Relative isotopy extension therefore gives
a representative

\[
 \beta_g:(X_0,\bar\Sigma)\longrightarrow(X_0,\bar\Sigma)
\]

which is the identity on a neighbourhood of $\bar\Sigma$ and of the four
chosen blow-up balls.  It is still the Lin--Wu--Xie--Zhang
self-referential barbell based on the section $T_0$.  On the minimal surface,

\[
 \operatorname{Dax}(T_0,\beta_g^n(T_0))
   =\pm n([g]+[g^{-1}])\ne0\qquad(n\ne0),           \tag{4.1}
\]

and the cohomologous forms $\omega_0$ and
$(\beta_g^n)^*\omega_0$ lie in different path components.

The barbell is homotopically trivial.  Its secondary class also vanishes:
every class of $H_1(X_0;\mathbb Z/2)$ has a loop representative disjoint from
the two cuff spheres and the bar, and the map-torus tangent bundle is the
product bundle over the corresponding torus because $\beta_g$ is the identity
there.  Thus $\widetilde w_2(\beta_g)=0$, so this is an element of
$\Gamma_\square(X_0)$ rather than merely of $\Gamma_\bullet(X_0)$.

### 4.2 Why the lifted maps remain nontrivial

Blow up the four fixed balls and write $\widetilde\beta_g$ for the lift.
It fixes a neighbourhood of the proper transform $\Sigma$ and all four
exceptional spheres, and acts trivially on $H_2(Y)$.  In fact it is
pseudo-isotopic to the identity, as is the underlying half-unknotted barbell.

Shevchishin's deformation lemma gives a natural bijection

\[
 \pi_0\Omega(X_0,\omega_0)
 \cong \pi_0\Omega(Y,\omega)                         \tag{4.2}
\]

under symplectic blow-up or contraction.  Because $\beta_g$ is the identity
near the blow-up balls, the blow-ups of $\omega_0$ and
$(\beta_g^n)^*\omega_0$ are exactly $\omega$ and
$(\widetilde\beta_g^n)^*\omega$.  Equation (4.2) therefore keeps them in
different components.  Hence the maps $\widetilde\beta_g^n$, $n\in\mathbb Z$,
are pairwise non-isotopic as absolute diffeomorphisms.

The last inference uses a mapping-class fact, rather than an unstated
uniqueness of rulings.

> **Lemma 4.1 (ruling classes have symplectic representatives).** Every
> homology-trivial mapping class represented by a diffeomorphism preserving
> the standard singular ruling of $Y$ has a representative in
> $\operatorname{Symp}(Y,\omega)$.

To see this, first normalize the four exceptional-sphere neighbourhoods and
blow them down.  The remaining map is fibre-preserving on
$S^2\times T^2$.  Lin--Wu prove that every mapping class with a
fibre-preserving representative on a minimal irrational ruled surface has a
symplectic representative.  On restoring the four blow-ups, the possible
pure motions of the blow-up values are the
$H_1(T^2;\mathbb Z)^4/H_1(T^2;\mathbb Z)_{\rm diag}$ factor, and the vertical
ambiguity is $H^1(T^2;\mathbb Z/2)$.  Shevchishin's Theorem 3(ii),(iii)
represents both factors by $\omega$-symplectomorphisms.  The Weyl factor is
absent because the original map acts trivially on $H_2$.

Consequently a ruling-preserving homology-trivial mapping class fixes the
component of $\omega$.  The preceding component calculation proves that no
$\widetilde\beta_g^n$, $n\ne0$, is isotopic to a ruling-preserving map.  In
particular,

\[
 \boxed{K\not\subseteq\mathcal R.}                  \tag{4.3}
\]

This remains a counterexample even if the definition of $\mathcal R$ allows
the sphere-neighbourhood normalizations used in blowing down.  Those local
normalizations do not change the symplectic-form component.

### 4.3 The Dax negative control and the boundary restriction

It would nevertheless be incorrect to use (4.1) itself after blow-up.  Let
$E$ be an exceptional class with a whisker and let $gE$ denote its translate.
Sesquilinearity and $E^2=-1$ give, up to the global group-ring convention,

\[
 \lambda(E,gE)+\lambda(gE,E)=-(g^{-1}+g),            \tag{4.4}
\]

while the Dax homomorphism satisfies

\[
 d_3([E,gE])=\lambda(E,gE)+\lambda(gE,E).            \tag{4.5}
\]

Thus one exceptional sphere kills exactly the symmetric term appearing in
(4.1).  The minimal Dax invariant vanishes in the blown-up quotient even
though the lifted mapping class remains nontrivial by (4.2).  This is a useful
negative control: vanishing of that Dax class is not an isotopy proof.

For the extension problem, the crucial fact is instead

\[
 \widetilde\beta_g^n|_{\nu\Sigma}=\operatorname{id}. \tag{4.6}
\]

Hence these explicit non-ruling directions lie in
$K\cap\ker(\operatorname{res}_\Sigma)$ and induce the literally trivial
framed boundary map on $\partial(Y\setminus\nu\Sigma)$.  They disprove the
proposed ruling-containment reduction but do **not** realize any nonzero
power of $d$.

## 5. A symplectic pair still centralizes the deck involution

There is a stronger obstruction than the earlier literal
ruling-preserving theorem in the symplectic category.

> **Theorem 5.1 (symplectic pair centralizer).** Fix a symplectic form
> $\omega$ for which $\Sigma$ is symplectic.  If
> $\Phi\in\operatorname{Symp}(Y,\omega)$ preserves $\Sigma$, then
> $[\Phi|_\Sigma]$ centralizes the elliptic deck involution $J$.

**Proof.**  Let $\mathcal J_\omega(\Sigma)$ be the space of
$\omega$-tame almost-complex structures making $T\Sigma$ invariant.  The
usual fibrewise linear-algebra argument makes this space contractible.
Shevchishin's ruling theorem assigns to every member $I$ a unique continuous
$I$-holomorphic singular ruling in the spherical class $B$; after the
standard local regularization its restriction

\[
 q_I:\Sigma\longrightarrow T^2
\]

is a connected holomorphic map of degree two.  It therefore has a unique
nontrivial deck involution $j_I$.  Along a path in
$\mathcal J_\omega(\Sigma)$, the involutions $j_I$ vary continuously, so
their mapping class is locally constant and hence constant.

The structure $\Phi_*I$ is again in $\mathcal J_\omega(\Sigma)$, and
naturality of the unique ruling gives

\[
 j_{\Phi_*I}
 =\Phi|_\Sigma\,j_I\,(\Phi|_\Sigma)^{-1}.
\]

Constancy of $[j_I]$ makes this equal to $[j_I]=J$ in
$\operatorname{Mod}(\Sigma)$.  This proves the theorem. $\square$

Combining Theorem 5.1 with (1.4) gives

\[
 \boxed{m\ne0\quad\Longrightarrow\quad
 d^m\text{ has no symplectic pair extension}.}      \tag{5.1}
\]

This conclusion does not assume that the symplectomorphism literally
preserves the initially displayed ruling.

## 6. The relative symplectic-form obstruction

Let $\Phi$ be a smooth homology-trivial pair map with
$[\Phi|_\Sigma]=d^m$.  Put $\omega'=\Phi^*\omega$.  Then

\[
 [\omega']=[\omega],
\]

and both forms are nondegenerate on the fixed $\Sigma$ with its coherent
orientation.

Suppose first that $\omega$ and $\omega'$ lie in the same **absolute** path
component of the cohomologous symplectic-form space.  Both endpoints are
nondegenerate on $\Sigma$ and induce its fixed orientation.  McDuff--Opshtein's
relative symplectic-cone proposition says that, inside a fixed absolute component, the
cohomologous forms nondegenerate on the fixed symplectic divisor $\Sigma$ form
a path-connected space.  Thus the absolute path can be replaced by one that
remains nondegenerate on $\Sigma$.  Their relative
deformation-to-isotopy theorem and relative Moser argument then give an
isotopy $h_t$ through pair maps such that

\[
 h_1^*\Phi^*\omega=\omega.
\]

Then $\Phi\circ h_1$ would be a pair symplectomorphism with the same surface
mapping class $d^m$, contrary to (5.1) when $m\ne0$.  Hence:

> **Corollary 6.1 (absolute component obstruction).** A nonzero smooth
> extension, if one exists, carries $\omega$ to a different path component of
> the absolute space of cohomologous symplectic forms.  A fortiori it changes
> the component in the subspace of forms nondegenerate on the fixed
> Matsumoto fibre.

This does not prove nonextension: Lin--Wu--Xie--Zhang prove that the absolute
cohomologous-form space on an irrational ruled surface really does have
infinitely many components.

## 7. The exact residual kernel

Let $\Gamma_\square^\Sigma$ be the inverse image of
$\Gamma_\square(Y)$ in the pair mapping class group.  The action fibration

\[
 \operatorname{Diff}^+(Y,\Sigma)\longrightarrow
 \operatorname{Diff}^+(Y)\longrightarrow
 \operatorname{Orb}(\Sigma)
\]

has the exact segment

\[
 \pi_1\operatorname{Diff}^+(Y)\longrightarrow
 \pi_1\operatorname{Orb}(\Sigma)\longrightarrow
 \pi_0\operatorname{Diff}^+(Y,\Sigma)\longrightarrow
 \pi_0\operatorname{Diff}^+(Y).                    \tag{7.1}
\]

Thus the relative black box has two logically different sources:

1. absolute $\Gamma_\square$ classes stabilizing the embedding-isotopy class
   of $\Sigma$; and
2. surface-pushing classes coming from loops in the unparameterized orbit of
   $\Sigma$, modulo loops of ambient diffeomorphisms.

No splitting of (7.1) is asserted.

Combining the direct $W(D_4)$ cancellation with the pair representatives for
point shifts and secondary rotations gives the exact criterion

\[
 \boxed{
 E=\{m\in\mathbb Z:d^m\in
       \operatorname{res}_\Sigma(\Gamma_\square^\Sigma)\}.
 }                                                       \tag{7.2}
\]

Let $\mathcal B_\Sigma$ be the normal subgroup of
$\Gamma_\square^\Sigma$ generated by the relative barbells from Section 4.
The secondary-class calculation in Section 4.1 places the generators in
$\Gamma_\square^\Sigma$, and equation (4.6) gives

\[
 \mathcal B_\Sigma\subseteq
 \ker(\operatorname{res}_\Sigma),                  \tag{7.3}
\]

so quotienting by $\mathcal B_\Sigma$ does not change the right side of
(7.2).  This removes an explicit infinite family of non-ruling kernel
phenomena from the extension question.  The exceptional relation (4.4)
prevents the minimal ruled Dax character from producing a verified invariant
of the remaining quotient.  For $m\ne0$, Corollary 6.1 further requires the
representing class to move the absolute symplectic-form component.  Formula
(7.2), together with (7.3), is the strongest justified kernel reduction.

### 7.1 Dax normalization of the remaining component

The residual can be narrowed further without pretending that the blown-up
Dax invariant survives.  On the minimal product $X_0$, Lin--Wu--Xie--Zhang
define a surjective homomorphism

\[
 \Psi_0:\Gamma_\bullet(X_0)\longrightarrow
 \mathbb Z[\mathcal C]^\sigma,
 \qquad
 [f]\longmapsto\operatorname{Dax}(T_0,f(T_0)),       \tag{7.4}
\]

where $\mathcal C$ is the set of nontrivial conjugacy classes in
$\pi_1(T^2)$ and $\sigma$ sends $g$ to $g^{-1}$.  The relative barbells of
Section 4 have zero secondary class and satisfy

\[
 \Psi_0(\beta_g)=\pm([g]+[g^{-1}]).                 \tag{7.5}
\]

Consequently the restriction of $\Psi_0$ to $\Gamma_\square(X_0)$ is still
surjective.

After choosing the base form $\omega_0$, the standard section $T_0$, and the
displayed blow-down, Shevchishin's simple transitivity labels every component
of the cohomologous-form space by a unique element of
$\Gamma_\square(X_0)$.  Composing this label with (7.4) gives a **based
minimal Dax coordinate** on form components.  It is useful bookkeeping, not a
canonical invariant independent of these choices.  The natural blow-up
bijection (4.2) transports the based coordinate to $Y$.  Because the relative
barbells are the identity on the blow-up balls, their lifted action commutes
with this transfer and changes the coordinate by (7.5).

It follows that any hypothetical homology-trivial extension of $d^m$ can be
composed with a product of boundary-trivial relative barbells so that its
form component has minimal Dax coordinate zero, without changing $m$.
Corollary 6.1 then shows that, when $m\ne0$, this normalized component must
still be a **non-base** component.  Thus the unresolved target has been
reduced to

\[
 \boxed{\text{non-base, minimal-Dax-zero form components in the pair
 stabilizer}.}                                     \tag{7.6}
\]

In particular, if the zero fibre of the component coordinate consists only
of the base component, then $E=\{0\}$.  The cited Dax theorem proves
surjectivity, not that assertion: its mapping-class homomorphism is not known
here to be injective.  This is why (7.6) is a reduction rather than a proof of
nonextension.

The source does identify part of that zero fibre, but its geometric-dual
hypothesis is essential.  Let $\operatorname{Stab}(T_0)$ denote the absolute
mapping classes which have a representative preserving the standard torus
section $T_0$.  Directly from the definition,

\[
 \Gamma_\square(X_0)\cap
   \operatorname{im}\!\left[
     \pi_0\operatorname{Diff}^+(X_0,T_0)
       \longrightarrow\pi_0\operatorname{Diff}^+(X_0)
   \right]
 \ \subseteq\ \ker(\Psi_0|_{\Gamma_\square(X_0)}). \tag{7.7}
\]

The converse is proved by the Lin--Wu--Xie--Zhang surface-classification
theorem **only when** $T_0$ and $f(T_0)$ have been arranged to agree near, and
be geometrically dual to, the same fixed ruling sphere $S_0$.  Under that
extra hypothesis, $\Psi_0(f)=0$ makes $f(T_0)$ ambiently isotopic to $T_0$,
and isotopy extension gives a section-preserving representative.  For a
general $f$, however, the evident dual of $f(T_0)$ is the moving sphere
$f(S_0)$, not $S_0$.  The cited theorem does not straighten this dual sphere
and therefore does not prove equality in (7.7) or injectivity of $\Psi_0$.

This exposes the exact next negative target.  One first needs a
**dual-fibre straightening theorem** for the relevant
$\Gamma_\square$ pair classes, taking $f(S_0)$ to $S_0$ while preserving the
Matsumoto bisection $\bar\Sigma$ and the future blow-up balls.  The complete
Dax classification can then straighten $f(T_0)$, again with the required
relative control.  What remains after those two steps is a diffeomorphism
supported in

\[
 X_0\setminus\operatorname{int}\nu T_0\cong T^2\times D^2. \tag{7.8}
\]

If this simultaneous dual-fibre/section/bisection straightening forces the
normalized component to be the base component, Corollary 6.1 proves
$E=\{0\}$.  No audited theorem currently proves the first relative
straightening step, so this is a program rather than a completed reduction.

### 7.2 Why the common-dual route stops

The missing straightening is not another direct application of the cited
light-bulb theorem.  Even after granting the favorable preliminary
normalization near the fixed torus section $T_0$, deleting $\nu T_0$ turns a
ruling sphere into a properly embedded meridional disk in

\[
 T^2\times D^2.
\]

Thus the remaining relative problem contains a rel-boundary isotopy problem
for meridional disks in $T^2\times D^2$.  The disk light-bulb input used in
the common-dual proof requires a geometric-dual sphere in the boundary.  Here
the boundary is $T^3$: every embedded $2$-sphere separates and no such sphere
can meet the essential meridian geometrically once.  The punctured Matsumoto
bisection does not replace it; it has positive genus and meets a ruling disk
twice, not once.

This is the predeclared stopping condition for the negative beam.  It does
not prove that the relevant disks are knotted, and it does not prove
$E=\{0\}$.  It says that the available common-dual Dax theorem has exhausted
its hypotheses and that continuing this route would require a new
bisection-relative disk-isotopy theorem for $T^2\times D^2$.

## 8. The Niu branch and the positive solution

The exact curve model gives

\[
 i(B_0,\delta)=0.
\]

Cutting the once-punctured-torus side of $\delta$ along $B_0$ produces a
pair of pants

\[
 P,\qquad\partial P=\delta\sqcup B_0^+\sqcup B_0^-.
\]

For the positively oriented parameterized thickened model barbell whose
active central slice is $P$, the boundary-orientation sign rule gives

\[
 t_\delta t_{B_0}^{-2}.
\]

The $B_0$ factor already extends by Matsumoto monodromy, so such an embedding
proves $d$ extends and hence $E=\mathbb Z$.  Sections 8.2--8.4 construct it.
The unmodified Matsumoto matching sphere has square $-2$, not the square-zero
normal bundle required by the model; the essential step is the two-section
relative framing correction.

This framing gap can be stated more sharply.  Splitting a cuff sphere along
its equator writes it as two disks bounded by the relevant vanishing cycle.
The normal Euler number is the sum of their relative framings.  The two
standard Lefschetz thimbles both have relative framing $-1$, producing the
known matching sphere of square $-2$.  A Niu cuff has square zero, so an
embedding must supply a two-unit framing correction (equivalently, replace
one standard cap by a cap with the opposite relative framing, in the chosen
convention).  Finding a disk is therefore not enough; its relative framing is
the decisive datum.

The existing ordered-thimble model now gives an exact obstruction to making
that correction **inside the fixed common-whisker handlebody**.  Put
$\Lambda=\mathbb Z[u^{\pm1},v^{\pm1}]$ and use the free kernel basis

\[
 (e_0,e_1,e_2,e_3,e_4,e_5)=
 (B_0\text{-diff},B_1\text{-diff},B_2\text{-diff},
  c\text{-diff},s_c,s_R).
\]

The restriction $H$ of the exact ordered-thimble pairing to this kernel has
rank four over $\mathbb Q(u,v)$.  Two explicit right-radical vectors are

\[
\begin{aligned}
r_1={}&\bigl(u(u-v),-u^2+v,v(u-1),0,0,0\bigr),\\
r_2={}&\bigl(-u(v+1),u+v,0,v(u-1),0,0\bigr).       \tag{8.1}
\end{aligned}
\]

All $5\times5$ minors vanish.  Two $4\times4$ principal blocks, on indices
$(0,1,4,5)$ and $(2,3,4,5)$, have successive leading determinants

\[
 (-2,P,-P,P),\qquad(-2,Q,-Q,Q),                    \tag{8.2}
\]

where

\[
 P=2-u-u^{-1},\qquad Q=2+u+u^{-1}.
\]

For $|u|=1$, $P=4\sin^2(\theta/2)$ and
$Q=4\cos^2(\theta/2)$, so at least one block is negative definite.  Hence
every unitary specialization of $H$ has four negative and two zero
eigenvalues.  If a Laurent vector has identically zero self-pairing, unitary
evaluation and density force it into the radical of $H$.

Exact row reduction says that a right-radical vector
$x=(x_0,\ldots,x_5)$ satisfies

\[
 x_4=x_5=0,\qquad x_0+x_1+x_2+x_3=0,
\]
\[
 (u+v)x_0+u(v+1)x_1+u(u+1)x_2=0.                 \tag{8.3}
\]

Augmenting gives
$\epsilon(x_0)+\epsilon(x_1)+\epsilon(x_2)=0$ and
$\epsilon(x_3)=0$.  Reducing (8.3) modulo two and retaining its first-order
terms at $u=v=1$ gives

\[
 \epsilon(x_0)=\epsilon(x_1)=\epsilon(x_2)\pmod2.
\]

Therefore all three augmentations are even.  In particular:

> **Proposition 8.1 (fixed-handlebody primitive-cuff obstruction).** In the
> source-locked common-whisker ordered-thimble model, no closed chain of exact
> equivariant square zero has odd $B_0$-duplicate coefficient.  Thus a cuff
> using one primitive $B_0$ matching pair cannot be produced by these
> thimble-chain operations.

This proposition is a `formal` statement about the encoded two-skeleton, not
a smooth nonexistence theorem.  A Niu realization can still use a new
cancelling handle pair, a different handlebody, or an embedded cuff not
captured by the thimble-chain model.  It does show that enlarging the old
coefficient boxes is no longer a sensible next step.

There is also a useful homological localization.  Any spherical class in
$Y$ has zero $A$-coefficient, since projection to $T^2$ kills $\pi_2(Y)$.
Writing such a class as

\[
 z=bB+\sum_i c_iE_i
\]

gives $z^2=-\sum_i c_i^2$.  Hence a square-zero sphere has class $bB$, and if
it is disjoint from $\Sigma$ then $0=z\cdot\Sigma=2b$, so it is
nullhomologous.  Consequently an exterior-only realization of either framed
cuff must use a nullhomologous (possibly knotted) sphere; an essential ruling
fibre cannot be hidden in the exterior.  This does not obstruct the
central-slice model, whose cuffs meet the slice cleanly, but it rules out the
simplest attempted construction.

The most literal attempted repair also fails.  A square-$-2$ spherical root
orthogonal to $\Sigma$ is, up to sign, of the form

\[
 E_i-E_j\quad\hbox{or}\quad B-E_i-E_j.
\]

Every such root pairs algebraically trivially with the ruling class $B$.
Tubing the $B_0$ matching sphere once to a ruling sphere therefore cannot
remove its exceptional coefficients, and the resulting class is not square
zero.  A picture with one geometric matching-sphere/ruling-fibre
intersection would in any case have to contain compensating intersections.
This rules out the one-tube proposal, not a construction using the
exceptional sections themselves.

### 8.2 The transported $B_0$ pair and its exact section incidence

The relevant four-section lift is Hamada's type $\mathrm{II}A$ lift, not
type $\mathrm{I}A$:

\[
 t_{\delta_1}t_{\delta_2}t_{\delta_3}t_{\delta_4}
 =t_{B_{0,1}}t_{B_{1,1}}t_{B_{2,1}}t_{C_1}
  t_{B_{0,2}}t_{B_{1,2}}t_{B_{2,2}}t_{C_2}.       \tag{8.4}
\]

It gives four disjoint $(-1)$-sections $E_1,\ldots,E_4$ after blowing up
the four base points.  The two raw curves $B_{0,1}$ and $B_{0,2}$ are not the
matching pair.  Baykur--Hamada first Hurwitz-move the second $B_0$ factor
through the rest of its block and define

\[
 B'_{0,2}
 =t_{C_2}^{-1}t_{B_{2,2}}^{-1}t_{B_{1,2}}^{-1}(B_{0,2}).              \tag{8.5}
\]

Their Appendix A states in text that $B_{0,1}$ and $B'_{0,2}$ are disjoint.
This is the source input used here; no disjointness is inferred from the
drawing.

There is an exact independent check of what happens under capping.  Cap
$\delta_3,\delta_4$ and put

\[
 K=t_{B_1}t_{B_2}t_C,\qquad J=t_{B_0}K.
\]

Baykur's source states that $B_{j,i}$ descends to $B_j$ and $C_i$ to $C$
under this cap.  Thus (8.5) descends to $K^{-1}(B_0)$.  Faithful raw-$B_6$
calculation gives

\[
 t_{K^{-1}(B_0)}\ne t_{B_0}quad\text{in }\operatorname{Mod}(\Sigma_2^2),
                                                               \tag{8.6}
\]

whereas the calibrated closed genus-two model gives equality after also
capping $\delta_1,\delta_2$.  Equivalently, the latter equality follows from
$[J,t_{B_0}]=1$ in $\operatorname{Mod}(\Sigma_2)$; it must not be used before
the final two caps.

The boundary labels are fixed without reading them off a picture.  In the
same Baykur--Hamada source, the mod-$2$ classes of the transported pair are

\[
 [B_0]=\alpha_1+\alpha_2+\delta_1+\delta_2+\delta_3,
 \qquad
 [B'_0]=\alpha_1+\alpha_2+\delta_3,                \tag{8.7}
\]

so their difference is $\delta_1+\delta_2$.  In the closed genus-two fibre
the disjoint curves are isotopic and hence cobound a unique annulus.  Its
preimage before the four caps is planar.  Equation (8.7), together with
$\delta_1+\delta_2+\delta_3+\delta_4=0$, leaves two possible boundary pairs
for that planar side: $\{\delta_1,\delta_2\}$ or
$\{\delta_3,\delta_4\}$.  The second possibility would make the curves
isotopic after capping $\delta_3,\delta_4$, contradicting (8.6).  Therefore

\[
 \boxed{B_{0,1},B'_{0,2},\delta_1,\delta_2
        \text{ bound a }\Sigma_0^4.}               \tag{8.8}
\]

The complementary component is a $\Sigma_1^4$ containing
$\delta_3,\delta_4$.  This also identifies a typographical problem in the
published sentence saying that the pair cobounds two copies of
$\Sigma_1^4$: their Euler characteristics cannot sum to that of
$\Sigma_2^4$; (8.8) gives the compatible $\Sigma_0^4\sqcup\Sigma_1^4$
decomposition.

Choose the annular isotopy after capping so that the two cap centres
$p_1,p_2$ occur at distinct parameter values.  The matching sphere $R$
obtained from the two Lefschetz thimbles and this isotopy then satisfies

\[
 R^2=-2,\qquad R\cdot\Sigma=0,\qquad
 |R\cap E_1|=|R\cap E_2|=1,\qquad
 R\cap(E_3\cup E_4)=\varnothing.                  \tag{8.9}
\]

Indeed, the thimbles avoid all four sections, and the annular trace crosses
a section exactly when it crosses that section's cap centre.  Statement
(8.8) therefore proves (8.9) geometrically.  Independently, the lattice
audit gives a consistency check: every spherical square-$-2$ class
orthogonal to $\Sigma$ is one of the $24$ roots
$\pm(E_i-E_j)$ or $\pm(B-E_i-E_j)$ and has exactly two unit section
pairings.

### 8.3 The two-unit correction, relative disk by relative disk

Put the equatorial reference fibre between the two crossing parameters in
the annular isotopy.  Then

\[
 R=D_1\cup_{B_0}D_2,
\]

where each $D_i$ is a Lefschetz thimble continued by a product annulus, has
relative framing $-1$, and meets exactly the corresponding section $E_i$
once.  If $\epsilon_i=D_i\cdot E_i\in\{\pm1\}$, resolve that intersection
after orienting the section as $\epsilon_iE_i$.  The resulting proper disk
$\widehat D_i$ has the same boundary $B_0$ and

\[
 \widehat D_i^{2}\big|_{\partial}
 =D_i^2+E_i^2+2D_i\cdot(\epsilon_iE_i)
 =-1-1+2=0.                                       \tag{8.10}
\]

The two resolutions are disjoint and away from the equator, so

\[
 \widehat R=\widehat D_1\cup_{B_0}\widehat D_2
\]

is an embedded square-zero sphere which retains the clean $B_0$ equator.
It also meets the reference fibre in one additional transverse point in
each hemisphere.  These points can be moved, through disjoint arcs in
$\Sigma\setminus B_0$, to any prescribed small disks: in the standard local
model for a transverse surface intersection, dragging the intersection
along an arc is an ambient isotopy supported in a neighbourhood of that arc.
This changes neither the equatorial clean intersection nor the relative
framings in (8.10).

The point of (8.10) is stronger than the total equality
$\widehat R^2=0$.  Let $n$ be the normal vector to $\widehat R$ along $B_0$
which lies in $T\Sigma$ and is normal to $B_0$.  The obstruction to extending
$n$ across either hemisphere is precisely its relative normal Euler number.
Both vanish by (8.10), so $n$ extends to a nowhere-zero normal field on
$\widehat R$.  The two small push-offs in the directions $\pm n$ are
disjoint framed cuff spheres $S_+,S_-$ whose clean intersections with
$\Sigma$ are the two boundary copies $B_0^+,B_0^-$ of the pair of pants
$P$.  Each cuff has one extra transverse intersection in each hemisphere.

### 8.4 Adapted barbell neighbourhood and the extension

We use the following elementary relative-neighbourhood lemma.

> **Adapted barbell lemma.**  Suppose two disjoint square-zero spheres have
> relative-framing-zero hemispheres along clean intersection curves
> $c_+,c_-$ in an oriented surface $\Sigma$, and these curves, together with
> $\delta$, bound a pair of pants $P\subset\Sigma$.  A framed arc in $P$
> from one cuff to the other has a regular neighbourhood diffeomorphic to
> the thickened model barbell.  The parametrization may be chosen so that
> its active $t=y=0$ surface slice is $P$.  Any additional transverse
> intersections placed one in each cuff hemisphere may simultaneously be
> put in off-equatorial disks contained in cuff neighborhoods on which a
> relative representative of the model barbell diffeomorphism is the
> identity.

To see this, take a regular neighbourhood in $P$ of
$c_+\cup a\cup c_-$, where $a$ is the connecting arc; this is $P$.  The
relative zero framings identify the two cap neighbourhoods with the standard
hemispherical cuff neighbourhoods, and the tubular-neighbourhood theorem
extends the identification over the framed bar.  A diffeomorphism of each
hemisphere relative to its equator moves its distinguished transverse point
off the active annuli.  In the based-ball model the endpoint fixes both cuff
spheres pointwise.  Its normal derivative on a cuff is a map
$S^2\to GL^+(2,\mathbb R)\simeq S^1$ and is therefore null-homotopic.
Relative tubular-neighborhood straightening makes the representative
literally the identity on smaller cuff neighborhoods.  This proves the
relative statement, including preservation of the extra transverse disks,
without inferring an open collar from the limiting $y$-levels.

Apply the lemma to $S_+,S_-$ and the pair of pants from Section 8.  The
intersection of the resulting barbell neighbourhood with $\Sigma$ has one
active component $P$ and four off-equatorial inactive disk components on
whose open neighborhoods the implanted map is the identity.  Hence the
implantation preserves $\Sigma$ setwise.
On $P$, the signs of Niu's point-push follow the boundary orientations;
after regluing the two $B_0$ boundaries its surface restriction is exactly

\[
 t_\delta t_{B_0}^{-2}.                            \tag{8.11}
\]

The twist $t_{B_0}$ already has a product-framed extension by Matsumoto
monodromy.  Composing the implantation with its square produces an
orientation-preserving product-framed pair diffeomorphism restricting
exactly to $t_\delta=d$.  Consequently

\[
 \boxed{E=\mathbb Z.}                              \tag{8.12}
\]

This extension is necessarily ruling-changing by the theorem in Section 5,
and it cannot be represented by a pair symplectomorphism by Section 6.  Thus
the positive result is compatible with both earlier obstructions.

## 9. Verdict and evidence boundary

### Proved

* The four explicit pair-disjoint roots generate the entire allowed
  $W(D_4)$ homology action, so it can be cancelled without changing the
  exponent or the surface restriction.
* The secondary and blow-up point-shift factors have ruling-preserving pair
  representatives with trivial unmarked surface restriction.
* There is an infinite family of pairwise non-isotopic homologically trivial
  pair maps fixing $\nu\Sigma$ pointwise and having no ruling-preserving
  representative.  Thus literal $K\subseteq\mathcal R$ is false, but every
  displayed counterexample has trivial framed boundary restriction.
* The exceptional-sphere $d_3$ relation kills the minimal symmetric Dax value
  of these maps after blow-up.  Their nontriviality is instead detected by
  Shevchishin's blow-up-stable symplectic-form components.
* Every symplectic pair map centralizes $J$; hence no nonzero $d^m$ has a
  symplectic pair extension.
* The smooth nonzero extension must move the **absolute** component of the
  cohomologous symplectic-form space.  Boundary-trivial relative
  barbells can then normalize its based minimal Dax coordinate to zero.
* A section-stabilizing $\Gamma_\square$ class has Dax value zero, and the
  converse holds once the image section shares the fixed geometric-dual
  sphere.  The attempted common-dual upgrade stops at an uncontrolled
  rel-boundary meridional-disk isotopy problem in $T^2\times D^2$.
* In the fixed ordered-thimble handlebody, exact equivariant square zero
  forces even $B_0$-duplicate multiplicity.  Hence the primitive Niu cuff is
  unavailable in that model; this is a formal algebraic obstruction, not a
  global smooth nonexistence theorem.
* Tubing the matching sphere once to a ruling sphere cannot supply the
  square-zero correction, by the exact spherical-class calculation.
* The published transported $B_0$ pair bounds a $\Sigma_0^4$ containing
  exactly $\delta_1,\delta_2$.  Its matching sphere therefore meets exactly
  $E_1,E_2$, once each.
* Resolving one incident section into each matching hemisphere changes each
  relative framing from $-1$ to $0$.  The resulting parallel cuffs and a bar
  in $P$ give an adapted Niu implantation whose extra intersections with
  $\Sigma$ lie in polar identity collars.
* The implantation restricts to $d^{\pm1}$ times an extendible $B_0$ power.
  Consequently $E=\mathbb Z$, and every power-twisted Matsumoto double is
  orientation-preservingly diffeomorphic to the untwisted double as an
  unmarked four-manifold.

### Not proved

* a classification of the full surface-restriction image of
  $\Gamma_\square^\Sigma$;
* a bisection-relative meridional-disk straightening theorem strong enough to
  resume the stopped common-dual route;
* that an arbitrary pair map with identity unmarked surface restriction has
  literally identity framed boundary action without a separate
  normal-framing check (the explicit barbells in (4.6) do fix the framed
  neighbourhood pointwise);
* a symplectic or standard-ruling-preserving representative of the nonzero
  extension (the earlier obstructions exclude both); or
* an equivalence carrying the displayed fiber-sum necks, fibrations, or
  sections of the power-twisted doubles to one another.

The deterministic lattice and claim-boundary artifact is
[`matsumoto_homology_kernel.json`](../search/matsumoto_homology_kernel.json).
It is regenerated by
[`generate_matsumoto_kernel.py`](../scripts/generate_matsumoto_kernel.py) and
has malformed-record rejection tests in
[`test_matsumoto_kernel.py`](../tests/test_matsumoto_kernel.py).  The geometric
arguments above are ordinary mathematical proofs, not claims of Lean
formalization.

## 10. Source locks

| Source | Local object | SHA-256 |
|---|---|---|
| Shevchishin, *Secondary Stiefel--Whitney class and diffeomorphisms of rational and ruled symplectic 4-manifolds*, arXiv:0904.0283 | `tmp/matsumoto_total_space_sources/shevchishin_2010/ti-c1-final.tex` | `0a4a698c4a1704fd4a8545c246bbd798e4c1ab94726841ed426a36600280fe81` |
| Lin--Wu, *Infinite connected components of the space of symplectic forms on ruled surfaces*, arXiv:2507.14636 | `tmp/matsumoto_kernel_sources/lin_wu_2025/main0706.tex` | `daa22ae346413251474a7f5e53b0fc44e33c8fa3a810c10b4c320b010d23c411` |
| Lin--Wu--Xie--Zhang, *Dax invariants, light bulbs, and isotopies of symplectic structures*, arXiv:2501.16083v5 | `tmp/matsumoto_kernel_sources/lin_wu_xie_zhang_2026.eprint` | `4a7ceb5dd705b45888fbe5e35c60d573058a18830a1f5a3da489ca547f512721` |
| McDuff--Opshtein, *Nongeneric J-holomorphic curves and singular inflation*, arXiv:1309.6425 | `tmp/matsumoto_kernel_sources/mcduff_opshtien_2013.eprint` | `4c110a45a10924cddc5293c00e96435e38f875e6ae65360a0eb16588623f9aee` |
| Niu, *Mapping class groups of 4-manifolds via barbell diffeomorphisms* | `tmp/matsumoto_extension_sources/niu_2024.pdf` | `ffcc472b98dc3db36728131cfcc20f482afddbad73127c3d5e4fc8ae1f1fbf54` |
| Hamada, *Sections of the Matsumoto--Cadavid--Korkmaz Lefschetz fibration*, arXiv:1610.08458 | `tmp/current_goal_sources/hamada_2016.eprint` | `b08d817c59108a4115f7394bb0f8e4312bf7f4e1ededa0c6982e03ebc35029e9` |
| Baykur, *Small symplectic Calabi--Yau surfaces and exotic 4-manifolds via genus-3 pencils*, arXiv:1511.05951 | `tmp/current_goal_sources/baykur_2022.eprint` | `c2486471bab9d277eb65bb77a5834ba2859714bde73040fad419cb1433a9f017` |
| Baykur--Hamada, *Lefschetz fibrations with arbitrary signature*, arXiv:2010.11916 | `tmp/current_goal_sources/baykur_hamada_2024/source.tar` | `5e4ba3f535b291363c9f881fa10fb5efa7794318083d640a77ab0b8a7eaafcd4` |
| Hamada--Hayano, *Topology of holomorphic Lefschetz pencils on the four-torus* | `tmp/matsumoto_total_space_sources/agt_2018_sections.pdf` | `f69f79d77332286cdf9f9087b6e873cbeaf2ce13808d5726e60d47bc533f3109` |
| Lee--Serván, *Infinitely many Lefschetz pencils on ruled surfaces*, arXiv:2602.10051 | `tmp/current_goal_sources/lee_servan_2026.eprint` | `cb576316cae571a2778d68379d067ed59b3d1ef782905919a01c53ab319321f2` |
