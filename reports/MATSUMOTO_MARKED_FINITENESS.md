# The marked Matsumoto factor group is not finitely presentable

Date: 2026-10-21. Claim level: `exact_external`, ordinary proof using
the source-locked core, centralizer and capping-kernel theorems.
Specialist review outstanding. The homology argument is NOT formalized
in Lean. The finite controls below are not its completeness proof.
The focused GitHub publication snapshot is unchanged.

## 1. Statement and scope

Use a=B_0, b=B_2, c=(21)^6, j=aB_1bc=Delta_6, z=j^2 in B_6.
Write G=H_hat=<a,b,c,j>/<z> for the actual two-pointed braid-image
factor group, retaining both labelled cap centers, and G_tilde=H_tilde
for its raw braid lift. These are subgroups of B_6/<z> and B_6,
respectively, not the entire two-pointed mapping class group.
The closed factor group is H=F(a,b,c) x C_2(J).

**Theorem.** Put F=F(a,b,c), N=<<c^2>>_F, Q=F/N=F(a,b)*C_2(c),
and let R be the set of reduced Q-words not ending in c, including
the empty word. Then

$$H_1(G;\mathbb Z)\cong\mathbb Z^3\oplus\mathbb Z/2,$$

$$H_i(G;\mathbb Z)\cong
\begin{cases}
\displaystyle\bigoplus_{r\in R}\mathbb Z/2,&i\ge2\text{ even},\\
\mathbb Z/2,&i\ge3\text{ odd}.
\end{cases}\tag{1}$$

In particular G and G_tilde are finitely generated but **not finitely
presentable**, and neither is of type FP_2 over Z or F_2.
This rules out every finite presentation of these groups, not merely
the previously rejected four-generator candidate. It does not rule out
their proved recursive presentations, the effective word algorithm,
or verification inside the finite Artin presentation of ambient B_6.

More precisely, inclusion of the elliptic factor-centralizer

$$C=C_G(j)\cong N\times C_2$$

induces an isomorphism on integral homology in **every degree i>=2**.
Its induced map on H_1 is not an isomorphism. This homological statement
does not recover the group from C or determine conjugate intersections.

## 2. The exact module, with no discarded inner action

The [constructive normal-form theorem](MATSUMOTO_MARKED_NORMAL_FORM.md)
gives G=T semidirect F, where T is a countable free product of C_2's.
The [whole elliptic-centralizer theorem](MATSUMOTO_ELLIPTIC_FACTOR_CENTRALIZER.md)
and [intrinsic orbit argument](MATSUMOTO_INTRINSIC_INVOLUTION_ORBIT.md)
identify the set of T-conjugacy classes of nonidentity involutions as
the transitive F-set F/N. The stabilizer is the WHOLE normal closure
N=<<c^2>> in F, not only the even subgroup of F.

Here is the orbit calculation explicitly. All G-involutions form
one G-orbit of j, so their T-orbits are T\G/C. The projection G->F
sends C onto N. Since T is normal, T\G/C is F/N, with its usual
left translation action. The identification is also obtainable from
the constructive source model and the stabilizer preimage theorem;
no additional braid-root theorem is needed for this proof.

For a free product of C_2 factors, integral homology is the direct sum
of the homologies of its factors in positive degrees. Thus

$$H_q(T;\mathbb Z)=
\begin{cases}
M:=(\mathbb Z/2)[F/N],&q>0\text{ odd},\\
0,&q>0\text{ even}.
\end{cases}\tag{2}$$

This is an equality of F-modules, not just of abstract abelian groups.
An automorphism carries a finite factor to a conjugate of another
factor. Inner conjugation acts trivially on homology, and the
automorphism of C_2 itself is necessarily identity. Consequently the
FULL source action, although not a literal permutation of the chosen
core generators, induces exactly the stated permutation module.
Discarding the inner corrections is justified HERE on homology;
it remains unjustified for the group normal form or pair stabilizers.

The direct-sum formula applies to the countable free product: use a
wedge of classifying spaces and finite-support cellular chains.

## 3. Short homology proof

Apply the homological Lyndon--Hochschild--Serre sequence to
1->T->G->F->1, with trivial integral coefficients:

$$E^2_{p,q}=H_p(F;H_q(T;\mathbb Z))\Longrightarrow
H_{p+q}(G;\mathbb Z).$$

The free group F has homological dimension one for ALL coefficient
modules. Only p=0,1 survive, so there are no differentials. For total
degree i>=2, precisely one term is nonzero by (2):

$$H_{2d}(G;\mathbb Z)=H_1(F;M),\qquad
H_{2d+1}(G;\mathbb Z)=H_0(F;M)=\mathbb Z/2\quad(d\ge1).\tag{3}$$

There is no unresolved extension problem in (3). The module M is
Ind_N^F(Z/2), with trivial N-action. Shapiro's lemma therefore gives

$$H_1(F;M)\cong H_1(N;\mathbb Z/2).\tag{4}$$

The Schreier graph of N in F has vertices Q and directed positive
edges q->qa, q->qb, q->qc. Each c-edge has a second, distinct
positive c-edge returning to its starting vertex. Collapse each such
two-gon to one edge. The resulting graph is the tree for the reduced
normal form of F(a,b)*C_2(c). Hence the original graph has a free
fundamental-group basis consisting of these two-gons, with the tree
paths to them. Explicitly,

$$N=F\bigl(r c^2 r^{-1}:r\in R\bigr).\tag{5}$$

This is a genuine Schreier spanning-tree basis, not arbitrary
representatives of meridian conjugacy classes. There are countably
infinitely many indices, for example r=a^n. Equations (3)--(5) prove
(1). In degree one, transitivity gives T_ab coinvariants Z/2; the
specified free splitting yields H_1(G;Z)=Z^3 direct-sum Z/2.

There is also a graph-of-spaces proof of the crucial degree-two step.
Take X to be a wedge of RP-infinity spaces, one per finite core factor.
Realize the three ACTUAL source automorphisms by homotopy equivalences
of X, and attach their three mapping cylinders over a three-petal
rose. This is a classifying space for T semidirect F. Its
Mayer--Vietoris sequence, using H_2(X;Z)=0, gives

$$H_2(G;\mathbb Z)=\ker\bigl(M^3\xrightarrow{
\sum(g_*-1)}M\bigr).$$

This is the degree-one chain kernel of the Schreier cover just used,
up to inversion of vertex indices and edge orientations. Its
independent two-gons give the same answer. In particular the
obstruction does not rely on a rational dimension approximation or
an unexamined spectral-sequence differential.

For the stronger statement about C, consider the commutative map of
extensions induced by inclusion:

```text
1 --> <j>=C2 --> C --> N --> 1
       |        |     |
1 -->    T   --> G --> F --> 1.
```

On each positive odd kernel-homology group, the coefficient map
Z/2->M sends 1 to the basis vector of the base coset N. In p=0 it
is an isomorphism onto coinvariants. In p=1 its induced map is
exactly the homological Shapiro isomorphism (the subgroup inclusion
and base-coset coefficient inclusion). Naturality of the spectral
sequence, together with the same one-term argument, proves
H_i(C;Z)->H_i(G;Z) is an isomorphism for every i>=2.

In contrast, a class from H_1(N;Z) has image zero in H_1(F;Z/2)
because each basis loop r c^2 r^-1 has even exponent vector. This
does not make the higher homology classes zero. Integrally the image
of H_1(C;Z) in H_1(G;Z) is exactly 2Z[c] direct-sum <[j]>;
it misses [a],[b] and the odd c-class. This also directly shows
why the degree-one statement must be excluded.

## 4. Finiteness obstruction and the raw lift

A finitely presented group has finitely generated H_2(-;Z), either
by Hopf's formula or by a classifying space with finite 2-skeleton.
Equation (1) contradicts that necessary condition. More generally,
type FP_2 over a ring implies finitely generated second homology
with trivial coefficients over that ring. Equation (1) rules out
FP_2 over Z; universal coefficients gives infinite-dimensional
H_2(G;F_2), ruling out FP_2 over F_2 as well.

The raw extension is

$$1\longrightarrow\langle z\rangle\cong\mathbb Z
\longrightarrow G_{\rm tilde}\longrightarrow G\longrightarrow1.$$

Its integral homology five-term sequence includes

$$H_2(G_{\rm tilde};\mathbb Z)\longrightarrow H_2(G;\mathbb Z)
\longrightarrow\mathbb Z.$$

The second map is zero since its domain is 2-torsion. Thus the first
map is onto the infinite direct sum in (1). It follows that raw
H_2 is not finitely generated either. Over F_2 the same five-term
sequence has a one-dimensional target after H_2(G;F_2), so raw
H_2 over F_2 is infinite-dimensional as well. This proves all stated
raw finiteness obstructions. A simpler proof of raw non-finite
presentability is that quotienting a finite presentation by the
single relation z=1 would give a finite presentation for G.

For clarity the central extension itself can be identified exactly.
Let chi:G->Z/2 send j to 1 and a,b,c to 0, and let pi:G_tilde->F
be the free quotient. With e:F->Z given by e(a)=e(b)=1,e(c)=12,
define

$$t(g)=\frac{\operatorname{exp}_{B_6}(g)-e(\pi(g))}{15}.$$

This is an integer homomorphism because its values on the four
source generators are (0,0,0,1). It has t(z)=2, and

$$G_{\rm tilde}\cong
\{(h,n)\in G\times\mathbb Z:\chi(h)=n\bmod2\}.\tag{6}$$

The map is g->(g mod z,t(g)). Its kernel is trivial since a
z-power has t=2 times that power; any target pair is obtained by
adjusting one raw lift by a suitable power of z. Formula (6) is a
standard parity pullback. Do not replace t by exp/15: for example
exp(a)=1. This central lift description does NOT explain away the
noncentral marked relations or the earlier capping-sensitive
centralizer intersections. The obstruction already occurs in G.

## 5. What this changes, and what it does not

The closed H=F_3 x C_2 is finitely presentable, but retaining the two
specified cap centers gives a finitely generated, non-FP_2 factor
group. Thus forgetting the markings changes its relation structure
in a provably essential way. Searching for one more finite list of
source-generator relations cannot complete its presentation. The
existing recursive normal form is an appropriate exact replacement.

All H_i(G;Q) vanish for i>=2: rational homology alone misses the
entire obstruction. This concerns homology of the GROUP, not fiber
homology, total-space homology, or new section self-intersections.
It establishes neither a new fibration nor any additional Hurwitz
or ambient-diffeomorphism classification. No novelty claim is made.
The remaining pair-stabilizer question is not settled by (1).

There is nevertheless a useful obstruction to one proposed shortcut.
There is NO minimal simplicial G-tree, without inversions, having a
vertex stabilizer C and finitely generated edge stabilizers. In
particular a cyclic-edge tree of the conjugate centralizers is not
available. Indeed finite generation and minimality give a finite
quotient graph: translate the finite subtree joining a base vertex
to its translates by a finite generating set. In a finite graph of
groups with finitely generated fundamental group and edge groups,
every vertex group is finitely generated. One proof retains the
finitely many vertex coefficients of generating normal forms together
with all incident edge-group generators; the resulting subgraph of
groups surjects onto G, and the normal-form theorem forces equality
on vertex groups. This contradicts C=F_infinity x C_2.

The finite-generation input is standard; see Rita Gitik,
[On local tameness of certain graphs of groups, Lemma10(1)](https://msp.org/agt/2019/19-7/agt-v19-n7-p14-p.pdf),
AGT19(2019), p.3707. Only its finite-generation assertion is used,
not the separate finite-presentation assertion of Lemma10(2).
Local PDF `papers/gitik_2019_local_tameness.pdf`, SHA-256
`5e5f58b84be1cf86748793cefaf2c7f783562df0dc104a0ef1b65350460b8860`.
This does not rule out other tree actions, infinitely generated edge
stabilizers, or a useful incidence COMPLEX with cycles. It neither
proves nor disproves cyclicity of every proper pair intersection.

## 6. Sources and independent controls

Standard homological inputs were checked in Clara Loeh,
[Group Cohomology, SS 2019, version July 30](https://loeh.app.uni-regensburg.de/teaching/grouphom_ss19/lecture_notes.pdf):
Corollary1.5.3 (finite presentations), Corollary1.6.13 (cyclic homology),
Corollary1.6.23 (free groups, arbitrary modules), Theorem1.7.8
(homological Shapiro and its natural map), Theorem3.2.12 and
Remark3.2.14 (extension sequence and naturality), Example4.1.29
(free-product classifying spaces), and Definition4.2.14 (FP_n).
The five-term sequence is the low-degree edge sequence of the same
homological spectral sequence. Local PDF:
`papers/loeh_2019_group_cohomology.pdf`, SHA-256
`d4f2d819bfa85c57277db74bf749d05f03e85833c76e89eab99127f077d2cd76`.

Run `make matsumoto-finiteness` and
`uv run pytest tests/test_matsumoto_finiteness.py`.
The [independent stdlib checker](../scripts/verify_matsumoto_finiteness.py)
reuses the prior direct raw-conjugation audit, not the production
normalizer. It checks426 distinct factor-class indices and636 signed
source transports, including that c^2 fixes the base CLASS but not
the chosen involution. A separate check compares the production
normal form with this independent action computation.

The full induced Schreier subgraphs through radius6 have:

| radius | vertices | positive directed edges | independent two-gons |
|---:|---:|---:|---:|
|0|1|0|0|
|1|6|6|1|
|2|26|30|5|
|3|106|126|21|
|4|426|510|85|
|5|1706|2046|341|
|6|6826|8190|1365|

Each finite tree collapse and disjoint-support cycle basis is checked
exactly, not estimated numerically. Radius is measured in reduced
Q-letters a^+/-1,b^+/-1,c. There is no heuristic, beam or state cap;
Q's proved free-product normal form is the canonical key. These are
finite COVER subgraphs of a known quotient, not exhaustive Hurwitz
neighborhoods or finite models of G. The infinite basis and homology
conclusions require the ordinary argument in Sections2--4.

The fixed audit uses registry matsumoto-finiteness-controls/v1, with
nine ordered operations; it is not an elementary-Hurwitz replay log.
Tests reject altered positions, operations, types, coefficients,
framing and scope claims. The new61 tests and the normal-form124 tests
passed together (185 tests in5.79s). The complete regression passed:
1924 Python tests in1031.08s, all selected non-search deterministic
artifact checks, and the3017-job Lean build, with both broad handles
terminal exit0. No complete Lean formalization
of this homology calculation or its geometric inputs is claimed.
