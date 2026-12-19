# Full-S Matsumoto gluing classification, after capping

Date: 2026-10-20. Ordinary source-dependent proof; implementation checks
are recorded below. Specialist review remains outstanding. No novelty or
complete Lean-formalization claim. This theorem is **closed**, unlike the
previous specified-section theorem for F(b,c,d).

**Two-section upgrade (same day):** a separate
[positive capping-kernel argument](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md)
now lifts this closed classification to the specified two-boundary braid
family, even allowing arbitrary boundary-group global conjugators when
testing equivalence. It does not classify arbitrary factorwise lifts or
all choices of sections. The closed proof below remains separate from
that additional argument; its raw relations are not silently changed.

## 1. The theorem

Keep the source-locked Matsumoto tuple F=(B_0,B_1,B_2,c)^2 and put

$$ a=B_0,\quad b=B_2,\quad c=(21)^6,\quad d=(43)^6,
       \quad j=B_0B_1B_2c,\quad H=\langle a,b,c,j\rangle. $$

The actual closed subgroup proved earlier is

$$ S=\langle H,d\rangle
 =\langle a,b,c,d,j\mid j^2=1,[j,a]=[j,b]=[j,c]=[a,d]=1\rangle. $$

Thus H=F(a,b,c) x C_2, and

$$ S=H*_{C}(C\times\langle d\rangle),\qquad C=\langle a\rangle. \tag{1} $$

These are injective closed presentations, not quotients guessed from
tested relations. Their source dependencies are retained from the
[graph-product proof](MATSUMOTO_GRAPH_PRODUCT_STRUCTURE.md) and
[closed normalizer input](../matsumoto-proof/docs/NORMALIZER_INPUT.md).

Let M=N_G(H) be the full closed pure-Hurwitz stabilizer of F and let
alpha=Ad_{t_3}. On S it fixes a,d,j and conjugates b,c by (bc)^-1.

> **Theorem (`exact_external`, ordinary proof using the retained inputs).**
> For every u,v in S, the following are equivalent:
>
> 1. FF^u and FF^v are Hurwitz equivalent up to arbitrary simultaneous
>    conjugation in the closed oriented genus-two mapping class group G;
> 2. K(u)=<H,uHu^-1> and K(v) are conjugate in G;
> 3. v belongs to H alpha^q(u^epsilon) H for some integer q and
>    epsilon=+/-1;
> 4. the explicit finite canonical fingerprints in Section 5 agree.

This proof classifies the indicated **closed** factorizations and therefore
their oriented unsectioned fibrations, using the standard external monodromy
correspondence. The specified-section version now follows from the separate
kernel theorem linked above, not merely from capping. No underlying
total-space constancy or arbitrary ambient neck classification follows.

## 2. The local coset lemma needed for the whole subgroup

For h in H outside C, set V_h=<C,hCh^-1>. Then

$$
V_h=\begin{cases}C&h\in\langle a,j\rangle,\\
C*(hCh^{-1})\cong F_2&h\notin\langle a,j\rangle,
\end{cases}
\qquad h\notin V_h.                                  \tag{2}
$$

Write h=f j^epsilon, f in F(a,b,c). Conjugation of a ignores j. If f
is a power of a, h outside C forces epsilon=1; then V_h=C and h is not
in it. Otherwise strip outer a-powers from f in
F(a,b,c)=<a>*F(b,c), obtaining a word w beginning and ending in the
other free factor. Reduced alternating expressions in <a> and w<a>w^-1
expand without cancellation at their junctions. This proves their free
product embedding. Every expression using the second factor has syllable
length at least 2|w|+1, so cannot equal w. Conjugating back by the stripped
a-power shows f is not in V_h. If epsilon=1, the j parity also excludes h.

The assertion h not in V_h is essential. Independence of the two cyclic
subgroups alone would not prove that the two outgoing edge orbits stay
distinct in the graph of groups.

## 3. An embedded path envelope and the endpoint groups

In the Bass-Serre tree of (1), take the geodesic from the H vertex to
uH. For u outside H it has positive even length. Give this interval a
graph of groups as follows:

- at its endpoints take the full H vertex stabilizers;
- on each edge take the full ambient cyclic edge stabilizer;
- at each internal vertex take the join of its two adjacent edge groups.

At a C x <d> vertex this join is C, since C is central there. The two
edges are distinct because the path is geodesic. At an internal H vertex
its join is V_h from (2), with the two edge positions represented by C
and hC for h outside C. Within each direction the local coset map is
injective because the full edge subgroup was retained. Across the two
directions its images would meet exactly if h belonged to V_h; (2)
excludes that. Endpoint local maps are injective as well.

Thus the interval graph of groups immerses in the original splitting.
Its tree map is locally injective and hence injective, since both are
trees. Any kernel element then fixes a vertex and lies in a vertex group
whose map was injective, so the group map is injective too. This is the
standard folded-graph mechanism of
[Kapovich--Weidmann--Myasnikov, Definition 4.1, Lemma 4.2 and Proposition 4.3](https://arxiv.org/pdf/math/0302206v2);
the local hypotheses for this particular path have just been verified.

Let r count its internal H vertices of free-rank-two type in (2).
Internal cyclic vertices can be collapsed. A free-rank-two vertex is
the free product of its incoming and outgoing cyclic edge groups, so it
splits the remaining amalgam chain without adding a relation. Consequently
the **path envelope**, with its actual endpoint groups, is

$$ E(u)\cong
\begin{cases}
H*_{C}H&r=0,\\
H*F_{r-1}*H&r\ge1.
\end{cases}                                             \tag{3}
$$

Only the two endpoint groups generate K(u). In the second row they generate
the free factor H*H, not the whole envelope when r>1. This proves the full
join, rather than deducing it from an intersection or matching generator rank.

Put P=<a,j,d>=Z_a x (C_2 * Z_d). There are no free gates exactly when
u is in HPH: after stripping endpoint H words, all internal H turns
are in <a,j>, and all other turns are in <a,d>. Conversely a representative
in P has precisely those cyclic turns. Thus

$$
\begin{array}{c|c}
\text{gluing map}&K(u)\\ \hline
u\in H&H\\
u\in HPH\setminus H&H*_{\langle a\rangle}H\\
u\notin HPH&H*H.
\end{array}                                               \tag{4}
$$

The cyclic edge is written as a after endpoint H normalization. The groups
are pairwise nonisomorphic: the middle contains Z^2, the other two are
virtually free, and their centers distinguish H from H*H. Every nonempty
row has two involution conjugacy classes, whose centralizers are exactly
the two natural H vertex groups, by the torsion-free-edge tree argument.

For example d b a b^-1 d^-1 has one free gate and gives H*H even though
killing a erased the entire conjugator in the previous model. The word
d b d c d has two free gates: its envelope is H*Z*H but K is still H*H.

## 4. Simultaneous alignment also for the cyclic amalgam

The earlier free-product common-inner lemma handles the third row. For the
middle row let J=H_0 *_C H_1. We need the corresponding statement

$$ \langle H_0,wH_1w^{-1}\rangle=J\quad\Longrightarrow\quad w\in H_0H_1. \tag{5} $$

Strip an initial H_0 and a final H_1 syllable. If a nonempty reduced
middle remains, it starts in H_1\C, ends in H_0\C and has length 2k.
The same local path-immersion proof applies in J. If any turn is outside
the cyclic normalizer <a,j_i>, the endpoint join is H*H, hence virtually
free and cannot be all J, which contains Z^2.

Otherwise every turn is a power of a times the corresponding j_i. Map
J onto C_2(j_0)*C_2(j_1), killing both free parts. The reduced middle
maps to (j_1j_0)^k. The two endpoint reflections then generate a subgroup
of index 2k+1 in this infinite dihedral group, not the whole group for
k>=1. In coordinates t=j_0j_1, their product is t^(2k+1).
This contradiction proves (5). It explicitly rules out a hidden slide
of the two vertex groups, rather than assuming the amalgam case behaves
like a free product.

Intrinsic involution-centralizer recognition plus (5) now aligns both
H factors by one common target inner adjustment, with optional exchange.
For all u,v outside H, ambient subgroup conjugacy is therefore equivalent
to v in MuM union Mu^-1M. For u,v in H both tuples are equivalent to FF;
the two nonempty rows cannot be conjugate to that case.

The [relative tensor-support lemma](MATSUMOTO_THREE_GENERATOR_CLASSIFICATION.md#3-relative-orbit-recognition-the-new-proof-gate)
already applies to every S element outside H. It forces every relevant
conjugator to preserve O_d, including mixed tensors containing base labels.
The full orbit-preserving normalizer is H<t_3,iota>. Since rho(S) acts
trivially on V, the two normalizer factors have inverse V actions;
central iota cancels. This reduces precisely to condition 3, with no
assumption that the original ambient conjugator normalizes S.
Conversely H and t_3 are pure-Hurwitz stabilizers of F in the closed group,
and exchange realizes inversion. This proves 1--3, including sufficiency.

## 5. A deterministic closed fingerprint

Use the proved index-two normal form

$$ S=(A*(Z_a\times D))\rtimes\langle j\rangle,
\quad A=F(b,c),\quad D=F(d_0,d_1),\quad d_0=d,\ d_1=jdj^{-1}. $$

First remove the final j parity by a right H multiplier. Strip initial and
final H_0=A*Z_a syllables up to the first and last B=Z_a x D syllables
with a nontrivial D word. Remove their endpoint a-powers as well. If none
remain the element is in H. Otherwise obtain a reduced middle R beginning
and ending with nontrivial D words and zero endpoint a-powers.

Two such normalized middles represent the same H double coset exactly when
they are equal or differ by tau, which swaps d_0,d_1. Indeed even H
multipliers cannot cancel an endpoint D word, so must be pure a-powers;
these vanish at the two normalized endpoints (or cancel each other in the
one-syllable case). Odd multipliers introduce tau. No other action survives.
The one-B-syllable case is exactly HPH\H in (4).

Alpha fixes all B syllables and conjugates every A syllable by (bc)^-1.
Anchor this single cyclic action in the primitive basis (b,z=bc): the first
A syllable not in <z> has a unique leading z exponent, which is set to zero.
If none exists alpha fixes the whole middle. Compare the four anchored
images under tau and inversion using any fixed deterministic syllable order.
This finite fingerprint is complete by condition 3. No word ball or bound
on the conjugating power occurs in its construction.

## 6. What fails before capping, and its geometry

The homomorphism is B_6->Gamma_2^2->Gamma_2, sending sigma_i to t_i,
then capping both boundary components and forgetting the cap centers.
It is not just the central quotient B_6/<Delta_6^2>; see the
[precise capping-map account](../docs/REPRESENTATION_COMPARISON.md#the-exact-two-boundary-capping-map).

The closed calculation uses j^2=1 and [j,c]=1. They cannot silently
normalize the boundary-sensitive source words. There is an exact raw identity

$$ [j,c]=(45)^6(21)^{-6}.                                \tag{6} $$

Indeed j=Delta_6 reverses the chain. The positive factors in (6) are the
separating twists C_R and C_L bounding the two disjoint one-holed tori
over the last and first three branch points. Their complement in Sigma_2^2
is a four-holed sphere with the two original boundary circles:

```text
one-holed torus -- C_L -- sphere with delta_+,delta_- -- C_R -- one-holed torus
```

Capping delta_+,delta_- makes that complement an annulus, so C_L and C_R
become isotopic and their twist difference vanishes. Before capping (6)
is nonidentity with braid exponent zero; since the braid center has nonzero
exponent on every nonidentity element, it is noncentral. It is not a
boundary multitwist either. This is a standard Birman/lift ambiguity,
not a newly inferred invariant of marked fibrations.

For the boundary-multitwist assertion, use the injective boundary-cover map
B_6->Gamma_2^2: a boundary multitwist would centralize the entire braid
image, and would make (6) central in B_6, contrary to the exponent test.

The conjugate u=d[j,c]d^-1 is therefore also closed identity but raw
nonidentity. Exact checks give F^u=F after capping but different raw
ordered tuples. This does **not** prove two-boundary Hurwitz inequivalence:
another move path could relate them. It proves that the closed canonical
calculation alone does not supply the specified-section conclusion.
The earlier F(b,c,d) theorem retains its stronger sectioned scope because
its positive algorithm was separately verified in raw B6.

Both displayed two-block lifts still have total boundary product
t_delta+^2 t_delta-^2 and sections of square -2. The ambiguity concerns
the lifted gluing map and vanishing curves, not a change in boundary
exponents or the displayed section self-intersection numbers.

The involution-centralizer recognition itself is also a closed argument:
before capping j has infinite order and is not central in the lifted
factor subgroup. The positive kernel theorem bypasses the need for an
identical boundary analogue: it first proves that the exact braid capping
kernel consists of actual Hurwitz stabilizers. It never treats raw j as
a central involution or makes raw capping injective.

All these closed tuples have type (12,4) and fundamental group Z^2: H and
d preserve F's abelianization-preimage vanishing-cycle kernel. No comparison
of the original underlying smooth total spaces is established here.

## 7. Verification boundary

The finite census covers all 73,811 freely reduced signed words in the five
source generators through length five; j aliases are retained, no state cap
is used. It gives 21,960 exact closed states and 408 canonical
classes in that input ball. States are hashed only by the proved faithful
normal form, not by homology or an unproved presented quotient.
These are finite input and decomposition witnesses, **not Hurwitz replay
logs or an exhausted path search**. Local coset predictions for 1,865 H
elements (free a,b,c words through length four, both j parities, excluding
<a>) are checked by an independent folded-free-group algorithm.
The diagram and geometry use explicit chain subsurfaces, not figure matching.

Final verification, 2026-10-20 at 12:59 UTC: all 463 Python tests passed
in 229.45 seconds; all explicit non-search artifact/certificate targets
passed. The three full-S artifacts and their independent checker were
rerun successfully, confirming the counts above, followed by the complete
3,017-job Lean build. None of these checks promotes the specified-section
version. The immersion, amalgam alignment, all-word normalizer and geometric
correspondence remain ordinary mathematical proofs, not results formally
discharged by finite sampling or the existing Lean build.
