# The cellular-generator orbit has no additional global obstruction

Date: 2026-10-21. Status: `exact_external`: ordinary local-group and
strong-approximation proof, supported by independently replayed actual
norm-line maps. Specialist review remains outstanding. This does NOT
settle the remaining local orbit or imply a geometric equivalence.

**Follow-up:** the [paired cellular equivalence](MATSUMOTO_PAIRED_CELLULAR_EQUIVALENCE.md)
now supplies a class-preserving local point, lifts it without changing
cohomology, and applies this global reduction. Thus the particular pair
has a global class-preserving comparison and an absolute homotopy
equivalence. The full automorphism image remains unclassified, and the
actual boundary homotopy map is still not matched.

## 1. Precise reduction

Keep the original marked paired lattices $M_0,M_{-3}$, native $G=C_3^2$,
and canonical cellular classes $\kappa_s\in H^3(G;M_s)\cong\mathbb Z/9$.

**Theorem.** For every paired native-boundary $\mathbb Z_3[G]$-isomorphism
$\ell_3:M_0\otimes\mathbb Z_3\to M_{-3}\otimes\mathbb Z_3$, there is a
GLOBAL integer paired native-boundary isomorphism $L:M_0\to M_{-3}$
inducing the SAME transport of $\kappa_0$. Its integral identification
of the fixed quotients may be prescribed in advance.

In particular,

$$\boxed{\text{a global paired marked $\kappa$-preserving map exists}
\iff\text{one exists over $\mathbb Z_3$}.}$$

For either piece the global and $3$-adic boundary-fixed paired
automorphism groups have the SAME image on $H^3(G;M_s)$. This image is
either trivial or $\{1,4,7\}$ by the
[native-fiber constraint](MATSUMOTO_BOUNDARY_CELLULAR_CLASS.md).
The value of this full image is not determined. The particular pair's
$\kappa$-preserving comparison is now proved in the follow-up; the
displayed equivalence remains the separate reduction theorem used there.

The previously proved integer isometry remains an existence theorem
without an explicit global matrix. The new assertion is that global
patching need not lose any cellular-class action actually realizable
by a local paired comparison.

## 2. One local generator is enough, for a proved reason

Put $\tau=1+2\zeta$, so $\tau^2=-3$, and let

$$\mathcal U=\{\eta\in O_3^\times:\eta\bar\eta=1,
\quad\eta\equiv1\pmod{\lambda^3}\}.$$

**Lemma.** The element

$$\eta_0=\frac{1+3\tau}{1-3\tau}=\frac{-5+3\zeta}{7}$$

topologically generates $\mathcal U$.

**Proof.** Cayley parametrization is a bijection

$$t\in3\mathbb Z_3\longleftrightarrow
\eta(t)=\frac{1+t\tau}{1-t\tau}\in\mathcal U.$$

The inverse is $t=(\eta-1)/(\tau(\eta+1))$; norm one makes it
rational, and the valuations make it a multiple of three. The group law
in this parameter is $(t+s)/(1-3ts)$. Tripling sends

$$t\longmapsto 3t\frac{1-t^2}{1-9t^2},$$

so increases its $3$-valuation exactly one. The filtrations
$t\in3^a\mathbb Z_3$ have successive quotients of order three, and
the successive third powers of $\eta(3)$ generate every quotient.
Their powers are therefore dense. $\square$

This is not an inference from testing several units. The tested unit
is an explicitly proved topological generator.

## 3. Four actual principal corrections are invisible to the cellular class

Fix the explicit $\Gamma_3$-linear splitting at the SATURATED radical
obtained by lifting the certified global $O$-basis generators with the
maximal-order character idempotents. For each of the four labelled
Hermitian quotient factors choose the actual norm line used in the
[integral comparison](MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md).

Write $P_i$ for its projection lifted to the FULL original rational
middle module, and

$$q_{i,\eta}=1+(\eta-1)P_i.$$

These are the specific lifts, not an assertion about every lift of a
quotient isometry. Their projections are integral on $\Gamma_3M_{-3}$
and have character support $i$. For $\eta\in\mathcal U$ they are
identity modulo the conductor on the normalized lattice, hence preserve
the original $M_{-3}\otimes\mathbb Z_3$ and native boundary pointwise.

The exact certificates establish, separately for ALL FOUR factors,

$$q_{i,\eta_0*}\kappa_{-3}=\kappa_{-3}.$$

The line generators are actual integer cycle vectors. The separate
checker reconstructs their projections directly from the original
pairing, verifies all nine deck equations, the full boundary, the form,
two-sided inverse and $3$-integrality. Primal mod-nine fillings and the
canonical dual prove the asserted cohomology action. They are actual
rational maps integral at three, not finite matrices merely presumed
to lift. They are NOT global integer maps.

For a fixed line, $\eta\mapsto q_{i,\eta}$ is a continuous group
homomorphism. Its action on the finite cohomology group is continuous:
two maps differing by nine times a module map have the same action,
because $9H^3(G;M)=0$. All powers of $\eta_0$ fix $\kappa$; density
and continuity therefore prove

$$q_{i,\eta*}\kappa_{-3}=\kappa_{-3}
\quad\text{for EVERY }\eta\in\mathcal U.$$

Thus the determinant correction used in the integer patching argument
is invisible to this cellular class. The earlier counterexample to
arbitrary-depth full-unitary approximation remains true; its determinant
obstruction simply does not obstruct this particular class.

## 4. Carry a local cellular action through the global patch

First normalize the local fixed-quotient action to a chosen integral
identification $T$, using the
[augmentation lifting theorem](MATSUMOTO_FIXED_FACTOR_PATCHING.md).
That correction is supported on a free $\mathbb Z_3[G]^8$ summand;
its positive group cohomology vanishes, so the correction does NOT
change the transport of $\kappa$.

Choose a global normalized paired map $\Phi:\Gamma M_0\to\Gamma M_{-3}$
with the chosen $T$, as in the
[global Hermitian comparison](MATSUMOTO_GLOBAL_EISENSTEIN_COMPARISON.md).
The local difference $h=\widetilde\ell_3\Phi_3^{-1}$ acts trivially
on the marked saturated radical and on the trivial nondegenerate
quotient. Its four unitary determinants can be changed to matching
global roots of unity by multiplying the above $q_{i,\eta}$.
Call their product $q$; it fixes $\kappa_{-3}$ and the full native
boundary, and is identity at the conductor. Thus $h'=qh$ has the
required exact GLOBAL determinant values.

Apply SPECIAL-unitary strong approximation, now at sufficient precision
to match the FULL map modulo $9\mathfrak f$, rather than merely
$\mathfrak f$. The radical Hom-shears also admit approximation at this
depth. Keep the definite quotient action exactly identity and the radical
mark exactly fixed. As before, include all denominator primes when
imposing global integrality. The applicable theorem is
[Kirschmer, Theorem 5.1.3](https://www.math.uni-bielefeld.de/~mkirschm/papers/herm.pdf).

The resulting global normalized automorphism $A$ satisfies

$$(A\Phi-q\widetilde\ell_3)(\Gamma_3M_0)
\subset9\mathfrak f\Gamma_3M_{-3}\subset9M_{-3,3}.$$

The conductor inverse-image criterion makes $L=A\Phi$ an isomorphism
of the ORIGINAL integer lattices. Its mod-nine action on them agrees
with $q\ell_3$, so it has the same cohomology transport as $\ell_3$.
The converse follows by completion. For automorphisms use the same
argument with source and target equal (or conjugate by any existing
paired comparison); this proves equality of the images. $\square$

Only the special unitary group is approximated at arbitrary depth.
The full unitary determinant is corrected first, at conductor depth,
by maps now proved not to alter the cellular class. There is no
contradiction with the exact higher-level determinant negative.

## 5. Reproduction and next mathematical gate

The [producer](diagnostics/matsumoto_cellular_norm_line_probe.py),
[compact line witness](diagnostics/matsumoto_cellular_norm_line_witness.json)
and [independent projection replay](diagnostics/matsumoto_cellular_norm_line_replay.py)
certify the four generators. The whole-principal-family and global
claims are ordinary proofs, not statements mechanically proved by
those four finite cohomology checks or by Lean.

```bash
uv run python reports/diagnostics/matsumoto_cellular_norm_line_probe.py --compact
uv run python reports/diagnostics/matsumoto_cellular_norm_line_replay.py
```

The follow-up now exhibits a local comparison realizing unit ONE and
proves its actual lift; classifying the other automorphism units is no
longer necessary for comparing this pair. The earlier selected-point
lifting failures remain valid. The useful next target is the actual
boundary homotopy map, proper-section-disk data and smooth/ambient
realization, not another ordinary paired or cellular-generator detector.
