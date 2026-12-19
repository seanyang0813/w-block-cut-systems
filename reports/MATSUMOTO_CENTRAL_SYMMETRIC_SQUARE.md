# The central push term is an integral symmetric square

Date: 2026-10-21. Claim level `exact_external`: an ordinary tensor proof
with independent full based-and-arc integer replay. This identifies a
characteristic image module, not a new fibration or section invariant.

## 1. Statement and conventions

Retain the project's labelled, boundary-pointwise genus-two model and
its SAME connecting arc. Use the primitive free basis (h_1,...,h_4,p),
where p is the first boundary and the transported second boundary is
b=p^-1 B, with

$$B=h_1h_2^{-1}h_3h_4^{-1}h_1^{-1}h_2h_3^{-1}h_4.$$

Let H be the rank-four homology quotient by the boundary radical.
The degree-two boundary tensor is

$$\Omega=\begin{pmatrix}
0&-1&1&-1\\1&0&-1&1\\-1&1&0&-1\\1&-1&1&0
\end{pmatrix}.$$

It is a unimodular alternating tensor. Its inverse fixes our pairing
convention; Omega is not silently substituted for the covariant pairing.
Let C=gamma_4(P_3), the actual rank-ten central image of the four-push
subgroup proved in [the push-image theorem](MATSUMOTO_COMPLETE_PUSH_IMAGE.md).

**Theorem.** There is an integral isomorphism

$$\Phi:\operatorname{Sym}^2 H\xrightarrow{\ \cong\ }C$$

that is equivariant for conjugation by actual labelled boundary-pointwise
mapping classes in this two-object model. The action factors through the
ordinary capped homological action on H. This describes how a higher
image module transforms; ordinary homology alone still does not detect
its nonzero elements.

Its saturation in the ambient integral top-coordinate space is the
divided-square formula lattice Gamma^2 H. There is a natural exact sequence

$$0\longrightarrow\operatorname{Sym}^2H
\longrightarrow\Gamma^2H\longrightarrow H/2H\longrightarrow0.$$

Thus the actual central push image has index 16 in that formal saturation.
No geometric realization of every saturated vector is asserted.

## 2. The full based-and-arc formula

Write s=sum_(i<=j) s_ij h_i h_j in Sym^2 H, and associate the symmetric
matrix

$$M(s)=\sum_{i\le j}s_{ij}(e_i e_j^T+e_j e_i^T),\qquad E=M\Omega^{-1}.$$

The diagonal entries of M are EVEN. In the top kernel the full image
Phi(s) is the pair (D_M,z_M), with

$$D_M(h)=[p,[p,Eh]],\qquad D_M(p)=0,\qquad
z_M=\sum_{i,j}M_{ij}[h_i,[p,h_j]]. \tag{1}$$

Brackets are commutators in the degree-three free Lie tensors. D_M is
the cubic perturbation of the based generator images; z_M is the cubic
INVERSE connecting-arc tensor. Inverse generator images have perturbation
-D_M. In particular h_i^2 gives arc 2[h_i,[p,h_i]], while h_i h_j for
i<j gives [h_i,[p,h_j]]+[h_j,[p,h_i]]. Omitting that diagonal factor
would change the actual integer lattice.

The certificate compares (1) with the previously certified actual
central basis on ALL 750 based-and-arc coordinates. The coordinate
matrix and its inverse are integer. Consequently this is equality of
the entire actual lattice, with actual push-word origins, not merely
agreement of rational dimensions or arc projections.

## 3. Naturality: why the arc correction is essential

For an actual boundary-preserving action g, write its linear action
and inverse-arc homology as

$$L=\begin{pmatrix}A&0\\r&1\end{pmatrix},\qquad v=(w,m).$$

Boundary compatibility A_g(b)=a_g^-1 b a_g gives, in degree two,

$$A\Omega A^T=\Omega,\qquad w=A\Omega r^T. \tag{2}$$

Indeed B starts in degree two, p is fixed, and conjugating the leading
-p term by the inverse-arc homology contributes -[p,w]. Comparing the
handle and peripheral terms gives (2). This holds for any actual g in
the stated category, not just the finitely checked primitive words.

The exact top conjugation formula is

$$D'=L^{\otimes3}D L^{-1},\qquad
z'=L^{\otimes3}z-D'v. \tag{3}$$

For (1), set M'=A M A^T. Then D'(h)=ad_p^2(AEA^-1 h), and
AEA^-1=M' Omega^-1. For the arc, direct bilinear expansion gives

$$L^{\otimes3}z_M=z_{M'}+\operatorname{ad}_p^2(AMr^T),$$

whereas (2) implies

$$D'v=\operatorname{ad}_p^2(AEA^{-1}w)
=\operatorname{ad}_p^2(AMr^T).$$

These terms cancel. Hence (D',z')=(D_(M'),z_(M')), precisely the
integral symmetric-square action. This proves universal naturality in
the declared category. The independent 28 signed primitive checks are
corroboration and convention tests, not a proof by finite sampling.

In particular a push can have trivial capped H action but a NONZERO
uncorrected arc change. Dropping -D'v would falsely destroy equivariance.
No connecting-arc change or reframing is made in this proof. Boundary
exchanges are not included in the stated boundary-pointwise category.

## 4. The index sixteen and the integral symplectic Lie lattice

Allowing all symmetric integer M in (1) defines a larger FORMULA lattice.
It is the divided-square lattice: a diagonal generator gives
[h_i,[p,h_i]], and an off-diagonal generator gives the polarized sum.
The coefficients of h_i h_j p, i<=j, in these arc tensors form a negative
identity minor. Thus that larger lattice is primitive in its rational
paired-tensor subspace, proving that it is the saturation, not merely a
selected over-lattice. The old/new basis change is integral unimodular,
so this conclusion holds in the stored 750-coordinate convention as well.

The actual push lattice instead doubles the four diagonal generators.
Its index is therefore 2^4. Modulo it, a symmetric matrix is determined
by diag(M) modulo two. Under M->A M A^T this diagonal transforms by A
modulo two, proving the stated H/2H quotient and natural exact sequence.

Equivalently the map M->E=M Omega^-1 identifies the larger formula
lattice with

$$\mathfrak{sp}_{\Omega}(\mathbb Z)
=\{E:E\Omega+\Omega E^T=0\}.$$

The actual central push image is its even-diagonal sublattice in the
M coordinates, not the whole integral Lie lattice. Over Z[1/2] they
agree. This explains exactly where the integral factor-of-two distinction
occurs, without identifying it with any earlier normalizer index.

There is no contradiction with C being primitive in the actual rank-30
push kernel: primitivity is relative to an ambient lattice. The larger
formal saturation is NOT asserted to consist of actual push elements,
or even to be wholly geometrically realizable in the ambient group.

## 5. Geometric meaning and limits

These are genuine third-jet based/arc data of actual higher point pushes.
They are not boundary Dehn-twist powers. Both independent boundary
twists are already jointly detected at class two: their based inner
action detects the first exponent, and inverse-arc homology then detects
the second. A nonzero element of C is class-two trivial and cubic
nontrivial, so it cannot be a nonzero boundary multitwist.

Nor is this a globally central ambiguity: C is central in the PUSH
IMAGE, but the ambient action is the nontrivial symmetric-square action.
The untruncated four-push group is free, so these ten commuting image
directions must not be promoted to a rank-ten commuting source subgroup.

The module describes higher boundary/point-push information, not new
section self-intersection numbers. The displayed conjugation constructions
keep the central boundary powers fixed. Whether particular full sections
or fibrations are equivalent still requires the full geometric problem.
The previously proved push-corrected cubic match is not undone by this
identification; generated-image invariants of this same module transport
under that actual conjugator as well.

For orientation in the literature, Akin's point-pushing/Johnson comparison
uses a closed surface with one marked point, whose point pushes act as
inner automorphisms of the closed surface group (Introduction and
Proposition 2.6). That is not the present free four-push/two-boundary
groupoid action with its nonzero homological boundary shear. Our degree
statements should not be substituted into that filtration comparison.
No genus-two consequence of Akin's separate uniqueness theorem is used.
See [Akin's primary preprint](https://arxiv.org/pdf/1608.03336).

## 6. Independent verification

```bash
make matsumoto-push-sym2
uv run pytest tests/test_matsumoto_push_sym2.py
```

Registry `full-peripheral-symmetric-square/v1` has three operations:
`peripheral-symmetric-square-formula` fixes the boundary word, basis and
unchanged arc; `actual-integral-central-identification` checks both
integer basis directions and full 750-coordinate equality;
`full-based-and-arc-naturality` checks each signed primitive's actual
linear/arc compatibility, full tensor action and explicit arc correction.
The [30-step artifact](../search/matsumoto_push_sym2.json) records exact
positions, inputs/outputs, source hashes and checker flags.

The stdlib-only independent checker uses closed monomial formulas and
the tensor conjugation law, not the producer's Lie-bracket expansion,
Kronecker matrices or dense groupoid composition. All 39 new targeted
tests passed, including the saturation unit minor, nonzero push arc
correction, malformed integral bases and forbidden framing/geometry
upgrades. Universal naturality above is an ordinary proof, not a full
Lean formalization. Final parent regression passed: 1,327 tests in 960.33s.
All explicit non-search deterministic artifact targets passed, including
this audit, and the Huang/HuangTest Lean build completed (3,017 jobs).
That build does not formally prove the geometric or universal naturality
arguments. The GitHub publication snapshot is unchanged; no novelty or
new-fibration claim is made.
