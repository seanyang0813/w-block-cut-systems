# Normalized section-marked comparison: descent remains at the conductor

Date: 2026-10-21 (local). Status: `exact_external`: an ORDINARY arithmetic
existence proof with separate exact input certificates. Source geometry,
upstream arithmetic and the ordinary proof await specialist review. No
original-order section comparison, relative-$k$ realization, or geometric
disk equivalence is claimed. No global comparison matrix is constructed.

## 1. Strongest result and its boundary

Keep the actual $Z_0,Z_{-3}$ and their canonical section projections
$\mu_s:M_s\to\Lambda$, with $\Lambda=\mathbb Z[C_3^2]$. Set

\[
O=\mathbb Z[\zeta],\quad\lambda=1-\zeta,\quad
\Gamma=\mathbb Z\oplus O^4,\qquad \widetilde M_s=\Gamma M_s.
\]

Extend $\mu_s$ to the $\Gamma$-linear map
$\widetilde\mu_s:\widetilde M_s\to\Gamma$. Let
$R^{\mathrm{sat}}_s=\widetilde M_s\cap(j_sR\otimes\mathbb Q)$ and
$\widetilde K_s=\widetilde M_s/R^{\mathrm{sat}}_s$.

**Theorem.** There exists a GLOBAL paired $\Gamma$-isomorphism

\[
\boxed{\Phi:\widetilde M_0\longrightarrow\widetilde M_{-3},\quad
\Phi j_0=j_{-3},\quad
\widetilde\mu_{-3}\Phi=\widetilde\mu_0.}
\]

The native boundary mark and all deck-character labels are retained.
More precisely, its fixed-quotient isometry $T$ may be prescribed exactly
when it preserves the residual character $\beta_s$ described below:
$\beta_{-3}T=\beta_0$ in $\mathbb Z/3$. The identity between the checked
common fixed frames is admissible, proving the displayed existence.

At every rational prime $p\ne3$, normalization changes nothing. Thus the
ACTUAL section-marked paired diagrams over $\mathbb Z_p[G]$ are isometric,
including at $p=2$. At three the theorem presently gives only the
MAXIMAL-ORDER comparison, not a $\mathbb Z_3[G]$ comparison.

The original lattices remain encoded by finite conductor submodules. We
have NOT proved that $\Phi(M_0)=M_{-3}$. Consequently the original integral
section-marked comparison from the
[augmentation-lattice report](MATSUMOTO_SECTION_AUGMENTATION_LATTICE.md)
remains open. This is not a comparison of section disks or fibrations.

## 2. Exact saturation and the fixed residue that must not be omitted

Use the previously checked twelve-dimensional $O$-lattices $L_{s,\chi}$
with INTEGRAL scaled form $b_{s,\chi}=9h_{s,\chi}$, signature $(2,10)$,
and regular integer determinant $81$. Let $v_{s,\chi}$ be the projection
of the labeled section adjoint for the first native $g$ with $\chi(g)=1$.
The NEW exact source identities give, in all eight actual factors,

\[
\boxed{v_{s,\chi}=\lambda u_{s,\chi},\qquad
u_{s,\chi}\in L_{s,\chi},\qquad
b_{s,\chi}(u_{s,\chi},u_{s,\chi})=-2.}
\]

The vector $u_{s,\chi}$ is primitive. At three this follows from its unit
norm. Away from three, $\Lambda_p=\Gamma_p$ and $\lambda$ is a unit;
the original primitive augmentation embedding remains primitive in each
component. In particular $v$ has EXACTLY one factor of $\lambda$, not
zero and not two. Primitivity over $\Lambda$ did not justify assuming
primitivity after the nonflat normalization.

There is also a fixed-component residue, invisible in the rational
augmentation module. Let $a_s$ be the trivial/Fourier component of
$\widetilde\mu_s$. The actual saturated radical has

\[
a_s(R^{\mathrm{sat}}_s)=3\mathbb Z.
\]

In the certified saturated radical frame its row is $(-3,0,\ldots,0)$,
whereas the native fiber has value $-9$. Hence $a_s$ modulo three
descends to a character

\[
\beta_s:(\widetilde K_s)^G\longrightarrow\mathbb Z/3.
\]

Both actual fixed frames have the SAME Gram matrix and the SAME row
$\beta_s=(0,0,0,0,0,0,0,1)$. The residue is zero on the other four
character summands. It cannot be discarded just because the section
augmentation lattice has no rational fixed part.

The independent replay verifies the anchors by WHOLE native-coordinate
identities, not only their norms. Writing $H_s/9$ for the old normalized
basis and $P_\chi$ for the character projector, it checks the identity
$9P_\chi w_g=9\lambda u$ modulo the actual saturated radical after clearing
denominators. It does not repeat the new coordinate solve. It also checks
an actual fixed radical vector of $a_s$-value $-3$.

## 3. Local vector matching, including the dyadic case

The following arguments concern the SCALED integral forms $b=9h$.
They do not use a blanket integral Witt-extension assertion.

### 3.1 A unit-denominator rank-one map

Let $x,y$ have the same nonzero norm $c$ in an integral Hermitian lattice,
with the form linear in the first variable. Put $w=x-y$ and
$a=b(x,w)$. Then $a+\bar a=b(w,w)$. If $a$ is a unit,

\[
S(z)=z-\frac{b(z,w)}a w
\]

is integral and unitary, maps $x$ to $y$, and has inverse with denominator
$\bar a$. This follows by multiplying the two rank-one operators and
expanding their pairings; it also allows the isotropic-transvection case.
If instead $c+b(x,y)$ is a unit, apply the same formula to $x,-y$ and
then compose with $-1$.

Over a local ring with $2c$ a unit, one of $c\pm b(x,y)$ is a unit.
This proves transitivity for equal unit norms at three and at every other
odd nonsplit place. It requires neither a unimodular ambient lattice nor
a classification of its complements. The actual replayer checks the
nontrivial PLUS branch on $x=u$, $y=\zeta u$ in all eight source factors,
including both inverse products and unitary equality at full rational
precision. The minus denominator is nonunit in that control.

At a split odd place, unitary lattices are pairs of mutually dual free
modules. A unit-norm vector is a pair $(a,\ell)$ with $\ell(a)=c$ a unit.
The direct splitting by $a$ and $\ker\ell$ shows transitivity under the
corresponding general linear group.

### 3.2 At two, unramified is essential

Here $O_2/\mathbb Z_2$ is the UNRAMIFIED quadratic extension and the
actual $L_{s,\chi,2}$ is unimodular. Let $x$ be primitive with norm
$c=-2$. Choose $z$ with $b(x,z)=1$. Solve

\[
b(z+tx,z+tx)=b(z,z)+\operatorname{Tr}(t)+c\operatorname{Nr}(t)=0.
\]

Modulo two the residue trace $\mathbb F_4\to\mathbb F_2$ is onto and its
derivative is nonzero in a trace direction. One-variable Hensel lifting
in that direction gives a solution. Moreover
$b(x,z+tx)=1+c\bar t$ is a unit. Rescale the resulting isotropic vector
to pair one with $x$. The two vectors span a UNIMODULAR plane with Gram
$\left(\begin{smallmatrix}c&1\\1&0\end{smallmatrix}\right)$.

Its complement is unimodular of rank ten. Unimodular Hermitian lattices
over this unramified dyadic ring are determined by rank: reduction gives
a vector of unit norm; split that line and induct, normalizing its norm
by surjectivity of the unit norm map. That surjectivity follows by the
same residue-trace lifting on principal units. Thus the complements of
any two such planes match and their distinguished norm-$c$ vectors match.
This proves dyadic transitivity for the vectors actually at issue. It is
NOT asserted for ramified dyadic extensions.

## 4. The vector stabilizer, not the old unrestricted unitary group

Fix a primitive norm-$-2$ vector $u$ in one actual $L=L_{s,\chi}$.
At EVERY finite place there is a unit-norm vector $z\in L_p\cap u^\perp$:

- At three, $u$ splits a unit line; the residue rank of $L$ is eight, so
  its complement has a unit part of rank seven.
- At two, the unimodular plane above leaves a rank-ten unimodular
  sublattice inside $u^\perp$.
- At the other places, $L_p$ is unimodular and $u$ splits a unit line,
  leaving a rank-eleven unimodular complement (with the same elementary
  interpretation in the split case).

For every integral norm-one scalar $\eta$, the map

\[
q_\eta=1+(\eta-1)P_z,\qquad
P_z(x)=\frac{b(x,z)}{b(z,z)}z
\]

is integral on the WHOLE $L_p$, fixes $u$, and has determinant $\eta$.
Thus the determinant of the INTEGRAL vector stabilizer is the full local
norm-one unit group. At three, $\eta\equiv1\pmod{\lambda^3}$ also makes
this map identity modulo $\lambda^3$, while still fixing $u$. This checks
the determinant-correction step inside the smaller group; it is not
inferred from determinant surjectivity of the unrestricted group.

The quasi-reflection convention is consistent with
[Kirschmer, Section 3](https://arxiv.org/pdf/1904.04518v1).
The primitive-vector arguments above are given explicitly rather than
misattributed to his determinant-group theorem.

## 5. Global matching of the saturated labeled vectors

The [earlier normalized theorem](MATSUMOTO_GLOBAL_EISENSTEIN_COMPARISON.md)
first identifies the two $O$-lattices without the vector. Work in the target
lattice $L$ with two primitive vectors $v,u$ of norm $-2$. A rational
rank-one map as in Section 3 matches them; over the field one of the two
denominators is nonzero. Correct its determinant to one by a rational
quasi-reflection in $u^\perp$. Denote the resulting rational map by $r$.

At each finite place choose an integral map $\ell_p$ sending $v$ to $u$,
using Section 3, and use Section 4 to make its determinant one. Then
$\ell_pr^{-1}$ fixes $u$ and belongs to $SU(u^\perp)(\mathbb Q_p)$.
The complement has Hermitian dimension eleven and signature $(2,9)$.
Its special unitary group therefore has strong approximation away from
the real place; see
[Kirschmer, Theorem 5.1.3, printed page 74](https://www.math.uni-bielefeld.de/~mkirschm/papers/herm.pdf).

Include TWO and every denominator/nonintegrality prime of $r$ in a finite
set. Approximate the prescribed $\ell_pr^{-1}$ there closely enough that
$ar$ preserves $L_p$. At every other finite place require $a$ to preserve
the lattice $L\cap u^\perp$. This extends to preservation of $L_p$ because
$-2$ is a unit at those places, so $L_p=O_pu\perp(L_p\cap u^\perp)$.
Including two is essential: that direct splitting is not integral there.
The approximation theorem supplies a rational $a\in SU(u^\perp)$ meeting
these open conditions. Hence $ar\in\operatorname{Aut}_O(L)$ sends $v$ to
$u$ exactly.

Applying this independently in all four labeled factors gives GLOBAL
normalized quotient isometries matching the section augmentation
embeddings. No character permutation or bounded search is used.

Source warning: Definition 5.1.2 in the habilitation prints a determinant
codomain $\{\pm1\}$. We use the displayed kernel $\det=1$, the special
unitary group, not the incorrect assertion that unitary determinants are
only signs. The approximation acts in the VECTOR COMPLEMENT, not in the
entire twelve-dimensional unitary group.

## 6. Restore the full normalized section projection

Choose an admissible fixed-factor isometry $T$ preserving $\beta$; the
common fixed frames supply one. At the saturated radical the exact
sequences split over $\Gamma$, a product of Dedekind rings. Combine the
identity on the common saturated radical, $T$, and the four quotient maps
from Section 5. This gives a paired $\Gamma$-map $\Phi_0$ fixing native
$R$. It matches all nontrivial components of $\widetilde\mu$.

The remaining discrepancy has only a trivial component. It vanishes on
the saturated radical, and $\beta_{-3}T=\beta_0$ says its values are in
$3\mathbb Z$. Write it as $(3\eta,0,0,0,0)\in\Gamma$.
There is a FIXED saturated-radical vector $f_*$ with section image
$(-3,0,0,0,0)$, separately checked in both models. Add $f_*\eta$ to
$\Phi_0$. This is a $\Gamma$-linear radical shear; $\eta$ vanishes on the
radical, so its square is zero. It is invertible, preserves the form and
native boundary, and removes the last discrepancy. This proves the
theorem. Necessity of the condition on $T$ follows from the definition
of $\beta$.

This uses a SATURATED radical vector, not a presumed fiber divided by
nine. Its image is three, not one; omitting the $C_3$ residue would make
the last correction unjustified.

## 7. The exact remaining problem

The original order has conductor
$\mathfrak f=9\mathbb Z\oplus(\lambda^3O)^4$. The actual source lattices
are inverse images of their finite submodules
$T_s=M_s/\mathfrak f\widetilde M_s$ in
$\widetilde M_s/\mathfrak f\widetilde M_s$. A normalized isometry descends
precisely when it carries $T_0$ to $T_{-3}$.

**Next target:** that finite conductor orbit under the FULL section- and
boundary-preserving normalized stabilizer. The local determinant argument
alone does not identify that image. In particular it is not a proof of
the original $\mathbb Z_3[G]$ marked comparison. Relative first $k$-classes
and geometric realization would still require further work even after
successful descent, with the torsion-bearing drilled boundary retained.

**Subsequent finite progress:** the
[original mod-three section comparison](MATSUMOTO_MOD3_SECTION_COMPARISON.md)
now supplies an actual section- and native-boundary-preserving paired
matrix over $\mathbb F_3[G]$, with a separate intermediate-stage replay.
This closes the residue-level gate, not the $\mathbb Z_3$ or conductor
descent problem above. Restriction also matches the $116$-dimensional
exterior pairing with its twenty inherited sweeps modulo three.

## 8. Verification and source scope

```bash
uv run python reports/diagnostics/matsumoto_section_normalization.py
uv run python reports/diagnostics/matsumoto_section_normalization_replay.py
```

The [witness](diagnostics/matsumoto_section_normalization_witness.json)
contains the eight actual $O$-coordinate anchors, their saturated-radical
corrections, and the fixed residue data. The
[replayer](diagnostics/matsumoto_section_normalization_replay.py) checks
whole native-coordinate identities, norms, residue ranks, fixed radical
image, common fixed residue, and actual rank-one unitary maps. It imports
no new anchor/coordinate solver. Earlier audited source constructors and
versioned $O$-bases remain disclosed inputs. Its
[log](diagnostics/matsumoto_section_normalization_replay_log.json) rejects
nine invalid controls, including a norm-preserving but wrong labeled
anchor. These calculations do NOT mechanize Hensel lifting, strong
approximation, a global matrix, conductor descent, or geometry.

Primary PDFs inspected: Kirschmer 1904.04518v1, complete printed pages 4--5,
SHA-256 `04a98eda90090c2e7d53df704b84c5df551c930ab20a6673b8dd186185a77a48`;
Kirschmer habilitation, complete printed page 74, SHA-256
`aef562cc9ea0cfcd7d82a6e325a3885c3527d367811eb39a8e8e7d544596e183`.
The preceding unmarked arithmetic theorem remains an input, not something
the new small certificate proves. No frozen or remote package is changed.
