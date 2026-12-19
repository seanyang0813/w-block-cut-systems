# Literature map for embedded fiber-sum decompositions

Search date: 2026-08-22. This is a focused source audit around the geometric
gap in the W-family theorem. It is not a claim that every paper using the words
“fiber sum” or “prime decomposition” has been found. Negative search results
are novelty evidence only, never novelty proof.

## 1. Reproducible source ledger

The cited arXiv pages and exact e-print archives below were read. Textual
source was used in preference to figures.

| source | version used | e-print SHA-256 |
|---|---|---|
| [Baykur, *Minimality and fiber sum decompositions of Lefschetz fibrations*](https://arxiv.org/abs/1407.5351v3) | 1407.5351v3 | `cfb586a58573ba7cbbdb211899f6eeae239d2d02123f7ad720a5841f022fc447` |
| [Baykur--Korkmaz, *Small Lefschetz fibrations and exotic 4-manifolds*](https://arxiv.org/abs/1510.00089v2) | 1510.00089v2 | `676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39` |
| [Park, *Unique fiber sum decomposability of genus 2 Lefschetz fibrations*](https://arxiv.org/abs/1507.04041v2) | 1507.04041v2 | `d1bced130e9ce528b456738ca363a3ea17dc0b8316f9f6443d00dabf484519b1` |
| [Baykur--Hayano, *Hurwitz equivalence for Lefschetz fibrations and their multisections*](https://arxiv.org/abs/1504.03051v2) | 1504.03051v2 | `a1a2ced41a479e943bff6c027ca449ed76d56b13abfe1ea432b70aebb5022abf` |
| [Auroux, *Fiber sums of genus 2 Lefschetz fibrations*](https://arxiv.org/abs/math/0204285v1) | math/0204285v1 | `51f4da6c4debe07d8d84a3de18e5b84258065656d18f6e8d7875dcab439056c4` |
| [Akhmedov--Monden, *Genus two Lefschetz fibrations with \(b_2^+=1\) and \(c_1^2=1,2\)*](https://arxiv.org/abs/1509.01853v3) | 1509.01853v3 | `ac1953efd41884b2aaabc2b91a0364f5105cf36554845fe1658999a07507b447` |
| [Lee--Serván, *Lefschetz fibrations with infinitely many sections*](https://arxiv.org/abs/2409.15265) | current e-print retrieved 2026-08-22 | `2fa950b2535455c524f7d759e4b6e7e181fd8407fe7f057df5ea2bce069676ba` |
| [Auroux, *A stable classification of Lefschetz fibrations*](https://arxiv.org/abs/math/0412120v2) | math/0412120v2 | `689b88de73b76a1f0cf737a6c5da951d589a6fd03023dd6480399c0f5ba5a561` |
| [Endo--Hasegawa--Kamada--Tanaka, *Charts, signatures, and stabilizations of Lefschetz fibrations*](https://arxiv.org/abs/1403.7946v4) | 1403.7946v4 | `94fd187669594e9cad05c1c9601c7fc6580feb850cc8ba3e741306a3d5b1765d` |
| [Endo--Kamada, *Chart description for hyperelliptic Lefschetz fibrations and their stabilization*](https://arxiv.org/abs/1306.2707) | current e-print retrieved 2026-08-22 | `0439c037c3cf3813975dd604c9f54bed0b46b72ec4d71aec81f2981db2c7bc35` |
| [Baykur--Sunukjian, *Exotic knottings and symmetries of surfaces in 4-manifolds*](https://arxiv.org/abs/2607.27751) | current e-print retrieved 2026-08-22 | `1371689a1e678e34ccfa228993bbbaee619dea8485c68f585f35fdf9e5e1a0e2` |

The Baykur--Korkmaz PDF used for visual cross-reference has SHA-256
`63297b4a2d54a3ae8605e4486d2d6719b7faca48b020541f7367f5641a3beb3b`.

## 2. Baykur: what “unique decomposition” means

Baykur defines

\[
(X_1,f_1)\#_{F,\Phi}(X_2,f_2)
\]

by deleting regular-fiber neighborhoods and gluing their boundaries with a
fiber-preserving orientation-reversing diffeomorphism \(\Phi\). The gluing is
called untwisted when its action on the fiber is the identity. A fibration is
indecomposable when it cannot be expressed as a fiber sum of two nontrivial
fibrations.

The paper's uniqueness relation is deliberately coarse: it asks whether the
smooth 4-manifold diffeomorphism types of the indecomposable summands are
uniquely determined. It does not require:

- isomorphism of the Lefschetz fibrations on those summands;
- equivalence of their gluing maps;
- a diffeomorphism of the total fibration carrying one splitting circle to
  another;
- ambient isotopy or ambient-diffeomorphism equivalence of the necks.

The main theorem gives, for many genera and a fixed number \(m\), examples
whose \(m\) summand total spaces are determined up to diffeomorphism. Baykur
explicitly warns that for \(g>1\) those examples might also decompose into a
different number of indecomposable summands. Thus even the paper's positive
“unique” theorem is not the Level-12 exhaustiveness statement sought here.

### Minimality and Kodaira dimension

The paper revisits the theorem that a fiber sum of two nontrivial relatively
minimal Lefschetz fibrations is minimal. Its corollaries constrain the
symplectic Kodaira dimension of a decomposable total space. The uniqueness
proofs use symplectic geography and gauge-theoretic restrictions to force
summand total spaces; they do not classify mapping-class factorizations.

### Nonuniqueness and stabilization

The introduction says unique prime decomposition fails for \(g\ge2\), and
points to stable equivalence under sums with universal fibrations as a source
of many examples. This establishes that nonunique fiber-sum decomposition is a
known phenomenon. It does not, on its own, give:

- arbitrarily many *prime* profiles in one fibration;
- pairwise inequivalent embedded neck systems under ambient \(\mathrm{Diff}(X)\);
- an exact orbit count;
- unboundedness for an explicit genus-two family.

### Problem 9

The question near the end asks whether a relatively minimal Lefschetz
fibration of symplectic Kodaira dimension one can decompose in more than one
way **up to diffeomorphisms of the summands**. This is Level 5 of the
[equivalence map](EQUIVALENCE_RELATION_MAP.md), not an embedded-neck or gluing
question. The present \(X_m\) have \(\kappa=2\), so they do not answer it.

No classification of embedded gluing hypersurfaces was found in this paper.

## 3. Baykur--Korkmaz: origin and use of the W-blocks

The purpose of the paper is to reverse-engineer small positive factorizations,
use them to construct small genus-two fibrations, and then build exotic
4-manifolds from conjugated products and Luttinger surgeries. The four relevant
source words are literal factorizations of \(t_\delta\in\Gamma_2^1\):

\[
\begin{aligned}
W_1&=e x_1x_2x_3dcx_4,\\
W_2&=(B_0B_1B_2c)^2,\\
W_3&=e x_1x_2x_3d(c_1c_2)^6x_4,\\
W_4&=B_0B_1B_2cB_0B_1B_2(c_1c_2)^6.
\end{aligned}
\]

Their construction makes the substitution structure transparent:

- \(W_3\) is obtained from \(W_1\) by replacing the separating twist
  \(t_c\) with the two-chain block \((t_{c_1}t_{c_2})^6\);
- \(W_4\) is obtained from \(W_2\) by making the same replacement in one
  of its two occurrences of \(t_c\).

Consequently, the relation \(W_4W_1\sim_HW_2W_3\) is latent in the way the
words were constructed: it transports the same chain substitution from one
factor to the other. The paper actually publishes

\[
\widehat W_6=W_4W_1,
\]

but does not state its Hurwitz equivalence to \(W_2W_3\), an arbitrary-product
classification, or the monoid presentation. Exact-string and conceptual
searches in the source found no such claim. This is evidence against an
explicit prior statement, not evidence that experts would regard it as
non-obvious.

### Indecomposability and summand data

Baykur--Korkmaz prove that every fibration of type \((4,3),(6,2),(18,1)\), or
\((20,0)\) has the stated ruled or rational total space and is indecomposable.
This directly covers \(W_1,W_2,W_4\) and \(W_5\). For \(W_3\) of type
\((16,2)\), indecomposability is not bundled into that proposition; the
repository derives it from the paper's necessary genus-two type constraints.
The short proof is given in
[W_BLOCK_PRIMENESS.md](W_BLOCK_PRIMENESS.md); the finite enumeration is only a
cross-check.

The source gives

| block | type | \(\pi_1\) | total space status |
|---|---:|---|---|
| \(W_1\) | \((4,3)\) | \(\mathbb Z^2\) | \((S^2\times T^2)\#3\overline{\mathbb{CP}}^2\), diffeomorphic |
| \(W_2\) | \((6,2)\) | \(\mathbb Z^2\) | \((S^2\times T^2)\#4\overline{\mathbb{CP}}^2\), diffeomorphic |
| \(W_3\) | \((16,2)\) | \(\mathbb Z/2\) | Enriques\(\#2\overline{\mathbb{CP}}^2\), homeomorphic |
| \(W_4\) | \((18,1)\) | \(1\) | \(\mathbb{CP}^2\#12\overline{\mathbb{CP}}^2\), diffeomorphic |

### Other uses in the paper

- \(W_1,W_2\) appear in conjugated two-block products
  \(W_i^\phi W_j\).
- \(W_1,\ldots,W_5\) appear in longer \(\widehat W_i\) used to create
  simply connected minimal examples.
- \(W_3\) appears in \(\widehat W_5=W_1^\phi W_3\).
- \(W_4W_1\) appears as \(\widehat W_6\).
- Most applications introduce independently conjugated blocks. The literal
  W-monoid theorem does not automatically classify those constructions.

The family theorem could therefore have been recognized from the paper's
substitution method, but it was not one of the paper's stated aims.

## 4. Park: what Proposition 29 does and does not prove

Park constructs fibrations \(X(n)\) by lantern substitutions. The explicit
decomposition theorem proves

\[
X(4)\cong \text{Matsumoto}\ \#_F\ Z(2),
\]

an untwisted sum of types \((6,2)+(16,2)\).

The later proposition on type \((22,4)\) enumerates two surviving numerical
patterns for a hypothetical two-summand decomposition:

\[
(4,3)+(18,1),\qquad (6,2)+(16,2).
\]

Its proof distributes the four separating cycles and uses congruence,
geography, and known total-space restrictions to exclude other pairs. It does
not construct both splittings of the same \(X(4)\). Only the
Matsumoto-plus-\(Z(2)\) splitting is established by the preceding monodromy
construction. The alternative is a possible profile.

“Determined up to diffeomorphism” in that proposition concerns the total spaces
of the summands, with \(Z(2)\) only determined up to homeomorphism. It does not
classify:

- the summand Lefschetz fibrations up to isomorphism;
- gluing maps;
- embedded necks;
- all positive-factorization splits.

The type match does not identify Park's and Baykur--Korkmaz's blocks:

- Park's \(Z(2)\) is simply connected and homeomorphic to
  \(\mathbb{CP}^2\#11\overline{\mathbb{CP}}^2\);
- \(W_3\) has \(\pi_1=\mathbb Z/2\) and is homeomorphic to an Enriques
  surface blown up twice.

Thus \(Z(2)\not\cong W_3\), even topologically. Park's \(Z(1)\) and \(W_4\)
have matching type and total-space diffeomorphism type, but that does not prove
their fibrations are isomorphic.

The source text locks Park's printed words, but six curves used in the lantern
substitutions—\(k,h,\bar k,\bar h,x,\delta\)—are defined only in EPS figures.
An exact Park/Baykur--Korkmaz monodromy comparison is therefore blocked by the
repository's geometry gate until those curves and lantern relations receive an
independent combinatorial encoding.

## 5. Baykur--Hayano: exactly what monodromy equivalence gives

Baykur--Hayano define an isomorphism of triples \((X,f,S)\) using
orientation-preserving diffeomorphisms of total spaces and bases that
intertwine the fibrations and send the multisection to the multisection. Under
the condition \(2-2g-n<0\), their main theorem gives an if-and-only-if
correspondence with generalized Hurwitz equivalence.

For framed lifts, generalized equivalence consists of:

1. elementary Hurwitz transformations;
2. simultaneous/global conjugation;
3. a boundary-twist framing conjugation for non-pure multisection factors.

For a pure multisection—a disjoint union of sections—the third move is
unnecessary because interior Dehn twists commute with boundary twists. Hence a
pure-Hurwitz equivalence in \(\Gamma_2^1\) is sufficient for the
section-preserving fibration isomorphisms used in the W-family.

The converse does not reduce to pure Hurwitz: a change of reference-fiber
marking produces simultaneous conjugation. The theorem also says nothing
directly about an arbitrary ambient self-diffeomorphism of \(X\) that forgets
\(f\) and \(S\).

No separately stated theorem fixing a prescribed splitting circle was found.
The Relative Sidewise Hurwitz Lemma in the hostile audit is instead obtained by
retaining supports in their standard construction: half-twists for the two
sidewise sequences live in disjoint critical-value disks and are the identity
near the separating circle. This is a local consequence of the construction,
not a stronger result attributed to Baykur--Hayano. The complete support and
section-framing argument is isolated in
[RELATIVE_SIDEWISE_HURWITZ_LEMMA.md](RELATIVE_SIDEWISE_HURWITZ_LEMMA.md).

### Auroux's fully invariant blocks and the W5 screen

Auroux's Lemma 6 says that if a factorization of a central element can be
Hurwitz-moved to begin with a Dehn twist \(\tau\), then simultaneous
conjugation by \(\tau\) does not change its Hurwitz class. Lemma 7 applies
this one generator at a time to blocks containing a generating set. This is
the precise standard mechanism behind the following conditional screen:

> Once the Baykur--Korkmaz type-\((20,0)\) word \(W_5\) is source-locked as
> containing the standard five Humphries chain twists in
> \(\Gamma_2^1\), then \(W_5^\phi\sim_HW_5\) for every \(\phi\).

The algebraic implication is exact; the chain-to-Humphries identification is
kept at `assumption` level until independently encoded under the repository's
geometry rules. Subject to that gate, the mixed family
\(W_2W_5^\phi\) is relatively Hurwitz equivalent to \(W_2W_5\) by moves
on the \(W_5\) side. It therefore cannot furnish different native necks, and
the \(W_5\)-side image makes the ordinary gluing double-coset set a singleton.

### Twisted Matsumoto sums are nevertheless gluing-sensitive

Akhmedov--Monden write a Matsumoto self-sum as
\(X(2,f)\), with monodromy \(W_2(W_2)^f\), and use explicit gluing maps in
constructions whose fundamental groups change. They also explain changes of
gluing in terms of rim-torus Luttinger surgery. This confirms that the
Matsumoto side is the nontrivial one to investigate; it does not prove that
two gluing classes yield the same total fibration, nor that a fixed total
fibration contains inequivalent same-profile necks.

No source located in this audit computes the full factorization-automorphism
image for Matsumoto's \(W_2\), its mapping-class double cosets, or ambient
orbits of the resulting splitting hypersurfaces. Thus the homogeneous
type-\((12,4)\) Matsumoto self-sum is the smallest surviving same-profile
test case.

## 6. Lee--Serván: a useful orbit framework

Lee and Serván fix one Lefschetz fibration \(\pi:M\to S^2\) and compare
sections under its smooth automorphism group. Two sections are isomorphic when
orientation-preserving total/base diffeomorphisms intertwine \(\pi\) and carry
one section to the other. They exhibit both:

- many homologically distinct sections lying in one automorphism orbit; and
- infinitely many pairwise non-isomorphic sections, distinguished through
  nonconjugate marked monodromy subgroups.

This supplies the right conceptual language for necks:

\[
\operatorname{Aut}(X,f,S)\curvearrowright
\{\text{embedded fiber-sum necks or cut systems}\}.
\]

One should then compare this orbit relation with the larger action of
\(\operatorname{Diff}(X)\). Stabilizers, monodromy subgroup conjugacy, and the
distinction between automorphisms covering the identity and arbitrary base
automorphisms are potentially useful.

Their objects are sections, not 3-dimensional splitting hypersurfaces, and
their equivalence remains fibration preserving. Their results do not imply the
ambient W-family theorem or classify gluing maps.

## 7. Recent Baykur work on embedded structures and symmetries

Baykur and Sunukjian study smooth surfaces \(F\subset X\) through the subgroup
of \(\operatorname{Mod}(F)\) extendable by ambient diffeomorphisms of the pair
\((X,F)\). Ambient maps preserve orientation but need not be isotopic to the
identity. Relative Seiberg--Witten invariants and rim-Newton profiles
distinguish pairs and constrain their smooth symmetry stabilizers.

This validates three pieces of language useful here:

1. an embedded structure should be studied as a pair \((X,Y)\), not only by
   the abstract diffeomorphism type of \(Y\);
2. its orbit and its stabilizer are different invariants;
3. ambient equivalence and ambient isotopy must not be conflated.

Their machinery does not transfer formally. Their embedded object is a
codimension-two symplectic surface and the relative invariant uses rim tori;
the W-family neck is a codimension-one copy of \(\Sigma_2\times S^1\). The
current Euler/signature complement invariant is elementary and detects
different capped profiles, not subtle same-profile knotting.

## 8. Stabilization and the true prior-art boundary

Auroux proves that two suitable sectioned Lefschetz fibrations with matching
Euler characteristic, signature, reducible-fiber counts, and section square
become isomorphic after sufficiently many sums with a universal fibration.
His Lemma on factorizations of central elements also contains the standard
central-factor exchange underlying W-block permutation. Neither ingredient is
new here.

Endo--Hasegawa--Kamada--Tanaka give chart-based stabilization theorems. Their
Proposition on “possibly different” fiber sums of fixed inputs says that after
one further sum with a universal fibration, the resulting fibrations are
isomorphic. They explicitly note many nonisomorphic examples that coalesce
after stabilization.

These results establish a broad stable-nonuniqueness mechanism. They do not by
themselves prove an unbounded number of prime decompositions in one fibration
or in an explicit sequence. To obtain such a statement one still needs, for
arbitrarily large counts:

- genuinely different prime inputs or profiles;
- a common stabilization that identifies their total fibrations;
- proof that all displayed pieces remain indecomposable;
- and, for the present stronger result, an invariant of the transported
  embedded cut systems under ambient \(\operatorname{Diff}(X)\).

Thus “nonunique after stabilization is known” does not subsume the exact
W-family theorem, but it substantially lowers the novelty of the broad slogan
that Lefschetz fibrations can have multiple decompositions.

## 9. Citation chain and division of labor

```mermaid
flowchart LR
  S["Stipsicz / Smith\nsmall and (-1)-section indecomposability"] --> B["Baykur\nminimality and summand-profile uniqueness"]
  U["Usher\nsymplectic-sum minimality and Kodaira dimension"] --> B
  A["Auroux\nstable classification and central exchanges"] --> B
  A --> E["Endo et al.\nchart stabilization and sum coalescence"]
  BK["Baykur--Korkmaz\nsmall genus-2 W blocks"] --> P["Park\nnumerical genus-2 decomposition profiles"]
  BK --> W["current W-family theorem"]
  P --> W
  BH["Baykur--Hayano\nmarked factorization correspondence"] --> W
  AM["Akhmedov--Monden\ntwisted Matsumoto sums"] -.-> N
  LS["Lee--Servan\nautomorphism orbits of sections"] -.-> N["neck-orbit framework"]
  BS["Baykur--Sunukjian\nambient pair symmetries"] -.-> N
  W --> N
```

## 10. What the search did and did not locate

Targeted searches included exact W-word comparisons, substitution transport,
prime-decomposition uniqueness, stable equivalence, relative monodromy,
gluing hypersurfaces, automorphism actions, and embedded-pair orbits. The
closest sources above were then read at source level and their cited stable and
genus-two papers followed.

No checked source states all—or any obvious equivalent reformulation—of:

1. the literal relation \(W_4W_1\sim_HW_2W_3\);
2. the arbitrary literal-W classification by \((k,n,s)\);
3. the \(D_{m,r}\) unbounded family;
4. ambient \(\operatorname{Diff}(X_m)\)-inequivalence of the complete W cut
   systems;
5. the exact \((m+1)^2-2\) orbit formula for the displayed individual necks.

This is `conjecture`-level novelty evidence only. The local transport identity
and central block exchange are standard, and the W application is sufficiently
close to the original construction that it may be unpublished folklore or a
straightforward overlooked corollary.

## 11. Geometric gap identified by the literature

The literature provides strong tools at three ends:

- numerical and smooth summand restrictions;
- monodromy classification of the total marked fibration;
- ambient-pair and automorphism-orbit language for other embedded structures.

The missing middle is a theory relating a positive-factorization split to the
ambient orbit of its codimension-one neck. In the two-summand case, a likely
algebraic model fixes the summand fibrations and studies the gluing mapping
class modulo the images of their fiber-preserving automorphism groups. In an
iterated sum, this becomes a compatible graph-of-spaces orbit problem.

For different-profile W decompositions the capped Euler multiset bypasses that
difficulty. For same-profile problems—especially \(\kappa=1\)—one should
expect to need precisely the missing automorphism, gluing, complement-group,
or stabilizer information.
