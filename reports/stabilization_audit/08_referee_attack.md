# Hostile referee attack

Status: all ten prescribed failure modes tested. Failure mode 5 succeeds
and kills the broad novelty claim. No listed attack invalidates the
equal-cardinality W-family theorem itself.

## 1. Logical dependency chain under attack

The W proof has seven links:

1. the four source words lie in \(\Gamma_2^1\), have product \(t_\delta\),
   and satisfy the two-chain equality \(\Pi(E)=x\);
2. the equal-product shuttle proves
   \(W_4W_1\sim_HW_2W_3\);
3. repeated shuttles make all \(D_{m,r}\) pure-Hurwitz equivalent in
   \(\Gamma_2^1\);
4. marked monodromy converts this into one fixed sectioned fibration;
5. the literal block boundaries give complete systems because all four
   blocks are fiber-sum indecomposable;
6. the intrinsic complement multiset
   \(\mathcal E_2=\{e(P_v)-2d_v\}\) is preserved by arbitrary ambient
   diffeomorphisms; and
7. its value
   \(\{3^{m-r},4^r,14^r,15^{m-r}\}\) recovers \(r\).

The Auroux attack has an even shorter chain:

\[
U_1^2\sim_HU_0^3
\Longrightarrow
A_{m,r}=U_1^{2(m-r)}U_0^{3r}\text{ all describe one fibration};
\]

the \(U_i\) are indecomposable, and the complete systems have
\(2m+r-1\) connected interfaces. Component count recovers \(r\).

## 2. Failure-mode ledger

| prescribed failure mode | attack | outcome |
|---|---|---|
| 1. Pure Hurwitz in \(\Gamma_2^1\) may omit section data | Compare with the marked monodromy correspondence and track the boundary exponent \(t_\delta^{2m}\). | **Does not break W theorem.** Pure Hurwitz in the same boundary-fixed group gives a section-preserving fibration isomorphism; square is \(-2m\). |
| 2. Some \(W_i\) may be decomposable | Apply all genus-two type constraints to every additive split, including the source-unstated \(W_3\) case. | **Does not break theorem.** All four blocks are indecomposable; see `04_W_blocks.md`. |
| 3. Complement data may only be fiber-preserving | Reformulate the invariant entirely from the embedded union and its complement. | **Does not break theorem.** A diffeomorphism of pairs preserves complement components, Euler characteristic, and boundary-component number without preserving \(f\). |
| 4. Capping may be noncanonical | Remove capping from the definition and use \(\{e(P_v)-2d_v\}\). | **Does not break theorem.** Capping only proves the interpretation; no extension of a neck map is chosen. |
| 5. Stabilization may already give unbounded complete prime systems | Search for a local \(p\)-versus-\(q\) relation among prime universal blocks rather than relying only on generic stabilization. | **Fatal to broad novelty.** Auroux's \(U_1^2\sim_HU_0^3\) gives the exact theorem by iteration and component count. |
| 6. A large automorphism group may identify the systems | Forget every fibration marking and test invariants under all self-diffeomorphisms. | **Cannot erase either construction.** Homeomorphisms preserve component count in the Auroux family and \(\mathcal E_2\) in the W family. |
| 7. The argument may count labels, not unordered systems | Allow arbitrary permutations of interfaces and complementary pieces. | **Does not break theorem.** Both detecting invariants are unordered: cardinality for Auroux and a multiset for W. |
| 8. Forgetting the section may collapse the distinction | Compare only underlying embedded pairs in \(X_m\). | **Does not break theorem.** The W obstruction uses no section; the section is needed only to strengthen the same-fibration construction. |
| 9. Nominally different \(W_i\) total spaces may be diffeomorphic | Compare intrinsic Euler characteristics before using finer identifications. | **Does not break displayed family.** The values \(3,4,14,15\) are pairwise distinct, so no diffeomorphism can identify those capped total spaces. |
| 10. The local shuttle may be standard | Treat the group lemma as machinery and search for prior statements/implicit use. | **Conceded.** Equality-of-product block transport is standard/folklore-level in Hurwitz theory and is not a novelty claim. |

## 3. Detailed geometric attacks

### Permutations and reassociation

Complete W-blocks can be permuted by Hurwitz moves because their product is
central. Reassociating an iterated fiber sum changes the presentation tree,
not the unordered multiset of capped complementary Euler characteristics.
The proof never relies on labels or a preferred linear parenthesization.

### Orientation reversal

The stated quotient uses orientation-preserving diffeomorphisms. Both
component count and \(\mathcal E_2\) are preserved even without the
orientation hypothesis, so allowing orientation reversal cannot create a
collision.

### Mapping-class and total-space symmetries

A fibration automorphism is only a special ambient diffeomorphism. The
invariance proofs already quantify over the full ambient diffeomorphism
group, including symmetries invisible in the monodromy presentation. No
calculation of that potentially large group is needed.

### Sliding interfaces

Sliding one interface through a neighboring fiber-sum piece may change a
chosen presentation. If such slides extend to an ambient self-diffeomorphism
carrying the entire old union to the new one, the intrinsic complement
multiset must remain unchanged. Different W parameters \(r\) have different
multisets, so no sequence of ambiently realizable slides can relate them.

### Mixing complementary pieces

A diffeomorphism carrying one embedded union to another induces a
homeomorphism of their complements. It maps each connected complement
component to exactly one connected complement component; it cannot merge
several components into one or split one component into several. It may
permute them, which is why the invariant is a multiset.

### Noncanonical transport to a fixed representative

For each \(r\), choosing a different fibration isomorphism
\(\Phi_{m,r}\) changes the transported system by an ambient
self-diffeomorphism of \(X_m\). Therefore the resulting ambient orbit is
independent of this choice. The proof needs no coherent family of
isomorphisms across different \(r\).

## 4. Attack on the Auroux competitor

The following possible escapes all fail:

- **Closed versus sectioned.** The primary question only asks for a
  genus-two Lefschetz fibration and arbitrary ambient equivalence. Auroux's
  closed-group relation therefore meets it.
- **External stabilization.** For each \(m\), all decompositions are
  presentations of the single fibration represented by \(U_1^{2m}\).
  How that fibration was built is irrelevant to the quantifier “one fixed
  fibration.”
- **Completeness.** Type \((20,0)\) and \((30,0)\) blocks cannot split
  nontrivially under the standard genus-two constraints.
- **Interfaces not preserved by the Hurwitz isomorphism.** They need not be.
  Each native system is pushed into a chosen common representative. The
  theorem asks that the systems exist in one \(X_m\), not that one
  isomorphism simultaneously fix every native interface.
- **Mutual disjointness across systems.** No such condition is part of the
  definition or theorem.
- **Large automorphism group.** It cannot change the number
  \(2m+r-1\) of connected hypersurfaces in the union.
- **Parameter mismatch.** Given a requested \(N\), choosing
  \(m\ge N-1\) yields \(m+1\ge N\) systems.

Thus the Auroux route reaches the exact genus, fixed-object, complete,
indecomposable, embedded, arbitrary-ambient conclusion.

## 5. Evidence-boundary attack

The computational artifacts establish encoded word manipulations,
certificate replay, and the integer-kernel statement. They do not formally
verify:

- the marked monodromy correspondence;
- fiber-sum indecomposability from the cited topology theorems;
- the construction of embedded interfaces; or
- ambient invariance of complement data.

Those steps are ordinary mathematical arguments with explicit cited
dependencies. No bounded search, homological representation, or
figure-derived curve guess is being promoted to a theorem.

## 6. Remaining issues

No correctness gap was found in the displayed W complete-system theorem.
The unresolved questions are narrower:

1. whether its **equal-cardinality**, section-preserving refinement has
   appeared implicitly or explicitly elsewhere;
2. whether specialists regard that refinement as mathematically
   significant; and
3. whether the W source identifications/topological conventions deserve an
   additional independent expert audit before publication.

These issues do not alter Verdict A for the broad theorem. In accordance
with the project instructions, no individual-interface orbit strengthening
is pursued here.
