# Mixed section pushes: a graph lattice and necessary Smith obstructions

Date: 2026-10-20. Ordinary source-dependent proofs (`exact_external`) with
independent exact graph, row-lattice and minors checks. Specialist review
outstanding. **This is not a mixed Hurwitz classification.** No novelty
or complete Lean claim; the publication snapshot remains unchanged.

## 1. What the mixed calculation actually proves

Use the calibrated actual boundary pushes P=Q1 and R=[Q1,Q2] from the
[two-family proof](MATSUMOTO_HOMOLOGY_INVISIBLE_SECTIONS.md). Put

$$F_{a,b}=FF^{P^aR^b},\qquad a,b\in\mathbb Z.$$

All these words cap to the literal one-section tuple F1 F1. They have
type (12,4), product t_delta+^2 t_delta-^2 and describe choices of a
second section of square -2 on the same fixed oriented sectioned fibration.
For fixed a, every factor's integral homology matrix is independent of b.
This does not assert equal section classes in H2(X).

> **Necessary condition.** If F_(a,b) and F_(c,d) are generalized-Hurwitz
> equivalent in the full two-boundary group, even allowing boundary
> permutations, then
>
> $$(|a|,\gcd(a,b))=(|c|,\gcd(c,d)),\qquad\gcd(0,0)=0.$$

The stronger algebraic result is an exact all-parameter description of
their class-two monodromy kernels and Smith factors. With
g=gcd(a,b) and, when a is nonzero, epsilon=gcd(|a|/g,2), the nonzero
Smith factors are

$$\begin{cases}
\varnothing &(a,b)=(0,0),\\
(|b|,2|b|)&a=0,\ b\ne0,\\
(g,\epsilon g,\epsilon |a|)&a\ne0.
\end{cases} \tag{1}$$

The rank is zero, two or three respectively. In particular, the mixed
kernel has rank **three**, not five, whenever a is nonzero. It is a
coupled graph lattice, despite the disjoint five-dimensional combined
span in the previous calculation. Equal factors in (1) do **not** prove
image-group conjugacy or Hurwitz equivalence. The previously proved
classifications on the two pure-power axes are unaffected.

## 2. The actual mixed cocycle and its graph map

Use the intrinsic integral outer-IA lattice U=Z^45 of the characteristic
torsion-free class-two quotient of the rank-five fiber group. The
previous proofs give source image (H,0), P=(L,T), R=(I,S), with L
normalizing H, rho(L)T=T, and the exact additional identity

$$\rho(L)S=S.$$

Consequently the actual **ordered** mixed word has image

$$P^aR^b\longmapsto(L^a,aT+bS) \tag{2}$$

for all integers a,b. This statement is in the quotient; it does not
make P and R commute as mapping classes.

Let D_P have its integral basis (p,q,w), and D_R its basis (u,v),
as in the previous module certificates. The map

$$\phi:D_P\to D_R,\qquad
\phi=\begin{pmatrix}1&0&-1\\0&1&2\end{pmatrix} \tag{3}$$

is integral and surjective, with kernel Z(1,-2,1). Every source
generator/inverse satisfies phi M_P=M_R phi, and each source difference
for S equals phi applied to its difference for T. These are exact
finite identities in the displayed integral bases, not inferred from a
sample of mixed words. The cocycle identity then proves the same
matching for every h in H.

The entire mixed augmentation is therefore

$$D_{a,b}=\{a x+b\phi(x):x\in D_P\}\subset D_P\oplus D_R\subset U. \tag{4}$$

The first two basis columns are actual source seeds and the third is
the A0 orbit of the first; equivariance proves integral stability and
the opposite containment. Because D_P and D_R have zero rational
intersection, (4) is injective in x when a is nonzero. At a=0,
surjectivity of phi gives bD_R. This proves the ranks stated above.

As in the earlier whole-image proof, conjugated source elements range
over (h,(aT+bS)-rho(h)(aT+bS)). Multiplying by the original (h^-1,0)
produces all translation seeds. Thus the **full** monodromy image is

$$K_{a,b}=D_{a,b}\rtimes H,\qquad K_{a,b}\cap U=D_{a,b}. \tag{5}$$

No presentation or enumeration of the infinite source group is assumed.
The two containments in (5), rather than one divisible witness, are what
make lattice invariants relevant.

## 3. Where the integral parity defect enters

Let B be the 50-by-5 matrix whose columns are (p,q,w,u,v) in the
canonical outer-IA coordinates. The five eliminated inner-pivot rows
are zero, so the nonzero Smith data agree with the intrinsic 45-coordinate
inclusion. The exact row lattice of B has basis

$$G=\begin{pmatrix}
2&0&0&0&0\\0&1&0&0&0\\1&0&1&0&0\\
1&0&0&1&0\\0&0&0&0&2
\end{pmatrix}. \tag{6}$$

Equivalently its rows satisfy r1-r3-r4 even and r5 even. The index in
Z^5 is four. The certificate proves **both** containments: all 50 rows
are integral combinations of (6), and (6) is an integral combination
of the original rows with zero-based indices 48,44,43,14,45. Their
selected determinant is -4. Thus this is not a rational-span or HNF-only
assertion.

The mixed coefficient matrix is (a I3; b phi). Right multiplication
preserves equality of row lattices, so the nonzero Smith factors of
the actual inclusion D_(a,b) -> U are those of

$$M(a,b)=G\binom{aI_3}{b\phi}=
\begin{pmatrix}
2a&0&0\\0&a&0\\a&0&a\\a+b&0&-b\\0&2b&4b
\end{pmatrix}. \tag{7}$$

Rational rank alone would miss the index-four defect and its parity
effect on (1). We do not replace the actual integral lattice by its
rationalization or saturation.

## 4. An all-parameter minors proof of the Smith formula

The products of the first k Smith factors are the gcds Delta_k of all
k-by-k minors. This standard fact and the cokernel interpretation are
recorded in [Stanley, Theorems 2.3--2.4, arXiv:1602.00166v2](https://arxiv.org/pdf/1602.00166v2).
Here is the complete parameter calculation, independent of the finite table.
It computes Smith forms after integer specialization; no Smith form
over the non-PID parameter ring Z[a,b] is assumed.

Assume a is nonzero and write a=gA,b=gB, gcd(A,B)=1. From (7),

$$\Delta_1=g,\qquad
\Delta_2=\gcd(a^2,ab,2b^2)=g^2\epsilon.$$

The three displayed generators for Delta2 occur as minors, and every
other two-minor is their integer combination. For Delta3 the generating
minor values are

$$2a^3,\quad2a^2b,\quad4ab^2,\quad a^2(a+2b).$$

Every other three-minor is their integer combination. Consequently

$$\Delta_3=|a|g^2\gcd(2A^2,2AB,4B^2,A(A+2B))
            =|a|g^2\epsilon^2.$$

Indeed the gcd of the first three inner entries is 2epsilon. If A is
odd the fourth is odd, giving gcd one. If A is even, B is odd and all
four are divisible by four, while the first-three gcd is exactly four.
Dividing successive determinantal divisors proves (1) for a nonzero.
For a=0, the row lattice on the R basis is diag(1,2), so scaling by b
gives (|b|,2|b|); the zero pair has no nonzero factors.

The saturation quotient of D_(a,b) has these invariant factors. Since
every ambient mapping class acts on U by an integral unimodular map,
they are invariant under all allowed conjugators. They recover g as
the first factor and |a| as the last factor divided by the ratio of
the second to the first when a is nonzero. Rank handles the remaining
cases. This proves the necessary condition in Section 1, not its converse.

## 5. Concrete distinctions and the exact blind spot

For a fixed at six, the following words have identical ordered integral
homological monodromy but are pairwise inequivalent:

| b | Smith factors | Necessary pair |
|---:|---|---|
| 1 | (1,2,12) | (6,1) |
| 2 | (2,2,6) | (6,2) |
| 3 | (3,6,12) | (6,3) |
| 6 | (6,6,6) | (6,6) |

The first two have the same saturation index 24, and the last two the
same index 216. Thus index alone discards distinctions retained by the
full Smith factors.

On the other hand, at a=1 every b gives (1,1,1). These invariants cannot
decide F_(1,0) versus F_(1,1). This does not prove their class-two image
groups conjugate, let alone their actual Hurwitz equivalence: the source
action and actual realizable normalizer have not been removed from
that problem.

The later [integral transport analysis](MATSUMOTO_INTEGRAL_TRANSPORT_PARITY.md)
identifies a rational symmetry shifting b by a and an actual geometric
word realizing its square in the complete class-two image. A universal
mod-two IA certificate blocks every integral lift with the prescribed
odd transport matrix. This is not a full ambient-normalizer calculation;
the odd prescribed transport remains obstructed. Subsequently the
[exact geometric collision](MATSUMOTO_CLASS_TWO_COLLISION.md) settled
the integral class-two subgroup-conjugacy question positively by a
different linear part, with an actual boundary-labelled conjugator.
The original Hurwitz question remains unresolved; further congruence
reductions of that subgroup invariant cannot distinguish the pair.

There is a separate exact warning about positive moves. The based
push-loop homomorphism sends [P,R] to

$$[a_1,[a_1,a_2]]
=a_1a_1a_2a_1^{-1}a_2^{-1}a_1^{-1}a_2a_1a_2^{-1}a_1^{-1},$$

a nonempty reduced word. Thus P and R do **not** commute as actual
mapping classes, although rho(L)S=S makes their class-two outer images
commute. The ordinary block sign symmetry sends a mixed word to its
inverse R^-b P^-a, not automatically to the chosen-order P^-a R^-b.
No mixed sign/ordering equivalence is asserted. Conversely, nonidentity
of this commutator alone is not a Hurwitz inequivalence argument.

## 6. Verification and scope

Run `make matsumoto-mixed-sections`. The
[audit](../search/matsumoto_mixed_sections.json) locks the preceding
groupoid/module audit by SHA-256. It contains the seed/intertwiner
identities, both row-lattice containments, actual ordered mixed-product
control, noncommutation witness and all 289 arithmetic pairs in
-8<=a,b<=8. The table is finite arithmetic corroboration, not a Hurwitz
search, equivalence census or proof of all parameters by sampling.

The [independent checker](../scripts/verify_matsumoto_mixed_sections.py)
reconstructs the preceding independent groupoid/Magnus/module data and
uses standard-library exact rational algebra. It computes every small
minor, unlike the producer's Smith routine. The all-parameter graph,
kernel and minors arguments are ordinary proofs above; Lean does not
formalize them.

All tuples cap to the same fixed one-section fibration. The obstruction
concerns oriented fibration isomorphism with its two sections, even if
unlabelled. It does not concern arbitrary ambient diffeomorphisms, all
section choices or new underlying fibrations. The actual mixed Hurwitz
classification remains open; no novelty claim is made.

### Completed checks

All **39 new targeted tests** passed in 19.92s, including edge cases,
negative/large exponents, parity, malformed graph/row certificates,
actual-order/framing controls, arithmetic rows and false sufficiency
claims. The full Python suite passed **725 tests in 299.54s**.
All explicit non-search artifact/certificate targets passed, followed
by the complete **3,017-job Lean build**. Lean does not formalize the
new whole-image, all-parameter or geometric arguments.

The 289-pair arithmetic table is checked two ways: Smith reduction and
all-minor gcds. The ordinary proof in Section 4 establishes all integer
parameters separately. The positive row-basis witness was found among
104 tested five-row subsets, then replaced by exact integral combinations;
no negative search or completeness claim depends on that discovery.
The proposed rank-five mixed module failed and was replaced by the
proved graph formula, rather than promoted from a direct-sum analogy.

The delivered publication manifest/ZIP and the older nested Git
repository's full dirty status are unchanged. No correspondence,
remote write or public release occurred. Historical extension-artifact
regeneration does not restore the withdrawn total-space theorem.
