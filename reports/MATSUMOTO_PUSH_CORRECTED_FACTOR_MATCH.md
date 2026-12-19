# A push normalizer repairs the cubic internal-factor match

Date: 2026-10-20. Claim level `exact_external`: actual-origin positive
certificates with independent full based-and-arc replay. No assertion of
original Hurwitz equivalence or section-preserving isomorphism is made.

## 1. Strongest proved statement

Use the two integral framed cubic image groups G_0,G_1 for the mixed
P and PR Matsumoto tuples. The old 255-letter word g^sharp conjugates
the whole groups, but the [parity theorem](MATSUMOTO_CYCLIC_PARITY_OBSTRUCTION.md)
proves that it fails on four internal factor classes.

**Theorem.** There is an actual push-kernel correction v such that
g^flat=v*g^sharp satisfies BOTH

$$g^{\flat}G_0(g^{\flat})^{-1}=G_1,$$

and, for each of the eight displayed factor types,

$$g^{\flat}x_i(g^{\flat})^{-1}
=k_i y_{\pi(i)}k_i^{-1}\quad\text{with }k_i\in G_1,
\qquad \pi=(0,6,5,7,4,2,1,3).$$

Thus all sixteen factor occurrences are matched, retaining every cubic
based and connecting-arc coefficient. The internal k_i and ambient v
have certified actual word origins, not only formal tensor solutions.
This does not require, and does not assert, that g^flat conjugates the
full untruncated geometric subgroups.

## 2. The explicit correction

Let V_0,...,V_29 be the certified actual top basis of the
[complete four-push kernel](MATSUMOTO_COMPLETE_PUSH_IMAGE.md), indexed
from zero. A correction that works is

$$v=V_5^3 V_8^2 V_9 V_{11}V_{12}V_{18}V_{19}V_{27}.$$

This is an equality in the represented abelian top kernel. Each V_j is
realized by a compressed integer product of actual push relators and
their conjugates. An actual ambient mapping-class word can be chosen
from those origins. No claim that the original geometric words commute
is needed: their ordered product realizes the displayed image.

For each of the eight TARGET generators t_j the certificate checks

$$[v,t_j]\in T,\qquad T=G_1\cap\ker(\rho_3\to\rho_2).$$

This implies v G_1 v^-1 subset G_1; replacing v by -v in the abelian
top kernel gives the reverse inclusion. Consequently v normalizes the
WHOLE G_1 image, not just the displayed factors. Composing with the
old whole-image conjugator proves the first equation of the theorem.

The eight internal k_i use only the actual target top basis, target
lower-kernel lifts, unprimed target source factors, and the primitive
lower-centralizer generator transported through g^sharp. Its membership
in G_1 is justified by the prior whole-image certificate. Every final
conjugacy equation is replayed directly, not inferred merely from
solvability of a linearized equation.

## 3. How the correction was found

The preceding four-push result identifies the ENTIRE actual top kernel
as a rank-30 integer lattice. Normalizing G_1 is then the exact lattice
condition (I-Ad_(t_j))v in T for all eight generators. Discovery finds
an index-32 normalizer sublattice. This index is not required for the
positive theorem and is NOT promoted as independently certified here;
the selected correction's eight memberships are independently checked.

A first normalizer candidate repaired all four previously chosen parity
characters and preserved marked abelianization, but failed full internal
conjugacy. The chosen characters were necessary conditions, not complete
invariants. Rather than search candidate words, the final calculation
solved the four coupled exact torsion-cocycle congruences simultaneously.
This supplied the correction above and positive internal transporters.
The two B_0 types also match; the separating factors remain unchanged
because both v and those cubic factors lie in the abelian ambient top
kernel. All eight conclusions are still directly checked.

## 4. Why the old negative result remains correct

The earlier theorem concerns g^sharp and all INTERNAL modifications of
it. The present correction induces a genuinely outer automorphism of
G_1: if its action were inner, it could not repair the already proved
internal-class mismatch. These are different ambient conjugators.
No old negative certificate or scope field has been overwritten.

Positive equality in a nonfaithful characteristic quotient does NOT
pull back to equality of full mapping classes or curves. Conversely,
the old negative equations still pull back for that same old g^sharp.
The two assertions are logically compatible. No claim that the ordered
tuples lie in the same Hurwitz orbit follows just from matching the
whole subgroup and multiset of internal factor classes.

## 5. Verification and stopping decision

```bash
make matsumoto-push-kernel matsumoto-push-transport
uv run pytest tests/test_matsumoto_push_kernel.py tests/test_matsumoto_push_transport.py
```

The [transport certificate](../search/matsumoto_push_transport.json)
has nine ordered registered operations: one actual normalizer check and
eight internal factor transports. Registry
`actual-push-normalizer-factor-transport/v1` defines
`actual-push-normalizer` by its actual basis coordinates and eight
integral commutator memberships; `internal-factor-class-transport` is
defined by its target-internal word-origin recipe and full conjugacy
equation. Inputs, outputs, exact zero-based positions, hashes and flags
are independently checked. This is not an elementary Hurwitz log.

The curated recipe is explicitly proposed input, not a certificate.
The independent stdlib checker reconstructs the full states without
producer, dense-model, SymPy, HNF or Smith imports. It independently
validates the complete push kernel and earlier complete target kernel,
then checks all normalizer and factor equations. All 71 new targeted
tests passed, including malformed origins, nonprimitive lattice data,
even coefficient errors, corrupt arcs and forbidden geometric upgrades.
The broader checks also passed on 2026-10-20: all 1,288 Python tests
(937.39s), every explicit non-search deterministic artifact/certificate
target, and the 3,017-job Lean build. Lean does not formalize the full
ordinary structural or geometric proof. The 922,483-byte transport
artifact has SHA-256
`63ecfd334de690a453fb2704cf6f79ed51b717c1ac9645ec8afb34561efbb252`.

This is a stopping point for the present cubic subgroup/marked-factor
invariants: they admit an explicit match for this pair. Repeating those
tests or searching powers of the old correction cannot establish
inequivalence. It does NOT prove that every possible tuple invariant
inside this representation is blind. The next worthwhile question is
full boundary-sensitive monodromy geometry or an independently justified
ordered-tuple invariant, not automatically another truncation degree.
The frozen GitHub publication package is unchanged.
