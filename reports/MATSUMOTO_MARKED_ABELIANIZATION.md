# Marked abelianizations of the mixed Matsumoto image groups

Date: 2026-10-20. Claim level `exact_external`: ordinary presentation
proof plus independently replayed integer witnesses. The main theorem
concerns generated IMAGE groups; Section 5 gives a narrow full-source
corollary. The full mixed geometric groups and Hurwitz orbits are not
classified.

## 1. Result, with the factor markings retained

Use H=<B_0,B_1,B_2,c>, P=Q_1 and R=[Q_1,Q_2], with the same actual
two-boundary conventions as the [integral cubic collision](MATSUMOTO_INTEGRAL_CUBIC_COLLISION.md).
Let K_(0,r) and K_(1,r) be the integral framed class-r images of
<H,PHP^-1> and <H,(PR)H(PR)^-1>, for r=2,3. Label the eight generator
types, in order, by

$$\alpha,\beta,\gamma,\zeta,\alpha',\beta',\gamma',\zeta'.$$

Primes mean conjugation by P or PR, respectively; they are not new curve
encodings. The actual sixteen-factor tuple has type pattern
(0,1,2,3,0,1,2,3,4,5,6,7,4,5,6,7).

**Theorem.** For each r=2,3 the two image groups have identical marked
abelianizations: there is an isomorphism identifying all eight labelled
generator classes literally. Their complete relations are:

| Level | Relations in the eight classes | Abstract group |
|---|---|---|
| 2 | zeta=zeta'=0; alpha'=alpha; 2(beta'-beta)=2(gamma'-gamma)=0; 8(alpha+beta+gamma)=0 | Z^2 plus Z/2 plus Z/2 plus Z/8 |
| 3 | alpha'=alpha; 4(beta'-beta)=4(gamma'-gamma)=0; 2((beta'-beta)+(gamma'-gamma)+(zeta'-zeta))=0 | Z^4 plus Z/2 plus Z/4 plus Z/4 |

These are whole relation lattices, not just Smith-factor coincidences.
The class-three image now retains a free separating-factor direction,
yet that additional information is still the same for the mixed pair.

There is also a stronger ambiently realized statement. The SAME actual
g^sharp from the cubic theorem, and its inverse, carry the eight factor
classes according to the zero-based permutation

$$\pi=(0,6,5,7,4,2,1,3).$$

In particular they match the full factor-class multisets. The two B_0
classes already agree, so fixing their labels here is a valid choice.
This is checked from the original-generator inclusion expressions, not
assumed from an arbitrary abstract abelian-group isomorphism. Its
class-two consequence also follows by reduction of the class-three match.

## 2. Why this is a genuine tuple invariant

A Hurwitz move replaces (a,b) by (aba^-1,a). It preserves the generated
subgroup K, and on K_ab merely swaps [a],[b]. Global conjugation induces
the corresponding isomorphism of marked abelian groups. Thus the multiset
of factor classes in K_ab is a necessary invariant of generalized
Hurwitz equivalence. This is NOT the homological action on the surface.

Here that invariant, even with the actual ambient conjugator supplied,
cannot distinguish the pair at levels two or three. We have not proved
that corresponding factors are conjugate INSIDE the image group, that
the ordered tuples are Hurwitz equivalent there, or that the original
sectioned fibrations are isomorphic. An invariant collision is not a
sufficiency theorem for any of those questions.

## 3. Completeness of the presentations being abelianized

The complete class-two source presentation and rank-four module, with
its source actions and diagonal identification, give the exact mixed
class-two presentation. Express its four module generators by their
actual origin words in the original eight generators. Retain ALL source
and module relators, including those with zero cubic lift. The independent
registry reconstructs the 74 basic relator recipes; verified translation
commutators add harmless redundant relators. The diagonal identification
is the zeroth old-origin reconstruction and is not omitted.

The old origin-coordinate matrix times the basis-from-origin matrix is
the 4-by-4 identity, as follows also from the independently verified
rank-four basis. Thus the module word definitions recover the adjoined
module generators. Adding the original second-block generators by their
seed definitions and eliminating the module generators are legitimate
Tietze operations; this is a complete presentation on the original eight
types, not merely a list of relations valid in a projected group.

For clarity, the extension step uses the following elementary lemma.
Suppose Q=<X|r_i>, K maps onto Q with free abelian kernel T=Z^d, actual
word basis t_j=w_j(X), conjugation actions A_x, and actual relator lifts
r_i(X)=t^(c_i). Then K is presented by X,T, their commuting-kernel
relations, the actions, and these lifted quotient relations. Indeed the
proposed presentation maps onto K; modulo its normal subgroup generated
by T it is exactly Q. Any kernel element therefore lies in T, where
the map is injective because the actual t_j are independent. This does
not assume a splitting of the extension.

Apply the lemma to the certified rank-44 cubic kernel. If E is the
8-by-44 matrix of free-word exponents of the actual t_j, adjoining their
word definitions and eliminating T shows that the COMPLETE abelianized
relations on X are

$$[r_i]_{F(X)_{\rm ab}}-E c_i,\qquad E(I-A_x).$$

Kernel commutators contribute zero exponent vectors. A quotient relator
whose cubic lift is zero has c_i=0; it must still contribute its full
free-word exponent vector. Testing only the nonzero cubic origins would
not establish this presentation or the theorem.

The word exponents E follow recursively from the actual basis-from-input
matrices in the cubic certificate. Signed conjugation leaves these free
exponents unchanged. The relator coordinates c_i are transported through
every basis change and checked against the entire 750-coordinate actual
state, including its inverse arc. Thus no arbitrary formal top tensor is
declared geometric.

## 4. Exact integer verification and the displayed decompositions

The independent checker reconstructs the full relator and word-exponent
logs without importing the producer, group model, SymPy or HNF/Smith code.
For each raw relation matrix A and proposed basis B it checks BOTH

$$A U=B,\qquad B V=A$$

with integer U,V. It then checks an explicit integral change of basis
and its integer inverse, together with both changes between B and the
displayed diagonal relations. These prove the exact whole lattices and
the group decompositions without trusting a normal-form algorithm.

The decompositions are also transparent by hand. At level two take
t=alpha+beta+gamma, u=beta'-beta, v=gamma'-gamma; the remaining killed
generators are zeta,zeta',alpha'-alpha. The displayed relations leave
two free generators and cyclic orders 8,2,2. At level three use
u=beta'-beta, v=gamma'-gamma and w=zeta'-zeta+u+v. The change of basis
is unimodular; alpha,beta,gamma,zeta are free and u,v,w have orders
4,4,2. The alpha'-alpha direction is killed.

Finally, the actual transport check evaluates each already-certified
generator inclusion as E*c_top+E_module*c_module+[source word]. Its
difference from the pi-selected target generator has explicit integer
coordinates in the target relation lattice. Both directions are checked.

```bash
make matsumoto-marked-abelianization
uv run pytest tests/test_matsumoto_marked_abelianization.py
```

The [machine-readable log](../search/matsumoto_marked_abelianization.json)
uses registry `marked-image-abelianization-from-actual-origins/v1`, with
exact positions, input/output data and checked flags. Tests reject missing
zero lifts, false word exponents, unknown operations, corrupted integer
containments, false splits and altered actual transports. Presentation
completeness remains ordinary mathematics, not a full Lean formalization.

Completed verification on 2026-10-20: all 29 new targeted tests passed
in 58.37 seconds; the full 1,157-test suite passed in 610.29 seconds.
All explicit non-search deterministic targets passed, including the new
marked-abelianization regeneration and independent replay. The 3,017-job
Lean build passed; it does not formalize this new presentation or geometric
corollary. Legacy extension regeneration does not restore withdrawn claims.
The 2,007,487-byte marked artifact has SHA-256
`5aab79920bcbd1b54cf22b920722440a0660449cf9a5046ce24b108e516d1f4e`.

## 5. A full-source abelianization corollary

Let H_geom be the actual subgroup generated by B_0,B_1,B_2,c in the
two-boundary mapping class group, not its class-two image. Then

$$ (H_{\rm geom})_{\rm ab}\cong\mathbb Z^4,$$

with the four displayed twists as a basis. The same holds for their raw
braid-generated source subgroup. Indeed, there are maps

$$\mathbb Z^4\twoheadrightarrow(H_{\rm geom})_{\rm ab}
\longrightarrow(K_{0,3})_{\rm ab}.$$

The composite is injective: alpha,beta,gamma,zeta are exactly the four
independent free classes in Section 4. Thus the first surjection is also
injective. For the raw braid source, apply the same argument to its map
into the two-boundary group. This does NOT prove that either source
group is free, that the cubic representation is faithful on it, or that
the full mixed eight-generator groups have the displayed image
abelianizations.

## 6. Research decision

Freeze this marked-abelianization invariant at the two levels, not merely
the abstract Smith factors. The same actual conjugator passes it already.
The next strictly finer question is internal nonabelian factor conjugacy
and its ambient-normalizer ambiguity, or exact Birman/peripheral data.
The subsequent [internal-factor theorem](MATSUMOTO_INTERNAL_FACTOR_CLASSES.md)
now has production replay for the positive B_0 conjugator, the complete
displayed profile, and four ambient factor-class matches. The remaining
four matches still require the cyclic lift-defect calculation.
Failure for the one known conjugator would not rule out every other one.
No automatic jump to a higher surface-group nilpotent degree, new fibration,
novelty assertion, or publication-snapshot change is justified.
