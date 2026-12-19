# Independent gluing and total-space audit

Date: 2026-09-06 (Pacific time).

## 1. The gluing implication is correct, but its premise is not established

Suppose an orientation-preserving pair diffeomorphism $\Phi$ has the
product germ $(x,z)\mapsto(d(x),z)$ near the oriented genus-two fiber.
Let $Y_i^\circ$ be the exteriors and identify the first boundary to the
second by

$$g_n(x,z)=(d^n(x),\bar z),\qquad |z|=1.$$

For positive, zero, and negative integers,

$$g_0\circ\widehat\Phi^n(x,z)=(d^n(x),\bar z)=g_n(x,z).$$

Consequently the piecewise map $\Phi^n$ on the **first** exterior and
identity on the second descends to $X_n\to X_0$. On equivalent boundary
points $x\sim g_n(x)$, the target identifies $\widehat\Phi^n(x)$ with
$g_0\widehat\Phi^n(x)=g_n(x)$. This checks the direction of the map,
not just equality of two exponent vectors.

Complex conjugation reverses the normal-circle orientation, as required for
oriented fiber-sum boundary gluing. Each exterior map is orientation
preserving, so the descended map is orientation preserving. Negative
powers use the inverse product-framed germ and introduce no extra reversal.
Replacing equality of germs by equality up to a pair isotopy requires that
isotopy to control the product normal framing; equality merely in the closed
mapping class group is insufficient.

The algebraic implication is sound. The required $\Phi$ is **not** supplied
by the submitted barbell construction: see
[the cocore obstruction](MATSUMOTO_GPT6_GEOMETRY_AUDIT.md). Hence this audit
does not establish $X_n\cong X_0$ for $n\ne0$.

## 2. Independent identification of $X_0$

[Fintushel--Stern, Section 7](https://arxiv.org/abs/math/0210206) describe
$M(n,g)$ as a resolution of a double cover of $\Sigma_g\times S^2$
branched along two horizontal genus-$g$ surfaces and $2n$ vertical spheres.
For $(n,g)=(1,1)$ this is the standard Matsumoto pair. The locked TeX
construction is `tmp/matsumoto_total_space_sources/fintushel_stern_2004/Examples.tex:1132`.

For the *identity* gluing of the standard pairs, their deck maps and branch
markings match. The quotient glues to $T^2\times S^2$, with four horizontal
tori and two vertical branch spheres. Projecting to $T^2$ gives a generic
elliptic fiber and two resolved $I_0^*$ fibers. One can identify the smooth
model without arguing from Euler characteristic and signature alone:
take a disk in $T^2$ containing the two vertical branch locations. Outside
the disk the cover is the product of the punctured base with the double
cover of $S^2$ branched at the same four fixed points. The disk piece and
its attaching trivialization are the corresponding disk piece of the
standard two-$I_0^*$ elliptic model of $E(1)$ in Fintushel--Stern's description.
Replace its trivial complementary base disk by a punctured torus. This is
the standard untwisted elliptic fiber sum

$$X_0\cong^+E(1)\#_{T^2}(T^2\times T^2)=E(1,1).$$

The branch construction specifies the double-cover character and product
marking; branch locus or the pair $(e,\sigma)$ alone would not do so.
There are eight ordinary double points, giving $e=12$ after resolution,
and $\sigma=-8$ agrees with the genus-two signature formula. This identity
member does not require the failed extension. Its deck maps need not patch
for the nonzero gluing exponents.

## 3. Consistency check of previous invariants

The task here is to look for a contradiction with a hypothetical
diffeomorphism, not to re-prove every previously asserted gauge-theory or
equivariant-handle identification. Where a geometric identification was not
independently re-established, the table says so.

| Invariant | Value/package in the current family | Independent check and boundary |
|---|---|---|
| $\pi_1$ | $\mathbb Z^2$ | The Matsumoto vanishing quotient is abelian of rank two. Since $d$ is Torelli, precomposition has the same map to this abelian quotient; van Kampen gives the same group for every $n$. Requires the usual vanishing-cycle quotient/section description. |
| Euler characteristic | $12$ | Type $(12,4)$ gives $4-8+16=12$, independently of conjugator. |
| Signature | $-8$ | Genus-two local formula $-(3\cdot12+4)/5=-8$; also additive from two Matsumoto pieces. |
| Betti numbers | $(b_1,b_2^+,b_2^-)=(2,3,11)$ | Follows from $\pi_1$, Euler characteristic, and signature. |
| Integral intersection form | $I_{3,11}$ | Torsion-free unimodular form; a persistent square-$-1$ genus-one component makes it odd. This is an algebraic form classification, not a diffeomorphism theorem. |
| $w_2$ type | Previously derived type III: nonspin, spin universal cover | Current report Section 7 compares $w_2$ to the mod-two classifying-space class and tracks Luttinger surgeries. No contrary $n$-dependent datum is present. The surgery/handle identification is not renewed by the new matrix checker. |
| Canonical package | Previously $K_n$ primitive characteristic, square zero, with the same lattice orbit; $K_n=c_n^*\eta$ | $K_n^2=2e+3\sigma=0$ independently. The stronger marked equality depends on the relative canonical-class and surviving-surface arguments, not on the failed barbell. Not independently re-proved in full here. |
| Ordinary Seiberg--Witten | Previously $\{\pm K_n\}$ with unit coefficients and matching homology orientation | Section 8's eight-leaf adjunction calculation and rim-area argument use persistent surfaces, not the barbell. The coefficient arithmetic is consistent; existence of those surfaces and the gauge-theory inputs remain ordinary geometry, not a fresh formal verification. |
| Reduced equivariant form | Previously an all-$n$ congruence via unipotent changes of basis | Section 7.3 uses $N_L^2=N_R^2=M^2=0$ and the section-completed handle model. Its arithmetic shows no $n$-dependence incompatible with isometry. Identification with the full topological form is an external geometric input, not established by a JSON comparison. |

The current finite artifacts contain **no verified $n$-varying invariant
contradicting a diffeomorphism**. Conversely, their agreement does not repair
the failed construction. In particular one may not transport an elliptic
structure, a canonical-class marking, or finite-cover smooth invariants
using a diffeomorphism that has not been constructed.

## 4. Remaining human geometric claims

| Claim | Standing after this audit |
|---|---|
| Standard Matsumoto pair agrees with the source branched-cover model | Imported geometric identification, made with the specified marking |
| Identity gluing has the standard untwisted elliptic attaching map | Explicit branch/product construction above; not numerical classification |
| Product-framed $\Phi$ extending $d$ | The submitted construction fails; another construction is open |
| Persistent surfaces, $w_2$ surgery control, and equivariant handle model | Relevant to independent weaker comparisons; not all re-proved by this audit |
| All unstabilized total spaces diffeomorphic | Not a consequence of current valid evidence |
