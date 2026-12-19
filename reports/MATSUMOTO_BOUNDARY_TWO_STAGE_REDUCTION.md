# The remaining boundary two-stage comparison is a finite translation problem

Date: 2026-10-21. Status: `exact_external`: ordinary integral arguments
and a fresh exact Smith-invariants cross-check for both actual modules.
The geometric source identifications and these ordinary proofs still need
specialist review. This is not a Lean theorem, an actual computed boundary
difference, or a boundary-relative homotopy/diffeomorphism result.

**Source-input follow-up:** the
[ordered annulus reconstruction](MATSUMOTO_BOUNDARY_ANNULUS_RECONSTRUCTION.md)
now supplies explicit representatives of the actual boundary two-stage
maps, by an ordinary local-asphericity/handle proof and separate integer
replay. It closes the source-map construction gate left open below;
neither the comparison class nor its translation subgroup is computed.

**Further update:** the
[relative two-type comparison](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md)
now proves the actual quotient comparison class is ZERO, using separately
replayed cone fillings and ordinary polar/global patching. The full
translation image remains unclassified. This does not establish full
boundary homotopy into the actual disk piece or smooth/ambient equivalence.

## 1. Setup and strongest statement

Keep the actual pieces and native marking from the
[paired cellular theorem](MATSUMOTO_PAIRED_CELLULAR_EQUIVALENCE.md):

\[
G=C_3^2,\quad\Lambda=\mathbb Z[G],\quad
Y=\Sigma_2\times S^1,\quad
M_s=\pi_2(Z_s)=H_2(\widetilde Z_s;\mathbb Z),\qquad s=0,-3.
\]

The common boundary quotient kills the circle and surjects onto $G$ on
the surface. Its cover is $\widehat Y=\Sigma_{10}\times S^1$.
Write $R=H_2(\widehat Y;\mathbb Z)$ and $j_s:R\to M_s$ for the actual
native inclusion. The actual two-dimensional spines have augmented
cellular extensions

\[
0\to M_s\to C_{2,s}=\Lambda^{17}\to\Lambda^4\to\Lambda
\to\mathbb Z\to0
\]

with canonical generators $\kappa_s\in H^3(G;M_s)=\mathbb Z/9$.
The preceding theorem supplies an integral paired isomorphism $L$ fixing
all native boundary columns and carrying $\kappa_0$ to $\kappa_{-3}$.

**Theorem (boundary two-stage reduction).** Fix the based boundary map
$q:Y\to BG$, the native deck marking, and Postnikov models over $BG$.
For either coefficient module $M_s$,

\[
\boxed{K_s:=\ker\bigl[H^2(Y;M_s)\to
\operatorname{Hom}_{\Lambda}(R,M_s)\bigr]
=\operatorname{Tor}H^2(Y;M_s)\cong(C_3)^5.}
\]

Here the map is restriction to the cover followed by evaluation. In fact

\[
H^2(Y;M_s)\cong\mathbb Z^{289}\oplus(C_3)^5,
\qquad H^1(G;M_s)\cong(C_3)^2,\qquad H^2(G;M_s)=0.
\]

The induced map $\Phi_L:P_2(Z_0)\to P_2(Z_{-3})$ is unique up to based
homotopy over $BG$ with the prescribed $\pi_1$ and $\pi_2$ maps. Thus the
actual boundary maps determine a difference $\Delta_L\in K_{-3}$;
its value is NOT computed here.

Let $\mathcal A$ be the group of native-$G$-linear automorphisms of $M_{-3}$
preserving its pairing, $j_{-3}$ pointwise, and $\kappa_{-3}$. There is a
homomorphism

\[
\tau:\mathcal A\longrightarrow K_{-3}
\]

whose image acts by translations on these boundary two-stage differences.
In particular

\[
\boxed{\overline\Delta\in K_{-3}/\operatorname{im}\tau}
\]

is independent of the choice of paired canonical-class-preserving $L$.
Its vanishing is equivalent to the existence of SUCH a comparison making
the boundary maps homotopic after projection to the target TWO-TYPE.
Neither $\operatorname{im}\tau$ nor $\overline\Delta$ is computed here.

This is an obstruction for the stated fixed native marking and paired
comparisons, not for all possible boundary identifications. Even vanishing
does NOT yet give a homotopy of boundary maps into the actual disk piece,
a boundary-pair equivalence, or a smooth/ambient equivalence.

## 2. Integral cohomology proof

Since the circle acts trivially, its cellular cochain differential is
zero and the product cellular complex gives

\[
H^2(Y;M)\cong H^2(\Sigma_2;M)\oplus H^1(\Sigma_2;M),
\qquad H^2(\Sigma_2;M)\cong M_G.
\]

First compute the torsion of $M_G$. Put $B_1=\operatorname{im}D_2$ and
$B_0=\operatorname{im}D_1$. The homology long exact sequence gives

\[
0\to H_1(G;B_1)\to M_G\to (C_2)_G.
\]

The right-hand image is free abelian. The left-hand group is finite, and
two further dimension shifts through the free $C_1,C_0$ terms identify it
with $H_3(G;\mathbb Z)$. The integral cyclic-group Kunneth calculation
therefore gives

\[
\operatorname{Tor}M_G\cong H_3(C_3^2;\mathbb Z)\cong(C_3)^3.
\]

For the other summand, the surface cover gives inflation-restriction

\[
0\to H^1(G;M)\to H^1(\Sigma_2;M)\to
\operatorname{Hom}_{\mathbb Z}(H_1(\Sigma_{10}),M)^G.
\]

The right-hand group is free abelian. Three Tate-cohomology dimension
shifts through the augmented cellular extension give

\[
H^1(G;M)\cong\widehat H^{-2}(G;\mathbb Z)
=H_1(G;\mathbb Z)\cong(C_3)^2,
\quad
H^2(G;M)\cong\widehat H^{-1}(G;\mathbb Z)=0.
\]

Consequently the torsion of the surface $H^1$ is exactly $(C_3)^2$.
The rational native module has invariant rank $13$; coinvariants have the
same rational rank. The twisted surface Euler characteristic then gives
$\operatorname{rank}H^1(\Sigma_2;M)=276$, so the boundary free rank is
$13+276=289$ and its torsion is $(C_3)^5$.

Finally, $M$ is torsion-free, and the boundary cover has free $H_1$.
Thus integral universal coefficients identify
$H^2(\widehat Y;M)$ with $\operatorname{Hom}_{\mathbb Z}(R,M)$.
Finite-cover transfer makes restriction an isomorphism onto the invariant
part after tensoring with $\mathbb Q$. Its integral target is torsion-free;
its kernel is therefore exactly the torsion just computed. Surjectivity
of integral restriction is NOT asserted or needed.

## 3. Why this is precisely two-stage information

Let $P=P_2(Z_{-3})$ and write $b_s:Y\to P_2(Z_s)$ for the actual boundary
map followed by the Postnikov projection. Homotopy classes of lifts over
the FIXED based map $q$ form a torsor for $H^2(Y;M_{-3})$, since the fiber
of $P\to BG$ is $K(M_{-3},2)$ and at least one lift exists.
Changing a lift by $\alpha$ changes its induced cover $H_2$ map by the
restriction/evaluation of $\alpha$. Hence the lifts with a fixed realizable
$H_2$ map form a torsor for $K_{-3}$: exactly 243 classes in THIS fixed
two-stage mapping problem, not 243 embedded necks or geometric objects.

For completeness, the standard low-degree evaluation sequence for a
source spine $X$ and target coefficient module $M$ is

\[
0\to H^2(G;M)\to H^2(X;M)\to
\operatorname{Hom}_{\Lambda}(\pi_2X,M)
\xrightarrow{a\mapsto a_*\kappa_X}H^3(G;M).
\]

Differences of maps over $BG$ are measured by the middle cohomology
group; the evaluation map measures their difference on $\pi_2$.
Since $H^2(G;M)=0$, a prescribed compatible $L$ leaves no further
two-stage-map choice. Extending across the cells of dimension at least
four in a Postnikov model adds no such choices. This proves the uniqueness
used to define

\[
\Delta_L=b_{-3}-\Phi_Lb_0\in K_{-3}.
\]

This is also the relative-$k$-invariant problem studied by Conway and
Kasprowski: [*The first relative k-invariant*, Theorem 1.1](https://arxiv.org/pdf/2510.18796).
It is the RELATIVE class, not the already matched absolute generator,
that is relevant now. A three-dimensional boundary can still retain
higher homotopy information after its maps to a two-type agree.

## 4. Why allowed comparisons act by translations, not general linear maps

There is a useful elementary strengthening of the finite reduction.
If $A\in\mathcal A$, then $(A-I)_*\kappa=0$. The Hom/Ext exact sequence
for $0\to M\to C_2\to B_1\to0$, followed by dimension shifting, implies
that $A-I:M\to M$ extends across $C_2$. Thus

\[
A-I=t\circ\iota,\qquad
M\xrightarrow{\iota}\Lambda^{17}\xrightarrow{t}M.
\]

This is an INTEGER free-module factorization. Moreover

\[
H^2(Y;\Lambda^{17})\cong H^2(\widehat Y;\mathbb Z)^{17}
\]

is torsion-free. Applying cohomology to the factorization therefore shows
that $A-I$ kills $K=\operatorname{Tor}H^2(Y;M)$. Every $A\in\mathcal A$
acts as the IDENTITY on $K$; this is not a computation on a sample of
automorphisms.

Choose the unique two-stage self-equivalence $\Phi_A$ with the prescribed
action $A$, and put $\tau(A)=\Phi_A b_{-3}-b_{-3}$. Since $A$ fixes $j$,
this belongs to $K$. The torsor action gives

\[
\tau(AB)=\tau(A)+A_*\tau(B)=\tau(A)+\tau(B).
\]

Thus $\operatorname{im}\tau$ is an $\mathbb F_3$-subspace, and $\tau$
factors through the mod-three abelianization of $\mathcal A$. Replacing
$L$ by $AL$ changes $\Delta_L$ to $\Delta_L-\tau(A)$, proving the claimed
quotient criterion. In particular the candidate obstruction group has
order $3^d$ for some UNCOMPUTED $0\le d\le5$. No nonzero obstruction has
been exhibited, and not every candidate lift is asserted to arise from a
four-manifold boundary.

## 5. Source and literature gates: why there is no automatic upgrade

The existing source computation determines the actual boundary $H_2$
inclusion: the fiber column is $(0,-\mathbf1_9)$, and the other twenty
columns are the ordered thimble sweeps with face coordinates zero. The
free-group monodromy is $\operatorname{Inn}(R^2)$, with the positive
boundary exponent retained. Proper section intersection evaluations
normalize these columns. See the
[native-boundary proof, Section 2](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md#2-resolving-the-full-boundary-marking).

These data do not yet record a source-derived cellular boundary CHAIN
map through degree two, with chosen attaching/nullhomotopy data and its
degree-three compatibility. Picking an arbitrary chain map realizing the
same $j$ would select an arbitrary member of the very torsor being tested.
It cannot be substituted for the actual geometric boundary inclusion.

There is a small concrete model for the missing input. Use the product
CW structure of $Y$, with cells $(1,5,5,1)$: four surface edges and the
circle edge, one surface face and four edge-times-circle faces, and one
three-cell. Keep the actual fiber inclusion, and contract the circle
edge using the source section disk. The surface face then maps to the
corresponding cap face of the actual handle spine, in the same fixed
orientation. Each of the four mixed faces becomes a sphere class in $M$.
Write these classes as

\[
v_s:C_1(\widehat\Sigma_2)\cong\Lambda^4\longrightarrow M_s.
\]

The three-cell requires $v_sD_{2,\Sigma}=0$: this is exactly a twisted
surface ONE-COCYCLE. Its restriction to cover cycles gives the twenty
known native torus-sweep columns. Modulo changing the circle contraction,
its class lies in $H^1(\Sigma_2;M_s)$. Restriction to cover $H_1$ loses
exactly its $(C_3)^2$ torsion, by the same transfer argument as above.
Thus, once the actual fiber inclusion is held fixed, only TWO ternary
cohomology coordinates remain invisible in the source sweep data. This
does not assign those coordinates: $v_s$ must come from the actual
ordered handle/nullhomotopy construction, not an arbitrary solution of
its cocycle and sweep equations. The other three coordinates of $K$ concern
comparison of the fiber maps themselves. Higher boundary data remain
outside this two-stage model.

The applicable next source framework is
[Conway--Kasprowski, *4-manifolds with a given boundary*, Sections 2 and 6](https://arxiv.org/pdf/2510.18836).
Their Theorem 1.1 includes finite two-generator abelian groups, but also
requires $H_1(Y;\Lambda)^*=0$. Our boundary module has integral rank 21,
and finite-group coinduction identifies its $\Lambda$-dual with its
ordinary integral dual, so this hypothesis FAILS. Their Theorem 1.3
relaxes the boundary condition only for torsion-free 3-manifold groups;
$C_3^2$ fails that group hypothesis. Neither theorem supplies a relative
equivalence here. The general obstruction framework remains useful, but
its actual relative inputs and subsequent obstructions must be checked.

## 6. Exact cross-check and next concrete target

The [diagnostic](diagnostics/matsumoto_boundary_twisted_cohomology.py)
uses the actual integral rank-125 modules, the native surface Fox complex,
and the cyclic tensor resolution. It computes Smith INVARIANTS ONLY:

| Group | Both $s=0,-3$ |
|---|---|
| $H^1(G;M_s)$ | $(C_3)^2$ |
| $H^2(G;M_s)$ | $0$ |
| $H^1(\Sigma_2;M_s)$ | $\mathbb Z^{276}\oplus(C_3)^2$ |
| $H^2(\Sigma_2;M_s)$ | $\mathbb Z^{13}\oplus(C_3)^3$ |
| $H^2(Y;M_s)$ | $\mathbb Z^{289}\oplus(C_3)^5$ |

It checks the exact group action and cochain squares, and matches the
surface top cohomology to native coinvariants. Positive finite-group
cohomology is rationally zero; integral torsion in $H^{i+1}$ is the
torsion of $\operatorname{coker}\delta^i$, because the remaining image is
free abelian. No large Smith change-of-basis, finite-cocycle promotion,
boundary comparison, or independent solver-free certificate is claimed.

```bash
uv run python reports/diagnostics/matsumoto_boundary_twisted_cohomology.py
```

Next: derive the four actual mixed-face sphere classes $v_s$ from the
ordered Lefschetz handle construction and source section contraction;
retain the actual fiber face map; then compute the relative class and
evaluate $\tau$ on justified generators. Keep the later
boundary-to-actual-space and smooth extension questions separate. More
plain paired-homology comparisons or another Hurwitz word ball would not
address this missing information.

## 7. Concrete source identities for the next reconstruction

The first local tracks need no curve inference. In the same free basis,
the source $B_0$ acts by

\[
y_1\mapsto y_1,\qquad y_j\mapsto y_1y_j\quad(j=2,3,4).
\]

Its elementary annulus row is $(0,1,1,1)$; evaluated on the actual group
cover it annihilates the surface relator face. Put $u=1234$,
$\alpha=1123$ and $\beta=2112$. The two transports

\[
H_1=\alpha\,(54)\,u^{-1},\qquad
H_2=\beta\,(43)(54)\,u^{-1}
\]

satisfy $H_iB_0H_i^{-1}=B_i$ as EXACT free-group actions, and send $y_1$
to the two precisely encoded source vanishing words

\[
1\,\bar2\,1\,\bar4\,3\,\bar2\,1,
\qquad 1\,\bar2\,3\,\bar2\,1\,\bar4.
\]

For the separating factor use the Nielsen basis

\[
a=y_1y_2^{-1},\quad b=y_3y_2^{-1},\quad
p=y_1y_2^{-1}y_3,\quad d=y_4.
\]

The source word is $[a,b]$, and its twist $(21)^6$ conjugates $a,b$ by
$[a,b]$ while fixing $p,d$. The inverse substitution is
$y_1=ab^{-1}a^{-1}p$, $y_2=b^{-1}a^{-1}p$, $y_3=a^{-1}p$, $y_4=d$.
Both inverse identities and the full partial-conjugation action have been
checked by exact free reduction, not homology.

These identities supply candidate local annulus nullhomotopy tracks for
all sixteen factors after the source conjugations. The next step is to
assemble their ordered chain homotopy, account for the closing
$\operatorname{Inn}(R^2)$ cap track, and verify the full mixed-face cocycle
and all native sweep columns. That assembly and its identification with
the actual boundary inclusion have NOT yet been performed here.
