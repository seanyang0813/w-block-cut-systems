# Reconstruction and primeness of the Baykur--Korkmaz W-blocks

Status: source words, boundary convention, numerical types, and
fiber-sum indecomposability checked. This report records the W construction
that survives the stabilization attack; it does not assert novelty.

## 1. Source-locked factorizations

Work in \(\Gamma_2^1\), the mapping class group of a compact genus-two
surface with one boundary component fixed pointwise. Products are written
left-to-right, mapping classes act on curves rightmost first, and all Dehn
twists are right-handed, as fixed in `docs/MATHEMATICAL_SPEC.md`.

With a symbol denoting the right-handed twist about the correspondingly
named curve, Baykur--Korkmaz define

\[
\begin{aligned}
W_1&=e\,x_1x_2x_3d\,c\,x_4,\\
W_2&=(B_0B_1B_2c)^2,\\
W_3&=e\,x_1x_2x_3d\,(c_1c_2)^6x_4,\\
W_4&=B_0B_1B_2c\,B_0B_1B_2(c_1c_2)^6.
\end{aligned} \tag{1.1}
\]

These are the textual source definitions, not reconstructions from a
figure. The relevant two-chain relation on the one-holed torus bounded by
\(c\) is

\[
(t_{c_1}t_{c_2})^6=t_c. \tag{1.2}
\]

Both sides of (1.2) are mapping classes of the full genus-two surface
supported in that subsurface. No capping map or figure-only curve
identification is used in the calculation below. See
[Baykur--Korkmaz](https://arxiv.org/abs/1510.00089v2).

## 2. Minimal common-block notation

Put

\[
P=e\,x_1x_2x_3d,\qquad Q=x_4,\qquad
R=B_0B_1B_2cB_0B_1B_2,
\]

and let

\[
x=(c),\qquad E=(c_1,c_2)^6
\]

denote ordered factorization blocks. Thus \(\operatorname{prod}(E)=x\) by
(1.2). The four words become

\[
\boxed{
W_1=PxQ,\qquad W_2=Rx,\qquad W_3=PEQ,\qquad W_4=RE.
} \tag{2.1}
\]

This decomposition exposes the whole local mechanism: \(W_1\) versus
\(W_3\) and \(W_2\) versus \(W_4\) differ only by replacing the single twist
block \(x\) with the equal-product block \(E\).

Each \(W_i\) has ordered product \(t_\delta\), where \(\delta\) is the
boundary curve. In \(\Gamma_2^1\), \(t_\delta\) is central and has infinite
order.

## 3. Numerical and topological data

The source calculations give:

| block | type \((n,s)\) | \(e\) | \(\sigma\) | \(c_1^2\) | \(\chi_h\) | \(\pi_1\) | section |
|---|---:|---:|---:|---:|---:|---|---:|
| \(W_1\) | \((4,3)\) | \(3\) | \(-3\) | \(-3\) | \(0\) | \(\mathbb Z^2\) | square \(-1\) |
| \(W_2\) | \((6,2)\) | \(4\) | \(-4\) | \(-4\) | \(0\) | \(\mathbb Z^2\) | square \(-1\) |
| \(W_3\) | \((16,2)\) | \(14\) | \(-10\) | \(-2\) | \(1\) | \(\mathbb Z/2\) | square \(-1\) |
| \(W_4\) | \((18,1)\) | \(15\) | \(-11\) | \(-3\) | \(1\) | \(1\) | square \(-1\) |

Here \(n\) and \(s\) count nonseparating and separating vanishing cycles.
For genus two, \(e(X)=n+s-4\) and
\(\sigma(X)=-(3n+s)/5\); the displayed
\(c_1^2=2e+3\sigma\) and \(\chi_h=(e+\sigma)/4\) then follow.

Baykur--Korkmaz identify the total spaces as follows:

- \(W_1\): \((S^2\times T^2)\#3\overline{\mathbb{CP}}^{\,2}\);
- \(W_2\): \((S^2\times T^2)\#4\overline{\mathbb{CP}}^{\,2}\);
- \(W_3\): homeomorphic to an Enriques surface blown up twice; and
- \(W_4\): \(\mathbb{CP}^2\#12\overline{\mathbb{CP}}^{\,2}\).

Only the type and Euler data are needed for the complete-system theorem.

## 4. Fiber-sum indecomposability

All four factorizations \(W_1,\ldots,W_4\) consist solely of twists about
essential curves on \(\Sigma_2\), so the resulting Lefschetz fibrations are
relatively minimal (no fiber contains a sphere of square \(-1\)). Moreover,
relative minimality is inherited by fiber-sum summands: any \((-1)\)-sphere
contained in a fiber of a summand can be moved off the regular fiber along
which the sum is taken and therefore persists in the total space.

For every nontrivial relatively minimal genus-two Lefschetz fibration of type
\((n,s)\), Baykur--Korkmaz Lemma 5 gives

\[
n+2s\equiv0\pmod {10},\qquad
2n-s\ge3,\qquad
n+7s\ge20. \tag{4.1}
\]

The type is additive under fiber sum.

For \(W_1\) and \(W_2\), \(n+2s=10\). A nontrivial splitting would express
10 as a sum of two positive multiples of 10, impossible.

For \(W_3\) and \(W_4\), \(n+2s=20\). In a nontrivial splitting both
summands would have weight 10. Writing \(n_i+2s_i=10\), the last inequality
in (4.1) becomes

\[
10+5s_i=n_i+7s_i\ge20,
\]

so \(s_i\ge2\) for each summand. A split of \(W_3\) would therefore require
total \(s\ge4\), contrary to \(s(W_3)=2\); a split of \(W_4\) is even more
immediately impossible because \(s(W_4)=1\).

Hence all four W-block fibrations are fiber-sum indecomposable. Proposition
9 of Baykur--Korkmaz directly states the result for
\((4,3),(6,2),(18,1)\); the preceding arithmetic supplies the omitted
\((16,2)\) case.

## 5. Evidence boundary

The statements in this report use:

- source-defined words and the standard two-chain relation;
- exact symbolic word data in the repository;
- published genus-two numerical constraints; and
- a direct additive argument for indecomposability.

The 77-move certificate is not used to infer the curve definitions or
primality. Figure-to-curve encodings elsewhere in the repository play no
role in this W-block reconstruction.
