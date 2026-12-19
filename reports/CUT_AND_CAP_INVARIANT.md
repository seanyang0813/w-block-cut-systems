# The cut-and-cap invariant for complete and individual fiber-sum necks

Status: complete elementary topological argument. The invariant is intrinsic
to an embedded pair and does not assume that an ambient diffeomorphism
preserves the Lefschetz fibration.

## 1. Complete neck systems

Let (X) be a closed oriented four-manifold and let

\[
\mathcal Y=Y_1\sqcup\cdots\sqcup Y_N\subset X,
\qquad Y_i\cong\Sigma_g\times S^1,
\]

be a disjoint fiber-sum neck system. Let (P_v) be the closures of the
connected components of (X\setminus\mathcal Y), and put

\[
d_v=b_0(\partial P_v).
\]

Define the genus-(g) cut-and-cap Euler multiset

\[
\mathcal E_g(\mathcal Y)
=\left\{e(P_v)+d_v(2-2g)\right\}_v.
\tag{1}
\]

For (g=2), this is

\[
\mathcal E(\mathcal Y)
=\left\{e(P_v)-2d_v\right\}_v.
\tag{2}
\]

## 2. Why formula (1) is the capped Euler characteristic

Cap each boundary component of (P_v) by (Sigma_g\times D^2). The common
boundary is (Sigma_g\times S^1). Inclusion--exclusion gives

\[
\begin{aligned}
e(\widehat P_v)
&=e(P_v)
 +d_v e(\Sigma_g\times D^2)
 -d_v e(\Sigma_g\times S^1)\\
&=e(P_v)+d_v(2-2g),
\end{aligned}
\]

because (e(D^2)=1) and (e(S^1)=0). In genus two,
(e(\Sigma_2)=-2), so the sign in (2) is negative.

The capping description explains the formula, but the right side of (1) is
defined entirely from the embedded complement. It does not depend on a
choice of cap, fiber marking, or gluing coordinate.

## 3. Ambient invariance

Suppose

\[
\Phi:(X,\mathcal Y)\longrightarrow(X',\mathcal Y')
\]

is a diffeomorphism of pairs. It induces a bijection between the connected
components of the two complements. For corresponding components it preserves

\[
e(P_v)\quad\text{and}\quad b_0(\partial P_v).
\]

It therefore preserves the multiset (1). No extension of
(Phi|_{P_v}) across the formal caps is used or required.

> **Cut-and-cap invariant.** If two complete neck systems have different
> multisets (mathcal E_g), no ambient diffeomorphism carries one union of
> necks to the other.

The statement remains valid even when the diffeomorphism is allowed to forget
the fibration, section, base, and all gluing coordinates.

## 4. Application to the (W)-block systems

A genus-two Lefschetz fibration of type ((n,s)) has

\[
e=n+s-4.
\]

For the four blocks this gives

| block | type ((n,s)) | capped Euler characteristic |
|---|---:|---:|
| (W_1) | ((4,3)) | (3) |
| (W_2) | ((6,2)) | (4) |
| (W_3) | ((16,2)) | (14) |
| (W_4) | ((18,1)) | (15) |

For

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r},
\]

cutting at every native block boundary gives a path-shaped complete system
(mathcal Y_{m,r}). Capping its complement pieces recovers exactly the
displayed (W_i)-summands. Hence

\[
\mathcal E(\mathcal Y_{m,r})
=\{3^{m-r},4^r,14^r,15^{m-r}\}
\tag{3}
\]

as a multiset. The multiplicity of (4) in (3) is (r). Therefore

\[
r\ne r'
\quad\Longrightarrow\quad
(X_m,\mathcal Y_{m,r})\not\cong
(X_m,\mathcal Y_{m,r'}),
\]

even under arbitrary ambient diffeomorphisms of the underlying oriented
four-manifold.

Together with [W_BLOCK_PRIMENESS.md](W_BLOCK_PRIMENESS.md), this proves that
the (m+1) systems are complete prime fiber-sum cut systems. Together with
the pure-Hurwitz (D)-family theorem, which transports them into a single
sectioned fibration, it yields

\[
d_{\mathrm{emb}}(X_m,f_m,S_m)\ge m+1
\quad\text{and hence}\quad
\sup_{(X,f,S)}d_{\mathrm{emb}}(X,f,S)=\infty.
\]

This is a lower bound from the displayed systems, not an exhaustive
classification of all prime decompositions of (X_m).

## 5. Individual-neck refinement

For one separating neck (Y\subset X), cut into two pieces and cap each side.
Euler characteristic alone may fail to distinguish their aggregate
genus-two types. Add the unordered signature data:

\[
\mathcal C(Y)
=\{(e(\widehat P_L),\sigma(\widehat P_L)),
     (e(\widehat P_R),\sigma(\widehat P_R))\}.
\tag{4}
\]

The cap (Sigma_g\times D^2) has signature zero. Novikov additivity therefore
identifies the capped signature with the signature of the corresponding
piece, and an orientation-preserving diffeomorphism of pairs preserves (4),
up to exchanging the two sides.

For the (W)-family total spaces, (sigma(X_m)=-14m\ne0), so an
orientation-reversing self-diffeomorphism cannot exist. Thus every ambient
self-diffeomorphism preserves the unordered pair (4). In genus two,

\[
e=n+s-4,\qquad \sigma=-\frac{3n+s}{5},
\]

and these equations recover ((n,s)) exactly. This supplies the necessity
half of the displayed individual-neck classification. It does not recover
the boundary exponent (k); that additional datum is checked separately in
[INDIVIDUAL_NECK_ORBIT_PROOF.md](INDIVIDUAL_NECK_ORBIT_PROOF.md) before the
relative sidewise-Hurwitz converse is applied.

## 6. Scope and evidence boundary

- Formula (1) and its ambient invariance are ordinary exact topology.
- Formula (3) uses only the source-locked block types and the displayed path
  decomposition.
- Primeness is a separate theorem and is not inferred from distinct Euler
  characteristics.
- The invariant obstructs an ambient diffeomorphism; equality of the
  invariant does not in general produce one.
- No claim is made about arbitrary non-native necks, gluing-map double
  cosets, or all decompositions of (X_m).
- The generated JSON audit independently checks every displayed finite case,
  but the general proof is the calculation above.
