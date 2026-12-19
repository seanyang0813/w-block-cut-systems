# The native fiber fixes the cellular class modulo three

Date: 2026-10-21. Status: `exact_external`: an ordinary cohomology
argument supported by exact integer cocycles and separate primal/dual
replay. No geometric realization or complete Postnikov orbit is claimed.

The [companion reduction](MATSUMOTO_CELLULAR_LOCAL_GLOBAL_REDUCTION.md)
now proves that the GLOBAL paired automorphism image for this particular
class equals its $3$-adic image. The value of that image is still unknown.
The [subsequent paired cellular proof](MATSUMOTO_PAIRED_CELLULAR_EQUIVALENCE.md)
now gives a unit-ONE comparison for the particular pair, without needing
to classify that entire image. It gives absolute, not boundary-relative,
homotopy equivalence.

## 1. What is forced before any automorphism search

Keep the actual spines, the native $G=C_3^2$, and the marked modules
$j_s:R\to M_s$ for $s=0,-3$. Their canonical cellular extensions give

$$H^3(G;M_s)\cong\mathbb Z/9,\qquad
\kappa_s\text{ a generator}.$$

Let $F\in R$ be the native oriented fiber class. Let
$\gamma\in H^3(G;\mathbb Z)\cong\mathbb Z/3$ be represented by
$(0,1,-1,0)$ in the cyclic tensor resolution with degree-$n$ generators
ordered by $(x\text{-degree},y\text{-degree})=(n-j,j)$.

**Proposition.** In BOTH source-locked pieces,

$$\boxed{j_{s*}(F_*\gamma)=3\kappa_s.}$$

Here $F_*:\mathbb Z\to R$ means $1\mapsto F$, a $G$-map.
The complete integral boundary group is

$$H^3(G;R)\cong(\mathbb Z/3)^3,$$

and its image in $H^3(G;M_s)$ is exactly $3\mathbb Z/9$.
Thus it cannot supply the whole order-nine cellular generator.

**Consequence.** Any native-$G$-linear isomorphism
$L:M_0\to M_{-3}$ carrying the native fiber to itself satisfies

$$L_*\kappa_0=u\kappa_{-3},\qquad u\in\{1,4,7\}\subset(\mathbb Z/9)^\times.$$

This does not even require the isomorphism to preserve the pairing or
the other twenty boundary columns. Naturality gives
$3L_*\kappa_0=3\kappa_{-3}$, hence $u\equiv1\pmod3$.

For the FULL boundary-fixed paired automorphism group, its image on
$H^3(G;M_s)$ is therefore either trivial or the entire cyclic subgroup
$\{1,4,7\}$. We have NOT determined which. A comparison with unit ONE
is now supplied by the subsequent paired cellular proof; this does not
classify every automorphism or the action of every integer isometry.
These are THREE possible identifications, not three proved inequivalent
objects or a new obstruction to ambient equivalence.

## 2. The cellular class is an actual generator

The augmented source complex is exact:

$$0\to M_s\to\Lambda^{17}\xrightarrow{D_{2,s}}
\Lambda^4\xrightarrow{D_1}\Lambda\to\mathbb Z\to0.$$

The actual rank-28 unit minor certifies the integral cellular kernel
coordinates and exactness at $C_1$. Positive cohomology of a free
$\mathbb Z[G]$-module vanishes. The invariant augmentation has image
$9\mathbb Z$. Three connecting maps therefore identify $1\pmod9$
with $\kappa_s$ and prove the displayed order-nine assertion. This is
ordinary dimension shifting, not a mod-nine rank extrapolation.

For a direct representative, the degree-one comparison sends the two
resolution generators to the source second and third one-cells, whose
native images are $x,y$. A unit cellular minor supplies three INTEGER
degree-two lifts. Extend those lifts equivariantly to $C_2$; composing
with the resolution's $d_3$ lands in $\ker D_{2,s}=M_s$ and gives four
integer vectors representing $\kappa_s$. All chain squares and the
degree-three cocycle equation are checked exactly.

## 3. Integral boundary calculation, not coefficient-only cocycles

For any actual module write $U=x-1$, $V=y-1$,
$N_x=1+x+x^2$, $N_y=1+y+y^2$. The cochain differentials used are

$$\delta^2=\begin{pmatrix}
U&0&0\\V&N_x&0\\0&-N_y&U\\0&0&V
\end{pmatrix},\qquad
\delta^3=\begin{pmatrix}
N_x&0&0&0\\-V&U&0&0\\0&N_y&N_x&0\\0&0&-V&U\\0&0&0&N_y
\end{pmatrix}.$$

On the native rank-21 boundary module, $\delta^3$ has rational rank
47. The witness records an integer $84\times37$ cocycle basis $K$
with an integer left inverse and a nonzero $47\times47$ rank minor.
These prove that $K$ spans the WHOLE integral kernel, not a rational
subspace or a finite reduction.

An exact filling identity $\delta^2T=3K$ proves the cohomology is
killed by three. The boundary-coordinate matrix has rank 34 modulo
three, leaving exactly three order-three generators. Three actual
integer representatives give a basis of this quotient. Their images
in the two target cohomology groups, in the recorded common basis, are

$$\begin{array}{c|ccc|c}
s&\alpha_1&\alpha_2&\alpha_3&F_*\gamma\\\hline
0&3\kappa_0&0&0&3\kappa_0\\
-3&3\kappa_{-3}&0&0&3\kappa_{-3}.
\end{array}$$

For every entry there is a mod-nine primal filling
$j_s\alpha-t\kappa_s=\delta^2\beta$ and a dual row killing
$\operatorname{im}\delta^2$ but evaluating $\kappa_s$ to one.
The primal identity proves the comparison after reduction; it also
proves the INTEGER cohomology comparison because reduction
$H^3(G;M_s)\to H^3(G;M_s/9)$ is injective: multiplication by nine
on the former group is zero. Integral cocycles are checked BEFORE
this reduction argument. An arbitrary mod-nine cocycle would not suffice.

## 4. Verification and remaining orbit

The [producer](diagnostics/matsumoto_cellular_extension.py),
[integer witness](diagnostics/matsumoto_cellular_extension_witness.json),
and [separate checker](diagnostics/matsumoto_cellular_extension_replay.py)
keep discovery separate from replay. The checker uses no producer,
cohomology Smith calculation or finite affine solver at this layer.
Shared audited source/surface primitives retain their disclosed Smith
dependencies. One rejection control adds a mod-nine cocycle whose
integer differential is NONZERO but divisible by nine; it must be rejected.

```bash
uv run python reports/diagnostics/matsumoto_cellular_extension.py --compact
uv run python reports/diagnostics/matsumoto_cellular_extension_replay.py
```

The full automorphism image could still be trivial or $C_3$; no absence
claim follows from not exhibiting a nontrivial action. But the particular
pair now has a unit-ONE comparison by the follow-up, so classifying that
entire image is no longer needed here. The productive next target is
the actual boundary homotopy map and proper section/cap data. Neither
another Hurwitz search nor another ordinary paired or canonical-class
profile can distinguish this already matched particular pair.
