# Stabilization and decomposition literature: exact theorem map

Status: primary-source reconstruction completed for the sources that bear
directly on the stated genus-two theorem. Levels A--D mean:

- **A:** different factorization block expressions;
- **B:** different fiber-sum presentations of one Lefschetz fibration;
- **C:** different multisets or numbers of indecomposable summands;
- **D:** different embedded complete splitting systems modulo arbitrary
  \(\operatorname{Diff}^+(X)\).

The papers usually stop at A--C. A Level-D conclusion below is labeled
"immediate corollary" when it follows by adding an elementary embedded
invariant to an exact published relation; it is not attributed as a theorem
stated by the authors.

## 1. Source ledger

The archived sources read for this audit are:

| source | archived file | SHA-256 |
|---|---|---|
| Auroux, *Fiber sums of genus 2 Lefschetz fibrations* | `tmp/stabilization_sources/auroux_2003.eprint` | `51f4da6c4debe07d8d84a3de18e5b84258065656d18f6e8d7875dcab439056c4` |
| Auroux, *A stable classification of Lefschetz fibrations* | `tmp/stabilization_sources/auroux_2005.eprint` | `689b88de73b76a1f0cf737a6c5da951d589a6fd03023dd6480399c0f5ba5a561` |
| Endo--Hasegawa--Kamada--Tanaka, *Charts, signatures, and stabilizations of Lefschetz fibrations* | `tmp/stabilization_sources/ehkt_2015.eprint` | `94fd187669594e9cad05c1c9601c7fc6580feb850cc8ba3e741306a3d5b1765d` |
| Endo--Kamada, *Chart description for hyperelliptic Lefschetz fibrations and their stabilization* | `tmp/stabilization_sources/endo_kamada_2014.eprint` | `0439c037c3cf3813975dd604c9f54bed0b46b72ec4d71aec81f2981db2c7bc35` |
| Baykur, *Minimality and fiber sum decompositions of Lefschetz fibrations* | `tmp/stabilization_sources/baykur_2016.eprint` | `cfb586a58573ba7cbbdb211899f6eeae239d2d02123f7ad720a5841f022fc447` |
| Baykur--Korkmaz, *Small Lefschetz fibrations and exotic 4-manifolds* | `tmp/stabilization_sources/baykur_korkmaz_2017.eprint` | `676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39` |
| Baykur--Hayano, *Hurwitz equivalence for Lefschetz fibrations and their multisections* | `tmp/stabilization_sources/baykur_hayano_2016.eprint` | `a1a2ced41a479e943bff6c027ca449ed76d56b13abfe1ea432b70aebb5022abf` |
| Sato, *The necessary condition on the fiber-sum decomposability of genus-2 Lefschetz fibrations* | `tmp/stabilization_sources/sato_2010/sato_2010.pdf` | `dbe90ad08d54199f7e8a04cbf5dd62cea0de4cfa0739d9c02dc65df5eea4043c` |
| Park, *Unique fiber sum decomposability of genus 2 Lefschetz fibrations* | `tmp/stabilization_sources/park_2017.eprint` | `d1bced130e9ce528b456738ca363a3ea17dc0b8316f9f6443d00dabf484519b1` |

## 2. Auroux 2003: the decisive genus-two source

Auroux works in the closed mapping class group \(\operatorname{Map}_2\).
He defines Hurwitz equivalence to use elementary Hurwitz moves, separately
from simultaneous conjugation. His main stabilization theorem says that for
any positive factorization \(F\) of the identity, for all sufficiently large
\(n\),

\[
F(W_0)^n\sim_H(W_0)^{n+k}(W_1)^\epsilon(W_2)^q
\]

for suitable \(k,q\ge0\) and \(\epsilon\in\{0,1\}\). Thus stabilization by
the rational \(20\)-singular-fiber fibration puts every genus-two fibration
into a holomorphic normal form. This is a Level-A statement and, via the
standard monodromy correspondence, a Level-B statement. It neither marks
the original splitting interfaces nor says that the stabilizing pieces are
terminal indecomposable pieces.

More important for the present audit, Auroux defines two all-nonseparating
identity factorizations of lengths \(20\) and \(30\), denoted \(W_0,W_1\),
and proves in Lemma 8

\[
(W_1)^2\sim_H(W_0)^3. \tag{2.1}
\]

The paper explicitly interprets (2.1) as the same genus-two fibration being
both \(f_1\#_Ff_1\) and \(f_0\#_Ff_0\#_Ff_0\). It also proves that the
blocks are fully invariant, so sums built from them are independent of the
fiber gluing map up to isomorphism. See
[Auroux's source paper](https://arxiv.org/abs/math/0204285).

Auroux therefore explicitly establishes Levels A and B and exhibits the
two-versus-three phenomenon underlying Level C. Once the two blocks are
checked fiber-sum indecomposable, iteration of (2.1) gives Level C with
arbitrarily many profiles. Keeping every displayed interface gives Level D
as an immediate corollary because the systems have different numbers of
connected hypersurfaces. That last embedded formulation is not stated in
the paper, but it requires no additional stabilization theorem; the full
derivation is in `03_stabilization_attack.md`.

What Auroux 2003 forgets relative to the W construction:

- it is a closed-group relation and does not preserve the distinguished
  \(\Gamma_2^1\) section used by the W family;
- the competing systems have different cardinalities, so their ambient
  inequivalence is detected by component count;
- it does not give the literal-W monoid classification or equal-cardinality
  complement profiles.

These are refinements, not a rescue of the broad theorem in the primary
question.

## 3. Auroux 2005: stable classification with sections

Auroux's Theorem 1 states that for every genus \(g\) there is a universal
fibration \(f_g^0\) such that two genus-\(g\) fibrations equipped with
distinguished sections become isomorphic after fiber summing each with the
same sufficiently large number of copies of \(f_g^0\), provided they have:

1. equal Euler characteristic and signature;
2. distinguished sections of equal self-intersection; and
3. equal numbers of reducible fibers of every topological type.

The theorem gives an isomorphism of the stabilized fibrations. Its
factorization proof works in \(\operatorname{Map}_{g,1}\), where a section of
square \(-k\) is encoded by a factorization of \(t_\delta^k\). Lemma 6 gives
the standard exchange rules for factorizations of central elements. The
paper says explicitly that the genus-two case was already proved in the
2003 paper. See [Auroux 2005](https://arxiv.org/abs/math/0412120).

This proves Levels A and B. It can be used to manufacture multiple
presentations after choosing starting fibrations, but the isomorphism is not
relative to the original fiber-sum circles. By itself it does not prove that
the displayed decompositions are complete, that their terminal pieces are
indecomposable, or that their embedded systems lie in different ambient
orbits.

## 4. EHKT: powerful, but its universal theorem assumes \(g>2\)

Endo--Hasegawa--Kamada--Tanaka define a universal fibration only after the
sentence "Suppose that \(g\) is greater than two." Their Theorem 4.1 says
that two genus-\(g\) (possibly achiral) Lefschetz fibrations become
isomorphic after the same number of sums with a universal fibration exactly
when their signed singular-fiber counts and signatures agree. Their remarks
record that Hasegawa removed Auroux's section hypothesis and that universal
stabilization erases the gluing choice. Proposition 4.4 further says that,
for \(g>2\), possibly different fiber sums of fixed inputs become isomorphic
after one universal stabilization. See
[EHKT](https://arxiv.org/abs/1403.7946).

These are Levels A and B and explain Baykur's statement that stable
equivalence produces many decompositions. They are not themselves a
genus-two theorem. Using EHKT as the direct genus-two input would be a
hypothesis error.

## 5. Endo--Kamada: the hyperelliptic route includes genus two

Endo--Kamada give stabilization normal forms for hyperelliptic Lefschetz
fibrations of arbitrary genus. Their basic fibrations \(f_0,f_1\) have

\[
4(2g+1),\qquad 2(g+1)(2g+1)
\]

positive irreducible singular fibers. In the proof they use the chart
equivalence

\[
(g+1)N_0\sim 2N_1. \tag{5.1}
\]

For \(g=2\), (5.1) is precisely a \(3\)-copy versus \(2\)-copy relation for
the length-\(20\) and length-\(30\) basic fibrations, independently
corroborating Auroux's Lemma 8. Chart equivalence implies isomorphism of the
hyperelliptic Lefschetz fibrations. See
[Endo--Kamada](https://arxiv.org/abs/1306.2707).

Thus this source also gives Levels A and B in genus two; with the same
indecomposability and component-count argument, it implies the Level-D
competitor.

## 6. Baykur: what "different decompositions" means there

Baykur defines a fibration to be indecomposable when it is not a fiber sum of
two nontrivial fibrations. He then states that uniqueness of indecomposable
summands, even **up to diffeomorphism types of the summand total spaces**,
fails for \(g\ge2\), and explicitly points to stable equivalence as a source
of many examples. His positive theorem constructs fibrations that, for a
fixed number \(m\), decompose uniquely into \(m\) indecomposable summands up
to diffeomorphism. He warns that other numbers of summands may still occur.
See [Baykur](https://arxiv.org/abs/1407.5351).

This is a Level-C comparison, coarser than an embedded-system orbit problem.
Baykur neither defines nor classifies the simultaneous splitting
hypersurfaces modulo \(\operatorname{Diff}^+(X)\). Nevertheless, his
observation correctly identifies stabilization as the threat that proves
decisive here.

## 7. Indecomposability and nearby decomposition work

- Stipsicz and Smith prove that a relatively minimal fibration with a
  square-\(-1\) section is fiber-sum indecomposable. Sato restates this and
  develops necessary conditions for genus-two decomposability.
- Baykur--Korkmaz give the genus-two numerical constraints used below and
  prove indecomposability for types \((4,3),(6,2),(18,1),(20,0)\).
- Park studies possible and unique genus-two decompositions up to
  diffeomorphism/homeomorphism types of summands. In particular, the two
  numerical profiles \((4,3)+(18,1)\) and \((6,2)+(16,2)\) appear in his
  type-\((22,4)\) analysis, but this is not an embedded-interface orbit
  theorem. See [Park](https://arxiv.org/abs/1507.04041).
- Çengel--Karakurt's "partial fiber sum decomposition" cuts a fibration over
  a disk to compute signatures using Wall nonadditivity. It does not concern
  complete decompositions of a closed fibration into indecomposable pieces
  or ambient orbits of interfaces. See
  [Çengel--Karakurt](https://arxiv.org/abs/1907.11507).
- Baykur--Hayano classify Lefschetz fibrations with multisections via marked
  monodromy factorizations. This supplies the section-preserving implication
  used for the W family, not an embedded splitting-system classification.
- Lee--Serván study sections, including orbits under the smooth automorphism
  group of a fibration. Their embedded objects and equivalence group are
  different from codimension-one splitting systems modulo arbitrary ambient
  diffeomorphisms. See
  [Lee--Serván](https://arxiv.org/abs/2409.15265).

## 8. Literature-level conclusion

No checked source states the primary question in the exact language of
embedded complete splitting systems. That absence is not the relevant test.
Auroux's published pure-Hurwitz relation (2.1), together with standard
genus-two indecomposability constraints and the invariant "number of
connected components of the embedded union," already implies the exact
statement. The broad theorem is therefore a known-work consequence, even if
its Level-D corollary was not singled out in print.

