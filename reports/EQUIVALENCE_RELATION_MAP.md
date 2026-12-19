# Equivalence-relation map for the embedded W-family

This report separates the equivalence relations that occur in the W-block
classification and its fiber-sum interpretation. They do not form one linear
hierarchy: words, fibrations, presentations, individual necks, complete cut
systems, and the set of all prime decompositions are different kinds of
objects.

The evidence labels `formal`, `exact_external`, `bounded_search`, `assumption`,
and `conjecture` have the meanings fixed in
[MATHEMATICAL_SPEC.md](../docs/MATHEMATICAL_SPEC.md).

## 1. The twelve levels

All words below use the fixed marking of \(\Sigma_2^1\). All necks are
unparametrized embedded separating copies of \(\Sigma_2\times S^1\). Unless a
section is explicitly forgotten, fibration automorphisms preserve the
distinguished section.

| no. | relation or object | precise meaning |
|---:|---|---|
| 1 | equality of words | The same ordered factor list in the same marked mapping class group. Equality after changing notation, conjugating the marking, or cyclically rotating the list is not literal equality. |
| 2 | pure-Hurwitz equivalence | Generated only by the fixed forward and inverse elementary Hurwitz moves. There is no simultaneous/global conjugation, boundary permutation, point push, framing conjugation, or cyclic-rotation primitive. |
| 3 | section-preserving fibration isomorphism | An orientation-preserving diffeomorphism of total spaces and one of bases intertwine the fibrations and send the distinguished section to the distinguished section. The map need not be the identity on a chosen reference fiber. |
| 4 | same numerical \((n,s)\)-type | Equality only of the numbers of nonseparating and separating vanishing cycles. It forgets the boundary exponent, ordered monodromy, total-space topology, section, summands, and gluing. |
| 5 | diffeomorphic capped summand total spaces | For a chosen decomposition, the unordered multisets of smooth diffeomorphism types of its capped complement pieces agree. This deliberately does not say that the Lefschetz fibrations on those manifolds are isomorphic. |
| 6 | equivalent fiber-sum presentations | There are isomorphisms of the summand fibrations, an isomorphism of the decomposition tree, and compatible fiber-boundary identifications that induce an isomorphism of the total fibration carrying the complete native neck system to the other. |
| 7 | fibration-automorphism orbit of a neck | Two necks \(Y,Y'\subset X\) lie in one orbit under \(\operatorname{Aut}(X,f,S)\): a self-isomorphism of the sectioned fibration sends \(Y\) to \(Y'\). Forgetting \(S\) gives a potentially larger orbit relation. |
| 8 | ambient \(\operatorname{Diff}(X)\)-orbit of a neck | Some self-diffeomorphism of the underlying smooth \(X\), with no obligation to preserve \(f\) or \(S\), sends one neck to the other. For the present \(X_m\), \(\sigma(X_m)\ne0\), so every self-diffeomorphism is orientation preserving. |
| 9 | ambient isotopy class of a neck | There is an isotopy through embedded unparametrized hypersurfaces in \(X\). By isotopy extension, this is stronger than merely being in one ambient-diffeomorphism orbit. |
| 10 | ambient orbit of a complete cut system | A self-diffeomorphism of \(X\) sends the full unordered union of neck components to the other union; components and complementary pieces may be permuted. It need not preserve the fibration, section, decomposition-tree labels, or gluing markings. |
| 11 | gluing-map equivalence / double cosets | With two summand fibrations and boundary markings fixed, gluing maps are equivalent after pre- and postcomposition by restrictions of allowable automorphisms of the two summands. For a two-vertex decomposition this is a double-coset problem. For an iterated sum, independent edge double cosets are insufficient: automorphisms at one vertex must be compatible across all incident edges. |
| 12 | all prime decompositions of the underlying \(X\) | The universe of all complete cut systems whose capped pieces support nontrivial fiber-sum-indecomposable Lefschetz fibrations, modulo a declared relation such as ambient \(\operatorname{Diff}(X)\). This is not itself an equivalence relation between words and is not restricted to W-block boundaries. |

Baykur's phrase “up to diffeomorphisms of the summands” concerns Level 5.
The current unbounded theorem distinguishes Level-10 ambient orbits. Those are
not the same uniqueness question.

## 2. Monodromy and fibration implications

| implication | status | reason and limitation |
|---|---|---|
| word equality \(\Rightarrow\) pure Hurwitz | **proved** | Use the empty move sequence. |
| pure Hurwitz \(\Rightarrow\) section-preserving fibration isomorphism | **standard theorem, with the fixed pure-section setup** | Elementary transformations are among the equivalence moves in Baykur--Hayano's marked-factorization correspondence. In \(\Gamma_g^1\), the local factors are interior twists, so the extra framing move for a genuine multisection is trivial. |
| section-preserving fibration isomorphism \(\Rightarrow\) pure Hurwitz | **false in general** | The converse correspondence allows simultaneous/global conjugation by a change of fiber marking. With unlabeled sections it can also allow boundary permutation; for non-pure multisections it allows framing conjugation. Pure Hurwitz is therefore a sufficient but not complete invariant of isomorphism. |
| section-preserving fibration isomorphism \(\Leftrightarrow\) generalized marked Hurwitz equivalence | **standard theorem, with Baykur--Hayano's hyperbolicity and marking hypotheses** | “Generalized” means elementary transformations plus the appropriate simultaneous and, where applicable, framing conjugations. It must not be silently replaced by Level 2. |
| pure Hurwitz \(\Rightarrow\) same \((n,s)\) | **proved** | Each move conjugates and permutes factors and therefore preserves separating versus nonseparating curve type. |
| section-preserving fibration isomorphism \(\Rightarrow\) same \((n,s)\) | **standard** | The isomorphism bijects singular fibers and preserves their topological type. |
| same \((n,s)\) \(\Rightarrow\) pure Hurwitz or fibration isomorphism | **false** | Type is only numerical geography. In the closest example, Park's type-\((16,2)\) \(Z(2)\) is simply connected, while the Baykur--Korkmaz \(W_3\) total space has \(\pi_1=\mathbb Z/2\); equal type does not even force homeomorphic total spaces. |
| same \((n,s)\) \(\Rightarrow\) same W boundary exponent \(k\) | **false** | \(W_3^3\) and \(W_2^2W_4^2\) both have \((n,s)=(48,6)\), but their products are \(t_\delta^3\) and \(t_\delta^4\). |
| equal \((k,n,s)\) \(\Rightarrow\) pure Hurwitz | **proved only inside the literal W-generated monoid** | This is the arbitrary-W classification theorem. It is not a classification of arbitrary genus-two factorizations with those invariants or of independently conjugated W-blocks. |

The primary source for the marked correspondence is
[Baykur--Hayano, Theorem 3.1 and its framed corollary](https://arxiv.org/abs/1504.03051v2).
Their theorem classifies fibrations with marked multisections; it does not
classify arbitrary ambient self-diffeomorphism orbits of hypersurfaces.

## 3. Presentations, gluing, and necks

| implication | status | reason and limitation |
|---|---|---|
| pure Hurwitz of the whole word \(\Rightarrow\) equivalent chosen fiber-sum presentations | **false without a relative-support hypothesis** | A Hurwitz sequence may move factors through the chosen block boundary and destroy the selected splitting circle. |
| sidewise pure Hurwitz, with equal side products \(\Rightarrow\) equivalent selected two-sided presentation | **proved here, true with hypotheses** | The Relative Sidewise Hurwitz Lemma replays the two sequences in disjoint factor intervals. Their base half-twists are supported in disjoint critical-value disks, so the induced section-preserving isomorphism is fixed near the separating circle and carries its inverse-image neck. |
| literal word equality plus identical segmentation \(\Rightarrow\) equivalent presentation | **proved** | The summands, gluing markings, and tree are literally the same. Literal word equality without a declared segmentation says nothing about a chosen decomposition. |
| equivalent fiber-sum presentations \(\Rightarrow\) section-preserving fibration isomorphism | **true by definition** | Presentation equivalence includes compatible summand and gluing isomorphisms. |
| equivalent fiber-sum presentations \(\Rightarrow\) same capped summand fibrations and Level-5 total-space profile | **proved** | The compatible isomorphisms permute the capped pieces. |
| equivalent fiber-sum presentations \(\Rightarrow\) same fibration-automorphism orbit of the complete cut system and of corresponding necks | **proved** | Transport both presentations into one fixed fibration; the presentation isomorphism becomes a fibration automorphism carrying the selected structures. |
| same capped summand total-space profile \(\Rightarrow\) equivalent presentation | **false in general; unsupported in this family** | The profile forgets the fibration structures on the summands, fiber markings, gluing maps, and compatibility at multi-valent vertices. |
| equivalent two-summand presentations \(\Leftrightarrow\) same gluing double coset | **true with substantial hypotheses** | One must fix the two summand fibrations, chosen regular fibers, boundary parametrizations, whether the section point is fixed, and which summand automorphisms are allowed. Swapping isomorphic summands may add a \(\mathbb Z/2\)-symmetry. |
| independent edge double-coset equality \(\Rightarrow\) equivalent iterated presentation | **currently unsupported and generally inadequate** | A single automorphism of a summand incident to several necks must realize all boundary changes simultaneously. The correct object is a compatible graph-of-spaces orbit problem, not a product of edge quotients. |

Baykur's definition of fiber sum explicitly includes a fiber-preserving
boundary gluing map and calls the identity-fiber gluing untwisted; see
[Baykur, Section 2](https://arxiv.org/abs/1407.5351v3). The present
\(D_{m,r}\) words give native untwisted, path-shaped presentations, but an
arbitrary ambient image of their necks need not retain those native markings.

## 4. Fibration orbits, ambient orbits, and isotopy

| implication | status | reason and limitation |
|---|---|---|
| fibration-automorphism orbit of a neck \(\Rightarrow\) ambient \(\operatorname{Diff}(X)\)-orbit | **proved by forgetting structure** | Every fibration automorphism is an ambient diffeomorphism. |
| ambient \(\operatorname{Diff}(X)\)-orbit \(\Rightarrow\) fibration-automorphism orbit | **false in general; currently unsupported for the displayed collisions** | An ambient diffeomorphism need not preserve fibers or the section. The cut-and-cap obstruction proves non-equivalence even after forgetting this structure, but equivalence at Level 8 does not reconstruct Level 7. |
| ambient isotopy \(\Rightarrow\) ambient \(\operatorname{Diff}(X)\)-orbit | **standard theorem** | Isotopy extension supplies a diffeomorphism isotopic to the identity carrying the first embedding to the second. |
| ambient \(\operatorname{Diff}(X)\)-orbit \(\Rightarrow\) ambient isotopy | **false in general** | The witnessing diffeomorphism can represent a nontrivial component of \(\operatorname{Diff}(X)\). No isotopy classification is computed here. |
| ambient orbit of a complete cut system \(\Rightarrow\) matching individual-neck ambient orbits after one permutation | **proved** | The one diffeomorphism carrying the whole union permutes its connected neck components. |
| pairwise matchability of individual necks \(\Rightarrow\) ambient orbit of complete systems | **currently unsupported and generally false as a compatibility principle** | The diffeomorphisms matching different components need not be the same diffeomorphism, preserve adjacency, or act compatibly on the complementary pieces. |
| equivalent presentations \(\Rightarrow\) ambient orbit of complete systems | **proved** | Forget the fibration structure of the presentation isomorphism. |
| ambient orbit of complete systems \(\Rightarrow\) equivalent presentations | **currently unsupported** | An ambient map need not respect either fibration, the section, the tree labeling, or the fiberwise gluing maps. |
| different cut-and-cap Euler multisets \(\Rightarrow\) different ambient complete-system orbits | **proved** | A pair diffeomorphism permutes complement components and preserves \(e(P_v)\) and \(b_0(\partial P_v)\). |
| equal unordered capped-side \((e,\sigma)\) data \(\Rightarrow\) same ambient neck orbit | **false without extra structure** | The invariant is necessary only. Sufficiency for the displayed W-necks comes from the separate collision calculation, equal sidewise \((k,n,s)\), and the Relative Sidewise Hurwitz Lemma. |

## 5. Relation to all prime decompositions

The displayed \(\mathcal Y_{m,r}\) are elements of Level 12 because every
\(W_i\) summand is independently known to be fiber-sum indecomposable. The
current theorem proves an injection

\[
\{0,\ldots,m\}\hookrightarrow
\operatorname{Dec}_{\mathrm{prime}}(X_m)/\operatorname{Diff}(X_m),
\]

so the target has at least \(m+1\) elements. It does not prove surjectivity.

In particular:

- classifying literal W-words at Level 2 does not classify Level 12;
- Park's list of possible numerical two-summand types constrains Level 4 but
  does not classify Levels 5, 6, 8, 10, or 12;
- the exact \((m+1)^2-2\) result counts only individual neck occurrences in
  the displayed systems;
- even an exhaustive classification of two-summand numerical profiles for
  \(m=1\) would not classify same-profile fibrations, gluing double cosets, or
  ambient neck orbits.

The still-unproved killer statement is

\[
\operatorname{Dec}_{\mathrm{prime}}(X_m)/\operatorname{Diff}(X_m)
=\{[\mathcal Y_{m,0}],\ldots,[\mathcal Y_{m,m}]\}.
\]

## 6. Compact dependency diagram

```mermaid
flowchart TD
  W["1. literal word equality"] --> H["2. pure Hurwitz"]
  H -->|"standard sufficiency"| F["3. sectioned fibration isomorphism"]
  F -.->|"converse needs generalized Hurwitz"| H
  H --> T["4. same numerical type"]
  F --> T

  SH["sidewise pure Hurwitz\nrelative to a cut"] --> P["6. equivalent presentation"]
  P --> F
  P --> A["7. fibration-automorphism orbit"]
  A --> D["8. ambient Diff orbit"]
  I["9. ambient isotopy"] --> D

  P --> C["10. ambient complete-system orbit"]
  C --> D
  G["11. gluing double coset\nfixed two-summand data"] <-->|"with hypotheses"| P

  C --> U["12. all prime decompositions / Diff"]
  X["displayed W systems"] -->|"injection only"| U
```

Dashed or unlabeled reverse arrows are deliberately absent. Most dangerous is
the nonexistent chain “same type \(\Rightarrow\) same summands
\(\Rightarrow\) same gluing \(\Rightarrow\) same neck.”

## 7. Evidence boundary for the D-family

- `exact_external`: literal W classification, relative sidewise algebra,
  cut-and-cap invariants, collision calculation, and ambient non-equivalence.
- `assumption`: the source-locked geometric W-data and the standard passage
  from marked factorizations to sectioned Lefschetz fibrations.
- `bounded_search`: the finite audits through the declared values of \(m\).
- `conjecture`: novelty and every exhaustiveness statement beyond the displayed
  W-generated systems.

This map is intentionally conservative: failure of an implication means it
cannot be used in the project, not necessarily that no special theorem could
ever restore it under additional hypotheses.
