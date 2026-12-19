# Relative smooth cobordism and finite interior stabilization

Date: 2026-10-21 (local). Status: `exact_external`: an ORDINARY
relative smoothing argument using published theorems and the preceding
source-locked TOP comparison. Source geometry, upstream arithmetic and
ordinary proofs await specialist review. This is NOT Lean geometry or
an unstabilized diffeomorphism theorem.

## 1. Strongest conclusions

Let $\Psi:(Z_0,Y)\to(Z_{-3},Y)$ be the orientation-preserving
[TOP homeomorphism](MATSUMOTO_RELATIVE_HOMEOMORPHISM.md), with the native
$Y=\Sigma_2\times S^1$ fixed pointwise. Put $H=S^2\times S^2$.

**Theorem.** With the ACTUAL original smooth structures on both pieces:

1. There is a smooth five-dimensional $s$-cobordism from $Z_0$ to
   $Z_{-3}$, with the prescribed product $Y\times I$ on its vertical
   boundary.
2. For some FINITE integer $r\geq0$, there is an orientation-preserving
   diffeomorphism

   \[
   \boxed{\Phi_r:Z_0\#rH\ \cong\ Z_{-3}\#rH,
   \qquad\Phi_r|_Y=\operatorname{id}_Y.}
   \]

   All connected sums are in the INTERIOR, away from a fixed boundary
   collar. The diffeomorphism can be taken to be identity on that collar.
3. It can be chosen TOP concordant, relative to the collar, to the
   induced stabilization of $\Psi$. In particular it has the same
   relative homotopy and algebraic actions as that stabilized map.

There is NO computed bound on $r$, and no assertion $r=0$ or $r=1$.
For $G=C_3^2$ the cited stabilization theorem gives a CONCORDANCE;
its stronger isotopy conclusion requires simple connectivity and is
not invoked here. A smooth $s$-cobordism in dimension five need not
be a smooth product.

For any fixed compatible SMOOTH cap $C$ on $-Y$, the resulting
diffeomorphism after these same interior stabilizations extends by
$\operatorname{id}_C$. Thus it fixes the cap POINTWISE. For
$C=\Sigma_2\times D^2$ this fixes the chosen regular-fiber neighborhood.
It does not identify Lefschetz fibrations or selected section disks.

## 2. The useful general principle

Let $M,N$ be compact oriented smooth four-manifolds with a fixed smooth
boundary identification, and suppose there is a TOP homeomorphism
$\psi:M\to N$ realizing it. If

\[
H_1(M;\mathbb F_2)=0,
\]

then the three conclusions above hold for $(M,N,\psi)$.
This is a sufficient-condition corollary of standard relative smoothing
and sum-stabilization theory, not a novelty or classification claim.
The vanishing condition kills the ENTIRE relevant obstruction group;
it is not an assumption that a particular obstruction was computed zero.

For our actual pair, $\pi_1(Z_s)=C_3^2$ gives

\[
H_1(Z_s;\mathbb F_2)
 =G_{\mathrm{ab}}\otimes\mathbb F_2=0.
\]

The [independent group-homology replay](diagnostics/matsumoto_relative_surgery_gate_replay.py)
also checks this exact algebraic input. Its bar contraction is not a
certificate of smoothing or a geometric cobordism.

## 3. Relative smoothing of a five-dimensional TOP product

First normalize $\psi$ on a collar using uniqueness of topological
collars, relative to the boundary. In the native identification it is
then the identity there. This is an isotopy of the TOP map, not an
assumption that it is already smooth in the interior.

Take the TOP product $W=M\times I$. Prescribe the original smoothing
of $M$ on its bottom, the pullback of the original smoothing of $N$
by $\psi$ on its top, and the fixed product smoothing on the vertical
boundary. These agree near the corners; round corners compatibly.
The top is diffeomorphic to the ACTUAL $N$ with its given structure,
not a replacement manifold with a convenient new smoothing.

By Poincare--Lefschetz duality,

\[
H^4(W,\partial W;\mathbb F_2)
 \cong H_1(W;\mathbb F_2)
 \cong H_1(M;\mathbb F_2)=0.
\]

The obstruction to extending the prescribed PL reduction is the
relative Kirby--Siebenmann class in this group: $\mathrm{TOP}/\mathrm{PL}
\simeq K(\mathbb Z/2,3)$. It therefore vanishes. The fiber
$\mathrm{PL}/\mathrm{DIFF}$ is six-connected, so there are no further
obstructions to a smooth stable tangent lift on the five-manifold.

[Freedman--Quinn, Theorem 8.7](https://archive.mpim-bonn.mpg.de/4789/2/FreedmanQuinn-TopologyOf4Manifolds-Reformatted2013.pdf)
integrates this RELATIVE lift to a smooth structure on $W$ extending
ALL the prescribed boundary smoothings. Its dimension hypothesis is
$\dim W\geq5$; the theorem explicitly allows the prescribed structure
on $\partial W$. There is no requirement here that this boundary be
at least five-dimensional. This is the hypothesis that needed checking.

The two end inclusions remain homotopy equivalences with zero Whitehead
torsion: the underlying TOP cobordism is the marked product. Canonical
simple types of compact manifolds agree with their smooth simple types;
alternatively $\operatorname{Wh}(C_3^2)=0$ already settles torsion in
this application. Consequently the obtained cobordism is a SMOOTH
$s$-cobordism relative to $Y$. This proves conclusion 1.

No uniqueness of its relative smoothing is asserted, and no smooth
product structure follows from Theorem 8.7.

## 4. Stable tangent compatibility and the actual stabilization theorem

The possible defect of the TOP tangent map of $\psi$ from a smooth
stable bundle map is its relative Casson--Sullivan class, in

\[
H^3(M,\partial M;\mathbb F_2)
 \cong H_1(M;\mathbb F_2)=0.
\]

In dimensions at issue, $\mathrm{TOP}/\mathrm{DIFF}$ has its only
relevant homotopy group $\pi_3=\mathbb Z/2$, since
$\mathrm{PL}/\mathrm{DIFF}$ is six-connected. Thus vanishing of this
group supplies the required homotopy of the stable TOP tangent map to
a smooth bundle map, relative to the fixed collar. This is a BUNDLE
statement, not yet an unstabilized diffeomorphism assertion.

Now apply [Freedman--Quinn, Theorem 8.15(2)](https://archive.mpim-bonn.mpg.de/4789/2/FreedmanQuinn-TopologyOf4Manifolds-Reformatted2013.pdf),
including the relative version immediately following it. It gives a
concordance of a sum-stabilization of $\psi$ to a diffeomorphism; the
stabilizations and changes can be confined to the complement of the
given open collar. This complement is compact, so the locally finite
set of connected-sum points is FINITE. The target set is the image of
the source set, hence both ends use the same number $r$ of standard
$S^2\times S^2$ summands.

In this source a concordance is a TOP homeomorphism of the two product
cylinders preserving the end levels, not necessarily all intermediate
levels. Projecting it to the target gives a homotopy between its two
end maps. Because the concordance is relative to the collar, so is this
homotopy. This proves conclusions 2 and 3, without using the additional
compact SIMPLY-CONNECTED isotopy clause.

Gluing $\Phi_r$ to $\operatorname{id}_C$ is smooth because $\Phi_r$ is
identity on a collar, not merely pointwise on its boundary. It proves
the stated cap-fixed stabilized consequence.

## 5. Exact boundary of the result

- The result is for the actual $Z_0,Z_{-3}$, with their fixed native
  boundary, not the whole original $W_n$ family.
- Stabilization is existential and finite. No cancellation, numerical
  bound or one-stabilization assertion has been proved here.
- The TOP map $\Psi$ itself is not proved isotopic to a diffeomorphism.
- Smooth cobordism, stable diffeomorphism and unstabilized
  diffeomorphism are different assertions in boundary dimension four.
- Chosen proper section disks were not part of the fixed subset. Their
  boundary circles and the common cap can be fixed without matching
  those interior disks or the resulting full sections.
- No claim of exotic smooth structures or novelty follows from
  inequivalence of monodromy factorizations.

## 6. Source and verification scope

The primary source is the inspected 2013 reformatted Freedman--Quinn
*Topology of 4-Manifolds*, SHA-256
`48a6d8d2cd7181f71fbff0c3ed52ec17a17d86238963cb7a3b47bf4fa0648599`.
The relevant statements are Theorem 8.7 on printed page 124 and
Theorem 8.15(2) and its relative clause on printed pages 130--131.
Complete relevant pages were visually inspected. Their numbering
should not be silently transferred to a different edition.

The only finite algebra needed here is the ALREADY separately replayed
$H_1(G;\mathbb F_2)=0$ input. No additional search, vanishing-cycle
encoding or geometric certificate is being claimed. Relative duality,
smoothing and the stabilization theorem are ordinary mathematics;
neither the existing Lean build nor a Python test suite proves them.

Verification checkpoint: the existing separate group replay again passed
all seven rejection controls and its valid-alternative control. The eight
research-method repository tests, selected deterministic artifact checks
and the 3,017-job Lean build passed again. The latest full unchanged
production-suite run remains 2,229 passing tests; no new geometry tests
or new formal smoothing claims were added.
