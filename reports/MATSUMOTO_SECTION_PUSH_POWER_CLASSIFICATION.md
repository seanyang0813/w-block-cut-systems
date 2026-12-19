# Exact classification of the displayed Matsumoto second-section powers

Date: 2026-10-20. Ordinary source-dependent proof (`exact_external`),
with independently replayed integral identities. Specialist review remains
outstanding. No novelty or complete Lean-formalization claim. The frozen
publication snapshot is not expanded by this research result.

**Subsequent commutator result:** the
[homology-invisible section proof](MATSUMOTO_HOMOLOGY_INVISIBLE_SECTIONS.md)
now treats R=[Q1,Q2]. It classifies that power family by |n| despite
identical ordered integral homology matrices, and separates every
nonzero member from the P family by exact outer-IA module rank.

## 1. The theorem and what stays fixed

Keep the actual framed push P along a1 constructed in the
[groupoid/section-tower proof](MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md#2-an-actual-framed-push-not-a-guessed-homology-matrix).
Thus kappa(P)=1 in the one-boundary group, and Lambda(a1)=0 integrally.
Let F=(B0,B1,B2,c)^2 be the source-locked two-boundary Matsumoto tuple.

> **Theorem.** For all integers m,n, with Z_n=FF^(P^n),
>
> $$Z_m\sim_{H,\mathrm{conj}}Z_n\quad\Longleftrightarrow\quad |m|=|n|.$$
>
> Global conjugation is allowed in the full two-boundary mapping class
> group, including boundary permutations. Sufficiency preserves the two
> individual section labels. All capped one-boundary tuples are literally
> F1 F1, and all boundary products are t_delta+^2 t_delta-^2.

Consequently one fixed oriented sectioned Matsumoto self-sum has a
displayed family of disjoint additional sections S_-^(n), all square -2,
whose fibration-isomorphism classes are indexed **exactly** by |n|.
Both base and fiber orientations are preserved. This classifies the
displayed push-power family, **not all sections** of that fibration.
It is not an arbitrary ambient four-manifold classification.

This is different from the older W_n=FF^(d^n) problem: there d need
not disappear after capping, whereas P here caps to identity. The present
family changes additional section data while keeping the underlying
fibration and its first section fixed.

## 2. The integral lattice that retains the power of two

Let N=F5/gamma3(F5) be the torsion-free free class-two quotient of the
two-boundary fiber group. It is characteristic, so every mapping class,
including one swapping boundaries, acts naturally in Out(N). Put
V=H1(F5;Z)=Z^5 and

$$\mathcal U=\ker(\operatorname{Out}(N)\longrightarrow GL(V)).$$

Collecting free class-two words gives

$$\mathcal U\cong
\frac{\operatorname{Hom}(V,\Lambda^2V)}
     {\{w\mapsto v\wedge w:v\in V\}}
\cong\mathbb Z^{45}. \tag{1}$$

Here is the integral point explicitly. An automorphism with identity
abelianization maps each a_i to a_i times an arbitrary integral central
commutator word. Thus its five central columns are an integral
Hom(V,Lambda^2 V) matrix. Inner automorphisms contribute v wedge -.
For v=e_i, the coordinate with input e_((i+1) mod 5) and wedge output
e_i wedge e_((i+1) mod 5) is a signed unit, and all other inner basis
vectors have zero in that coordinate. These five pivots give a primitive
direct summand. Eliminating them identifies the quotient with 45 integral
coordinates and embeds it in its rationalization without losing 2-torsion
or 2-divisibility.

For background on this first-Johnson module and integral equivariance,
see [Enomoto--Satoh, Sections 2.2 and 2.6](https://msp.org/agt/2011/11-5/agt-v11-n5-p12-p.pdf).
The elementary class-two argument above is the actual input here; no
claim about higher Johnson filtrations is needed.

In rational BCH coordinates, write an outer action as (A,S), where
S is reduced modulo rational inner wedge maps. Multiplication is

$$(A,S)(B,T)=(AB,S+\rho(A)T),\qquad
\rho(A)T=(\Lambda^2A)TA^{-1}. \tag{2}$$

These rational coordinates do **not** assert that the full integral
automorphism extension splits. Only the kernel (1) is being identified
with an intrinsic integral lattice. Conjugating (I,U) by any actual
(A,S) gives (I,rho(A)U). Since A is integral unimodular, rho(A) acts
on (1) by an integral unimodular map, regardless of S.

For a subgroup M of this lattice, let cont(M) be the gcd of all its
coordinates, with cont(0)=0. It is invariant under every such conjugation.
Intrinsically, it is the nonnegative generator of the ideal generated
by lambda(x), for x in M and lambda in Hom(U,Z); no preferred basis is
part of the invariant.
For a monodromy tuple, apply it to the intersection of its generated
**image in Out(N)** with U. Hurwitz moves preserve that image group;
global conjugation conjugates it. This is an invariant of the declared
full geometric equivalence, not of a preferred downstairs marking.

## 3. Exact linear normalization, not factor-group normalization

Let A0,A1,A2,Ac be the old-basis integral homology matrices of B0,B1,B2,c,
and write

$$\mathscr H=\langle A_0,A_1,A_2\rangle,\qquad A_c=I.$$

The source's class-two outer images are (A_i,0). For the actual push,
the previous exact groupoid/Magnus calculation gives

$$P\longmapsto(L,T),\quad L=I+N_0,\quad N_0^2=0,
\quad\rho(L)T=T,\quad P^n\longmapsto(L^n,nT). \tag{3}$$

The crucial additional **integral matrix identities** are

$$\begin{aligned}
LA_0L^{-1}&=A_0,\\
LA_1L^{-1}&=A_2A_0A_1A_0^{-1}A_2^{-1},\\
LA_2L^{-1}&=A_0A_1A_0A_1A_2^3,\\
L^2&=[A_J,A_0],\qquad A_J=A_0A_1A_2.
\end{aligned} \tag{4}$$

The first three give L H L^-1 contained in H. The last puts L^2 in H,
so L^-1 H L=L^-2(L H L^-1)L^2 is also contained in H. Hence

$$L\mathscr H L^{-1}=\mathscr H. \tag{5}$$

Every equality in (4) is a source-matrix equality, independently replayed
over Z. **None is asserted as a mapping-class equality**, and P does
not normalize the full factor-generated mapping-class subgroup.
Finite congruence normalization alone would not prove (5).

## 4. Compute the entire outer-IA intersection

For h in H define D_h=T-rho(h)T and put

$$D=\operatorname{span}_{\mathbb Z}\{D_h:h\in\mathscr H\}.$$

The cocycle identity D_hk=D_h+rho(h)D_k shows that D is the H-module
generated by D_A0,D_A1,D_A2. Direct exact calculation makes all these
seed matrices integral, and D_A1 has coefficient 1 at wedge row (1,4),
input a1. Since rho(H) preserves the integral lattice (1), it follows
that D is integral and cont(D)=1. We do **not** need D to be saturated
or compute an integral basis for it.

Let K_n be the image of the group generated by all factors of Z_n in
Out(N). By (3) and (5), the image of the conjugated source group ranges
over precisely

$$\{(h,nD_h):h\in\mathscr H\},$$

whereas the original source image is {(h,0):h in H}. Therefore

$$K_n=nD\rtimes\mathscr H,\qquad K_n\cap\mathcal U=nD. \tag{6}$$

**Both containments matter.** Each displayed generator lies in nD
semidirect H, which is a subgroup because D is H-invariant. Conversely,
multiplying (h,nD_h) by (h^-1,0) produces the pure translation
(I,nD_h). Such translations generate nD, and the original source supplies
the whole pure-linear H. This proves (6) for the entire image group,
not just divisibility of selected commutators. No presentation of H,
linear-kernel enumeration or finite sampling is assumed.

Consequently the intrinsic invariant is exactly

$$\boxed{\operatorname{cont}(K_n\cap\mathcal U)=|n|.} \tag{7}$$

This includes n=0. It retains the power of two that was lost upon
reducing only modulo odd integers.

## 5. Necessity, sufficiency and geometry

If Z_m and Z_n are generalized-Hurwitz equivalent, their image groups
are conjugate in Out(N). Equation (7) forces |m|=|n|, even if the
ambient map permutes the boundaries.

For this displayed family, conjugacy of the class-two image groups in
Out(N) is therefore already equivalent to generalized Hurwitz equivalence.
The same is true of conjugacy of the full factor-generated mapping-class
subgroups: either conjugacy implies (7), and the positive equivalence
below supplies the converse. This completeness is confined to this family.

For sufficiency, equality of absolute values leaves only n versus -n.
Simultaneous conjugation by P^-n gives

$$FF^{P^n}\longmapsto F^{P^{-n}}F\sim_H FF^{P^{-n}}.$$

The block exchange is pure Hurwitz: both eight-factor products are the
same central boundary multitwist. It expands into 64 inverse adjacent
Hurwitz moves. This is a conventional all-parameter argument, not a claim
that new full replay logs have been emitted for every n. The global
conjugator fixes both boundary labels, so the two sections are retained.

The [source-locked groupoid construction](MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md)
already proves that P is a genuine framed boundary push, not merely a
linear or nilpotent automorphism. Its capping is identity. The
[sectioned-monodromy correspondence of Baykur--Hayano](https://arxiv.org/abs/1504.03051)
therefore gives the geometric conclusion in Section 1. This proof does
not infer geometric realization or section preservation from a quotient
calculation alone.

## 6. Verification, scope and next question

Run `make matsumoto-section-power`. The
[integral audit](../search/matsumoto_section_power.json) source-locks the
previous groupoid audit by SHA-256, stores 23 ordered source-matrix
multiplication steps, the five unit inner pivots, integral augmentation
seeds and sample contents including large exponents. The
[independent verifier](../scripts/verify_matsumoto_section_power.py) imports
no producer or project model: it first verifies the preceding tuple-
groupoid/Magnus data, then reconstructs the integral identities and pivots.

These are matrix-replay and exact algebra audits, not elementary-Hurwitz
certificates or formal proofs of (6), (7) or the geometry. The latter
are ordinary arguments above. The odd-prime finite image calculations
remain valid corroboration, but are no longer the limit of the theorem.

There is no claim to classify arbitrary pushes, all additional sections,
all boundary lifts, arbitrary ambient diffeomorphisms, or the underlying
four-manifolds of the older closed power-twist family. No novelty claim
is made. The concrete commutator gate has now succeeded, as linked above:
it has identity linear action and a nonzero rank-two augmentation module,
versus the rank-three module here. Mixed P^a R^b words remain a separate
problem; neither the two individual classifications nor a direct-sum
observation alone classifies them.

### Completed checks

All **31 new targeted tests** passed in 14.89s, including malformed
replay positions, letters, states, flags, denominators and scope claims.
The full Python suite passed **649 tests in 266.19s**. All explicit
non-search artifact/certificate targets passed, followed by the complete
**3,017-job Lean build**. These do not formally prove the integral
whole-image kernel argument or geometric classification.

The normalizer identities were discovered by a positive exact matrix
word search through a 904-state radius-four ball, then independently
verified by the 23 ordered multiplications. No negative membership or
exhaustive Hurwitz-search claim follows from that discovery. The initial
mod-four screen found equal source/join orders 256 and was not promoted
to equivalence. The proof needs neither finite screen.

The separately delivered publication manifest and ZIP hash are unchanged,
as is the full status of the older dirty nested Git repository. No public
release, remote write or correspondence occurred.
