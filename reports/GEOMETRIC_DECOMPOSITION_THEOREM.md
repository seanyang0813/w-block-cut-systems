# Embedded fiber-sum nonuniqueness in the Baykur--Korkmaz W family

Status: mathematical theorem with deterministic arithmetic verification;
novelty unconfirmed.

This report answers the geometric question left open in
[`FAMILY_THEOREM.md`](FAMILY_THEOREM.md).  The answer is positive for the full
fiber-sum neck systems, and is stronger than section-preserving inequivalence:
the systems are not related by any diffeomorphism of the ambient four-manifold.

The four proof components are isolated for independent checking:

- [relative sidewise Hurwitz lemma](RELATIVE_SIDEWISE_HURWITZ_LEMMA.md);
- [exact individual-neck orbit proof](INDIVIDUAL_NECK_ORBIT_PROOF.md);
- [W-block primeness](W_BLOCK_PRIMENESS.md);
- [cut-and-cap invariant](CUT_AND_CAP_INVARIANT.md).

## 1. Precise decomposition equivalence

Let \((X,f,S)\) be a sectioned genus-\(2\) Lefschetz fibration over \(S^2\).
An **iterated fiber-sum cut system** is a disjoint union

\[
\mathcal Y=\coprod_{e\in E(T)}Y_e\subset X,
\qquad Y_e\cong\Sigma_2\times S^1,
\]

arising as the necks of a fiber-sum expression indexed by a finite tree
\(T\).  Cutting \(X\) along \(\mathcal Y\) gives connected pieces \(P_v\), one
for every vertex \(v\in V(T)\).  If \(d_v\) is the degree of \(v\), then
\(P_v\) has \(d_v\) boundary components.  Capping each boundary component by
\(\Sigma_2\times D^2\) recovers a closed summand \(X_v\) with its genus-\(2\)
Lefschetz fibration.  The section cuts into punctured section spheres and is
reassembled across the same necks.

The following equivalence notions will be used.

1. **Level A — type profile.** The multisets of \((n,s)\)-types of the capped
   summands agree.
2. **Level B — summands.** After a permutation, the capped summand Lefschetz
   fibrations are pairwise isomorphic.
3. **Level C — fibered gluing.** Level B holds and the gluing maps agree modulo
   automorphisms of the summands, equivalently in the appropriate mapping-class
   double cosets.
4. **Level D — sectioned embedded decomposition.** A section-preserving
   fibration automorphism of \((X,f,S)\) carries the full neck system
   \(\mathcal Y\) to the other system.
5. **Level E — ambient smooth pair.** An arbitrary diffeomorphism of \(X\), not
   required to preserve \(f\) or \(S\), carries the full neck system to the
   other system.

Every Level-D equivalence is a Level-E equivalence after forgetting structure.
Thus non-equivalence at Level E is stronger than the requested Level-D result.
This definition concerns the **full neck system**.  It does not silently identify
decompositions after grouping prime pieces.

## 2. Strongest theorem obtained

Recall

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r},
\qquad 0\leq r\leq m.
\]

> **Theorem (unbounded embedded prime-decomposition complexity).**  For every
> \(m\geq1\), there is a fixed sectioned genus-\(2\) Lefschetz fibration
> \((X_m,f_m,S_m)\) and \(m+1\) iterated fiber-sum cut systems
> \(\mathcal Y_{m,0},\ldots,\mathcal Y_{m,m}\) such that:
>
> 1. \(S_m^2=-2m\), \(f_m\) has type \((22m,4m)\), and each cut system has
>    \(2m-1\) necks and \(2m\) indecomposable genus-\(2\) summands;
> 2. \(\mathcal Y_{m,r}\) has capped summands
>    \[
>    W_1^{m-r},\quad W_2^r,\quad W_3^r,\quad W_4^{m-r};
>    \]
> 3. if \(r\neq r'\), no diffeomorphism of \(X_m\) carries
>    \(\mathcal Y_{m,r}\) to \(\mathcal Y_{m,r'}\).

In particular, the systems are pairwise inequivalent at Levels A--E and are
not ambiently isotopic.  If

\[
d_{\mathrm{emb}}(X,f,S)
=\#\{\text{ambient-diffeomorphism orbits of prime fiber-sum cut systems}\},
\]

then

\[
d_{\mathrm{emb}}(X_m,f_m,S_m)\geq m+1,
\qquad
\sup d_{\mathrm{emb}}(X,f,S)=\infty.
\]

This is an unbounded family \(X_m\); it is not a claim that one single fixed
four-manifold has infinitely many decompositions.

There is also an exact refinement for the individual necks. Index the edge
after the first \(j\) blocks of the native word by \((r,j)\), where
\(1\leq j<2m\).

> **Individual-neck orbit theorem.** Among the
> \((m+1)(2m-1)\) individual neck occurrences in all
> \(\mathcal Y_{m,r}\), there are exactly
> \[
> (m+1)^2-2
> \]
> orbits under \(\operatorname{Diff}(X_m)\). Every one system
> \(\mathcal Y_{m,r}\) has \(2m-1\) pairwise inequivalent individual necks.
> The only cross-system coincidences are, for \(1\leq j<m\),
> \[
> \{(r,j):0\leq r\leq m-j\}
> \quad\text{and}\quad
> \{(r,2m-j):0\leq r\leq m-j\};
> \]
> these share the literal prefix \(W_1^j\) or suffix \(W_4^j\), respectively.

## 3. Explicit decompositions and summands

The source-locked summand data are as follows.  For a genus-\(2\) fibration of
type \((n,s)\),

\[
e=n+s-4,
\qquad
\sigma=-\frac{3n+s}{5},
\qquad
c_1^2=2e+3\sigma.
\]

| block | \((n,s)\) | \(e\) | \(\sigma\) | \(c_1^2\) | \(\pi_1\) | known total space | indecomposability |
|---|---:|---:|---:|---:|---|---|---|
| \(W_1\) | \((4,3)\) | 3 | -3 | -3 | \(\mathbb Z^2\) | \((S^2\times T^2)\#3\overline{\mathbb{CP}}^2\), diffeomorphic | Baykur--Korkmaz Proposition 9 |
| \(W_2\) | \((6,2)\) | 4 | -4 | -4 | \(\mathbb Z^2\) | \((S^2\times T^2)\#4\overline{\mathbb{CP}}^2\), diffeomorphic | Baykur--Korkmaz Proposition 9 |
| \(W_3\) | \((16,2)\) | 14 | -10 | -2 | \(\mathbb Z/2\) | Enriques\(\#2\overline{\mathbb{CP}}^2\), homeomorphic | no proper type split satisfies Baykur--Korkmaz Lemma 5 |
| \(W_4\) | \((18,1)\) | 15 | -11 | -3 | 1 | \(\mathbb{CP}^2\#12\overline{\mathbb{CP}}^2\), diffeomorphic | Baykur--Korkmaz Proposition 9 |

Each block factors \(t_\delta\in\Gamma_2^1\), so each carries a distinguished
\((-1)\)-section.  The native factorization concatenation gives a path-shaped,
untwisted fiber sum: relative to the common reference fiber, every gluing map is
the identity in \(\operatorname{Mod}(\Sigma_2)\), and the distinguished point is
matched by the identity one-pointed marking.

Consequently, every \(D_{m,r}\) has

\[
\begin{aligned}
(n,s)&=(22m,4m), & e(X_m)&=26m-4,\\
\sigma(X_m)&=-14m, & c_1^2(X_m)&=10m-8,\\
\pi_1(X_m)&=1, & S_m^2&=-2m.
\end{aligned}
\]

The fundamental group is trivial because the \(r=0\) representative contains
\(W_4\), whose vanishing cycles already normally kill \(\pi_1(\Sigma_2)\), and
all \(D_{m,r}\) are isomorphic fibrations.  Fiber-sum minimality and
\(c_1^2>0\) put these examples at symplectic Kodaira dimension \(2\).

## 4. Distinguishing invariant

Let \(P_v\) be a component of \(X\setminus\mathcal Y\), and let \(d_v\) be its
number of boundary components.  Since

\[
e(\Sigma_2)=-2,
\qquad e(\Sigma_2\times S^1)=0,
\]

capping gives

\[
e(X_v)=e(P_v)+d_v e(\Sigma_2)=e(P_v)-2d_v.
\]

Define the **cut-and-cap Euler multiset**

\[
\mathcal E(\mathcal Y)
=\big\{e(P_v)-2d_v:v\in V(T)\big\}.
\]

If \(H:(X,\mathcal Y)\to(X,\mathcal Y')\) is a diffeomorphism of pairs, then
\(H\) permutes complement components, preserving both \(e(P_v)\) and \(d_v\).
Thus

\[
\mathcal E(\mathcal Y)=\mathcal E(\mathcal Y').
\]

No fibered extension over the caps is assumed; this is why the invariant works
for arbitrary ambient diffeomorphisms, not only fibration automorphisms.

For the \(r\)-decomposition,

\[
\boxed{
\mathcal E(\mathcal Y_{m,r})
=\{3^{m-r},4^r,14^r,15^{m-r}\}
}
\]

as a multiset.  The multiplicity of \(4\), equivalently of \(14\), is exactly
\(r\).  Hence \(\mathcal E(\mathcal Y_{m,r})\neq
\mathcal E(\mathcal Y_{m,r'})\) whenever \(r\neq r'\).

The first case already gives two inequivalent single-neck embeddings:

```mermaid
flowchart TB
  A1["W1  type (4,3), e=3"] ---|"neck Y(1,0)"| A4["W4  type (18,1), e=15"]
  B2["W2  type (6,2), e=4"] ---|"neck Y(1,1)"| B3["W3  type (16,2), e=14"]
  A1 -. "same sectioned fibration via 77-move shuttle" .-> B2
  A4 -. "W4 W1 ~ W2 W3" .-> B3
  EA["cut-and-cap invariant {3,15}"]
  EB["cut-and-cap invariant {4,14}"]
  A1 --> EA
  B2 --> EB
```

For \(m>1\), the same argument distinguishes the full path-shaped systems of
\(2m-1\) necks.

## 5. General proof

Choose \((X_m,f_m,S_m)\) to be the sectioned fibration represented by
\(D_{m,0}=W_1^mW_4^m\).  The arbitrary-W classification theorem supplies, for
each \(r\), a pure-Hurwitz equivalence

\[
D_{m,r}\sim_H D_{m,0}
\]

inside \(\Gamma_2^1\).  By the standard factorization correspondence, this
gives a section-preserving fibration isomorphism from the fibration represented
by \(D_{m,r}\) to \((X_m,f_m,S_m)\).  Transport the native path-shaped neck
system of \(D_{m,r}\) through this isomorphism and call the result
\(\mathcal Y_{m,r}\subset X_m\).

Each capped complement component is one of the four \(W_i\) fibrations.  All
four are indecomposable: this is published for \(W_1,W_2,W_4\), while the
complete integer split check for \((16,2)\) proves it for \(W_3\).  Therefore
\(\mathcal Y_{m,r}\) is a prime fiber-sum decomposition system.

The cut-and-cap formula gives

\[
\mathcal E(\mathcal Y_{m,r})
=\{3^{m-r},4^r,14^r,15^{m-r}\}.
\]

If a diffeomorphism of \(X_m\) carried \(\mathcal Y_{m,r}\) to
\(\mathcal Y_{m,r'}\), invariance of \(\mathcal E\) would force the two
multisets to agree, hence their multiplicities of \(4\) to agree, hence
\(r=r'\).  This proves the theorem.  An ambient isotopy would produce such a
diffeomorphism at its final time, so the systems are also non-isotopic.

The orbit of \(\mathcal Y_{m,r}\) does not depend on which Hurwitz-induced
isomorphism is chosen: two choices differ by an automorphism of the fixed
sectioned fibration.  The same invariant distinguishes the resulting systems.

For the individual-neck refinement, cut only the neck \((r,j)\) and formally
cap its two sides. Record the unordered pair of capped-side invariants

\[
\mathcal C_{m,r,j}
=\big\{(e_L,\sigma_L),(e_R,\sigma_R)\big\}.
\]

Euler characteristic and signature are computed directly from the two
complement pieces; the cap \(\Sigma_2\times D^2\) contributes signature zero.
Since \(\sigma(X_m)=-14m\neq0\), \(X_m\) admits no orientation-reversing
self-diffeomorphism. Hence \(\mathcal C\) is invariant under every ambient
self-diffeomorphism. Moreover,

\[
e=n+s-4,
\qquad -5\sigma=3n+s
\]

is an invertible pair of equations, so \(\mathcal C\) recovers the unordered
pair of capped-side \((n,s)\)-types.

This does **not** recover the side boundary exponent \(k\) in general. For
example,

\[
W_3^3:(k,n,s)=(3,48,6),\qquad
W_2^2W_4^2:(k,n,s)=(4,48,6).
\]

Thus the topological invariant proves only necessity. The sufficiency step
below includes a separate calculation of \(k\) for every actual collision.

A direct four-region calculation in
\(W_1^{m-r}W_2^rW_3^rW_4^{m-r}\) shows that two such pairs agree only for the
displayed common-prefix and common-suffix families (or for the same
occurrence). Explicitly, with \(a=m-r\), the left capped side has type

\[
(n_L,s_L)=
\begin{cases}
(4j,3j), & 1\leq j\leq a,\\
(6j-2m+2r,\;2j+m-r), & a<j\leq m,\\
(16j-12m+2r,\;2j+m-r), & m<j\leq m+r,\\
(22m-18q,\;4m-q),\ q=2m-j, & m+r<j<2m.
\end{cases}
\]

Equality either of these pairs or of one pair with the total complement
recovers \(r\) outside the first and last regions. In the first region only
\(j\) remains, giving the common \(W_1^j\) prefixes; in the last, the
complement is \((18q,q)\), giving the common \(W_4^q\) suffixes.

Conversely, at every listed coincidence one side is literally
the same \(W_1^j\) or \(W_4^j\), and the complementary sides have equal
\((k,n,s)\). Apply the arbitrary-W pure-Hurwitz classification separately on
the two sides. For a common-prefix collision the complementary triple is

\[
(k,n,s)=(2m-j,22m-4j,4m-3j),
\]

and for a common-suffix collision it is

\[
(k,n,s)=(2m-j,22m-18j,4m-j).
\]

The sidewise move sequences are supported in the two factor intervals. On the
base, realize them by half-twists supported in disjoint critical-value disks
separated by the chosen circle. The induced section-preserving fibration
isomorphism is then fixed near that circle and carries its inverse-image neck
to the corresponding neck. No move crosses the cut and no global conjugation
is used. This is the Relative Sidewise Hurwitz Lemma proved in
[`CURRENT_THEOREM_HOSTILE_AUDIT.md`](CURRENT_THEOREM_HOSTILE_AUDIT.md).

There are \((m+1)(2m-1)\) occurrences. Replacing each common-prefix or
common-suffix family by one orbit removes

\[
2\sum_{j=1}^{m-1}(m-j)=m(m-1)
\]

duplicates, leaving \((m+1)^2-2\) orbits. This proves both necessity and
sufficiency; it is not merely a bounded orbit search.

## 6. Small-\(m\) exhaustive verification

Every proposed value of \(r\) and every unordered pair were checked for
\(m=2,3,4\): 12 profiles and 19 pairs in total.

| \(m\) | \(r\) | block counts \((a_1,a_2,a_3,a_4)\) | \(\mathcal E(\mathcal Y_{m,r})\) |
|---:|---:|---:|---|
| 2 | 0 | (2,0,0,2) | 3,3,15,15 |
| 2 | 1 | (1,1,1,1) | 3,4,14,15 |
| 2 | 2 | (0,2,2,0) | 4,4,14,14 |
| 3 | 0 | (3,0,0,3) | 3,3,3,15,15,15 |
| 3 | 1 | (2,1,1,2) | 3,3,4,14,15,15 |
| 3 | 2 | (1,2,2,1) | 3,4,4,14,14,15 |
| 3 | 3 | (0,3,3,0) | 4,4,4,14,14,14 |
| 4 | 0 | (4,0,0,4) | 3,3,3,3,15,15,15,15 |
| 4 | 1 | (3,1,1,3) | 3,3,3,4,14,15,15,15 |
| 4 | 2 | (2,2,2,2) | 3,3,4,4,14,14,15,15 |
| 4 | 3 | (1,3,3,1) | 3,4,4,4,14,14,14,15 |
| 4 | 4 | (0,4,4,0) | 4,4,4,4,14,14,14,14 |

This finite enumeration is labeled `bounded_search`; it is a falsification
check, not the general proof.  An independent checker reconstructs every row
and all 19 pair comparisons directly from the formula and rejects altered
profiles, missing pairs, duplicate pairs, and malformed parameters.

The adjacent individual-neck formulas were additionally enumerated through
\(m=6\). That audit checks every occurrence, every invariant collision, the
closed formula \((m+1)^2-2\), and tamper rejection. The general result is the
symbolic cut-and-cap and sidewise-Hurwitz proof above.

Artifacts:

- [geometric theorem audit](../search/geometric_decomposition_audit.json)
- [independent arithmetic check](../search/geometric_decomposition_independent_check.json)
- [literature audit](../search/geometric_decomposition_literature_audit.json)
- [individual-neck orbit audit](../search/individual_neck_orbit_audit.json)

Regenerate or byte-check them with

```bash
uv run python scripts/generate_geometric_decompositions.py
uv run python scripts/generate_geometric_decompositions.py --check
```

## 7. Relationship to the W-classification theorem

The algebraic classification and the embedded theorem play different roles.

1. The relation \(W_4W_1\sim_HW_2W_3\) and its normal-form theorem put all
   \(D_{m,r}\) in one section-preserving fibration isomorphism class.
2. The block boundaries in each literal \(D_{m,r}\) provide its native prime
   cut system.
3. Transport through the fibration isomorphisms places all systems inside one
   fixed \(X_m\).
4. The cut-and-cap Euler multiset proves that those transported systems are in
   distinct ambient-diffeomorphism orbits.

Thus the new conclusion does not come from failure of a bounded Hurwitz or
automorphism search.  The computer is used only to audit formulas; the
inequivalence is proved by a conventional topological invariant.

The full automorphism group of the factorization is not needed.  The result is
stronger: even the full diffeomorphism group of \(X_m\) cannot join two of the
orbits.  Similarly, no gluing double-coset calculation is needed.  In native
coordinates all gluing maps are already the identity, and the closed pieces
distinguish the systems before gluing data enters.

## 8. Comparison with existing decomposition theory

[Baykur](https://arxiv.org/abs/1407.5351v3) defines fiber-sum
indecomposability and proves uniqueness results up to diffeomorphism of
summands.  His introduction also notes that unique prime decomposition fails
for genus at least two through stable-equivalence constructions.  Thus
nonuniqueness of Lefschetz-fibration decompositions is not new in general.

[Park](https://arxiv.org/abs/1507.04041v2) studies genus-\(2\) decomposition by
enumerating possible summand types.  Particularly relevant is Proposition 29:
for a type-\((22,4)\) fibration it lists the two possible patterns

\[
(4,3)+(18,1),
\qquad
(6,2)+(16,2).
\]

These are exactly the patterns realized simultaneously by
\(W_4W_1\sim_HW_2W_3\).  Park's statement constrains possible decompositions;
it does not provide this Hurwitz equivalence or the unbounded iterated family.
It is therefore essential prior art and also evidence that the observed pair is
geometrically natural rather than accidental.

The match is only at the level of types.  Park's \(Z(2)\) is homeomorphic to
the simply connected manifold
\(\mathbb{CP}^2\#11\overline{\mathbb{CP}}^2\), whereas the Baykur--Korkmaz
\(W_3\) summand has \(\pi_1=\mathbb Z/2\) and is homeomorphic to an Enriques
surface blown up twice.  Thus \(Z(2)\) and \(W_3\) are not even homeomorphic.
Park's \(Z(1)\) and \(W_4\) both have type \((18,1)\) and total space
\(\mathbb{CP}^2\#12\overline{\mathbb{CP}}^2\); whether their Lefschetz
fibrations are isomorphic remains an exact monodromy question.  A check of the
version-2 TeX source locks Park's printed \(Z(1)\), \(Z(2)\), and lantern
substitution words, but the curves
\(k,h,\bar k,\bar h,x,\delta\) are defined only in three EPS figures.  Under
the repository geometry rules, an exact Park--Baykur--Korkmaz comparison is
therefore blocked until those six curves are independently encoded and the
three lantern relations are checked.  Matching types and drawings are not a
substitute for that gate.

[Auroux](https://arxiv.org/abs/math/0412120v2) and
[Endo--Hasegawa--Kamada--Tanaka](https://arxiv.org/abs/1403.7946v4) provide the
stable-classification background that can generate nonunique stabilized
descriptions.  [Baykur--Hayano](https://arxiv.org/abs/1504.03051v2) supplies
the equivalence between marked monodromy factorizations and fibrations with
sections used here.  The four source words, their fundamental groups, total
spaces, and published indecomposability results come from
[Baykur--Korkmaz](https://arxiv.org/abs/1510.00089v2).

## 9. Novelty assessment

### Verified mathematics

- all \(D_{m,r}\) represent one fixed sectioned fibration for each \(m\);
- every native decomposition has \(2m\) indecomposable summands;
- the cut-and-cap Euler multiset is invariant under arbitrary diffeomorphisms
  of the ambient pair;
- its value recovers \(r\), proving \(m+1\) distinct embedded decomposition
  orbits and unbounded \(d_{\mathrm{emb}}\).
- the individual neck occurrences have exactly \((m+1)^2-2\) ambient
  diffeomorphism orbits, with the complete common-prefix/suffix collision list.

### Literature-confirmed prior art

- fiber-sum/monodromy concatenation and section correspondence;
- general failure of unique decomposition in higher genus;
- uniqueness questions phrased up to diffeomorphism of summands;
- the two type patterns above already appearing as possibilities in Park's
  analysis.

### Novelty unconfirmed

The dated search did not locate a prior source that simultaneously states:

1. the actual equivalence \(W_4W_1\sim_HW_2W_3\);
2. the unbounded \(D_{m,r}\) realization inside one genus-\(2\) fibration;
3. the ambient cut-system obstruction; or
4. the lower bound \(d_{\mathrm{emb}}(X_m,f_m,S_m)\geq m+1\); or
5. the individual-neck orbit formula \((m+1)^2-2\) and its complete collision
   classification.

These remain `conjecture` as novelty assertions.  A negative search is not a
novelty proof; Baykur, Korkmaz, and Park should be asked before publication.

The family does **not** answer Baykur's Problem 9 about multiple decompositions
at symplectic Kodaira dimension \(1\): here \(c_1^2=10m-8>0\) and
\(\kappa=2\).

## 10. Unresolved stronger versions

The following stronger claims are not made.

1. The gluing-map double cosets are classified beyond the orbit statements
   proved here.
2. The full automorphism group of \((X_m,f_m,S_m)\) is computed.
3. The displayed \(m+1\) systems exhaust all prime decompositions of \(X_m\).
4. One fixed \(X\) admits infinitely many prime cut systems.

The adjacent arithmetic audit proves that a genus-\(2\),
Kodaira-dimension-one example cannot be distinguished by two different
summand-type profiles: \(c_1^2=0\) forces \(n+7s=40\) and leaves only the
summand types \((6,2)\) and \((20,0)\), with a unique profile for each total
type. The highest-value next problem is therefore the same-profile
\(\kappa=1\) gluing/embedded-neck question. The naive \(W_2W_5^\phi\)
family is screened out, conditionally on the standard \(W_5\) chain-generator
identification, because Auroux's central-factor lemma removes every \(W_5\)
conjugation relative to the cut. The smallest surviving test is the
type-\((12,4)\) Matsumoto self-sum \(W_2(W_2)^\phi\), beginning with its
factorization stabilizer and gluing double cosets. The secondary \(m=1\)
exhaustiveness problem, including Park's \((22,4)\) bridge, remains behind an
independent encoding of six figure-only curves. See
[`ADJACENT_RESEARCH_BEAMS.md`](ADJACENT_RESEARCH_BEAMS.md).
