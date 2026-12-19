# Independent Matsumoto geometry audit

Date: 2026-09-06 (Pacific time). **Verdict: D. FATAL_ERROR in the submitted extension proof.**
This is not a counterexample to the existence of some other extension of
$d$, or to diffeomorphism of the total spaces. It refutes the local
fixed-disk claim required by the submitted construction.

## 1. Decisive obstruction: a proper transverse disk cannot be inactive

Write $\mathcal B=(S^2\times D^2)\natural(S^2\times D^2)$, its oriented
cuffs $P_1,P_2$, and standard proper normal cocores $T_1,T_2$. These $T_i$
are **not** the exceptional sections called $E_i$ in the Matsumoto argument.
Budney--Gabai, *Knotted 3-balls in $S^4$*, Lemmas 5.2 and 5.5, give

$$
H_2(\mathcal B;\mathbb Z)=\mathbb Z[P_1]\oplus\mathbb Z[P_2],
\quad H_2(\mathcal B,\partial\mathcal B;\mathbb Z)
=\mathbb Z[T_1]\oplus\mathbb Z[T_2],
$$
$$
\beta_*[T_1]=[T_1]+[P_2],\qquad
\beta_*[T_2]=[T_2]-[P_1]
\quad\text{in }H_2(\mathcal B,\partial T_1\cup\partial T_2).
\tag{G1}
$$

These statements occur immediately after Construction 5.3 in the
[primary source](https://arxiv.org/html/1912.09029). The locked source used
by the earlier proof itself contains them at
`tmp/matsumoto_hardening_sources/bg_1912/2-Parameter.Calculus.2.54.tex:2235`
and `:2278`. Thus this is not a mismatch between a different barbell and Niu's
model: Niu's Section 2.1 explicitly reconstructs the Budney--Gabai barbell.
Since the union of the two boundary circles has zero $H_2$, the absolute
cuff classes inject into the relative group used in (G1). Thus the
nonzero differences in (G1) are genuine absolute classes, not artifacts of
quotienting by the disk boundaries.

Here is the independent deduction that the earlier audit missed. For a
boundary-pointwise-fixed map $f$, define the variation homomorphism

$$
\operatorname{Var}_f:H_2(\mathcal B,\partial\mathcal B)\longrightarrow
H_2(\mathcal B),\qquad [Z]\longmapsto[f(Z)-Z].
\tag{G2}
$$

This is well-defined: $\partial Z$ lies in the boundary, so the difference
is a cycle. Replacing $Z$ by $Z+\partial U+V$, with $V$ in the boundary,
changes the difference by the boundary of $f(U)-U$ because $f(V)=V$.
An isotopy relative to the boundary leaves (G2) unchanged.

In the displayed bases, (G1) yields

$$
\operatorname{Var}_{\beta}=
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\tag{G3}
$$

In particular it is injective. A proper transverse disk $K$ meeting $P_1$
once with sign $\epsilon=\pm1$ and missing $P_2$ has relative class
$\epsilon[T_1]$, by the perfect intersection pairing with the two cuffs.
Hence $\operatorname{Var}_\beta[K]=\epsilon[P_2]\ne0$. The same argument
for the other cuff gives $-\epsilon[P_1]\ne0$.

If $\beta$ carried $K$ to itself, fixing its boundary, the disk orientation
would be preserved and this variation would be zero. **No representative
of this boundary-relative barbell mapping class can fix such a proper disk,
even setwise.** The conclusion is unaffected by relocating the disk or
changing its orientation. The cuff classes are nonzero inside $\mathcal B$;
their possible cancellation after embedding in $Y$ is irrelevant to this
local obstruction.

Also $\beta$ acts trivially on absolute $H_2(\mathcal B)$, so
$\operatorname{Var}_{\beta^q}=q\operatorname{Var}_\beta$ for every integer
$q$. Reversing the bar, or using any nonzero power, does not repair the
problem. This is an exact all-integer obstruction, not a bounded search.

## 2. Where it contradicts the submitted proof

Section 5, equation (12), of `MATSUMOTO_EXTENSION_HARDENED.md` claims

$$
\Sigma\cap\mathcal B=P\sqcup K_+^N\sqcup K_+^S\sqcup K_-^N\sqcup K_-^S,
\tag{G4}
$$

with four transverse disk components, two on each cuff, all fixed on open
neighborhoods. These are **proper components** of the intersection with the
chosen regular neighborhood: their boundaries lie on $\partial\mathcal B$.
Each crosses its cuff once and misses the other. They therefore satisfy the
hypotheses of (G3), and none can be fixed by the claimed barbell map.

Even weakening pointwise fixing to preservation of the whole fiber does not
save (G4). A boundary-fixed map preserving that surface must preserve each
disk component: its boundary circle is individually fixed and is different
from the boundaries of the other components. A disk cannot be exchanged with
the pair of pants. Thus (G4) cannot be preserved by this map.

The assertion that a smaller cuff neighborhood contains each full proper
disk confuses a **disk germ near a transverse intersection** with the whole
disk extending to the boundary. Fixing a germ need not fix the remaining
annulus of the disk. Enlarging the fixed region to include the whole disk
would violate (G3). Shrinking the barbell neighborhood does not help: a
nontrivial barbell on the new neighborhood has the same cocore variation.

Consequently the submitted $\beta_Y$ has not been constructed as a pair map
of $(Y,\Sigma)$. Its asserted surface restriction and the composition
$M_{B_0}^2\circ\beta_Y$ are not established. The extension theorem and the
unstabilized total-space corollary must be withdrawn as proved results.

## 3. Source-defined configuration and intersection table (3A--3B)

The text of [Hamada](https://arxiv.org/abs/1610.08458v2), even-genus type IIA,
and the appendix of [Baykur--Hamada](https://arxiv.org/abs/2010.11916) give

$$
t_{B_{0,1}}t_{B_{1,1}}t_{B_{2,1}}t_{C_1}
t_{B_{0,2}}t_{B_{1,2}}t_{B_{2,2}}t_{C_2}
=\prod_{i=1}^4t_{\delta_i},
$$
$$B'_{0,2}=t_{C_2}^{-1}t_{B_{2,2}}^{-1}t_{B_{1,2}}^{-1}(B_{0,2}).$$

The latter source explicitly states disjointness of $B_{0,1},B'_{0,2}$.
[Baykur's partial-capping statement](https://arxiv.org/abs/1511.05951)
identifies $B_{j,i}\mapsto B_j$ and $C_i\mapsto c$ after capping
$\delta_3,\delta_4$. Its local source is `SmallGenus3Pencils2.tex:638`.
The fresh checker confirms that the transported twist is unequal to $B_0$
in raw $B_6$, but equal in the closed group. Along with the boundary class
$\delta_1+\delta_2$ and the source disjointness, this selects the annulus
with those two punctures: a four-holed sphere $Q$ before capping. Its
complement is $\Sigma_1^4$, not a second $\Sigma_1^4$.

The printed sentence describing two $\Sigma_1^4$ pieces has incompatible
Euler characteristic; it is not used as an input. The boundary labels in its
mod-two calculation are identified via the boundary pushes specified in the
appendix, not merely by relabeling a similar drawing.

| Objects | Geometric intersection claimed/established | Sign or framing | Audit status |
|---|---|---|---|
| $B_{0,1},B'_{0,2}$ in the four-boundary fiber | Empty | Not applicable | Explicit source statement; no homology-only inference |
| Capped matching annulus, cap points | Contains $p_1,p_2$, not $p_3,p_4$ | Unoriented incidence | From planar component plus capped chart |
| Exceptional sections $E_i,E_j$, $i\ne j$ | Empty | $E_i^2=-1$ | Hamada's disjoint-section lift |
| $E_i,\Sigma$ | One transverse point each | $+1$ with section orientation | Section property |
| Matching sphere $R,E_1,E_2$ | One each; $R$ misses $E_3,E_4$ | Signs depend on orientation of $R$ | Follows from annular trace if embedded matching construction is supplied |
| Matching halves $D_i,E_j$ | One for $i=j$, none otherwise | Choose the sign of each auxiliary $E_i$ to make the chosen crossing positive | Requires placing the reference fiber between the two annular crossing times |
| $\widehat R,\Sigma$ | Clean equator $B_0$ and two isolated points | Isolated signs inherited from the signed sections | Conditional on the resolutions; signs need not both be positive |
| Cuffs $S_+,S_-$ | Empty | Square zero individually | Conditional on the two relative-zero fields |
| $S_\pm,\Sigma$ | Clean $B_0^\pm$ and two isolated transverse points each | Each isolated local sign is $\pm1$ | This is precisely what produces the obstructed proper disks |
| Bar interior, cuffs | Empty except endpoints | Framed arc in $P$ | Standard neighborhood construction if the preceding data are given |
| $B_0,\delta$ | Empty | Commuting right twists | Exact source-chain curve check; no equality inferred from a picture |
| Each $K_\pm^{N,S}$, cuffs | One crossing on its own cuff, zero on the other | $\pm1$ | Forces nonzero variation by (G3) |

The standard annular trace and two disjoint vanishing paths can provide
embedded matching disks; the separate crossing times allow disjoint local
resolution balls because the exceptional sections are disjoint. Local
oriented smoothing at a transverse intersection is an embedded connected
sum with a sphere, so it leaves genus and the boundary circle unchanged.
These are ordinary local constructions, not consequences of the software.
The fatal obstruction above grants all these favorable upstream properties;
it does not depend on an additional failure of embeddedness or source matching.

## 4. Individual framing calculation (3C)

Use the local positive Lefschetz model $z_1^2+z_2^2$ and a real vanishing
disk. Along its real boundary circle, the normal field within the complex
fiber is $i$ times the tangent to that circle. Relative to the oriented
normal plane of the real disk its winding is $-1$: the normal basis
$(i\partial_{x_1},i\partial_{x_2})$ has the opposite orientation to the one
required by the ambient complex orientation and the chosen disk orientation.
This reproduces the usual $-1$ relative Lefschetz framing.

Under an oriented resolution with a signed section, the relative Euler number
changes by $E_i^2+2D_i\cdot E_i=-1+2=1$. Thus the individual arithmetic
$-1-1+2=0$ is correct **provided the prescribed boundary field is retained**.
Reversing an auxiliary section's orientation changes the crossing sign but
not its square; it also changes its intersection sign with $\Sigma$ and that
must not be silently reset to $+1$ later. The aggregate square calculation
$-2-1-1+2+2=0$ is consistent. None of this implies that transverse cocores
are fixed by the barbell.

## 5. Niu hypothesis checklist (3D)

Source: [Niu's thesis](https://theses.gla.ac.uk/84779/), Section 2.1,
printed pp. 6--17. The short quoted fragments below are exact wording;
the other entries are paraphrase and explicit application checks.

| Item | Source wording/object | Proposed Matsumoto realization | Independent assessment |
|---|---|---|---|
| N1 | $S^2\times D^2\natural S^2\times D^2$, pp. 6--7 | Two square-zero cuff neighborhoods joined by a 1-handle | Correct model assuming embedded framed cuffs |
| N2 | Oriented cuffs with trivial normal bundles (Budney--Gabai Definition 5.1) | Push-offs of $\widehat R$ | Square-zero arithmetic consistent; existence is geometric |
| N3 | “framed embedded bar”, p. 9 | Arc in the active pair of pants | An embedded framed arc has the required neighborhood |
| N4 | “fixes the boundary pointwise”, p. 8 | Extend by identity outside $\mathcal B$ | Source supports boundary-relative implantation, not interior disk fixing |
| N5 | Definition 2.1: “embedded barbell” | Neighborhood in the original $Y$ | Does not imply that its implantation preserves a second embedded surface |
| N6 | “t- and y-level preserving”, Proposition 2.6 | Central slice identified with $P$ | Source provides this for its own model before additional isotopies |
| N7 | “up to three Dehn twists”, Proposition 2.6; point push in Definition 2.5 | Boundary multitwist on central $P$ | Supports the slice mapping class, not a map of $P$ plus four proper cocores |
| N8 | No source statement fixes the four extra proper disks | The four components $K$ in (G4) | **Impossible by (G3)** |

## 6. Straightening, restriction, and normal framing (3E--3H)

1. Returning a parameterized complementary ball to the inclusion fixes that
   ball and the relevant boundary. It does not immediately identify every
   specified interior cuff with that boundary sphere. Even granting the
   desired pointwise cuff fixing does not resolve the obstruction.
2. For a fixed framed cuff the normal derivative indeed defines
   $S^2\to GL^+(2,\mathbb R)\simeq S^1$ and is nullhomotopic.
3. A nullhomotopic normal derivative allows **local germ** straightening:
   first contract the derivative through bundle automorphisms, then conjugate
   by normal rescaling to contract the higher-order terms, and use a cutoff
   in a sufficiently small tubular neighborhood. This controls a local
   neighborhood, not a specified proper disk running to $\partial\mathcal B$.
4. A relative version fixing those entire disks cannot follow from any
   tubular theorem, because (G3) contradicts its conclusion. Moving twist
   annuli within $P$ does not change this relative homology obstruction.
5. The original level-preserving derivative has identity normal quotient on
   its central slice. An additional isotopy is not automatically level- or
   surface-preserving. In any case it cannot supply the impossible N8.

For the abstract central pair of pants, the positive-outer convention gives
$t_\delta t_{B_0^+}^{-1}t_{B_0^-}^{-1}$. The boundary sign rule is also
described in [Budney--Gabai's later barbell paper](https://arxiv.org/abs/2303.05010),
Section 2. This statement about a slice is compatible with (G1): the
transverse disks are precisely additional data not fixed by that model.

The $B_0$ monodromy extension itself has a direct framed construction. Choose
a based small disk of regular values and move that disk around the relevant
critical value through regular values, returning with its parametrization.
Parallel transport over the disk gives a path of embeddings
$\Sigma\times D^2\to Y$ whose endpoint is $(t_{B_0}(x),z)$. Isotopy
extension supplies an orientation-preserving ambient map with this product
germ. The use of a *family over the base disk* controls the normal framing;
the earlier bare assertion about a two-plane bundle over $S^1$ does not by
itself rule out a fiber-dependent gauge $\Sigma\to S^1$.

If a valid $\beta_Y$ with the asserted framed restriction existed, composing
with $M_{B_0}^2$ would cancel the inner twists, since $B_0$ and $\delta$ are
disjoint. The surface calculation and orientation bookkeeping are correct
as conditional statements. The submitted barbell does not satisfy that
premise. An outside-the-barbell correction might be a new research route,
but is not an isotopy-relative-boundary repair of this proof.

## Remaining human geometric claims

| Claim | Current standing |
|---|---|
| Source matching annulus and section intersections | Ordinary geometric construction to check in the stated source chart; not independently encoded in four dimensions |
| Prescribed relative framings after annular transport | Local arithmetic correct; retention of the boundary field requires the geometric identification |
| Existence of square-zero auxiliary cuffs and the adapted active $P$ | Not refuted here; cannot imply fixed transverse proper disks |
| Fixed proper disk components for a nonzero barbell | Refuted, not merely awaiting formalization |
| A different ambient extension of $d$ | Open in this audit |
| Any outside-supported correction of the cocore motion | Not constructed |
| Unstabilized $X_n\cong X_0$ for all $n$ | Not established by the submitted package |
