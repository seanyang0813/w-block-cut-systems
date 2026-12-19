# The actual native-boundary paired diagrams agree at every prime

Date: 2026-10-21. Status: `exact_external`: independently replayed
coefficient-81 matrices and ordinary algebraic/geometric proofs.
Specialist review of the source-to-geometry input remains outstanding.
No geometric Lean, integral isometry, homotopy, or ambient equivalence
is claimed.

**Subsequent update:** the
[integral paired-blindness theorem](MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md)
now proves an integer marked isometry by a separate global arithmetic
argument. It does not assert that the displayed modulo81 matrix lifts
to that integer map, or supply any geometric realization.

## 1. Strongest statement

Retain the actual two-Matsumoto disk pieces $Z_0,Z_{-3}$, the SAME
native $G=C_3\times C_3$, and the fixed identification of their boundary
covers $\widehat\Sigma\times S^1$. Write

$$M_s=H_2(\widetilde Z_s;\mathbb Z),\qquad
j_s:R=H_2(\widehat\Sigma\times S^1;\mathbb Z)\longrightarrow M_s.$$

The modules have rank 125. The marked radical has rank 21 and the
unimodular nondegenerate quotient has rank 104.

**Theorem A.** There exists a $\mathbb Z_3[G]$-linear isomorphism
$L:M_0\otimes\mathbb Z_3\to M_{-3}\otimes\mathbb Z_3$ such that

$$\boxed{Lj_0=j_{-3},\qquad L^tB_{-3}L=B_0.}\tag{1}$$

The native deck identification is fixed, not permuted or forgotten.

**Corollary B.** The same assertion holds over $\mathbb Z_p[G]$ for
EVERY prime $p$, and hence over $\widehat{\mathbb Z}[G]$. In particular,
for EVERY positive integer $N$ the paired native-boundary diagrams over
$(\mathbb Z/N)[G]$ are isometric. These objects lie in the same arithmetic
genus, with the marking retained. Rational marked isometry holds as well.

Thus EVERY invariant depending only on these full finite-coefficient
paired homology diagrams is blind to the pair, not merely the earlier
lists of ranks, flags or selected residues. No integer lattice isometry
or geometric realization follows from this local/profinite statement.
The displayed modulo-81 matrix need not itself be the reduction of the
$3$-adic isometry constructed by the finite-precision proof.

## 2. Proof of the adic statement

The [saved coefficient-81 witness](diagnostics/matsumoto_mod81_native_boundary_paired_witness.json)
contains a full $125\times125$ matrix $L_{81}$ and two-sided inverse.
The [independent checker](diagnostics/matsumoto_mod81_paired_replay.py)
reconstructs actual source cells, ordered form, deck action and native
boundary. It checks directly

$$L_{81}\rho_0(g)=\rho_{-3}(g)L_{81}\quad(g\in G),\qquad
L_{81}j_0=j_{-3},\qquad L_{81}^tB_{-3}L_{81}=B_0\pmod{81}.$$

Matrix SHA-256, using row-major coefficient bytes:

```text
668584a947bcb918f78d710d92281ddea084bcc4c6abfa013a7b3ca06ab2c77c
```

The [finite-precision theorem](MATSUMOTO_PAIRED_FINITE_PRECISION.md)
applies: the integral native radical is common and primitive, the quotient
is unimodular, $p=3$ is odd, and $v_3(|G|)=2$. Its sufficient precision
is $3^{2\cdot2}=81$. It proves existence of (1), not pointwise lifting
of $L_{81}$. This proves Theorem A.

For $p\ne3$, the quotient-form isometries were proved in the
[intersection-detector report, Section 4](MATSUMOTO_INTERSECTION_DETECTOR_BOUNDARY.md),
including $p=2$.
The unramified Hermitian lattice input there is
[Gross, Theorem 7.1](https://people.math.harvard.edu/~gross/preprints/incoherent.pdf);
Section 7 explicitly imposes no residue-characteristic restriction.
Since $9$ is a unit, average an ordinary section of
$M_s\to M_s/j_s(R)$ over $G$ to split that sequence equivariantly.
Combine the quotient isometry with the IDENTITY of the common native
$R\otimes\mathbb Z_p$. This preserves the full boundary marking as well
as the degenerate form. The same splitting works over $\mathbb Q$, where
the earlier rational quotient-form theorem applies. Taking the product
of the prime-local marked maps gives the profinite assertion. Reduction
and the Chinese remainder theorem give every $N$. These reductions are
the ACTUAL coefficient homology groups: $H_1(\widetilde Z_s;\mathbb Z)=0$
and the boundary's $H_1$ is torsion-free, so the relevant universal
coefficient Tor terms vanish. $\square$

## 3. How the actual witness was found

This is a construction, not a classification of all isometries or a
bounded Hurwitz search. All splitting and matrix identities below are
checked in the actual coefficient-81 representation.

**Reduce first.** A nondegenerate free group-ring block of rank eight
splits off orthogonally. Coinduction retracts the marked free radical of
rank two, without division by nine. The dimensions are

$$125=72+18+35.$$

The residual core has a trivial marked radical of dimension three and a
unimodular quotient of dimension 32. The full native boundary is tracked
through the change of basis; no boundary column is dropped. A marked
linear core isomorphism modulo 81 exists, with six generator images
(210 scalar coordinates). Its mod-three reduction is paired.

**Correct the quotient.** For the induced quotient linear map $T$, put
$C=h_0^{-1}T^th_1T$. Then $C-I$ is divisible by three. Its integral
inverse-square-root polynomial modulo 81 makes $\phi=TC^{-1/2}$ a
quotient isometry. Lifting $\phi$ through the radical is a SEPARATE
condition, not automatic from matching the form.

**Repair the extension linearly.** The norm kills the actual radical
extension by nine. Seek a skew-adjoint equivariant endomorphism $H$ of
the quotient and a boundary lift for $\phi(I+3H)$. Equivariance,
skew-adjointness and this lift condition are simultaneous LINEAR
equations over $\mathbb Z/81$. There are 288 unknowns and 1,220
equations; complete unit/three reduction gives layer ranks
$203,19,2,0$ and a solution.

The actual unitary correction is the Cayley transform

$$\Psi=(I-3H/2)^{-1}(I+3H/2).\tag{2}$$

It differs from $I+3H$ by nine times an equivariant endomorphism.
Consequently the two quotient maps have the SAME pullback radical
extension class. The true extension equations for $\phi\Psi$ are then
re-solved directly; their layer ranks are $26,4,2,0$. This produces the
paired marked core map. A separate free-block correction and the identity
on the free radical complete the full matrix.

Two failed shortcuts were retained as scoped diagnostics: the previously
saved full mod-nine map does not admit a boundary-linear lift to 27;
and a direct adjoint lift for the newly chosen core-linear map fails.
Neither was treated as an object obstruction. The successful construction
uses a different representative. The negative first claim has its own
finite dual replay. The second is a producer diagnostic, not a separately
replayed negative theorem; neither failure implies inequivalence.

## 4. The reusable Cayley-extension lemma

Let $A=O[G]$, where $O=\mathbb Z_p$ or $\mathbb Z/p^a$, $p$ odd.
Let the marked extensions of the two paired modules have free quotient
$K_i$ and radical $R$. Suppose $p^2\epsilon_1=0$ for the target
extension class. Let $\phi:K_0\to K_1$ be a quotient isometry, and let
$H\in\operatorname{End}_A(K_0)$ be skew-adjoint for $h_0$.

**Lemma.** A marked module lift of $\phi(I+pH)$ exists if and only if
a marked paired lift of

$$\phi(I-pH/2)^{-1}(I+pH/2)$$

exists.

**Proof.** The Cayley factor is defined since its denominator is
invertible modulo $p$. It commutes with $G$ and is unitary. Moreover

$$\Psi-I-pH=\frac{p^2}{2}H^2(I-pH/2)^{-1}=p^2D$$

with $D$ an exact $A$-endomorphism. Additivity of pullback on
$\operatorname{Ext}^1_A(K_1,R)$ gives
$(\phi\Psi)^*\epsilon_1=(\phi(I+pH))^*\epsilon_1$, since
$p^2\epsilon_1=0$. Equality to the source extension class is exactly
the marked-lift criterion. A lift of the unitary quotient map is
automatically paired because the forms pull back from the quotients.
$\square$

The $G$-equivariance and skew-adjointness here are at the FULL precision,
not just in the residue field. This construction need not parametrize
every finite unitary correction. Its failure would not be a complete
object obstruction. No novelty claim is made for the lemma.
More generally, if $p^{2d}\epsilon_1=0$, replace $pH$ throughout by
$p^dH$. The same proof makes the quadratic error invisible to the
extension class. This remains a sufficient construction, not a claim
that every finite unitary adjustment has such a full-precision parameter.

## 5. Independent verification and evidence boundaries

```bash
.venv/bin/python reports/diagnostics/matsumoto_prime_power_core.py
.venv/bin/python reports/diagnostics/matsumoto_mod81_paired_replay.py
```

The [producer](diagnostics/matsumoto_prime_power_core.py) checks its
splittings and the assembled full equations. The independent replayer
imports neither it nor any prime-power/core lifting or repair solver.
It uses the earlier independent integer source reconstruction (including
boundary sweeps by ordered transvections rather than back substitution)
and direct unit Gaussian inverses rather than Hensel inverse updates.
Shared source-word, covering-surface and registered pairing primitives
are disclosed; independence of everything is not claimed.

Four controls reject an out-of-range coefficient, a false inverse, an
invertible equivariant map with the wrong native boundary, and an
invertible equivariant boundary-fixed map with the wrong pairing.
These are finite matrix certificates, NOT elementary-Hurwitz replay logs.
The adic implication and the geometric interpretation of the input remain
ordinary proofs, not consequences formally proved in Lean.

Verification checkpoint, 2026-10-21 21:02 UTC: all eight selected new/prior
diagnostic programs ran twice with byte-identical sorted JSON; both new
artifacts regenerate byte-for-byte. The complete positive JSON SHA-256 is
`5eaa590373fb8c4888c2bfce2dae49eaef3149ebfecf500d12cbdb0bd39d82b3`
(distinct from the matrix hash above). The negative parent artifact hash is
`2a462eb1bb0d097cb98b8add986f759da56d1d84e4988f58f752feba6b4cc429`.
The frozen 79-file publication manifest, four new AST checks, 106 local
links, and specification/lesson-index checks pass. Existing Huang,
Section-5, published-block, substitution, W-block, decomposition and Lean
certificate checks pass; the unchanged complete Lean build passes
(3,017 jobs). This is regression evidence, not a formalization of (1).
The full Python suite is still running at this checkpoint; no full-suite
pass is asserted here.

Regression closeout, 2026-10-21 21:25 UTC: the inherited full Python run
completed successfully: **2,229 passed in 1955.25 seconds**. Together with
the already completed certificate checks and 3,017-job Lean build, this
closes the production regression gate. It does not formalize the new
ordinary algebraic or geometric proofs; diagnostic replays are separate.

## 6. What this stops, and what remains worth investigating

No further prime-power or composite-coefficient paired-H2 detector of
THIS marked pair can distinguish it. The result also rules out those
detectors after forgetting some of the retained data. It does not concern
every reflected pair, all complements, or the complete neck-system theorem.

The remaining algebraic possibility is a GLOBAL integral marked lattice
class inside this common genus, not another local residue test. Relative
chain or Postnikov data and smooth relative cap geometry retain additional
information not classified by (1). None has been matched or distinguished
here. Ambient equivalence of the individual necks, after forgetting the
outer neck, remains OPEN; the complete-system signed theorem is unchanged.

The next reading target is therefore integral genus/patching for these
marked group-ring forms, alongside the distinction between paired $H_2$
data and a relative geometric realization. More finite-coefficient
homology searches for this pair are no longer a useful direction.

A first reading guardrail is already clear. The introduction to
[Brandhorst--Hofmann, with Manthe's appendix](https://arxiv.org/pdf/2104.12529)
distinguishes determinant/special-genus data from an isometry class and
uses indefiniteness for the single-class assertion. Our rational trivial
$G$-component is negative definite of rank eight, while the four nontrivial
Hermitian components are indefinite. We have NOT checked an integral
patching theorem for this mixed, boundary-marked group-ring object.
Treating it as one ordinary indefinite Hermitian lattice would discard
precisely the integral coupling that remains to be investigated.
The [fixed-factor follow-up](MATSUMOTO_FIXED_FACTOR_PATCHING.md) now proves
that the fixed integral quotient itself is -9I8 and that any prescribed
integral identification of it can be imposed in EVERY local marked paired
comparison. This sharpens, rather than bypasses, that guardrail: the local
fixed action can be adjusted, but a global coupled integer map is still open.
