# The native boundary identity extends to a homotopy equivalence

Date: 2026-10-21 (local). Status: `exact_external`: an ORDINARY
obstruction-theoretic proof, using the source-locked geometric models,
previous paired relative-two-type theorem, exact integer controls and
published realization results. The source geometry and ordinary proof
await specialist review. This is NOT a Lean theorem, a homeomorphism,
a diffeomorphism, or a proper-section-disk extension.

**Subsequent TOP upgrade:** the
[relative surgery argument](MATSUMOTO_RELATIVE_HOMEOMORPHISM.md)
now proves a boundary-identity HOMEOMORPHISM for this pair, using Khan's
normal-invariant adjustment, the whole Whitehead-group calculation and
odd-order surgery vanishing. This is separate from the homotopy proof
below. It still supplies no diffeomorphism or proper-section-disk control.

## 1. Strongest conclusion and scope

Keep the ACTUAL disk pieces $Z_0,Z_{-3}$ and native boundary identity
$Y=\Sigma_2\times S^1$, with $G=C_3^2$ and $\Lambda=\mathbb Z[G]$.
The pieces and native marks are those of the
[relative two-type theorem](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md).

**Theorem.** There is an orientation-preserving homotopy equivalence

\[
\boxed{f:(Z_0,Y)\longrightarrow(Z_{-3},Y),\qquad f|_Y=\operatorname{id}_Y.}
\]

It induces the native identity on $G$. Its paired $\pi_2$ map fixes the
whole native boundary image. One may retain any prescribed integral
fixed-quotient action allowed by the preceding paired theorem, but not
necessarily its particular previously chosen $\pi_2$ isomorphism: the
parity adjustment can add a radical shear.

This extends the boundary identity into the ACTUAL target piece, not
merely into its Postnikov two-type. It is a statement about THIS PAIR,
not all Matsumoto twists. It does not establish smooth total-space
constancy, an ambient isotopy, or preservation of proper section disks.
In particular, it is not an isomorphism of Lefschetz fibrations.

The missing bridge was not a new search or a calculation of the actual
secondary form. Instead, every possible EVEN secondary change is
realizable because $H^2(G;M)=0$, where $M=\pi_2(Z_{-3})$. Together with
the already proved parity adjustment, this annihilates its geometric orbit.

## 2. The exact inputs already established

1. The [paired relative two-type comparison](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md)
   gives a global $\Lambda$-isometry fixing the native boundary image and
   preserving the ACTUAL relative first $k$-class. Its finite inputs have
   separate cone replay; its arithmetic/geometry is an ordinary proof.
2. The [primary relative-pairing argument](MATSUMOTO_PRIMARY_RELATIVE_PAIRING.md)
   uses the integral split
   $R=H_2(\widehat Y;\mathbb Z)\cong\Lambda^2\oplus\mathbb Z^3$,
   $N=H_1(\widehat Y;\mathbb Z)\cong\Lambda^2\oplus\mathbb Z^3$,
   and Conway--Kasprowski Proposition 7.7's FINITE clause. Hence suitable
   boundary-compatible three-connected maps $c_0,c_1$ have zero primary
   obstruction.
3. The [parity reduction](MATSUMOTO_SECONDARY_PARITY_REDUCTION.md), using
   their Theorem 11.2's FINITE clause and an actual invariant vector of
   norm $-729$, makes the secondary form algebraically even. It retains
   the native boundary and fixed-quotient marks, but may change the
   particular absolute map by a radical shear.

The previous failure of the convenient Theorem 9.4 module hypotheses
remains TRUE. The argument below replaces that sufficient converse;
it does not reinterpret $M$ as projective or augmentation-plus-free.

## 3. A cohomological even-transport lemma

**Lemma.** Let $Y$ be a closed oriented three-manifold with an epimorphism
$\pi_1Y\twoheadrightarrow G$ to a finite group. Assume
$N=H_1(\widehat Y;\mathbb Z)$ is free abelian. Let $c:Y\to B$ map into
a Postnikov two-type with this quotient on $\pi_1$, and put
$M=\pi_2(B)$ and $R=H_2(\widehat Y;\mathbb Z)$. If

\[
H^2(G;M)=0,
\]

then every sesquilinear form $q$ on $S=H^2(Y;\Lambda)$ is realized as
$q_H$ by a loop of homotopies $H$ of $c$ back to itself, trivial on the
additional circle in $\pi_1$. The resulting self-equivalence $\Xi(H)$
preserves the primary pairing and translates the secondary form by
$q+q^*$.

Here the conclusion about primary/secondary forms is in the setup of
[Conway--Kasprowski, Propositions 9.21 and 9.23](https://arxiv.org/pdf/2510.18836v2).
We do NOT apply the restricted converse of their Theorem 9.4 or the
$\pi_1$-isomorphism statement of their Theorem C.2.

### Proof: lift a required homology map, not an arbitrary chain map

First, finite-group-ring duality is integral duality on a lattice.
For a $\mathbb Z$-free $\Lambda$-lattice $A$, taking the identity
coefficient identifies its $\Lambda$-dual with its integral dual.
Explicitly an integer functional $a$ determines

\[
\ell\longmapsto\sum_{g\in G}a(g^{-1}\ell)g.
\]

Thus $R\to R^{**}$ is an isomorphism; projectivity is not required.
Since $N$ is free abelian, evaluation is also an isomorphism
$e_Y:S\overset\cong\longrightarrow R^*$. This follows by identifying
$\operatorname{Hom}_\Lambda(C_*(\widehat Y),\Lambda)$ with the integral
dual complex and applying the integer universal-coefficient theorem.

Write $p:S\to N$ for boundary Poincare duality. A sesquilinear form $q$
determines $\varphi:S\to N^*$ by
$q(a,b)=\overline{\varphi(b)(p(a))}$, with the conjugation in
Conway--Kasprowski Construction 9.22. Thus the cohomological form is
conjugate-linear in its first argument and linear in its second.
Reflexivity of $R$ gives a map
$\psi:N\to R$ whose dual is

\[
\psi^*=\varphi\circ e_Y^{-1}:R^*\longrightarrow N^*.
\]

Let $j=c_*:R\to M$ and set $u=j\psi:N\to M$. All these maps respect
the actual group action and the usual involution $g\mapsto g^{-1}$.

The degree-one Cartan--Leray exact sequence of the ACTUAL regular cover
is

\[
0\to H^1(G;M)\to H^1(Y;M)
 \xrightarrow{\mathrm{ev}}\operatorname{Hom}_\Lambda(N,M)
 \longrightarrow H^2(G;M)\longrightarrow H^2(Y;M).
\]

Consequently $u$ is the evaluation of an INTEGRAL class
$\eta\in H^1(Y;M)$. This is not a rational or finite-modulus lift, and
no uniqueness is claimed. The sequence is the low-degree consequence of
the standard Cartan--Leray spectral sequence; see
[Brown, Lectures on the Cohomology of Groups, Section 5](https://pi.math.cornell.edu/~kbrown/papers/cohomology_hangzhou.pdf).
On the cover the coefficient system is constant, so its degree-one
invariant term is precisely $\operatorname{Hom}_\Lambda(N,M)$.

Start from $c\circ\operatorname{pr}_Y:Y\times S^1\to B$. The cross
product of $\eta$ with the relative circle class is an element of

\[
H^2(Y\times S^1,Y\times\{1\};M)\cong H^1(Y;M).
\]

Apply [Conway--Kasprowski, Proposition C.1](https://arxiv.org/pdf/2510.18836v2)
to this ACTUAL cohomology class, with sign chosen to add $u$ on the
mixed summand. Its hypotheses require a cofibration and a two-type,
not an isomorphism on fundamental groups. It produces a map
$H:Y\times S^1\to B$, equal to $c$ on $Y\times\{1\}$, with the same
$\pi_1$ map and with

\[
H_*:R\oplus N\longrightarrow M,\qquad H_*(r,n)=j(r)+u(n).
\]

Thus it really is a homotopy of $c$ to itself; the extra circle is
killed on $\pi_1$. Naturality of evaluation gives, in the notation of
their Construction 9.14,

\[
\varphi'_H=u^*e_B
 =\psi^*j^*e_B
 =\varphi e_Y^{-1}e_Yc^*
 =\varphi c^*.
\]

Their Proposition 9.21 now verifies primary-pairing preservation.
Construction 9.22 gives $q_H=q$, and Proposition 9.23 gives the stated
translation by $q+q^*$. Homotopy extension gives $\Xi(H)$; it is
homotopic to the identity ABSOLUTELY, but need not be homotopic to it
RELATIVE to $Y$. This distinction is exactly what makes the secondary
change possible. This proves the lemma.

## 4. Why its additional hypothesis holds for the actual disk pieces

There is an exact augmented cellular sequence

\[
0\to M_s\to\Lambda^{17}\xrightarrow{d_2}\Lambda^4
 \xrightarrow{d_1}\Lambda\xrightarrow\varepsilon\mathbb Z\to0.
\]

It is exact at $\Lambda^4$ because the ACTUAL cover is the simply
connected universal cover; it is not inferred from abelianized
fundamental-group data. Put $I=\ker\varepsilon$ and
$K=\ker d_1$. Finite-group cohomology of a free regular lattice
vanishes in positive degrees. The exact sequences

\[
0\to K\to\Lambda^4\to I\to0,
\qquad0\to M_s\to\Lambda^{17}\to K\to0
\]

give $H^1(G;K)=0$ and $H^2(G;M_s)=0$. For the first assertion note
$I^G=0$: invariants of $\Lambda$ are integer multiples of the norm
element, whose augmentation is $9$, so none but zero lie in $I$.
The second assertion is then the ordinary long exact sequence.

This is an all-integer dimension-shifting proof; the exact native
cochain/Smith calculation independently checks it for BOTH parameters.
Nonzero $H^1(G;M_s)\cong(C_3)^2$ still rules out projectivity. No
contradiction with the previous negative shortcut audit occurs.

## 5. Finish the relative homotopy theorem

After the primary adjustment and parity adjustment, write the remaining
secondary form as $q+q^*$. Apply the lemma with the negative half.
It produces an allowed boundary homotopy making the secondary form
ZERO, while retaining the primary-zero condition. Since this last
self-equivalence is absolutely homotopic to the identity, it does not
further alter the chosen paired $\pi_2$ map.

Finally $\Gamma(M_s)_G$ is torsion-free by the MODULE-level result
[Kasprowski--Powell--Ruppik, Proposition 6.1 and Lemma 4.2](https://www.maths.gla.ac.uk/~mpowell/gamma-computations5.pdf):
$M_s$ is the degree-two kernel in a free resolution head of $\mathbb Z$,
so the proposition applies stably. This is not their closed-manifold
classification theorem applied to a manifold with boundary.

Every hypothesis of the FINITE-group clause of
[Conway--Kasprowski, Theorem 2.8](https://arxiv.org/pdf/2510.18836v2)
is now met. It gives a homotopy equivalence $f:Z_0\to Z_{-3}$ extending
the actual boundary identity. The additional conclusion realizes the
last chosen two-type map. Its degree is $+1$ because the boundary
identity has degree $+1$ and the boundary map sends the relative
orientation class to $[Y]$. This proves the theorem.

## 6. Independent algebraic controls and remaining limitations

The [exact form-algebra diagnostic](diagnostics/matsumoto_even_transport_algebra.py)
enumerates coordinate ORBITS, not group words or sample forms. These
disjoint supports give full INTEGER bases of the sesquilinear lattice
(rank 57) and Hermitian lattice (rank 31) for
$\Lambda^2\oplus\mathbb Z^3$. The symmetrization map has Smith factors
$1^{26},2^5$; each of the 31 even-basis generators has an explicit
integral half. All 57 candidate homology maps land in the actual
radical and respect all nine native deck labels in BOTH pieces.
The actual low group-cochain calculation again gives $H^2(G;M_s)=0$.
The [deterministic algebra log](diagnostics/matsumoto_even_transport_algebra_log.json)
records these checks for both native parameters.

These computations support the algebra, not an encoded map of manifolds.
The homotopy realization, relative criterion and upstream arithmetic
arguments remain ORDINARY mathematics requiring specialist review.
Neither an explicit actual secondary matrix nor a combinatorial map
between the full pairs is produced; the proof makes their calculation
unnecessary for this existence assertion.

```bash
uv run python reports/diagnostics/matsumoto_even_transport_algebra.py
uv run python reports/diagnostics/matsumoto_secondary_parity_gate.py
uv run python reports/diagnostics/matsumoto_boundary_twisted_cohomology.py
```

No claim of novelty is made. The new project deduction is the application
of the cohomological lifting bridge to this source-locked pair. Smooth
boundary extension, proper-section-disk control, and all-parameter
generalizations remain separate questions. Do not revive the withdrawn
Matsumoto smooth total-space-constancy assertion.

Verification checkpoint (2026-10-21 local): the existing complete Python
suite finished with 2,229 passing tests. The selected deterministic
Huang/Section-5/block/substitution/W-block/decomposition/generated-Lean
checks and the complete 3,017-job Lean build passed. The NEW diagnostics
above ran separately and regenerated byte-identical canonical logs.
The independent annulus, integral-splitting and relative-cone replayers
also passed their 7, 7 and 8 rejection controls respectively; the splitting
replayer accepted its valid alternative trivial frame. The unchanged
79-file publication manifest passed. These checks do not turn the new
ordinary geometric proof into a formal theorem, and no frozen release
bundle was modified to include this follow-up.

### Source and next gate

The realization source is Conway--Kasprowski, arXiv:2510.18836v2.
The inspected PDF has SHA-256
`8062de3c1cb524f500dfc2e7cee74515277c83b047a37bb950ddafec4d8ae90d`.
Complete relevant pages were visually checked, including the conjugation
in Construction 9.22 and the lack of a fundamental-group-isomorphism
hypothesis in Proposition C.1. Their Proposition 1.5 permits a
homeomorphism upgrade for the trivial group, finite CYCLIC groups and
solvable Baumslag--Solitar groups, not the present $C_3^2$. A topological
upgrade would therefore need a separate relative surgery/normal-invariant
argument or another theorem with hypotheses actually verified here.
Goodness of the finite group alone is not such an argument.
The required separate argument is now supplied by the linked TOP upgrade;
the failed convenient cyclic-group shortcut itself remains inapplicable.
