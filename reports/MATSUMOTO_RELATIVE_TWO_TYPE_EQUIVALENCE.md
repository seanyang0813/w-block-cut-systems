# The boundary-marked paired two-types agree

Date: 2026-10-21. Status: `exact_external`: ordinary obstruction and
arithmetic proofs supported by exact INTEGER relative cocycles and
independently replayed coefficient-27 fillings. Source geometry and the
ordinary arguments still require specialist review. This is not a Lean
geometric theorem, a full boundary-pair homotopy equivalence, or a
diffeomorphism theorem.

**Primary-pairing follow-up:** the
[integral boundary-splitting argument](MATSUMOTO_PRIMARY_RELATIVE_PAIRING.md)
now proves that suitable boundary-compatible two-type maps can also
match the PRIMARY relative pairing. It uses a separately replayed
GLOBAL integer free-plus-trivial boundary module and the explicit
finite-group clause of Proposition 7.7. The secondary Hermitian orbit
obstruction remains uncomputed; full boundary-relative homotopy and
smooth/ambient equivalence remain open.

**Full relative-homotopy follow-up:** the
[cohomological even-transport argument](MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md)
now combines primary realization, parity removal and integral cohomology
lifting to annihilate the secondary orbit for THIS PAIR. It extends the
native boundary identity to an actual homotopy equivalence of the pieces.
This supersedes the preceding boundary-homotopy frontier, not the separate
smooth, ambient or proper-section-disk limitations.

## 1. Strongest result

Keep the ACTUAL Matsumoto disk pieces $Z_0,Z_{-3}$, their common native
$G=C_3^2$, boundary $Y=\Sigma_2\times S^1$, modules
$M_s=\pi_2(Z_s)$, pairings $B_s$ and full native inclusions
$j_s:H_2(\widehat Y;\mathbb Z)\to M_s$. Let

\[
\kappa_s^\partial\in H^3(BG,Y;M_s)
\]

be their relative first $k$-classes, with the SAME based map $Y\to BG$.
As usual this relative cohomology means the mapping-cylinder pair of
that map, not a literal inclusion in a prechosen $BG$.

**Theorem.** There is an ORIGINAL integer $\mathbb Z[G]$-isomorphism
$L:M_0\to M_{-3}$ with

\[
\boxed{Lj_0=j_{-3},\qquad L^tB_{-3}L=B_0,
\qquad L_*\kappa_0^\partial=\kappa_{-3}^\partial.}
\]

Any prescribed integral isometry of the previously identified fixed
quotients may still be imposed. The global map exists by the arithmetic
patch below; no explicit global integer isometry matrix is asserted.

**Geometric interpretation at exactly this level.** There is a
two-type equivalence $\Phi:P_2(Z_0)\simeq P_2(Z_{-3})$ inducing the native
identity on $G$ and $L$ on $\pi_2$, such that, for the actual boundary
inclusions $i_s$ and Postnikov maps $c_s$,

\[
\boxed{\Phi\,c_0i_0\simeq c_{-3}i_{-3}.}
\]

An absolute homotopy equivalence $f:Z_0\simeq Z_{-3}$ can realize this
paired $\pi_2$ map and projected boundary compatibility. We do NOT prove
$fi_0\simeq i_{-3}$ as maps to the actual target piece. Proper section
disks, higher relative realization and smooth/ambient equivalence remain
separate. The withdrawn closed-$W_n$ diffeomorphism claim stays withdrawn.

In particular the ACTUAL obstruction class left in
$(C_3)^5/\operatorname{im}\tau$ by the
[finite translation reduction](MATSUMOTO_BOUNDARY_TWO_STAGE_REDUCTION.md)
is ZERO for this pair. Computing the entire automorphism translation
subgroup is no longer necessary for that conclusion; its full value is
not classified here.

## 2. Build actual integral relative cocycles

Use the [source boundary representatives](MATSUMOTO_BOUNDARY_ANNULUS_RECONSTRUCTION.md),
not an arbitrary map with the same cover homology. Write $P_*$ for the
tensor cyclic free resolution, and $D_*^Y$ for the product boundary
complex. Choose the common augmentation-preserving comparison
$q_*:D_*^Y\to P_*$ with one-skeleton routes

\[
y_1\mapsto0,\quad y_2\mapsto e_x,\quad y_3\mapsto e_y,
\quad y_4\mapsto e_x+x e_y,\quad\eta\mapsto0.
\]

An exact integer unit minor fills $q_2$; its four mixed-face columns
are zero, so $q_3=0$. All comparison chain squares are checked over
$\mathbb Z$. This realizes the fixed map to $BG$ factoring through the
surface. Augmentation-preserving comparisons into a free resolution
are unique up to chain homotopy, as required for the common relative
cohomology identification.

Let $\alpha_{1,s},\alpha_{2,s}$ be the already certified integral
cellular comparisons $P_{\le2}\to C_*(\widetilde Z_s)$, and $I_{*,s}$
the actual boundary representative. Choose an equivariant INTEGER map
$H_{1,s}$, using a rank-28 unit cellular minor, with

\[
D_{2,s}H_{1,s}=I_{1,s}-\alpha_{1,s}q_1.
\]

Define

\[
\varphi_s=\alpha_{2,s}q_2+H_{1,s}D_2^Y-I_{2,s}.
\]

It lands in the whole integral cycle lattice $M_s$, and
$\varphi_sD_3^Y=0$ exactly. The relative cocycle on the mapping cone is

\[
\boxed{K_s=(\alpha_{2,s}d_3^P,\ \varphi_s).}
\]

The absolute component is precisely the canonical cellular generator,
not a renamed generator of the same cyclic group. Both components are
checked as INTEGER source cochains before any reduction. This is the
relative construction of [Conway--Kasprowski, Construction 3.1](https://arxiv.org/pdf/2510.18796),
with the displayed homotopy sign fixed by the equation for $H_1$.

## 3. Why coefficient 27 detects the actual differences

The ordinary dimension-shifting proof in
[the boundary two-stage report, Section 2](MATSUMOTO_BOUNDARY_TWO_STAGE_REDUCTION.md#2-integral-cohomology-proof)
gives these groups independently of Smith invariant calculations.
A [subsequent targeted audit](MATSUMOTO_RELATIVE_K_INPUT_AUDIT.md) also
directly certifies exactness of BOTH encoded integral cellular heads by
unit-minor inverses and full integer rank factorizations, with no normal-form
solver called in replay. With the stated native product-boundary action,

\[
H^2(G;M_s)=0,\qquad
H^2(Y;M_s)=\mathbb Z^{289}\oplus(C_3)^5,\qquad
H^3(G;M_s)=C_9.
\]

The relative exact sequence therefore presents $H^3(BG,Y;M_s)$ as an
extension of $H^2(Y;M_s)$ by a subgroup of $C_9$. Its torsion is
$3$-primary and annihilated by 27. Indeed, nine times a torsion element
lies in the kernel torsion, which is killed by three. Consequently
reduction to coefficient $M_s/27$ is injective on this torsion: its
kernel is $27H^3$, whose intersection with torsion is zero. The group
is finitely generated, as is also evident from the finite-rank
cochains in these degrees.

The rational cover evaluation of the relative class is the native $j_s$,
up to the common sign. Finite-cover transfer makes that evaluation
rationally injective. Thus an ACTUAL equivariant comparison fixing $j$
has torsion relative-class difference, so a coefficient-27 filling
proves equality of the actual classes. The same argument holds over
$\mathbb Z_3$. This is why finite fillings suffice here; it is NOT a
claim that an arbitrary finite cocycle or filling lifts integrally.

## 4. Five actual maps preserve the relative class

First take the explicitly constructed integer first average

\[
T_0=j_1p_0+L_{81}(1-j_0p_0),\qquad
T=\frac19\sum_{g\in G}\rho_1(g)^{-1}T_0\rho_0(g).
\]

It is an ACTUAL integer $G$-map fixing the boundary, invertible at three,
and has pairing defect divisible by nine. It is not yet paired and need
not be unimodular over $\mathbb Z$.

Also take the four ACTUAL rational maps integral at three

\[
q_{i,\eta_0}=1+(\eta_0-1)P_i,\qquad
\eta_0=(-5+3\zeta)/7,
\]

on the target piece. The projections are those of the certified norm
lines in the original source lattice, with the four native character
labels retained. The separate checker reconstructs them from their two
line vectors and the original Gram matrix. It verifies exact character
and small-form/unit equations, vanishing on the native radical, and
$3$-integrality of each map and inverse. These are not finite points
assumed to lift.

For each map $A$, the new witness supplies degree-two cone cochains
$(\beta,\psi)$ satisfying

\[
A K_{\mathrm{source}}-K_{\mathrm{target}}
=\delta_{\mathrm{Cone}}(\beta,\psi)\pmod{27}.
\]

The independent replayer evaluates the two equations as group-ring maps:

\[
\beta d_3^P=A\kappa_{\mathrm{source}}-\kappa_{\mathrm{target}},
\qquad
\beta q_2-\psi D_2^Y=A\varphi_{\mathrm{source}}-\varphi_{\mathrm{target}}.
\]

ALL five succeed. By Section 3 this proves

\[
T_*\kappa_0^\partial=\kappa_{-3}^\partial,
\qquad
q_{i,\eta_0*}\kappa_{-3}^\partial=\kappa_{-3}^\partial
\quad(i=1,2,3,4),
\]

integrally for $T$ and over $\mathbb Z_3$ for the four correction maps.

## 5. Preserve the class through the paired correction and global patch

**Polar correction.** The quotient polar lift has difference from
identity factoring $M\to F\to M$ through a free module, with its FIRST
map killing $jR$. The
[relative free-coefficient lemma](MATSUMOTO_BOUNDARY_ANNULUS_RECONSTRUCTION.md#6-a-useful-relative-class-invisibility-lemma-for-the-next-comparison)
therefore makes that correction invisible to $\kappa^\partial$.
Correcting $T$ gives an actual PAIRED native-boundary $\mathbb Z_3[G]$
isomorphism $\ell_3$ preserving the relative class.

**Whole principal families.** The previous
[Cayley-parameter proof](MATSUMOTO_CELLULAR_LOCAL_GLOBAL_REDUCTION.md#2-one-local-generator-is-enough-for-a-proved-reason)
shows $\eta_0$ topologically generates the entire norm-one group
$\eta\equiv1\pmod{\lambda^3}$. The chosen norm-line lifts form a
continuous group homomorphism. Their relative-class differences are
torsion; congruence modulo 27 detects them by Section 3, so their
relative-class stabilizer is closed. The independently checked generator
therefore proves that EVERY principal correction in each of these four
chosen families fixes $\kappa^\partial$. No statement about all possible
lifts of the same quotient isometry is used.

**Prescribed fixed action.** The previous fixed-quotient normalization
is supported on a free nondegenerate $\mathbb Z_3[G]^8$ summand. Its
projection kills the radical, so it too satisfies the relative
free-coefficient lemma. An arbitrary chosen integral fixed action can
therefore be imposed without changing the relative class.

**Global patch.** Repeat the
[proved special-unitary/conductor patch](MATSUMOTO_CELLULAR_LOCAL_GLOBAL_REDUCTION.md#4-carry-a-local-cellular-action-through-the-global-patch),
now at depth $27\mathfrak f$ instead of $9\mathfrak f$.
The principal corrections first make the local determinants exact
global roots, without changing the relative class. Approximate ONLY
in the special unitary groups, retaining denominator primes, radical
marks and Hom shears. The old deeper-level full-unitary determinant
obstruction remains true; it is not bypassed or contradicted.

The conductor inverse images then supply an ORIGINAL integer paired
isomorphism $L$ congruent to the corrected $\ell_3$ modulo $27M_{-3,3}$.
Both fix $j$, so their relative-class difference is torsion. Section 3
and this congruence make that difference zero after completion at three.
The integral difference is also torsion and $3$-primary, so completion
is injective on it. Completion commutes with this cohomology by flatness
and the finite-rank cochains in each relevant degree. Hence the difference
is zero integrally. This proves the theorem.

The arithmetic approximation, procyclic and geometric arguments are
ordinary proofs, not statements mechanically proved by five finite
fillings or by the Lean build.

## 6. Exact geometric consequence and the next obstruction

Relative first-$k$ equality gives the stated boundary-compatible
two-type map by
[Conway--Kasprowski, Theorem 1.1](https://arxiv.org/pdf/2510.18796).
The existing integral two-spine realization gives an absolute homotopy
equivalence realizing $L$; its two-type map can be taken to be the one
just obtained. The uniqueness for fixed $L$ follows also from
$H^2(G;M_{-3})=0$.

Equivalently, for suitable CW models of the ACTUAL boundary pairs,
their Corollary 1.3 gives a map from the source three-skeleton together
with its boundary into the target, extending the native boundary
identity and inducing the prescribed $\pi_1,\pi_2$ maps. This is NOT an
extension over the remaining relative four-dimensional data.

Do not call this vanishing of every obstruction in *4-manifolds with a
given boundary*. That paper's primary relative pairing and secondary
realization issues still need to be treated. Its convenient Theorem 1.1
has the failed boundary-dual-zero hypothesis here (rank 21), and its
Theorem 1.3 has a failed torsion-free-group hypothesis. A full
boundary-pair homotopy equivalence, smooth equivalence and ambient neck
equivalence do not follow automatically.

There IS a precise general criterion available for the next step.
The actual $M_s$ is the kernel of the degree-two map of a free
resolution head $(\Lambda^{17},\Lambda^4,\Lambda)$; extend it to a full
resolution by resolving this kernel. For $G=C_3^2$,
[Kasprowski--Powell--Ruppik, Proposition 6.1 and stable invariance Lemma 4.2](https://www.maths.gla.ac.uk/~mpowell/gamma-computations5.pdf)
give that $\Gamma(M_s)_G$ is torsion-free. This is their MODULE-level
result, not their closed-four-manifold classification theorem applied
to a manifold with boundary.

Consequently the finite-group hypothesis of
[Conway--Kasprowski, Theorem 2.8](https://arxiv.org/pdf/2510.18836)
does hold here. It reduces full boundary-identity homotopy extension
to the primary pulled-back relative pairing and secondary Hermitian
orbit obstruction for suitable boundary-compatible two-type maps.
Those are the two concrete next targets; neither is evaluated here.
This general theorem does not require the boundary-dual-zero hypothesis
that invalidated the convenient shortcut above.

The next meaningful target is therefore the RELATIVE realization
obstruction beyond the paired boundary two-type, not more homology,
absolute $k$-class, or first relative-$k$ profiles of this matched pair.

## 7. Verification package

- [Discovery producer](diagnostics/matsumoto_relative_cellular_class.py):
  exact integral sources and finite affine fillings at 27. The surface
  elimination unit ranks are $345,4,0$; the mixed part has $110,2,0$.
- [Bound witness](diagnostics/matsumoto_relative_cellular_witness.json):
  common $q_2$, both integer source cocycles and homotopies, and all five
  fillings; checksums bind the previous source/annulus/norm-line inputs
  and the actual first average.
- [Independent replay](diagnostics/matsumoto_relative_cellular_replay.py):
  imports no relative producer, cochain-system builder or affine solver.
  It reconstructs actual integer sources and actual maps, then checks
  both cone equations by direct precomposition on group-ring maps.
- Eight negative controls include a source integer change by 27 that
  finite reduction alone would miss, a certified nonzero-image filling
  alteration, an altered mixed filling, wrong modulus, malformed source
  comparison, wrong map label and unregistered schema.

Shared source and covered-surface primitives retain their disclosed
Smith dependencies. The new layer is not claimed dependency-free, and
the geometric/global theorem is not formally proved in Lean.
The [independent replay log](diagnostics/matsumoto_relative_cellular_replay_log.json)
records all five successful comparisons and the eight rejection controls.

```bash
uv run python reports/diagnostics/matsumoto_relative_cellular_class.py --summary
uv run python reports/diagnostics/matsumoto_relative_cellular_replay.py
```
