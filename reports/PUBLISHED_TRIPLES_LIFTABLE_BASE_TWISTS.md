# A concrete base Dehn twist with no liftable nonzero power

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`); specialist review outstanding. This interprets the
[relative boundary action](RELATIVE_PRIME_NECK_BOUNDARY_ACTION.md) in
the language of liftable BASE mapping classes. It is not a new
classification or a novelty claim.

## 1. Which braid groups and which boundary convention?

Let $f_{ij}:X_{ij}\to S^2$ be one of the four published fibrations
$R_iF_iF_j$, with $F_i=W_i$, $R_i=F_i^\phi$, $i,j\in\{1,2\}$,
as in the [source-native report](BAYKUR_KORKMAZ_PUBLISHED_TRIPLE_CUTS.md).
Let $\Delta_{ij}$ be its set of critical VALUES in the base.

Following Jackson, define

$$\operatorname{Br}(f_{ij})=
\{[b]\in\operatorname{Mod}(S^2,\Delta_{ij}):
\text{some representative admits a fiber-preserving lift}\}.$$

This is a subgroup of the mapping class group of the CRITICAL-VALUE
BASE. It is not the fiber mapping class group, the monodromy-factor
subgroup, or the hyperelliptic fiber-braid model $B_6$. The base here
has 21, 22, 23 or 24 marked critical values.

There is an important source convention over a DISK. Jackson's
Definition (2.5) requires the lifted total-space diffeomorphism to fix
the ENTIRE horizontal boundary pointwise. Write $\operatorname{Br}_\partial(E)$
for that group. For comparison write $\operatorname{Br}_{\mathrm{free}\partial}(E)$
for the group allowing arbitrary fiberwise action on that boundary,
while the base map is still fixed near its boundary. These groups
must not be conflated. The relative report's $D_i$ belongs to the
second category, not the first: its boundary fiber map is the
nonseparating twist $t_i$, which acts nontrivially on fiber homology.

## 2. A simple curve supporting the base motion

Work first in the two-block base disk of $E_i=E(F_iR_i)$. Let
$\nu_i$ be the number of factors in $F_i$: $\nu_1=7$, $\nu_2=8$.
The selected twist $t_i=t_{\phi(\beta_i)}$, with
$\beta_1=x_4$, $\beta_2=B_2$, is a factor of $R_i$.

Make one fixed cyclic path change INSIDE the $R_i$ disk to put that
factor last. The product of $R_i$ is central, so this is pure
Hurwitz transport and preserves its native neck and the outer marking.
In these reference paths the two-block tuple is

$$U=(u_1,\ldots,u_{N-1},t_i),\qquad N=2\nu_i,\qquad
\operatorname{prod}(U)=t_\delta^2.$$

Let $\Gamma_i$ be the simple base circle enclosing the first $N-1$
critical values, but not the selected last critical value. Thus it
surrounds ALL $F_i$ values and all but one of the $R_i$ values:
13 points when $i=1$, 15 when $i=2$. This is a curve specified in
the CRITICAL-VALUE disk, not a curve guessed from a fiber diagram.

Its interior monodromy is

$$\mu_i=u_1\cdots u_{N-1}=t_\delta^2t_i^{-1}.$$

The positive full twist on those $N-1$ base strands conjugates their
whole factor tuple by $\mu_i$. Since $t_\delta^2$ is central, this
is conjugation by $t_i^{-1}$; the last factor $t_i$ is also fixed
by that conjugation. Consequently the entire local monodromy
representation transforms by simultaneous conjugation by $t_i^{-1}$.

With the forward Hurwitz convention of the project and Jackson's
precomposition action, the inverse base twist

$$\boxed{b_i=T_{\Gamma_i}^{-1}}\tag{1}$$

therefore has a boundary-FREE local lift whose boundary fiber action
is $t_i$. One way to realize it is global fiber relabeling by $t_i$
followed by the full-twist Hurwitz normalization on the first $N-1$
factors. Use the boundary-gauge normalization from the relative report
to make the latter map the identity near the outer boundary.
The based naturality equation is
$\rho\circ(b_i)_*=t_i\rho t_i^{-1}$, so both the sign and the
boundary action are accounted for. Using the opposite base-action
convention inverts (1), changing none of the power obstructions below.

This permits the automorphism $D_i$ of the relative report to be
chosen over a SINGLE inverse base Dehn twist, rather than an
unspecified complicated braid. It does not assert that $b_i$ is
liftable in Jackson's boundary-fixed disk sense.

## 3. Strict disk nonliftability

Let $C$ be the native base circle enclosing all $R_i$ critical values.
Then $N_i(k)=D_i^kN_i(0)$ is the inverse-image neck of $b_i^k(C)$.
The outer boundary-inclusion kernel of that neck is

$$K_i(k)=T_v^kL(F_i),\qquad v=[\phi(\beta_i)],$$

and these kernels are distinct for all signed $k$, as proved in the
relative report. A boundary-FIXED local lift of $b_i^m$ would take
$N_i(0)$ to $N_i(m)$ while acting identically on that boundary kernel,
which is impossible for $m\ne0$.

This also rules out lifts for ANY representative of the same base
mapping class. Isotopic regular base circles, by an isotopy avoiding
the critical values and the outer boundary, have ambiently isotopic
inverse-image necks relative to the outer boundary: lift a supporting
vector field in the regular fibration and extend by zero near the
critical fibers and outer collar.

Thus the cyclic subgroup $C_i=\langle[b_i]\rangle$ is infinite and

$$\boxed{C_i\subset\operatorname{Br}_{\mathrm{free}\partial}(E_i),\qquad
C_i\cap\operatorname{Br}_\partial(E_i)=\{1\}.}\tag{2}$$

In particular the boundary-fixed group has infinite index even in
the larger boundary-free group. This quantifies a genuine boundary
MARKING distinction, not an untracked central framing ambiguity.

## 4. No nonzero power lifts after attaching the fixed prime cap

Attach $F_j$ to $E_i$ with the native marked gluing. Extend $b_i$ by
the identity over its base disk, obtaining a class
$\overline b_{ij}\in\operatorname{Mod}(S^2,\Delta_{ij})$.
The base curve $\Gamma_i$ remains essential: it separates its 13 or
15 enclosed values from the selected value and all $F_j$ values.

Any global lift of $\overline b_{ij}^{\,m}$ would carry the native
inner neck $N_i(0)$ to $N_i(m)$. The latter's two ACTUAL complementary
groups are $\{\mathbb Z^2,G_{ij}(m)\}$, where

$$\begin{array}{c|cc}
 &m=0&m\ne0\\\hline
i=j&G_{ii}(0)=\mathbb Z^2&G_{ii}(m)=\mathbb Z\oplus\mathbb Z/|m|\\
i\ne j&G_{ij}(0)=\mathbb Z&G_{ij}(m)=\mathbb Z/(4|m|).
\end{array}$$

The unordered free-rank pairs are $(2,2)$ versus $(2,1)$ in the
repeated cases, and $(2,1)$ versus $(2,0)$ in the mixed cases.
Thus NO $m\ne0$ can have a global lift, even without requiring
preservation of the section. The same regular-circle isotopy argument
makes this independent of the representative of the base mapping class.

Only FIRST HOMOLOGY ranks of these actual sides are needed here;
the stronger displayed fundamental-group calculations are not a
dependency of the obstruction. The separate
[homology-only proof](HOMOLOGY_RANK_JUMP_PRIME_CUTS.md) derives those
ranks directly from the integral vanishing lattices without an
abelian fundamental-group hypothesis.

It follows that

$$\boxed{\langle\overline b_{ij}\rangle
\cap\operatorname{Br}(f_{ij})=\{1\}.}\tag{3}$$

In particular the cosets $\overline b_{ij}^{\,m}\operatorname{Br}(f_{ij})$
are pairwise distinct, and

$$\boxed{[\operatorname{Mod}(S^2,\Delta_{ij}):
\operatorname{Br}(f_{ij})]=\infty.}\tag{4}$$

This is a construction of a particular cyclic nonliftability witness,
not a classification of the full liftable subgroup. Global
Hurwitz equivalence of unmarked fibrations does not imply liftability
of a PRESCRIBED base mapping class.

## 5. How this fits existing liftable-braid theory

Jackson's [Section 2, equations (2.5)--(2.10) and Theorem 2.1](https://arxiv.org/html/2510.04389v2#S2)
give precisely the disk boundary convention and the distinction
between stabilizing a based monodromy representation and stabilizing
its global conjugacy class over the sphere. Her Theorem 3.1 also
uses Auroux's central-factor lemma. The two viewpoints are compatible;
one must keep their boundary conditions distinct.

Moreover the infinite-index conclusion already lies within her
[Lemma 5.2](https://arxiv.org/html/2510.04389v2#S5) criteria. In the
three words containing $W_2$, its repeated $B_0,B_2,B_0,B_2$ cycles
have intersection at least two by their algebraic classes. In
$\widehat W_1$, the two literal $W_1$ blocks provide
$x_1,x_4,x_1,x_4$ with algebraic intersection of absolute value three.
Subsets of the original reference paths give the required spiders.
Thus (4) is not being promoted as a new general infinite-index result.
The present argument supplies the concrete large-subdisk Dehn twist
and explains its obstruction by embedded-neck complements and
peripheral boundary data.

The primary sources for the four factorizations and their group
calculations remain [Baykur--Korkmaz](https://arxiv.org/html/1510.00089v2),
as locked in the source-native report. No production code, certificate,
test or Lean theorem was changed for this deduction. In particular,
no fiber-$B_6$ computation is being substituted for a base-braid proof.

Fresh independent controls in the FREE GROUP of base meridians check
the partial full-twist action in both directions: 156 elementary
position moves for the 14-value disk, 210 for the 16-value disk,
with every local product and the full endpoint checked exactly.
They verify the algebraic action used in Section 2, not the geometric
lifting theorem, and are terminal diagnostics rather than saved
standalone Hurwitz certificates.
