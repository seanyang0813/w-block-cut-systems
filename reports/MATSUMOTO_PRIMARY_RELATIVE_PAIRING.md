# The primary relative pairing can be matched

Date: 2026-10-21 (local). Status: `exact_external`: a global integral
boundary-module frame with separate replay, and an ordinary duality/
realization argument using a specific finite-group clause in the
literature. Source geometry and the ordinary proof still require
specialist review. This is not a Lean theorem, a full boundary-pair
homotopy equivalence, or a smooth/ambient equivalence.

**Subsequent result:** after the parity reduction, the
[cohomological even-transport proof](MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md)
now removes the remaining secondary orbit and extends the native boundary
identity to a homotopy equivalence of the actual pair. This report itself
establishes only the primary stage. Smooth/ambient and proper-section-disk
claims remain unproved.

## 1. Strongest conclusion

Keep the actual pair $Z_0,Z_{-3}$, the native $G=C_3^2$ and boundary
$Y=\Sigma_2\times S^1$, and the global paired, relative-$k$-preserving
comparison from the
[relative two-type theorem](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md).
Write $B=P_2(Z_{-3})$, using a mapping-cylinder model containing $Y$.

**Proposition.** The boundary-compatible three-connected maps
$c_0:Z_0\to B$, $c_1:Z_{-3}\to B$ can be chosen to induce that paired
$\pi_2$ comparison and satisfy

\[
\boxed{c_0|_Y=c_1|_Y,\qquad
c_0^*b_{Z_0}^\partial=c_1^*b_{Z_{-3}}^\partial.}
\]

Here $b_X^\partial$ is the COHOMOLOGICAL relative pairing on
$H^2(X,\partial X;\Lambda)\times H^2(X;\Lambda)$, with
$\Lambda=\mathbb Z[G]$. Thus the primary relative-pairing obstruction
can be made ZERO. This is an existence result for a suitable choice
of boundary-compatible two-type maps/homotopy data; it does NOT say
that every homotopy produced by the earlier finite fillings already
has this property.

The remaining full-homotopy question is the secondary Hermitian
obstruction for such primary-zero choices, modulo the allowed relative
two-type self-equivalences. Its value and orbit are NOT calculated here.
No boundary-identity homotopy extension or diffeomorphism is concluded.

## 2. The boundary module is globally free plus trivial

Put $R=H_2(\widehat Y;\mathbb Z)$ and $N=H_1(\widehat Y;\mathbb Z)$.
The new EXACT integral result is

\[
\boxed{R\cong\Lambda^2\oplus\mathbb Z^3,
\qquad N\cong\Lambda^2\oplus\mathbb Z^3.}
\]

The second isomorphism follows from three-dimensional Poincare duality
and the fact that both the regular lattice and trivial lattice are
self-dual. Use the usual conjugate $\Lambda$-dual with involution
$g\mapsto g^{-1}$; this does not change the native deck labeling.
Unlike the earlier mod-three decomposition, these are ORIGINAL
integer lattices, not a finite reduction or a completion.

### An independently replayable integral frame

In the already fixed native basis $r_0,\ldots,r_{20}$ of $R$, $r_0$ is
the fiber class. Two free generators are $r_1,r_{10}$ (zero-based
indices). Their nine deck translates, followed by the three fixed
vectors $u,r_0,v$, give an INTEGER unimodular basis, where

\[
\begin{aligned}
u={}&-r_1-r_2-r_6-r_9+r_{10}+r_{11}+2r_{12}
      +r_{15}+r_{18}-r_{19},\\
v={}&-r_6-r_9+r_{12}+r_{15}+r_{18}.
\end{aligned}
\]

The maximum basis coefficient is 2 and the inverse has coefficients
of absolute value at most 1. The native fiber is the middle fixed
vector, not hidden in or forgotten from a free summand.
The checker verifies the integer inverse BOTH ways and all nine native
deck equations directly in EACH actual raw 153-cell cover. No Smith,
Hermite, inverse or splitting solver is used at this replay layer.

### Why the cover has this shape geometrically

There is also a conventional explanation, independent of selecting a
convenient lattice frame. The native quotient has integer coordinate
covectors

\[
\alpha=(0,1,0,1),\qquad\beta=(0,0,1,1).
\]

The source-oriented polygon cup matrix is

\[
J=\begin{pmatrix}
0&1&-1&1\\-1&0&1&-1\\1&-1&0&1\\-1&1&-1&0
\end{pmatrix},\qquad \alpha J\beta^t=-1.
\]

Thus the integer lift of the quotient is supported on a primitive
symplectic rank-two direct summand. Complete this pair to an integral
symplectic basis and realize it by a surface homeomorphism (the standard
surjectivity theorem for the symplectic representation; see Farb--Margalit,
[*A Primer on Mapping Class Groups*, Theorem 6.4](https://pagine.dm.unipi.it/~a019210/Farb%20Magalit_Primer%20on%20Teichmuller%20theory.pdf)). The quotient is then
supported on one torus handle, with the appropriate native oriented labels.
This is an algebraic cup calculation and a standard realization theorem,
not an identification of curves from a drawing.

The cover of that punctured torus is a torus with nine boundary circles.
The other punctured torus has nine disjoint lifts, one attached at each
circle, permuted regularly by $G$. Mayer--Vietoris gives the two trivial
torus homology classes plus two regular lattices from the added handles:
$H_1(\widehat\Sigma_2)\cong\mathbb Z^2\oplus\Lambda^2$.
Translations act trivially on the first torus homology after the boundary
circles are filled. The product with $S^1$ contributes the extra trivial
fiber class in $R$, proving the displayed type. The explicit native frame
checks this reasoning without changing the actual deck labels.

## 3. Upgrade the paired map to a compatible triple

Let $L:M_0\to M_{-3}$ be the existing global paired native-boundary
map preserving the relative first $k$-class. For finite $G$,

\[
H^i(G;\Lambda)=0\quad(i>0).
\]

Evaluation and Poincare duality therefore identify

\[
Q_s:=H_2(Z_s,Y;\Lambda)\cong M_s^\vee.
\]

The relative pairing between $M_s$ and $Q_s$ is perfect under this
identification, even though the ABSOLUTE pairing on $M_s$ has the
rank-21 radical. The actual exact sequence becomes

\[
0\to R\xrightarrow{j_s}M_s\xrightarrow{B_s}M_s^\vee
\xrightarrow{j_s^\vee}R^\vee\to0,
\]

with $R^\vee\cong N$ under the common boundary duality. Define
$L^!:Q_0\to Q_{-3}$ by $(L^\vee)^{-1}$ under these identifications.
Pairing preservation makes the middle square commute; $Lj_0=j_{-3}$
makes the last square commute with the IDENTITY on $N$. The first
square is the already fixed native $R$ mark. Hence

\[
\boxed{(L,L^!,\operatorname{id}_Y)\text{ is a compatible triple}.}
\]

This verifies the boundary $H_1$ marking, not merely the absolute form.
It is the finite-group evaluation/duality mechanism in
[Conway--Kasprowski, Lemma 7.3 and Section 7.2](https://arxiv.org/pdf/2510.18836).

## 4. The precise literature clause that realizes the primary pairing

Apply [Conway--Kasprowski, Proposition 7.7, SECOND bullet](https://arxiv.org/pdf/2510.18836).
It allows a FINITE group and a boundary module consisting of a free
lattice, a dual-zero summand, and arbitrary trivial integral summands.
Here the group is $C_3^2$, the free rank is two, the dual-zero summand
is zero, and there are three trivial summands. The compatible triple
and its relative-$k$ preservation are established above and in the
preceding theorem. The boundary identity has degree one, and both
boundary fundamental-group maps are the already verified surjections.
Every hypothesis of this specific finite-group clause is therefore met.

The proposition realizes $L,L^!$ by boundary-compatible two-type maps,
which makes their pulled-back relative pairings equal. This proves the
proposition in Section 1.

The adjustment has a concrete reason: the discrepancy in the relative
$H_2$ map factors through $N$, and the relevant lifting map from
$\operatorname{Hom}_\Lambda(N,M)$ to
$\operatorname{Hom}_\Lambda(N,M/jR)$ is onto. It is onto on the free
summands by projectivity; on the trivial summands it is onto because
$H^1(G;R)=0$, which follows from $R=\Lambda^2\oplus\mathbb Z^3$.
The relative cohomology adjustment then changes the boundary-compatible
two-type map while retaining its prescribed absolute $\pi_2$ map.
This is why uniqueness of the ABSOLUTE map for fixed $L$ does not
force uniqueness of its boundary homotopy data.

This does NOT invoke the stricter free/dual-zero boundary-module condition
in Theorem 2.9, nor the failed boundary-dual-zero condition in Theorem 1.1.
Their failure remains true; Proposition 7.7 explicitly has the additional
finite-group case needed here. The abstract realization mechanism is
literature, not a new theorem being claimed by this project.

## 5. Verification and exact remaining boundary

The [producer](diagnostics/matsumoto_boundary_integral_split.py) uses
small Smith transforms only to DISCOVER the frame.
The [integer witness](diagnostics/matsumoto_boundary_integral_split_witness.json)
records the $21\times21$ frame and inverse.
The [separate replay](diagnostics/matsumoto_boundary_integral_split_replay.py)
imports no splitting producer and checks actual raw cover deck orbits
instead of reconstructing the producer's Smith calculations.
Seven invalid witnesses are rejected, including a wrong-action frame
whose integer inverse remains correct. A genuinely valid alternative
$\mathrm{GL}_3(\mathbb Z)$ basis of the trivial part is ACCEPTED as a
positive control; not every syntactic change is an invalid witness.

```bash
uv run python reports/diagnostics/matsumoto_boundary_integral_split.py --summary
uv run python reports/diagnostics/matsumoto_boundary_integral_split_replay.py
```

The relative-pairing realization itself is an ORDINARY application of
the published proposition, not a computer-produced relative fundamental
class or a Lean proof. We have not selected and encoded the resulting
adjusted boundary homotopy explicitly.

The general boundary-extension criterion now leaves the SECONDARY
Hermitian orbit obstruction for primary-zero choices. No assertion
that it vanishes follows from this report. In particular, the odd-form
and even-form simplifications in that paper have their own hypotheses;
their cohomological-dimension assumptions must not be imported for this
finite group without proof. A global paired form and a vanishing first
relative class still do not constitute a full boundary-relative
homotopy, section-preserving, smooth or ambient equivalence.
