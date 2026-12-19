# A boundary-identity TOP homeomorphism for the actual pair

Date: 2026-10-21 (local). Status: `exact_external`: an ORDINARY
application of published normal-invariant, K/L-theory and relative
topological surgery results, starting from the preceding relative
homotopy theorem. Source geometry, upstream arithmetic and the ordinary
proof still await specialist review. This is NOT Lean geometry, a
diffeomorphism, a fibration isomorphism or a proper-section-disk theorem.

**Smooth follow-up:** the
[relative smoothing argument](MATSUMOTO_RELATIVE_SMOOTH_STABILIZATION.md)
now gives a smooth $s$-cobordism with the original end smoothings and a
boundary-collar-fixed diffeomorphism after some FINITE number of interior
$S^2\times S^2$ stabilizations. No bound, one-stabilization result or
unstabilized diffeomorphism is asserted. The TOP theorem below is the
input to that separate smoothing/stabilization step.

## 1. Strongest result

Keep the ACTUAL disk pieces $Z_0,Z_{-3}$ and their native boundary
$Y=\Sigma_2\times S^1$ with $\pi_1(Z_s)=G=C_3\times C_3$.
The [relative homotopy theorem](MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md)
gives a degree-one homotopy equivalence $f:Z_0\to Z_{-3}$ with
$f|_Y=\operatorname{id}_Y$.

**Theorem.** There is an orientation-preserving TOP homeomorphism

\[
\boxed{\Psi:(Z_0,Y)\longrightarrow(Z_{-3},Y),
       \qquad\Psi|_Y=\operatorname{id}_Y.}
\]

It may be chosen to induce the same maps as $f$ on $\pi_1$, $\pi_2$
and relative $H_2(-,Y;\mathbb Z[G])$. Thus it retains the native
boundary and the previously prescribed fixed-quotient action. It is NOT
claimed homotopic to the particular $f$ relative to $Y$: a Novikov pinch
may change that homotopy class while keeping those algebraic maps.

Only THIS PAIR is treated. No all-parameter Matsumoto constancy, smooth
equivalence, proper-section-disk control or equivalence of Lefschetz
fibrations follows.

## 2. The three group-theoretic gates

Write $\Lambda=\mathbb Z[G]$, with the standard untwisted involution.
The required facts are

\[
\boxed{H_2(G;\mathbb F_2)=0,\qquad
       \operatorname{Wh}(G)=0,\qquad L_5^s(\Lambda)=0.}
\]

The group is finite, hence good for Freedman--Quinn surgery and
$s$-cobordism. Goodness ALONE is not the argument: all three additional
gates and the normal-invariant adjustment below are used.

**Mod-two group homology.** Since $|G|=9$ is invertible in $\mathbb F_2$,
averaging contracts the positive-degree bar complex. A separate exact
replay checks this in degrees one and two, with normalized chain ranks
$8,64,512$, using

\[
d_2s_1=I_8,\qquad d_3s_2+s_1d_2=I_{64},\qquad d_2d_3=0.
\]

**The whole Whitehead group, not only its rational rank.** For an
elementary abelian $p$-group of rank $k$,
[Bouc--Romero, Lemma 3.3 and Theorem 3.7](https://arxiv.org/pdf/1604.06306v2)
give

\[
\operatorname{rank}\operatorname{Wh}(G)
 =\frac{(p^k-1)(p-3)}{2(p-1)},\qquad
\operatorname{SK}_1(\mathbb Z[G])
 \cong(C_p)^{(p^k-1)/(p-1)-\binom{p+k-1}{p}}.
\]

At $p=3,k=2$ the free rank is zero and the torsion rank is $4-4=0$.
Thus $\operatorname{Wh}(C_3^2)=0$, not merely
$\operatorname{Wh}(C_3^2)\otimes\mathbb Q=0$.
An exact cross-check of their SK1 presentation evaluates the four cubic
monomials at $(1,0),(0,1),(1,1),(1,2)$ modulo three. Its integer
representative matrix is

\[
\begin{pmatrix}1&0&0&0\\0&0&0&1\\1&1&1&1\\1&2&1&2\end{pmatrix},
\]

with determinant $-1$ and an independently replayed two-sided integer
inverse. The link from that presentation to SK1 is the cited theorem,
not a computer proof of algebraic K-theory.

**The degree-five surgery group.** Bak's odd-order vanishing theorem
gives $L_5^s(\Lambda)=L_5^h(\Lambda)=0$. The statement is recalled at the
start of [Davis, Evaluation of odd-dimensional surgery obstructions with
finite fundamental group](https://jfdavis.pages.iu.edu/papers/d_odd_eval.pdf).
The original reference is Bak, *Topology* 14 (1975), 367--374,
[DOI 10.1016/0040-9383(75)90021-X](https://doi.org/10.1016/0040-9383(75)90021-X).
Since $\operatorname{Wh}(G)=0$, the simple/homotopy decoration distinction
also disappears here. The vanishing theorem is an EXTERNAL input, not
something proved by the finite bar calculation.

## 3. Match normal invariants before invoking surgery exactness

View $f$ as a degree-one relative TOP normal map to $X=Z_{-3}$, with
the fixed boundary identification. Its surgery obstruction is zero
because it is already a homotopy equivalence. Its relative
Kirby--Siebenmann defect is zero because both disk pieces are smooth
and their specified boundary identity is smooth.
In Khan's notation this is
$\operatorname{ks}(f)=f_*(\operatorname{ks}(Z_0)\cap[Z_0,Y])
-\operatorname{ks}(X)\cap[X,Y]=0\in H_0(X;\mathbb F_2)$.
Vanishing of this defect does NOT assert $\eta(f)=0$; the remaining
codimension-two normal invariant is the reason for the pinch adjustment.

Apply [Khan, On smoothable surgery for 4-manifolds,
Hypothesis 3.2 and Proposition 3.5](https://arxiv.org/pdf/math/0702074v6).
The hypothesis asks that
$\kappa_2:H_2(G;\mathbb F_2)\to L_4^h(\Lambda)$ be injective on a
specified subgroup. Its domain is ZERO, so the hypothesis holds.
The proposition is explicitly for compact manifolds WITH BOUNDARY and
normal bordisms relative to its identity. All its hypotheses apply here.

It gives a TOP normal bordism, relative to $Y$, between $f$ and a
Novikov-pinch self-equivalence $p_\alpha:X\to X$. Equivalently

\[
\eta(f)=\eta(p_\alpha)\quad\text{in }[X/Y,G/\mathrm{TOP}].
\]

The proof in Khan's pages 8--9 obtains a spherical mod-two normal
invariant and uses

\[
X\longrightarrow X\vee S^4
 \xrightarrow{1\vee\Sigma\eta}X\vee S^3
 \xrightarrow{1\vee\eta}X\vee S^2
 \xrightarrow{1\vee\alpha}X.
\]

This pinch is supported away from the boundary. It induces the identity
on $\pi_1$, $\pi_2$, and relative $H_2(-,Y;\Lambda)$: adjoining the
$S^4$ summand does not change degree-two data, and the map is identity
on the original summand. No explicit value of the normal invariant of
our particular $f$ is needed for this existence argument.

## 4. Exactness gives an actual relative homeomorphism

Use the relative simple TOP surgery sequence

\[
L_5^s(\Lambda)\longrightarrow\mathcal S^s_{\mathrm{TOP}}(X,Y)
 \xrightarrow\eta [X/Y,G/\mathrm{TOP}]
 \longrightarrow L_4^s(\Lambda).
\]

It is available because the actual group is good. See
[Freedman--Quinn, Theorem 11.5 and Section 11.5.1](https://archive.mpim-bonn.mpg.de/4789/2/FreedmanQuinn-TopologyOf4Manifolds-Reformatted2013.pdf).
Both $f$ and $p_\alpha$ are SIMPLE since $\operatorname{Wh}(G)=0$.
Exactness says the fibers of $\eta$ are the $L_5^s$ orbits. Because
$L_5^s=0$, the equality of normal invariants implies
$[f]=[p_\alpha]$ in the relative structure set.

We use the HOMOTOPY-equivalence version of this structure set.
Freedman--Quinn Section 11.4 explains the identification with their
initial homology-equivalence formulation for good groups via the plus
construction. We do not identify arbitrary homology cobordisms with
homotopy cobordisms without that step.

Thus there is a relative $s$-cobordism between the two source manifolds,
with the specified product on the vertical boundary $Y\times I$.
The relative TOP $s$-cobordism theorem makes it a product, retaining
that boundary identification. In the 2013 reformatted source this is
Section 7.1, Theorem 7.2, printed pages 105--106 (the numbering differs
from the original edition). It yields an orientation-preserving
homeomorphism $\Psi:Z_0\to X$ with $\Psi|_Y=\operatorname{id}_Y$ and

\[
p_\alpha\circ\Psi\simeq f\quad\text{relative to }Y.
\]

Since $p_\alpha$ acts identically on the three algebraic groups above,
$\Psi$ realizes their prescribed maps. This proves the theorem. It
does NOT show that $f$ itself is homotopic to a homeomorphism rel $Y$.
Nor does a TOP product supply a smooth product in dimension five.

## 5. A concrete cap consequence and exact limitations

For ANY fixed collared oriented cap $C$ with $\partial C=-Y$, the map

\[
\Psi\cup\operatorname{id}_C:
Z_0\cup_Y C\longrightarrow Z_{-3}\cup_Y C
\]

is an orientation-preserving homeomorphism, fixing $C$ POINTWISE.
For the native trivial fiber cap $C=\Sigma_2\times D^2$, the two
capped manifolds are therefore homeomorphic with the chosen regular
fiber neighborhood fixed. This is a stronger geometric consequence
than absolute homotopy agreement, but is still not an isomorphism of
fibrations or a claim about the full original $W_n$ family.

Chosen proper section disks INSIDE $Z_s$ were not included in the
normal-map or surgery data and need not be carried to one another.
Their extension problem and the smooth boundary-identity problem remain
separate. The withdrawn barbell/diffeomorphism argument is not revived.
No claim of novelty is made for this standard surgery upgrade.

## 6. Verification and source lock

The [producer](diagnostics/matsumoto_relative_surgery_gate.py) writes an
explicit [small algebra witness](diagnostics/matsumoto_relative_surgery_gate_witness.json).
The [separate replayer](diagnostics/matsumoto_relative_surgery_gate_replay.py)
imports no producer, inverse, Smith routine or equation solver. It checks
all bar contraction identities and both cubic-frame inverse products,
rejects seven malformed or false witnesses, and ACCEPTS a genuinely
different contraction obtained by adding a nonzero boundary cycle.
An invertible but wrong SOURCE evaluation is rejected.
The [replay log](diagnostics/matsumoto_relative_surgery_gate_replay_log.json)
records these exact algebraic gates, NOT geometric surgery or TOP maps.

```bash
uv run python reports/diagnostics/matsumoto_relative_surgery_gate.py
uv run python reports/diagnostics/matsumoto_relative_surgery_gate_replay.py
```

The inspected primary PDF hashes are:

- Khan v6: `fea876e0f390f12856eb93a732dee67c89b77c0a73217e6cac9d3af71b80a21d`.
- Bouc--Romero v2: `f5856c55422629cef8970d9e5b3ac630350aa6e5f039f0f771e236ba338d49ef`.
- Davis: `ad2b803093bf944e0dd930b8046e2c3463195296f7dd40ded157b502c1f02c18`.
- Freedman--Quinn reformatted: `48a6d8d2cd7181f71fbff0c3ed52ec17a17d86238963cb7a3b47bf4fa0648599`.

Relevant complete pages were inspected visually to check hypotheses,
decorations, the actual pinch construction and boundary formulations.
The geometric and K/L-theoretic arguments remain ordinary external
mathematics; these files do not constitute a Lean proof of a homeomorphism.

Verification checkpoint: the new witness and separate replay log regenerate
byte-identically, including all seven rejection controls and the valid
alternative contraction. Selected deterministic certificate/artifact checks
and the 3,017-job Lean build passed again. The unchanged production Python
suite's latest completed run remains 2,229 passing tests; the new research
replayer was run separately, not counted as additional pytest tests.
None of these checks mechanically certifies the normal bordism or surgery.
