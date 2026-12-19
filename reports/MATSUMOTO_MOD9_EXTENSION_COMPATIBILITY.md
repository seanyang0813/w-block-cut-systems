# Mod-nine paired boundary equivalence and a nonliftable mod-three representative

Date: 2026-10-21. Status: `exact_external`: explicit finite-ring witnesses,
independent matrix/dual replay, and ordinary source-dependent geometric
input. Specialist review of that input remains outstanding. No geometric
Lean theorem, integral isometry or ambient equivalence is claimed.

The [subsequent finite-precision theorem](MATSUMOTO_PAIRED_FINITE_PRECISION.md)
now supplies a sufficient finite endpoint: existence of a full native-boundary
paired map modulo81 is equivalent to existence over Z3. The
[actual81 follow-up](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md) now supplies that
witness and proves marked paired Z3 existence. The equal actual
radical-extension order9 is separately certified in the precision report.

## 1. Two results that must not be conflated

Retain the actual two-Matsumoto disk pieces $Z_0,Z_{-3}$ and the SAME
native $G=C_3\times C_3$ and boundary marking from the
[mod-three theorem](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md).
Their reference cover is the common genus-ten surface
$\widehat\Sigma$. No section tubes are removed. Put

$$M_s=H_2(\widetilde Z_s;\mathbb Z/9),\qquad
\iota_s:H_2(\widehat\Sigma\times S^1;\mathbb Z/9)\longrightarrow M_s.$$

**Theorem A.** There is an explicit invertible map $L_9:M_0\to M_{-3}$
with

$$\boxed{L_9\rho_0(g)=\rho_{-3}(g)L_9,\quad
L_9\iota_0=\iota_{-3},\quad L_9^tB_{-3}L_9=B_0\pmod9.}\tag{1}$$

Thus the FULL paired native-boundary diagrams over $(\mathbb Z/9)[G]$
are isometric. Every invariant depending solely on this diagram is
blind to the pair, not merely the earlier finite list of profiles.

**Theorem B.** The PARTICULAR mod-three isometry $L_3$ saved in the
preceding report does NOT admit a paired native-boundary lift modulo
nine. This has an independently checked dual witness, not just a
failed search. Nevertheless $L_9\bmod3$ is another valid mod-three
isometry, and

$$\boxed{(L_9\bmod3)L_3^{-1}=I+S,\qquad
\operatorname{rank}S=3,\qquad S^2=0.}\tag{2}$$

The image of $S$ lies in the target radical, and $S$ kills the marked
radical. It is an equivariant, boundary-fixing radical shear, which
preserves the form. Nonliftability of one representative is therefore
NOT nonisometry of the objects. No coefficient $27$, $3$-adic, integral,
relative-chain or ambient statement follows from (1).

## 2. The complete fixed-representative obstruction

The actual source cellular boundary is $D_2:\mathbb Z^{153}\to
\mathbb Z^{36}$. Its image is $\ker D_1$ because the cover is
simply connected. The graph boundary $D_1$ has primitive image;
hence $D_2$ has 28 nonzero UNIT Smith factors. A chosen unit minor
therefore lifts kernel coordinates modulo nine. The checker verifies
$D_2K_9=0$, 125 free-coordinate identity rows, and $K_9\bmod3=K_3$.
This uses the actual source complex, not a rational nullspace or an
inference from rank alone. The actual ordered chain pairing, deck
permutations and integer section-normalized boundary columns are
retained simultaneously.

Sixteen group-ring generators cover each 125-dimensional coefficient
module. The cover has coefficient rank 144 and a 19-dimensional
COEFFICIENT-MODULE relation kernel, not nineteen independent
group-ring relations. Write the possible generator images as
$Y=Y_0+3X$. All relation, boundary and paired equations are linear
over $\mathbb F_3$ in the 2,000 scalar entries of $X$: quadratic
correction terms vanish modulo nine.

The relation and boundary equations have a solution, and an explicit
linear native-boundary lift and inverse are saved. Its pairing is
wrong. Already 5,432 equations (2,375 relation, 2,625 boundary,
432 Gram equations) exclude a paired lift of this $L_3$.
The saved dual $u$ has 269 nonzero coefficients and satisfies

$$u^tA=0,\qquad u^tb=1\quad\text{over }\mathbb F_3.$$

This is the finite obstruction proof. The separate checker rebuilds
the equations as a WEIGHTED GRADIENT, without importing or repeating
the discovery row-reduction solver. It computes mod-nine inverses
by direct unit Gaussian elimination, not the producer's Hensel update.

## 3. What the missing compatibility actually represents

Let $A=(\mathbb Z/9)[G]$, let $R$ denote the common marked boundary
radical, and let $K_s=M_s/R$. The induced form $h_s$ on $K_s$ is
nonsingular. Record the ACTUAL extension classes

$$e_s=[0\to R\xrightarrow{\iota_s}M_s\to K_s\to0]
\in\operatorname{Ext}^1_A(K_s,R).$$

**Standard extension criterion.** A paired $A$-isomorphism matching
the native radical exists exactly when some quotient isometry
$\phi:(K_0,h_0)\to(K_{-3},h_{-3})$ satisfies

$$\boxed{\phi^*e_{-3}=e_0.}\tag{3}$$

**Proof.** A native-boundary paired map descends to such a quotient
isometry and gives a morphism of the two marked extensions. Conversely,
equality of these extension classes supplies an isomorphism of middle
modules fixing $R$ and inducing $\phi$. Their forms are pullbacks
of the quotient forms, so that isomorphism is paired. This is ordinary
extension/pullback formalism; see
[Stacks, Section 12.6](https://stacks.math.columbia.edu/tag/010I).

This is a classification criterion for the marked ALGEBRAIC diagrams,
not for the underlying fibrations or embedded necks. The orbit of
$e_s$ under the quotient isometry group is the relevant compatibility
datum. Matching the unpaired extension and the quotient form separately
does not settle that orbit. No identification of $e_s$ with a
Postnikov $k$-invariant is being asserted.

In this example both forgetful matches already exist modulo nine:

| Data retained | Verified result |
|---|---|
| Module and full native boundary, forgetting the form | Explicit invertible lift |
| Nonsingular rank-104 quotient form and deck action | Explicit polar-corrected isometry |
| Both together, with the OLD full mod-three matrix fixed | Obstructed by the dual |
| Both together, allowing the radical shear (2) | Explicit isometry (1) |

For the second row, if $T$ is the induced quotient module isomorphism,
put $C=h_0^{-1}T^th_{-3}T$. Then $C\equiv I\pmod3$ and
$C^3=I\pmod9$. It is self-adjoint and equivariant, so $TC$ is
the quotient isometry. Lifting that quotient map compatibly through
the marked radical is the SEPARATE task described by (3).

## 4. Constructive repair, without a blind isometry search

The common native radical splits explicitly as
$A^2\oplus(\mathbb Z/9)^3$. Coinduced retractions split off its
free rank-two part without dividing by $|G|=9$. This leaves modules
of coefficient dimension 107, with three trivial radical vectors and
nonsingular quotient dimension 104.

Choose a coefficient-linear section of each quotient. Its deck matrices
have blocks

$$\rho_s(g)=\begin{pmatrix}I_3&c_s(g)\\0&q_s(g)\end{pmatrix}.$$

For a quotient isometry $\phi_9$, a lift with upper-right block $t$
exists exactly when

$$tq_0(g)-t=c_{-3}(g)\phi_9-c_0(g)\quad(g\in G).\tag{4}$$

The two group generators suffice. These are three systems with a
common $208\times104$ coefficient matrix over $\mathbb Z/9$.
The exact unit/three split has ranks 90 and FOUR; a tentative rank-six
guess was rejected by the calculation, not used as an assumption.

The initial polar quotient map did not provide the successful lift.
Allow all quotient adjustments $\phi_9(I+3H)$ with

$$H\in\operatorname{End}_{\mathbb F_3[G]}(K_0/3),\qquad
H^th_0+h_0H=0\pmod3.$$

These are EXACTLY the first-order unitary adjustments with that fixed
quotient reduction. Conversely each such $H$ gives a valid unitary
adjustment modulo nine. Its endomorphism can be encoded by fourteen
generator images; a basis of the 22-dimensional field-relation kernel
tests equivariance. Unit elimination in (4) leaves fourteen field
coordinates per radical row. Thus existence is a COMPLETE affine
field problem in 1,498 scalar variables, with 4,406 equations.
Its coefficient rank is 868 and a particular solution suffices.
The resulting $H$ has rank 28. The retained free-radical component
avoids an irrelevant larger shear; the final reduction changes by
the rank-three shear (2).

The assembled full matrix is checked directly. Correctness of (1)
does not require trusting the smaller construction, the rank counts
or the search/repair solver. This is not a classification of every
mod-nine isometry or of every quotient-isometry orbit.

## 5. Independent evidence

The [positive witness](diagnostics/matsumoto_mod9_native_boundary_paired_witness.json)
contains the full matrix and two-sided inverse, in decimal digit rows
with entries $0,\ldots,8$. Matrix SHA-256:

```text
53a3d78808b96e3a6e84f487aab3acca817970871493e7d54b8c58c06ea3fd82
```

```bash
.venv/bin/python reports/diagnostics/matsumoto_mod9_paired_replay.py
.venv/bin/python reports/diagnostics/matsumoto_mod9_obstruction_replay.py
```

The [paired replayer](diagnostics/matsumoto_mod9_paired_replay.py)
checks both inverse equations, all nine deck elements, all twenty-one
native boundary columns, full paired congruence, and (2). Its four
negative controls reject invalid digits, a wrong inverse, an invertible
equivariant scalar change with wrong boundary, and the linear-only
mod-nine lift falsely presented as paired.

The [obstruction witness](diagnostics/matsumoto_mod9_prescribed_lift_obstruction.json)
and [dual replayer](diagnostics/matsumoto_mod9_obstruction_replay.py)
prove the fixed-representative failure independently and also verify
the successful nonsingular-quotient comparison. Both replayers import
NO lifting/repair solver. They share disclosed source-word/surface
primitives; independence of every mathematical primitive is not claimed.
The [fixed-parent producer](diagnostics/matsumoto_mod9_paired_lift.py)
and [repair construction](diagnostics/matsumoto_mod9_radical_repair.py)
regenerate the two witnesses. These are finite matrix/dual witnesses,
not elementary-Hurwitz replay logs.

Fresh component validation: all eleven diagnostic programs, in twelve
command variants, ran twice with byte-identical sorted JSON. All four
saved mod-three/mod-nine witnesses regenerate byte-for-byte. The ten
existing pointed/closed genus-two tests passed in 1.17 seconds, and
the frozen 79-file publication manifest passed unchanged. These are
component gates, not a new full Python-suite or Lean build.

## 6. Geometric boundary and next target

The source-to-topology and native-section normalization are unchanged
from the mod-three report. Algebraic isometry modulo nine supplies
neither an integral relative chain equivalence nor an ambient map of
the individual necks. The existing complete-system signed theorem is
unchanged. Production code/tests/dependencies/Lean and the frozen
publication are not modified by these diagnostics.

The quadratic-2-type literature is useful context, not a shortcut:
[Kasprowski--Powell--Ruppik, Theorem 1.1](https://doi.org/10.1017/S0305004124000227)
classifies oriented four-dimensional Poincare complexes for finite groups
whose 2-Sylow subgroup is abelian with at most two generators, using
their quadratic 2-types, which include an integral
module, pairing and Postnikov class. Our objects have boundary, and no
relative version or integral quadratic-2-type match has been established.
That theorem is NOT being applied to conclude homotopy equivalence here.

The next worthwhile goal is a finite-precision criterion or an analysis
of the higher relative extension orbit, not automatic generation of
coefficient-27 certificates. Pointwise lifting obstructions can be real
and removable, as (1)--(2) demonstrate. Preserve the distinction between
a selected map, an isometry class and a geometrically realized map.
The subsequent report now proves the finite-precision criterion; the next
gate is an actual source-locked paired81 isometry or a complete obstruction
to all such maps, not simply failure to lift one selected9 representative.
