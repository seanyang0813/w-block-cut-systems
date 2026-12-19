# Decision gate for the embedded (W)-block theorem

## Verdict: READY

Status: proofs and deterministic checks completed; the relative geometric
argument and literature placement should now be reviewed by specialists.

The result is ready for expert mathematical review in the precise, restricted
form below. “READY” does not mean that novelty has been certified, that the
geometric theorem has been formalized in Lean, or that every prime
decomposition of the total spaces has been classified.

## 1. The theorem that survives

For every (m\ge1), the pure-Hurwitz equivalent words

\[
D_{m,r}=W_1^{m-r}W_2^rW_3^rW_4^{m-r},
\qquad 0\le r\le m,
\]

define one sectioned genus-two Lefschetz fibration
((X_m,f_m,S_m)). Their native block boundaries yield (m+1) complete
prime cut systems (mathcal Y_{m,r}) such that no ambient diffeomorphism of
(X_m) carries (mathcal Y_{m,r}) to (mathcal Y_{m,r'}) when
(r\ne r'). Hence

\[
d_{\mathrm{emb}}(X_m,f_m,S_m)\ge m+1,
\qquad
\sup_{(X,f,S)}d_{\mathrm{emb}}(X,f,S)=\infty.
\]

Among the ((m+1)(2m-1)) individual neck occurrences in these displayed
systems, there are exactly

\[
(m+1)^2-2
\]

ambient-diffeomorphism orbits. This exact count concerns only the displayed
(W)-block necks.

## 2. Gate checklist

### Relative sidewise Hurwitz argument: passed

[RELATIVE_SIDEWISE_HURWITZ_LEMMA.md](RELATIVE_SIDEWISE_HURWITZ_LEMMA.md)
separates the purely algebraic replay lemma from its geometric realization.
The two Hurwitz sequences are supported in complementary critical-value disks;
the separating base circle and a collar are untouched; the corresponding
sectioned fibration isomorphism carries the inverse-image neck. Equality is in
(Gamma_g^1), so the boundary powers and section framings agree. No global
conjugation or move across the cut is used.

The closest published input is Baykur--Hayano's marked-monodromy
correspondence. The prescribed-circle conclusion is a support-localized use of
their construction, not a separately attributed theorem.

### Primeness of all four blocks: passed

[W_BLOCK_PRIMENESS.md](W_BLOCK_PRIMENESS.md) gives the exact source citation.
Baykur--Korkmaz Proposition 9 directly covers (W_1,W_2,W_4). Their Lemma 5
constraints rule out every nontrivial type split of (W_3:(16,2)); the report
also explains why a longer iterated decomposition would induce a forbidden
binary split.

### Complete-system invariant: passed

[CUT_AND_CAP_INVARIANT.md](CUT_AND_CAP_INVARIANT.md) proves

\[
e(\widehat P)=e(P)-2b_0(\partial P)
\]

and proves that its multiset is intrinsic under arbitrary diffeomorphisms of
pairs. For the displayed systems it is

\[
\{3^{m-r},4^r,14^r,15^{m-r}\},
\]

whose multiplicity of (4) recovers (r).

### Exact individual-neck classification: passed

[INDIVIDUAL_NECK_ORBIT_PROOF.md](INDIVIDUAL_NECK_ORBIT_PROOF.md) gives the
complete four-family prefix calculation and separately excludes all extra
collisions caused by exchanging sides. It proves that equality of the
ambiently necessary capped ((n,s))-pair occurs exactly in the literal
(W_1^j)-prefix and (W_4^j)-suffix families. In every such family the full
side ((k,n,s))-data agree, so the arbitrary-(W) theorem applies on each
side and the relative lemma realizes the collision geometrically.

The generated
[individual-neck audit](../search/individual_neck_orbit_audit.json) now
records the full unordered side ((k,n,s)), ((n,s)), and
((e,\sigma)) data for every occurrence in its declared finite range.

### Scope: passed

The theorem is expressly limited to:

- the (m+1) displayed complete systems;
- the individual neck occurrences inside those systems;
- ambient diffeomorphism, not merely fibration automorphism, as the
  inequivalence relation.

It does not assert exhaustive classification of all prime decompositions,
all embedded necks, gluing double cosets, or all conjugated (W)-products.

### Literature subsumption screen: passed conservatively

[EMBEDDED_DECOMPOSITION_LITERATURE_MAP.md](EMBEDDED_DECOMPOSITION_LITERATURE_MAP.md)
checks the relevant definitions and results in Baykur, Baykur--Korkmaz, Park,
Baykur--Hayano, Auroux, the stabilization literature, Lee--Serván, and the
ambient-symmetry viewpoint of Baykur--Sunukjian. General nonuniqueness and
stabilization are established prior art. Baykur and Park compare the
diffeomorphism types of summands, not ambient orbits of the displayed
codimension-one cut systems. No checked theorem obviously implies the exact
ambient statement or the displayed-neck orbit formula.

This is a subsumption screen, not a novelty certificate. The conservative
boundary remains in [NOVELTY_BOUNDARY.md](NOVELTY_BOUNDARY.md).

## 3. Evidence separation

### Mathematical proof

- the source-locked arbitrary-(W) theorem;
- the relative sidewise support argument;
- the primeness proof;
- the cut-and-cap invariant;
- the complete symbolic collision calculation.

### Computational support

- replayed elementary Hurwitz certificates;
- deterministic artifact regeneration and tamper rejection;
- finite enumeration of every displayed neck through the declared bound;
- formal integer-kernel and encoded algebraic components.

The computation checks the encoded algebra. It is not a formal proof of the
ambient geometric theorem.

## 4. Questions for expert review

1. Does the support-localized Baykur--Hayano construction justify the relative
   sidewise converse with the section framing exactly as stated?
2. Is the ambient cut-system theorem already implicit in a known uniqueness or
   stabilization result under a different equivalence relation?
3. Is the exact displayed individual-neck orbit theorem mathematically useful
   enough to retain in the main statement, or should it be presented as a
   refinement?

## 5. Consequence for the next phase

Because the current theorem passes the gate, the next target may be launched:
the type-((12,4)) Matsumoto self-sum. Its two prime pieces both have type
((6,2)), so the Euler/type-profile obstruction deliberately disappears. Any
second neck must be understood through gluing classes, summand automorphisms,
complement data, or a finer ambient invariant.
