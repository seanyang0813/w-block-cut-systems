# Mathematical specification

## Superseding Matsumoto correction (2026-09-06)

The subsequent repair pass has verdict C. BARBELL_CLASS_OBSTRUCTED;
see reports/MATSUMOTO_EXTENSION_REPAIR.md and Section 17 below.
Strict outside support and fiber-preserving corrections cannot repair
the failed map. Common-slice barbell cancellation also cancels the desired
surface twist. Any single nonzero barbell preserving the Matsumoto
bisection must have two null-homologous cuffs. These are scoped no-go
theorems, not a determination of the full extension subgroup.

The independent audit in `reports/MATSUMOTO_GPT6_CORRECTNESS_AUDIT.md`
supersedes all claims below that the section-completed barbell proves a
product-framed extension of `d` or unstabilized smooth total-space constancy.
Its required fixed proper transverse disks contradict Budney--Gabai's cocore
variation (Lemma 5.5). Local normal-germ straightening does not remove that
relative homology obstruction. Sections 16.8b and later statements relying
on that extension are historical, not current theorem claims. The closed
classification of Section 15 is independently audited and is not refuted.
The existence of another extension and unstabilized diffeomorphism remain
open in this audit. Old generated `PROVED_E_EQUALS_Z` labels are retained
as historical false-positive inputs, not mathematical evidence.

## 1. Scope and authority

This document fixes the conventions for the research prototype. The primary
source is Evan Huang, *Equivalent genus-2 factorizations of type (4, 3)*,
arXiv:2602.20451v1 (24 February 2026), stored as `papers/huang.pdf` with
SHA-256

```text
53db2e454f79aeb1b7d1653fa77212df07ce8cc8edd9a84a56d0bc3818173ab0
```

The matching arXiv source is stored in `papers/huang-source/`. The mathematical
text and all twelve rendered PDF pages have been read. Textual formulas take
precedence over visual interpretation. A curve identity shown only in a figure
is an input claim to be encoded and checked, not something this project may
silently infer from visual similarity.

The prototype checks algebraic certificates and bounded searches. It does not
claim a new proof of a geometric identification unless the figure-to-data
translation is itself supplied with independently checkable combinatorial data.

## 2. Surfaces and notation

- `Sigma_2` is the closed, oriented genus-2 surface.
- `iota : Sigma_2 -> Sigma_2` is the standard hyperelliptic involution.
- `p : Sigma_2 -> S_{0,6}` is the quotient branched over a marked set `A` of
  six points.
- `Mod(Sigma_2)` and `Mod(S_{0,6})` mean orientation-preserving mapping class
  groups. Marked points are preserved as a set unless a checker explicitly
  selects a pointwise-pure subgroup.
- `c_1,...,c_5` are Huang's standard chain curves (Figure 1). Section 5 uses
  only `c_1,...,c_4` and abbreviates `t_{c_i}` by `t_i`, or by the digit `i`.
- `I` and `1` both denote the identity mapping class.
- A bar, such as `bar(c)`, denotes the quotient image `p(c)` in `S_{0,6}`.
  A tilde on a Xiao curve denotes Huang's chosen lift to `Sigma_2`.

## 3. Algebraic conventions

### 3.1 Multiplication and action

Group multiplication is written by juxtaposition. For mapping classes acting
on curves, products compose as functions:

```text
(g h)(c) = g(h(c)).
```

Thus the rightmost mapping class acts first. An ordered factorization
`[g_1,...,g_n]` has list product

```text
product([g_1,...,g_n]) = g_1 g_2 ... g_n,
product([]) = 1.
```

Implementations must use a left fold with the same displayed order. They must
not reverse a list to accommodate a library convention; an adapter must make
the convention change explicit instead.

Inverses satisfy `(g h)^-1 = h^-1 g^-1`. Conjugation by `phi` is

```text
conj(phi, g) = phi g phi^-1.
```

For a curve `c`, naturality of twists is

```text
t_{phi(c)} = phi t_c phi^-1.
```

### 3.2 Twists

- `t_c` is the right-handed (positive) Dehn twist about `c`.
- If `a` is an arc in `S_{0,6}` with endpoints in `A`, `w_a` is the right
  half-twist about `a`.
- For a hyperelliptic curve `c` on `Sigma_2`, Huang uses

  ```text
  c nonseparating:  p t_c = w_{bar(c)} p,
  c separating:     p t_c = t_{bar(c)}^2 p.
  ```

  A checker must therefore retain the curve type; replacing every genus-2
  Dehn twist by the same kind of sphere mapping class is invalid.

### 3.3 Hurwitz moves

At zero-based position `i`, a forward Hurwitz move replaces adjacent factors

```text
(a, b)  ->  (a b a^-1, a).
```

It preserves their ordered product because `(a b a^-1) a = a b`. When
`a=t_c` and `b=t_d`, the first output is `t_{t_c(d)}`.

The inverse Hurwitz move is

```text
(a, b)  ->  (b, b^-1 a b).
```

It preserves product because `b (b^-1 a b) = a b`. Forward and inverse moves
at the same position are mutual inverses.

### 3.4 Global conjugation and cyclic permutation

Global conjugation by `phi` maps

```text
[g_1,...,g_n] -> [phi g_1 phi^-1,...,phi g_n phi^-1].
```

The new total product is `phi product(F) phi^-1`; hence an identity
factorization remains an identity factorization. A verifier must not report
that global conjugation preserves an arbitrary total product literally.

A left cyclic permutation by `k` moves the first `k mod n` factors to the end.
For a general factorization it changes `u v` to `v u`, a conjugate product. It
preserves the assertion `product(F)=1`, but not an arbitrary product literally.
The empty-list case is defined to be unchanged.

### 3.5 Generalized equivalence for marked sections and pencils

For positive factorizations of a boundary multitwist encoding a disjoint union
of sections, the natural equivalence is the one proved by Baykur--Hayano
([arXiv:1504.03051](https://arxiv.org/abs/1504.03051)):

1. forward and inverse Hurwitz moves;
2. simultaneous/global conjugation in the framed mapping class group, including
   conjugators that permute boundary components when section labels are not
   fixed; and
3. in the general multisection setting, framing conjugation of an individual
   lifted factor by a boundary Dehn twist.

For a pure multisection, i.e. a disjoint union of sections, every local factor
is an interior Dehn twist. Such a factor commutes with boundary twists, so the
framing-conjugation move is trivial and is not needed. A computation claiming
equivalence or inequivalence of marked pure-section factorizations must
therefore distinguish:

- pure-Hurwitz equivalence, using only item 1;
- labeled-section generalized equivalence, using items 1 and 2 with boundary
  components fixed individually; and
- unlabeled-section generalized equivalence, additionally allowing a boundary
  permutation.

A pure-Hurwitz lower bound is not evidence of marked-fibration inequivalence
when global conjugation has not been considered.

### 3.6 Hurwitz full twist on factor positions

For an `m`-factor word `F=(g_1,...,g_m)` with `H=product(F)`, the central full
twist in the braid group on the factor positions acts by

```text
(sigma_1 ... sigma_(m-1))^m(F) = H F H^-1.
```

Under the forward convention in Section 3.3, its zero-based replay positions
are `(0,1,...,m-2)` repeated `m` times. If the word occurs as a contiguous
block after `r` fixed factors, add `r` to every position. A certificate using
this identity must still record and check every elementary Hurwitz move; the
identity is not permission for an unnamed block simplification.

### 3.7 Equal-product block shuttle

Let `U,P,V` be contiguous ordered factor blocks of lengths `k,n,m`, and write

```text
product(U)=product(V)=H.
```

Then there is a pure-Hurwitz replay

```text
U P V  ~  V P U
```

valid in an arbitrary group. Under the conventions of Section 3.3, the replay
has four phases:

```text
U P V
  ~ U V (H^-1 P H)                 inverse-exchange P and V
  ~ (H V H^-1) U (H^-1 P H)       forward-exchange U and V
  ~ V U (H^-1 P H)                inverse full twist on the first V block
  ~ V P U.                         forward-exchange U and the middle block
```

Here `H^-1 P H` and `H V H^-1` mean factorwise conjugation. The four phase
lengths are

```text
n*m,  k*m,  m*(m-1),  k*n,
```

for a total of `n*m+k*m+m*(m-1)+k*n` elementary moves. A certificate must
expand all four phases into zero-based adjacent forward/inverse moves. The
block display is an explanation, not a new primitive certificate operation.

This statement is standard Hurwitz-braid bookkeeping. In particular, central
block exchange is already recorded in Lemma 6 of Auroux, *A stable
classification of Lefschetz fibrations*, Geometry & Topology 9 (2005). No
novelty is claimed for the abstract identity.

## 4. The three length-7 factorizations

Factors are listed in the exact left-to-right order printed in Section 4.

### 4.1 Baykur-Korkmaz (Huang equation (1))

```text
BK = [t_e, t_{x_1}, t_{x_2}, t_{x_3}, t_d, t_{B_2}, t_C]
product(BK) = 1.
```

The separating curves are `e,d,C`; the nonseparating curves are
`x_1,x_2,x_3,B_2`. This type assignment is also forced by Huang's conjugation
identities in Figure 8 and the Hamada types below.

### 4.2 Hamada (Huang equation (2))

```text
H = [t_alpha, t_D, t_sigma, t_E, t_gamma, t_F, t_G]
product(H) = 1.
```

The separating curves are `alpha,sigma,gamma`; the nonseparating curves are
`D,E,F,G`.

### 4.3 Xiao (Huang equation (3))

```text
X = [t_{tilde(P)}, t_{tilde(R_3)}, t_{tilde(Q_3)},
     t_{tilde(R_2)}, t_{tilde(Q_2)}, t_{tilde(R_1)},
     t_{tilde(Q_1)}]
product(X) = 1.
```

The separating curves are `tilde(Q_1),tilde(Q_2),tilde(Q_3)`; the
nonseparating curves are `tilde(P),tilde(R_1),tilde(R_2),tilde(R_3)`.

## 5. Algebraically specified curve data

The following are literal formulas from Section 5. Here an expression such as
`g(c)` is an action on a curve, while a bare Greek or Latin curve symbol in a
word denotes its Dehn twist.

```text
alpha = t_4^-1 t_3^-1(sigma)
D     = t_2 t_1^2 t_2(c_3)
E     = t_4^2 t_1^-2 t_2^-1(c_3)
F     = (t_3 t_4)^-3(c_2)
G     = t_4^-2 t_1^2 t_2(c_3)

t_sigma = (t_1 t_2)^6
t_gamma = (t_3 t_4)^6
```

Accordingly, every Hamada *mapping-class factor* has an algebraic word in the
standard chain generators. For example, if `g=t_4^-1 t_3^-1`, then
`t_alpha = g t_sigma g^-1`.

Huang also explicitly states the following cross-factorization identities.
They are geometric claims illustrated in Figures 8 and 9 and must be checked
against independently encoded curves rather than treated as consequences of
similar drawings.

```text
phi = t_1^-2 t_5

phi(e)   = gamma
phi(x_1) = F
phi(x_2) = G
phi(d)   = alpha
phi(B_2) = D
phi(C)   = sigma

Z = phi(x_3)                         (upstairs on Sigma_2)
t_sigma^-1 t_D^-1 t_alpha^-1(Z) = E (upstairs on Sigma_2)

z = p(Z)                             (downstairs on S_{0,6})
t_{bar(alpha)}^-2(z) = z'
w_{bar(D)}^-1(z') = z''
t_{bar(sigma)}^-2(z'') = bar(E)

tilde(R_3) = D
tilde(Q_3) = sigma
tilde(R_2) = F
tilde(R_1) = G
tilde(Q_1) = alpha
t_sigma^-1 t_D^-1(tilde(P)) = E
t_F(tilde(Q_2)) = gamma
```

In composite actions, the rightmost map acts first. The symbols `Z` and `z`
must not be conflated: `Z` is a genus-2 curve and `z=p(Z)` is its quotient.
On `S_{0,6}`, the actions of a separating `t_alpha` or `t_sigma` become squared
Dehn twists, exactly as the labels in Figures 8 and 9 show. Figure 9 itself has
a source-level notation inconsistency: its inputs omit bars (`P,R_i,Q_i`) but
its outputs carry bars. The use of `w_{R_i}` and `t_{Q_i}^{-2}` makes clear that
the entire calculation in that figure is downstairs.

## 6. Huang's two displayed equivalence paths

These are the target certificate skeletons, not substitutes for checking the
curve identities in Section 5.

### 6.1 Baykur-Korkmaz to Hamada

Global conjugation of `BK` by `phi=t_1^-2 t_5` gives

```text
[gamma, F, G, Z, alpha, D, sigma].
```

Three inverse Hurwitz moves, each at the current `Z` position, move
`alpha,D,sigma` left across it and transform the upstairs curve to `E`. Figure
8 checks the corresponding quotient images `z,z',z''`:

```text
[gamma, F, G, alpha, D, sigma, E].
```

A left cyclic permutation by three positions gives `H`.

### 6.2 Xiao to Hamada

After the five stated identifications, `X` is

```text
[tilde(P), D, sigma, F, tilde(Q_2), G, alpha].
```

Two inverse Hurwitz moves move `D,sigma` left across `tilde(P)` and produce
`E`. One forward Hurwitz move on `(F,tilde(Q_2))` produces `(gamma,F)`:

```text
[D, sigma, E, gamma, F, G, alpha].
```

A left cyclic permutation by six positions gives `H`.

## 7. Section 5 word language and relation registry

Section 5 suppresses `t` and writes digits `1,...,4` for the twists
`t_1,...,t_4`. Parentheses denote grouping and powers denote repeated word
concatenation, not a new generator. Named auxiliary curves/words are

```text
G'      = t_4^2(G) = t_1^2 t_2(c_3)
alpha'  = t_4(alpha) = t_3^-1(sigma)
alpha'' = (t_1^2 t_2)^-1(alpha') = t_2^-1 t_3^-1(sigma)
W       = 43211234
W'      = 321123
```

### 7.1 Complete displayed equality chain

The four unnumbered displays on PDF pages 6-7 are transcribed below. Spaces
and parentheses expose the blocks Huang highlights or moves; juxtaposition is
still group multiplication.

```text
I = alpha D (12)^6 E (34)^6 F G
  = alpha D (12)^3 211 211 E 44 3443 (34)^3 F G
  = alpha D (12)^3 (211)(44)3(211)(3443)(34)^3 F G
  = alpha D 2112 11(211)(44)3(211)(3443)2(34)^3 G
  = alpha(2112)3(11)21144321134432(344344)G
  = alpha211231121144321134432(3443)G'44
  = alpha'42112311211443211344323443G'4

I = alpha'42112311211443211344323443G'4
  = alpha'(11211243)211443211344323443G'4
  = alpha''(11243)211443211344323443G'4(112)

I = alpha''(11243)211443211344323443G'4(112)
  = alpha''(11243)211443211344323443(112)34
  = 1124321144321134432(11)3443234alpha''
  = 1124321144321134432113442324alpha''
  = 2112432114432113443211344234alpha'
  = 211243211443211344321134(2343)alpha'
  = 3211243211443211344321134234(12)^6
  = 32112432114432113443211(23423)(12)^6
  = 321124321144321134W23(12)^6

I = 321124321144321134W23(12)^6
  = 3211243211(44321134)(23)W(12)^6
  = 3211243211(23433211)23W(12)^6
  = 32112W3321123W(12)^6
  = 321123321123WW(12)^6
  = W'W'WW(12)^6
  = (1234)^10
  = I.
```

The penultimate equality is cited to the start of Baykur-Korkmaz Section 3.2;
the last is the capped 4-chain relation. They remain distinct certificate
steps.

### 7.2 Relation registry

The verifier's relation registry may contain only explicitly named or
explicitly derived instances of:

1. free reduction `i i^-1 = 1 = i^-1 i`;
2. braid relations `i(i+1)i = (i+1)i(i+1)` and their inverse/contextual
   forms;
3. commutations `i j = j i` for `|i-j| >= 2`;
4. conjugation/naturality `t_{g(c)} = g t_c g^-1`;
5. cyclic rotation of a word already asserted equal to `I`; this is not a
   literal equality rule for arbitrary products;
6. the two 2-chain substitutions `sigma=(12)^6` and `gamma=(34)^6`;
7. the fact that `W` fixes `c_1,c_2,c_3`, hence commutes with `1,2,3`;
8. the cited Baykur-Korkmaz terminal identity
   `W' W' W W (12)^6 = (1234)^10`;
9. the 4-chain relation giving `(1234)^10=I` in the relevant capped
   genus-2 surface.

Items 7 and 8 need their own independent algebraic checks or must remain
clearly marked external assumptions. A generic "words look equivalent"
rewrite is forbidden. Every Section 5 line transition must record its exact
source word, target word, relation name, occurrence/position, substitution,
and an independent exact equality result.

Implementation status: the certificate embeds the complete versioned relation
registry `huang-hurwitz/section5-relation-registry/v1`. Items 7 and 8 are
checked as raw `B_5` equalities by the faithful Artin action; item 9 is checked
only in the explicitly named genus-2 capped four-chain quotient.

## 8. Figure-only data and translation assumptions

### 8.1 Classification

- The standard chain `c_1,...,c_5` is named in text but its embedding and the
  precise quotient arcs are supplied by Figure 1.
- The seven Baykur-Korkmaz curves and quotient images are supplied by Figure 3.
  Figure 8 supplies additional claimed images under `phi`.
- Hamada has the algebraic descriptions in Section 5; Figure 4 is a geometric
  drawing of those curves, not the only specification.
- Xiao's original planar curves are supplied by Figure 5. The branch-point
  isotopy is supplied by Figure 6. The standardized quotient curves and chosen
  lifts are supplied by Figure 7. The two nontrivial transformations are
  supplied by Figure 9 and stated in the prose.
- Figures 2 and 5 color three of the six branch points red and three black. The
  red branch points lift to distinguished ramification/section points. Their
  color is irrelevant to equality in unmarked `Mod(Sigma_2)`, but their
  identity matters for the claimed lift to `Mod(Sigma_2^3)`.

### 8.2 Assumptions required before a drawing becomes combinatorial data

Every curve-data file derived from a figure must state all of the following.

1. The orientation of the page model for `S_{0,6}` and whether the omitted
   point at infinity is fixed.
2. A stable numbering of all six branch points, including the three colored
   red in Figures 2 and 5. In a standardized row, the default proposal is
   left-to-right `1,...,6`, but this is not accepted until checked consistently
   across Figures 1 and 3-9.
3. Which endpoints of a blue path are branch points. A path ending at a branch
   diamond (black or red) is an arc endpoint; a blue closed path disjoint from
   all diamonds is a closed curve. Near-coincidence in a raster image is not
   enough.
4. Which crossings are actual intersections and which are planar over/under
   drawing artifacts. The source PDF contains vector paths but no topological
   crossing metadata.
5. The isotopy class relative to all six marked points, including whether a
   path passes above, below, or around points not incident to it. Metric shape
   and visual closeness carry no meaning.
6. The orientation convention selecting the *right* half-twist about an arc.
7. For a closed quotient curve, which complementary puncture set it encloses;
   on a sphere the two complementary descriptions refer to the same curve.
8. For Figure 6, the full ambient isotopy (or induced braid) tracking all branch
   points and every Xiao curve. Matching the final point layout alone does not
   determine that braid.
9. For a lift to `Sigma_2`, the chosen double cover, sheet convention, and how
   solid/dotted portions of the genus-2 drawings cross the branch cuts. A lift
   is not certified merely because it resembles another drawn curve.
10. Whether isotopies fix the three red branch points and their lifted
    ramification/section points. This must be declared when making statements
    in `Mod(Sigma_2^3)`.
11. The source and status of every cross-label identification such as
    `tilde(R_3)=D`: textual theorem input, exact coordinate equality, or an
    unverified manual transcription.
12. A second check (another exact representation or a human-reviewed path
    description) for every manual figure transcription used in a theorem
    certificate.

Until these assumptions are discharged, figure encodings are tagged
`geometric_assumption`, and results depending on them are not classified as
fully formal theorems.

## 9. Verification levels

Every command and generated report must classify claims into exactly one of
these evidence levels:

1. `formal`: proved by Lean from abstract group axioms;
2. `exact_external`: checked by an exact group/curve representation outside
   Lean, with representation and version recorded;
3. `bounded_search`: established only inside explicitly reported finite bounds;
4. `assumption`: supplied geometrically or textually and not independently
   checked;
5. `conjecture`: neither proved nor exhaustively checked.

Numerical agreement, raster-image similarity, or failure to find a
counterexample is never promoted to `formal` or `exact_external`.

## 10. Search semantics and closure certificates

The bounded search may compare factorizations with an arbitrary common total
product when the move set contains only forward and inverse Hurwitz moves.
Those moves preserve the total literally. The current cyclic-search interface
is restricted to identity factorizations; it must not silently use cyclic list
rotation for a nonidentity total, even in a special case where that total is
central.

For every expanded state, the exhaustive engine generates every declared move.
Canonical-state deduplication may merge paths but must retain every predecessor
edge arriving at the state's shortest depth when all geodesics are requested.
A shortest-path count is exact only when neither directional state cap was
reached.

A frontier-closure certificate records the encoded endpoints, the exact move
set and directional depth split, state and edge counts for every expanded
layer, and SHA-256 commitments to the full exact canonical keys and labeled
edges. Hashes do not decide equality. Verification decodes the endpoints,
regenerates every state and edge with the exact group model, and compares the
complete deterministic certificate. A negative bound is certified only if the
two regenerated frontiers have no meeting state with combined depth at most the
declared bound and neither frontier was truncated.

## 11. Text-only substitution-transport application

This application is independent of Huang's figure encodings. Baykur--Korkmaz,
*Small Lefschetz fibrations and exotic 4-manifolds*, arXiv:1510.00089v2,
textually define the following positive factorizations of `t_delta` in
`Gamma_2^1`:

```text
W_1 = e x_1 x_2 x_3 d c x_4,
W_2 = B_0 B_1 B_2 c B_0 B_1 B_2 c,
W_3 = e x_1 x_2 x_3 d (c_1 c_2)^6 x_4,
W_4 = B_0 B_1 B_2 c B_0 B_1 B_2 (c_1 c_2)^6.
```

The same text supplies the standard 2-chain relation

```text
(t_c1 t_c2)^6 = t_c.
```

It publishes `hat(W)_6=W_4W_1`. Put

```text
R = B_0 B_1 B_2 c B_0 B_1 B_2,
P = e x_1 x_2 x_3 d,
Q = x_4,
x = t_c,
E = (t_c1,t_c2)^6.
```

Then `product(E)=x` and the source-level comparison is

```text
W_4 W_1 = R E P x Q,
W_2 W_3 = R x P E Q.
```

Section 3.7, with `(k,n,m)=(12,5,1)` and offset 7, gives an ordered
77-move pure-Hurwitz replay. The certificate is checked in the universal
one-relator presentation

```text
<R,P,Q,x,e_1,...,e_12 | e_1...e_12=x>,
```

which becomes a free group after eliminating `e_12`. Thus the equality model
is faithful for precisely the stated hypothesis; it is not a lossy quotient of
the mapping class group.

Since every `W_i` has central product `t_delta`, an additional 133 forward
moves exchange `W_1` and `W_4`. This gives a 210-move replay from the survey's
ordering `W_1W_4` to `W_2W_3`. Neither replay is claimed geodesic.

Claim levels:

- `formal`: Lean computes the specialized 77-move replay in the universal free
  group and proves its total product is preserved;
- `exact_external`: the general block generator and the 210-move ordered
  certificate;
- `exact_external`: the application after specializing the published textual
  words and standard 2-chain relation;
- `conjecture`: absence of an earlier published statement of this particular
  comparison. A negative literature search is not a novelty proof.

The corresponding genus-two Lefschetz fibrations are therefore isomorphic
with their distinguished section of self-intersection `-2`. This interpretation
uses pure Hurwitz equivalence only; it does not depend on a bounded search or
on the conditional Xiao/Hamada figure transcriptions.

## 12. Embedded W-family decomposition systems

For `m>=1` and `0<=r<=m`, put

```text
D_(m,r) = W1^(m-r) W2^r W3^r W4^(m-r).
```

The arbitrary-W classification places all `D_(m,r)` for fixed `m` in one
pure-Hurwitz class in `Gamma_2^1`.  Their literal block boundaries prescribe
path-shaped iterated fiber sums with `2m` capped summands and `2m-1` necks.
The four capped summand Euler characteristics are

```text
e(W1)=3, e(W2)=4, e(W3)=14, e(W4)=15.
```

For a fiber-sum neck system `Y`, let `P_v` be a connected component of its
complement and `d_v` its number of boundary components.  Capping every
boundary by `Sigma_2 x D^2` gives

```text
e(X_v) = e(P_v) + d_v e(Sigma_2) = e(P_v) - 2 d_v.
```

An arbitrary diffeomorphism of pairs `(X,Y) -> (X,Y')` permutes complement
components and preserves both `e(P_v)` and `d_v`.  Therefore the cut-and-cap
Euler multiset is an ambient-diffeomorphism invariant.  For `D_(m,r)` it is

```text
{3^(m-r), 4^r, 14^r, 15^(m-r)}.
```

Its multiplicity of `4` recovers `r`.  After transporting the native neck
systems through the section-preserving fibration isomorphisms, the same fixed
fibration consequently contains `m+1` systems not related by any ambient
diffeomorphism. This proves inequivalence of the full systems. The refinement
below classifies the individual necks occurring in these displayed systems;
it does not classify arbitrary fiber-sum hypersurfaces, gluing-map double
cosets, or all decompositions of `X_m`.

Claim levels:

- `exact_external`: the cut-and-cap formula and ambient-pair invariant;
- `exact_external`: the pairwise inequivalence theorem, conditional only on
  the already source-locked W theorem and standard factorization
  correspondence;
- `bounded_search`: the independent enumeration for `m=2,3,4`;
- `assumption`: published summand identifications and the standard geometric
  factorization/fiber-sum correspondence;
- `conjecture`: novelty of the exact unbounded W-family application.

For an individual path edge `(r,j)`, cutting only that neck and formally
capping both sides defines the unordered Euler/signature pair of the two
sides. Since

```text
e=n+s-4,  -5 sigma=3n+s,
```

this invariant recovers the unordered side-type pair. Across all native
`D_(m,r)` systems, two individual necks have the same invariant exactly when
they are the same occurrence or belong to one of the common-prefix/suffix
families

```text
{(r,j): 0<=r<=m-j},       1<=j<m,
{(r,2m-j): 0<=r<=m-j},   1<=j<m.
```

The recovered `(n,s)` data do not determine the boundary exponent `k` for an
arbitrary W-word: `W3^3` and `W2^2 W4^2` both have `(n,s)=(48,6)` but have
`k=3` and `k=4`. At every collision listed above, however, the literal common
side and the fixed total block count force equal sidewise `(k,n,s)` triples.
The arbitrary-W classification is then applied separately to the two sides.
The move sequences are supported in the two factor intervals and geometrically
in disjoint critical-value disks separated by the chosen circle, so no Hurwitz
move crosses the chosen neck and the induced section-preserving isomorphism is
fixed near that circle. Therefore the
`(m+1)(2m-1)` occurrences have exactly `(m+1)^2-2`
ambient-diffeomorphism orbits, and each single system has `2m-1` pairwise
inequivalent necks. The finite audit through `m=6` is `bounded_search`; the
general cut-and-cap and sidewise-Hurwitz proof is `exact_external` with the
standard geometric correspondence recorded as `assumption`.

## 13. Genus-two Kodaira-dimension-one rigidity

For a relatively minimal genus-two Lefschetz fibration of type `(n,s)`, the
standard Euler and hyperelliptic signature formulas give

```text
c1^2 = (n+7s-40)/5.
```

A nontrivial fiber sum is minimal. If its symplectic Kodaira dimension is one,
then `c1^2=0`, hence the total satisfies `n+7s=40`. Every nontrivial genus-two
summand satisfies `n_i+7s_i>=20` by the source-locked Baykur--Korkmaz
constraints. Therefore a decomposable example has exactly two summands and
both attain equality. The remaining exact integer constraints leave only

```text
(n_i,s_i) = (6,2) or (20,0).
```

Consequently the total type admits exactly one summand-type multiset:

```text
(12,4) -> (6,2)+(6,2)
(26,2) -> (6,2)+(20,0)
(40,0) -> (20,0)+(20,0).
```

Baykur--Korkmaz Proposition 9 fixes the diffeomorphism types of the total
spaces for both possible summand types. This proves rigidity only up to the
diffeomorphism-type multiset of summands. It does not rule out different
fibration structures, gluing double cosets, or embedded neck systems with the
same summands, and it does not address higher fiber genus.

Claim levels:

- `exact_external`: the finite integer classification and its symbolic
  inequality proof;
- `assumption`: the published genus-two constraints, minimality theorem, and
  summand total-space identifications;
- `conjecture`: novelty of this packaged rigidity observation.

## 14. Matsumoto type-`(12,4)` self-sum gluing audit

Update 2026-10-20: Section 27 supersedes this section's older open status
for k=[1234554321,t1]. It is now proved to lie in the raw pure-Hurwitz
stabilizer, hence in the pointed stabilizer, while still outside the
factor subgroup. The older finite nonmembership obstruction is unchanged.

The source-locked Matsumoto block is

```text
F = W2 = (B0 B1 B2 c)^2 = t_delta in Gamma_2^1.
```

In raw `B_6`, using Korkmaz's textual definitions specialized to `g=2`,

```text
B0 = (1234) 5 (1234)^-1,
B1 = (1123) 4 (1123)^-1,
B2 = (2112) 3 (2112)^-1,
c  = (21)^6.
```

The first four factors have product the Garside half twist `Delta`, and the
eight-factor total is the central full twist `Delta^2`. After capping it is the
identity in the closed genus-two mapping class group. The half product is not
the hyperelliptic involution: on integral homology it acts as `(-I_2,I_2)` in
the lattice/orthogonal basis below.

Capping the one boundary component while retaining its center gives the
pointed group

```text
G = Gamma_2^1 / <t_delta> = Gamma_(2,1).
```

The central ambiguity does not affect factorwise conjugation. Define the
pure-Hurwitz factorization stabilizer

```text
A_F = {phi in G : F^phi ~_H F}.
```

For chain words the pointed capping map is checked in an actual mapping-class
representation:

```text
q_p : B_6 -> Gamma_(2,1),  sigma_i |-> t_i.
```

It is obtained by lifting to `Sigma_2^2`, capping both boundary components,
retaining one cap center, and forgetting the other. The exact flipper
`S_2_1` chart uses the standard five-chain `(f,a,b,c,d)` and reverses
flipper's documented left-twist sign so positive project letters are right
twists. For

```text
z=(12345)^6, r=1234554321,
```

the checker gives

```text
q_p(z)=1, q_p(r)!=1, q_p(r^2)=1, q_p([r,sigma_1])!=1.
```

The commutator dies after forgetting the marked point. Likewise the closed
three-chain relator `(123)^4 5^-2` is nontrivial pointedly and trivial after
forgetting. These equalities calibrate the intermediate model; they do not
assert a complete presentation of `ker(q_p)`.

For labeled, section-preserving, fibration-preserving native fiber-sum cuts,
the gluing parameters are classified by the ordinary double quotient

```text
A_F \ G / A_F.
```

This is not a classification under arbitrary ambient diffeomorphisms of the
total four-manifold. When the identical sides are unlabeled, one must also
allow side exchange, represented after fixing the symmetric convention by
inversion of the gluing class.

The three nonseparating vanishing-cycle classes in the ordered basis
`(a1,b1,a2,b2)` are

```text
[B0]=(0,1,0,1), [B1]=(1,1,1,1), [B2]=(1,0,1,0).
```

They span the primitive rank-two lattice

```text
L={(x,y,x,y): x,y in Z}.
```

Let `rho:G->Sp(4,Z)` be the homology representation. Exact Hurwitz
certificates and an integral matrix proof give

```text
rho(A_F) = Stab_Sp(4,Z)(L)
         = {(A,D) in SL(2,Z)^2 : A=D mod 2}
```

in the rational basis
`(a1+a2,b1+b2,a1-a2,b1-b2)`. The proof uses the factor stabilizers
`B0,B1,B2` to generate `(Gamma(2),I)` and the two exact stabilizers
`t1 t5,t2 t4` to generate diagonal `SL(2,Z)`. The permutation image is also
exactly the order-48 normalizer `C2 wr S3` of
`{{0,5},{1,4},{2,3}}`.

For the twisted self-sum `F F^phi`,

```text
H1(X_phi;Z) = Z^4 / (L + rho(phi)L).
```

If its free rank is two, as for the untwisted sum, primitivity forces
`rho(phi)L=L`. Homology-image saturation then lets the gluing double coset be
represented by a Torelli element. This is a reduction to the Torelli kernel of
`A_F`, not a proof of a second same-total neck or an ambient inequivalence.

Put `J=B0 B1 B2 c` after forgetting the section point. Exact closed
mapping-class equality gives

```text
J^2=1 and [J,B0]=[J,B1]=[J,B2]=[J,c]=1.
```

If two adjacent factors commute with `J`, both their forward and inverse
Hurwitz transforms also commute with `J`. Thus factorwise membership in
`C_Gamma2(J)` is a pure-Hurwitz invariant. For the targeted separating
Torelli twist `d=(43)^6`, the eight conjugated factors have centralizer
pattern

```text
(true,false,false,false)^2.
```

It follows exactly, not from bounded search, that

```text
d notin A_F,
A_F d A_F != A_F,
F^d is not pure-Hurwitz equivalent to F,
F F^d is not pure-Hurwitz equivalent to F F.
```

In the pointed group, `J` and every factor lie in `A_F`. Hence the four
commutators `[J,f_i]` are certified elements of `A_F intersect I_(2,1)`.
The independent `Out(F_4)` cover model identifies their pushing loops
exactly as the inverse vanishing loops. It does so by checking all four
generator images in

```text
pi_1(Sigma_2)=<x1,x2,x3,x4 |
  x1 x2^-1 x3 x4^-1 x1^-1 x2 x3^-1 x4>
```

with the symmetrized Dehn word algorithm. The candidate `k=[r,t1]` pushes
the loop `x2 x1^-1`, whose image in the vanishing-cycle quotient `Z^2` is
`(1,0)`; every certified inverse-vanishing loop maps to zero.

For an independent subgroup obstruction, take degree-two Magnus
automorphisms of `F_4` modulo `3` and quotient by all `3^4` inner states. A
complete finite subgroup closure has exactly `216` states. The image of `k`
is not in the subgroup generated by the four factor images, proving

```text
k notin M=<B0,B1,B2,c>.
```

The same quotient shows that `k` normalizes the projected `M`; it therefore
does not prove `k notin A_F`. The larger stabilizer-membership question
remains open.

Finally, the pointed and ambient gluing questions must be separated. If a
gluing map is changed by a Birman point push, its unmarked fiber map is
isotopic to the original. Isotopy extension across a fiber-boundary collar
gives a fiber-preserving diffeomorphism carrying the native seam to the
native seam. Point-push classes can change how chosen sections are spliced,
but they cannot give ambiently distinct unsectioned native necks. This is the
geometric role of the point-push-conjugated self-sums studied by
Lee--Servan.

The closed normalizer branch admits a stronger structural stop theorem.  In
the closed group put

```text
H=<B0,B1,B2,c>, J=B0 B1 B2 c,
A_F^closed={phi in Gamma_2 : F^phi ~_H F}.
```

The exact word has `J^2=1`, reverses the five-chain, and acts by `(-I,I)` on
the two rational homology blocks.  Hence it is the elliptic involution for a
double cover `p_2:Sigma_2->T^2` branched at two points.  For the action on the
quotient torus after forgetting the branch points,

```text
lambda:C_Gamma2(J)->Mod(T^2)=SL(2,Z),
```

Kapari's closed-centralizer generators, translated to the project's
right-twist convention, are

```text
J, A=t1 t5, B=t2 t4, C=t3,
D=t1 t2 t3 t4 t5 t5 t4 t3 t2 t1.
```

Ghaswala's presentation of `LMod_p2(T^2,{two points})` shows that
`ker(lambda)` is normally generated upstairs by

```text
J, C A^-2, D (A B)^-3.
```

Faithful closed equality gives

```text
C A^-2       = c^-1 B2^-1,
D (A B)^-3   = c^-1,
(A B)^6      = c^2.
```

The short Hurwitz certificates for `A,B,C`, together with centrality for
`D` and factorwise centrality for `J`, prove that `H` is normal in
`C_Gamma2(J)`.  Therefore

```text
H=ker(lambda).
```

For the center calculation one must not identify `H/<J>` with the full
Birman kernel.  Rather,

```text
P=ker(Mod(T^2,{two points})->Mod(T^2))
  =B_2(T^2)/Z(B_2(T^2))=C2*C2*C2,
K=H/<J>=ker(LMod_p2(T^2,{two points})->Mod(T^2)),
[P:K]=4.
```

Every nonidentity element of `P` has virtually cyclic centralizer, whereas
`K` is finite index in the non-virtually-cyclic group `P`.  Thus `Z(K)=1`
and `Z(H)=<J>`.  A normalizer of `H` must preserve this center and therefore
centralize `J`.  Conversely, `H=ker(lambda)` is normal in `C_Gamma2(J)`.
The factorization-stabilizer certificates give the final identities

```text
N_Gamma2(H)=C_Gamma2(J)=A_F^closed,
N_Gamma2(H) intersect I_2 = H intersect I_2.
```

The Torelli gluing layer also has an intrinsic classification relative to the
untwisted fibration orbit. Put

```text
D=t1 t2 t3 t4 t5^2 t4 t3 t2 t1,
H_phi=<H,phi H phi^-1>.
```

The quotient-torus Birman kernel, Ghaswala's direct-product description, and
the pseudo-Anosov centralizer theorem give

```text
C_Gamma2(H)=<J,D> = C2 x C2,
C_Gamma2(H_phi)=<D> = C2 for every phi in I_2 minus H.
```

On the other hand, if `phi` lies in `H intersect I_2`, then the closed
factorization-stabilizer theorem gives `F^phi ~_H F`. Therefore

```text
for phi in I_2:
F F^phi ~_(Hurwitz plus global conjugation) F F
if and only if phi lies in H intersect I_2.
```

This classifies which closed Torelli conjugators return the untwisted
fibration orbit; it does not classify the twisted orbits pairwise.

For the separating-twist specialization put `d=(t4 t3)^6`. The faithful
closed genus-two model checks that `D` is central, `d` is Torelli, `[d,J]`
is nontrivial, and `d J d^-1` does not lie in `<J,D>`. Elementary Hurwitz
moves preserve the
subgroup generated by all factors, whereas simultaneous global conjugation
conjugates that subgroup.  Since the displayed centralizers have different
orders,

```text
F F^d is not equivalent to F F
under Hurwitz moves plus arbitrary simultaneous global conjugation.
```

Thus the two words describe nonisomorphic genus-two Lefschetz fibrations.
This does not distinguish their underlying smooth four-manifolds after the
fibrations are forgotten and does not put two necks into one fixed fibration.

The requested finite list of useful closed non-Birman Torelli normalizer
candidates is therefore empty.  Every such class already has a factor-word
lift in the pointed stabilizer; other lifts differ by the point-pushing
phenomena already dismissed for unsectioned native necks.  The full pointed
stabilizer and membership of `k` in it remain open, but they do not reopen
the closed normalizer search.  No full rigidity theorem or same-profile
ambient nonuniqueness theorem is claimed.

Claim levels:

- `exact_external`: the raw-`B_6` word checks, seven stabilizer replays,
  pointed capping representation, separating-partition orbit calculation,
  permutation image, integral homology image, Smith calculations, closed
  centralizer obstruction, exact pushing-loop identifications, and complete
  216-state class-two outer subgroup calculation; also the closed
  normalizer theorem, whose external inputs are Birman--Hilden, Kapari's
  generator theorem, Ghaswala's presentation, and Bellingeri--Godelle's
  torus-braid center calculation, with all source-word identifications and
  kernel identities checked exactly; and the intrinsic subgroup-centralizer
  obstruction, whose additional external inputs are the mapping-class
  subgroup and pseudo-Anosov centralizer theorems, with the concrete
  Klein-group intersection checked exactly;
- `assumption`: the standard sectioned factorization/fiber-sum and relative
  gluing correspondences and the standard collar-isotopy interpretation;
- `conjecture`: membership of `k` in the full `A_F`, diffeomorphism of the
  underlying four-manifolds in the `d` branch, and any exhaustive ambient-neck
  rigidity/nonuniqueness statement.

## 15. Infinite Matsumoto power twists

This section fixes the setup and evidence boundary for the pairwise
classification of the closed factorizations

```text
F=(B0 B1 B2 c)^2,
H=<B0,B1,B2,c>,
d=(t4 t3)^6,
W_n=F F^(d^n),
K_n=<H,d^n H d^-n>.
```

The exponent `n` is any integer.  Factorwise conjugation follows Section 3:
`F^g` has factors `g f_i g^-1`.  The equivalence relation allows elementary
Hurwitz moves and arbitrary simultaneous global conjugation in the closed
group `Gamma_2`.

The source words are exactly those of Section 14.  In particular, no new
figure-to-curve transcription is introduced.  The two separating twists

```text
c=(t2 t1)^6,
d=(t4 t3)^6
```

are positive two-chain boundary twists and lie in `I_2`.

### 15.1 The canonical Torelli lattice

Let `S` denote the set of integral symplectic splittings of
`H_1(Sigma_2;Z)`.  Mess's theorem gives a canonical equivariant
abelianization

```text
mu:I_2 -> A=Z[S],
mu(t_gamma)=e_(s_gamma)
```

for positive separating twists.  Canonicality means that two separating
curves with the same splitting have the same abelianization: they are related
by a Torelli element, hence their twists are conjugate inside `I_2`.  For
`g in Gamma_2`,

```text
mu(g x g^-1)=rho(g) mu(x).
```

This replaces the Lee--Servan Johnson target.  In genus two that target is
zero because `rank(Lambda^3 H/H)=4-4=0`.

### 15.2 The Matsumoto Torelli kernel

Put `J=B0 B1 B2 c`.  The source-locked quotient-torus calculation from
Section 14 gives

```text
P=C2*C2*C2,
K=H/<J>,
[P:K]=4,
```

and `K` is generated by the images of `B0,B1,B2`.  Kurosh gives
`K=F_r*(C2)^(star q)`.  Multiplicativity of Euler characteristic and the
three-generator bound give

```text
2r+q=6,
r+q<=3,
```

so `q=0`, `r=3`.  The chosen three lifts split the central extension and

```text
H=F(B0,B1,B2) direct-product <J>.
```

On the rational decomposition `L direct-sum L_perp`, the exact matrices give

```text
rho(H)=R=Gamma(2) on L and identity on L_perp,
rho(B0)|L=U^2,
rho(B2)|L=T^2,
rho(J)|L=-I.
```

Since `c=(B0 B1 B2)^-1 J` and
`Gamma(2)=<U^2,T^2,-I>=F2 direct-product C2`, it follows that

```text
H intersect I_2 = normal_closure_H(c).
```

If `O_c=R orbit s_c`, then

```text
mu(H intersect I_2)=Z[O_c].
```

### 15.3 The intrinsic subgroup invariant

For a normal subgroup `T` of a group `G`, `d in T`, and `N=H intersect T`,
the subgroup

```text
<H,d^n H d^-n> intersect T
```

is generated by `N` and the `H`-conjugates of

```text
a_h(n)=d^n h d^-n h^-1.
```

Applying `mu` gives

```text
mu(a_h(n))=n(e_(s_d)-e_(rho(h)s_d)).
```

For `O_d=R orbit s_d`, let `I(O_d)` be the augmentation-zero lattice in
`Z[O_d]`.  The exact formula is

```text
mu(K_n intersect I_2)=Z[O_c] direct-sum n I(O_d).       (15.1)
```

The direct sum and its invariance under conjugacy require the following
normalizer check.  The common rational fixed space of `R` is `L_perp`, so
every symplectic normalizer of `R` preserves `L` and `L mod 2`.  For an
unordered splitting `{Q,Q_perp}`, record the sorted pair

```text
{dim(Q mod 2 intersect L mod 2),
 dim(Q_perp mod 2 intersect L mod 2)}.
```

Using the source chain homology classes, the profiles are

```text
s_c: {0,0},
s_d: {1,1}.
```

Thus no normalizer exchanges `O_c` and `O_d`.  The exact Pluecker check shows
that `B2(s_d) != s_d`, so `I(O_d)` is nonzero and contains a primitive
difference.

### 15.4 Classification and scope

Hurwitz moves preserve the generated factor subgroup, and global conjugation
conjugates it.  Therefore equivalence of `W_m,W_n` forces conjugacy of
`K_m,K_n`.  Their homology images are both `R`, so a conjugator normalizes
`R`.  Equivariance of (15.1) and the two distinct splitting profiles then
force

```text
|m| I(O_d)=|n| I(O_d),
```

and hence `|m|=|n|`.

Conversely, global conjugation by `d^-n` sends `W_n` to `F^(d^-n) F`.
The two blocks have equal product, so the pure equal-product block shuttle
exchanges them and yields `W_-n`.  Therefore

```text
W_m ~_(Hurwitz plus global conjugation) W_n
if and only if |m|=|n|.                                (15.2)
```

The machine artifact `search/matsumoto_infinite_twists.json` checks every
concrete word and matrix above, the two unordered mod-two profiles, a moved
`d` splitting, explicit divisibility witnesses for `n=1,...,8`, and a
120-move sign-symmetry replay for each of those eight exponents.  It uses no
search.

Claim levels:

- `exact_external`: equation (15.2), relying on the ordinary Kurosh theorem,
  Mess's theorem, the prior source-locked quotient-torus calculation, and the
  exact concrete audits;
- `assumption`: the standard passage from generalized Hurwitz classes of
  positive identity factorizations to oriented Lefschetz-fibration
  isomorphism classes;
- `exact_external` (proved separately in Section 16.8b): the underlying
  unmarked smooth four-manifolds are all orientation-preservingly
  diffeomorphic to `X_0=E(1,1)`;
- `conjecture`: whether those diffeomorphisms preserve any displayed
  fibration, section, fiber-sum neck, or surgery torus; also any novelty claim.

## 16. Matsumoto power-twist total spaces

Let `X_n` denote the smooth total space prescribed by `W_n` in Section 15.
The total-space audit uses the same source words and introduces no new
figure-to-curve transcription.

### 16.1 Adjacent surgery convention

The identity

```text
(F^(d^n))^d = F^(d^(n+1))
```

is interpreted using the conjugation convention of Section 3.  Since `d` is
the single separating Dehn twist supplied by the two-chain relation,
Baykur--Korkmaz's partial-conjugation theorem realizes `X_(n+1)` from `X_n`
by one integral `+/-1` fibered Luttinger surgery.  The sign depends on the
local gluing convention and is not used.  This adjacent statement alone does
not imply a direct `+/-1/n` description from `X_0`; the all-integer local
gluing calculation recorded below supplies the fixed-complement description.

The fibered torus is

```text
T_n = d x gamma,
```

where `gamma` encloses the conjugated Matsumoto block, and the surgery curve
is the `d` direction.

### 16.2 Fintushel--Stern page-boundary negative control

The standard `M(1,1)#_Phi M(1,1)` model of Fintushel--Stern supports `Phi`
on one punctured-torus summand of the genus-two fiber.  The separating
boundary of that page is preserved by the periodic half-monodromy, so its
Dehn twist must commute with the half-monodromy.  In the source-locked
Matsumoto model the latter is

```text
J=B_0*B_1*B_2*c.
```

The exact closed checker gives

```text
all eight source factors commute with J,
[d,J] != 1.
```

Independently, the six-branch-point model puts the source support of `c` in
the transversal matching-normalizer orbit and the support of `d` in the
nontransversal orbit.  Thus `d` is not the standard punctured-torus page
boundary under this fibration identification.  This refutes only the direct
Fintushel--Stern capped-page/knot-surgery shortcut.  It does not rule out an
ordinary non-fibration-preserving diffeomorphism of the Matsumoto disk piece
and has no unstabilized homeomorphism or diffeomorphism consequence.

The adjacent Monden--Yabuguchi factorization has the form

```text
Phi(W)^2 * W^2,
Phi=t_(a_2)^-1*t_(a_1)^-1,
Phi^-6=(t_(a_1)*t_(a_2))^6=t_(page boundary).
```

For its genus-two Matsumoto specialization the aligned page boundary is the
source curve `c=(t_2*t_1)^6`, whereas the present family uses
`d=(t_4*t_3)^6`.  The exact sphere-braid model gives `i(c,d)=2`, and the
closed checker gives `[c,J]=1` but `[d,J]!=1`.  Hence their surface Kirby
cancellation does not move the standard page to the targeted page.  Moreover,
their Section 3.2 explicitly omits 2-handle framings and all 2-handles not
used for 1-handle cancellation.  Their theorem proves a handle decomposition
without 1- and 3-handles; it does not provide the framed relative boundary
extension required here.  This is an exact negative control on that published
method, not an obstruction to a different changed-handlebody construction.

### 16.3 Identity-sum elliptic model and nonzero deck obstruction

Use the source branched-cover model

```text
M(1,1) -> T^2 x S^2
```

with branch set consisting of two horizontal tori and two vertical spheres.
The genus-two fiber is the double cover of `T^2` branched at two points, and
its deck involution is `J=B_0*B_1*B_2*c`.  In the identity double the deck
actions patch.  On the quotient, the two horizontal branch pairs concatenate
to four horizontal tori while corresponding vertical halves concatenate to
two vertical spheres.  Hence `X_0` is the resolved double cover of
`T^2 x S^2` branched over four horizontal tori and two vertical spheres.  The
projection to `T^2` is an elliptic fibration with two `I_0^*` fibers, so

```text
X_0 is diffeomorphic to E(1,1).
```

Here `E(1,1)` denotes the standard relatively minimal elliptic surface over
`T^2` with holomorphic Euler characteristic one and no multiple fibers.
Equivalently it is `E(1)#_(T^2)(T^2 x T^2)`.

The exact `SB_6` normal coordinates of the downstairs support of `d` and its
`J`-image are

```text
delta    = (0,1,1,1,1,1,1,0,1,0,0,1),
J(delta) = (1,1,1,0,1,1,0,0,0,0,1,0),
i(delta,J(delta)) = 2.
```

Consequently `d^k` does not commute with `J` for any nonzero integer `k`:
otherwise naturality and equality of nonzero Dehn-twist powers would force
the two support curves to agree.  The full source monodromy centralizer is
`{1,J,D,JD}`.  Its elliptic involutions are `J` and `JD`; centrality of `D`
gives the same obstruction for `JD`, and the fact that `d` is Torelli rules
out cross-matching `J` with `JD` on homology.  Thus the standard elliptic
deck actions on the two Matsumoto pieces patch across the literal `d^k`
gluing exactly for `k=0`.

This does not prove that a nonzero `X_k` admits no unrelated elliptic
fibration or involution, and it has no unstabilized diffeomorphism consequence.

The obvious closed-pair Rokhlin-form obstruction is also unavailable.  In the
ordered basis `(A,B,E1,E2,E3,E4)` for
`Y=(S^2 x T^2)#4 CPbar^2`, with `A={pt}xT^2` and
`B=S^2x{pt}`, one has

```text
[Sigma]              = (2,1,-1,-1,-1,-1),
[Sigma] mod 2        = (0,1, 1, 1, 1, 1),
PD(w_2(Y)) mod 2     = (0,0, 1, 1, 1, 1),
H_1(Y;Z_2)           = (Z_2)^2.
```

Thus the fiber embedding is not characteristic; the class `A` is the direct
witness `[Sigma].A=1 != A.A=0 mod 2`.  Both this and the nonzero ambient
`H_1` violate the hypotheses of the Rokhlin quadratic form used in the
source-locked Lawande--Saha criterion.  Independently, `d` is separating and
acts trivially on `H_1(Sigma_2;Z_2)`, so a quadratic-refinement obstruction
depending only on that action could not distinguish its powers.  This is only
an applicability audit: it neither proves nor disproves extension of `d^n`
over `(Y,Sigma)`.

Ordinary exterior-group data also collapse.  For
`Y^circ=Y\int(nu(Sigma))`, the Lefschetz presentation gives
`pi_1(Y^circ)=Z^2` with fiber-generator images

```text
x1 -> (0,0), x2 -> (1,0), x3 -> (0,1), x4 -> (-2,1).
```

The normal meridian bounds the punctured `(-1)`-section and maps to zero.
The exact pointed action of `d` preserves all four quotient images.  Hence
precomposing the peripheral inclusion by `d^n` leaves the homomorphism to
`pi_1(Y^circ)` unchanged for every `n`.  This rules out only an obstruction
from the exterior group plus its ordinary peripheral map; it is not an
extension theorem and does not exhaust smooth peripheral data.

The exact relative Laurent-chain screen also collapses.  With `H` the
homotopy-intersection matrix, `A` the three-row Matsumoto relator matrix, and
the already recorded square-zero generators `N_left`, `N_right`, and `M`,

```text
J_left(d^n)  = I+n*N_left,
J_right(d^n) = I+n*N_right,
J_left(d^n)*H*transpose(J_right(d^n)) = H,
A*J_left(d^n) = (I+n*M)*A.
```

Thus the encoded `Z[Z^2]` surface pairing and relator module are preserved.
This is a chain equivalence only.  The fixed-handlebody parity theorem blocks
its promotion to the displayed framed 2-handle-slide sequence, and no smooth
extension follows.

### 16.4 Exact slope and complement checks

In the cover basis from Section 14, the Matsumoto disk-piece quotient is

```text
x1 -> (0,0), x2 -> (1,0), x3 -> (0,1), x4 -> (-2,1).
```

The downstairs even orbifold word `(3,4,5,3,4,5)` lifts exactly to

```text
d_curve = (3,-4,-1,2,-3,4,-2,1),
```

and its quotient image is `(0,0)`.  A parallel copy of the surgery slope is
therefore nullhomotopic in a Matsumoto disk-piece and can be chosen disjoint
from `T_n`.

The torus `T_n` is nullhomologous: `d` bounds a once-punctured torus `S` in
the fiber, the full block has identity boundary monodromy, and
`boundary(S x gamma)=T_n`.  If

```text
C_n = X_n minus int(nu T_n),
```

the pair exact sequence and Thom isomorphism give

```text
0 -> Z<mu_T> -> H1(C_n) -> H1(X_n)=Z^2 -> 0,
H1(C_n)=Z^3.
```

Thus inclusion of the complement is not an isomorphism even on `H1`.  Any
stabilization theorem requiring a complement-`pi1` isomorphism is inapplicable
as stated.

The local Luttinger maps give a single fixed-complement family, not merely
adjacent surgeries.  Fix `T=d x gamma` in the exponent-zero member and choose
the coorientation so that the positive shear inserts `d`.  On the ordered
boundary basis `(mu_T,d)`, the coefficient-`n` map is

```text
phi_n = [[1,0],[n,1]],
phi_m*phi_n=phi_(m+n),
phi_n(mu_T)=mu_T+n*d.
```

The ADK fibered local model therefore gives

```text
X_n=X_0(T,d,n)=(X_0)_(T,d)(1/n).
```

Here `n=0`, equivalently `1/0`, denotes the original meridional filling.
Reversing the coorientation reverses every exponent and does not change the
family.

The complement is nonspin.  A genus-one component of a reducible Matsumoto
singular fiber is disjoint from `T_n` and has square `-1`.

### 16.5 One-stable theorem

For an adjacent integral surgery, split the five-dimensional round 2-handle
trace into a 2-handle and a 3-handle.  The lower loop-surgery circle is `d`,
which is nullhomotopic in the common complement.  The upper circle is the old
meridian `mu_T`.  The `+/-1` filling relation is

```text
mu_T^(+/-1) d = 1,
```

so `mu_T` is nullhomotopic in the surgered manifold as well.  The odd surface
in the common complement removes the twisted-versus-untwisted loop-surgery
framing ambiguity on both sides.  Hence

```text
X_n # (S^2 x S^2) = X_(n+1) # (S^2 x S^2)
```

up to orientation-preserving diffeomorphism.  Iteration gives

```text
X_m # (S^2 x S^2) = X_n # (S^2 x S^2)
```

for every pair of integers `m,n`.

The canonical adjacent surgery trace itself is not an `h`-cobordism.  By the
round-handle decomposition it has one relative 2-handle and one relative
3-handle, and their algebraic incidence is zero (although their geometric
intersection number is two).  Hence its ordinary relative Morse complex is

```text
0 -> Z --0--> Z -> 0
```

in degrees 3 and 2.  In particular, both `H_3(V_n,X_n;Z)` and
`H_2(V_n,X_n;Z)` are `Z`.  The trace is therefore neither an `h`-cobordism
nor an `s`-cobordism.  This is the one-round-handle specialization of
Baykur--Sunukjian's proposition that an `h`-cobordism of closed
4-manifolds cannot admit a round-2-handle decomposition.  The two
nullhomotopic attaching circles prove the middle-level one-stabilization
statement above; they do not change this relative-homology calculation.

Consequently, the `s`-cobordism-based Gabai--Huang cancellation argument
cannot be applied to this canonical trace: its algebraically
cancelling-sphere hypothesis is absent.  This does not exclude a different
smooth `s`-cobordism between the same endpoints, nor does it exclude a direct
comparison of the two sphere-surgery descriptions in the common middle
level.

No abstract smooth-cancellation theorem used in the project removes the
single stabilization.  Kasprowski--Nicholson--Vesela's theorem for finitely
generated abelian fundamental groups concludes stable diffeomorphism, not
unstable diffeomorphism; their cancellation analysis is topological.  Khan's
virtually-abelian theorem is likewise topological and, for free-abelian rank
two, only reduces arbitrary stable homeomorphism to four stabilizing
`S^2 x S^2` summands.  These results are strictly weaker here than the
already proved actual homeomorphism and one-stable diffeomorphism.  They do
not justify cancelling the displayed `S^2 x S^2`.

For that direct comparison, let `B_n` be the lower loop-surgery belt sphere
in the common middle level `M_n`, and let `A_n` be the reverse upper
loop-surgery belt sphere (equivalently the original 3-handle attaching
sphere).  Sphere surgery on `B_n` and `A_n` recovers `X_n` and `X_(n+1)`,
respectively.  Both spheres have individual embedded transverse spheres,
because the two corresponding loop-surgery circles are nullhomotopic.

They also represent the same ordinary homology class up to orientation.  If
`W_-` is the lower 2-handle cobordism, then

```text
ker(H_2(M_n;Z) -> H_2(W_-;Z)) = Z[B_n].
```

The local round-handle model identifies `A_n` with the surgery torus `T_n`
compressed along the lower attaching circle, so its image in `H_2(W_-;Z)`
is the image of `[T_n]`.  Since `[T_n]=0`, `[A_n]` is an integer multiple of
`[B_n]`.  The individual transverse duals make both classes primitive;
hence `[A_n]=+/-[B_n]`.

The marked universal-cover calculation shows that destabilization cannot be
obtained from these two canonical spheres.  Both circle factors of `T_n`
have trivial image in `pi_1(X_n)`: the `d`-direction bounds in a Matsumoto
disk piece, while the capped Matsumoto block is the identity relative to the
section point, so the `gamma`-direction is homotopic to a loop on the global
section and bounds there.  Hence `T_n` has a compact lift
`Ttilde_n` to the universal cover.

For `a` equal to a Matsumoto vanishing curve, let `Z_(a,n)` be the certified
block-2 transport cycle from Section 16.10: take the conjugated `a`-thimble
and correct it by the finite Laurent combination of source thimbles specified
by the boundary transition matrix.  The exact Fox boundary identity makes
this a compact 2-cycle.  At `n=0` it is the literal two-thimble matching
sphere; no single-sphere claim is made for general `n`.  With the
common-whisker and lift conventions of Section 16.10, its equivariant
intersection with the lifted torus is

```text
Z_(a,n) . Ttilde_n = eta(a,d).
```

The exact homotopy-intersection calculation gives

```text
eta(B_0,d) = 0,
eta(B_1,d) = 1-u^-2,
eta(B_2,d) = 1-u^-1+u^-2*v-u^-3*v,
eta(c,d)   = 1-u^-1-u^-1*v+u^-2*v.
```

In particular, `[Ttilde_n]` is nonzero in
`H_2(Xtilde_n;Z)` for every `n`.  The all-`n` statement is exact: `d`
fixes its support curve, acts trivially on the `Z^2` quotient, and the
square-zero Fox-Jacobian identities in Section 16.10 show that every `d^n`
preserves `eta`.  Each displayed polynomial has augmentation zero, so this
does not contradict `[T_n]=0` in ordinary homology.

There is an independent reduced-form cross-check valid for every `n`.  Use the
project's right-pairing coordinate convention: `P_n*tau_n` is the column of
pairings of the selected basis cycles with `Ttilde_n`.  If `z` is the column
in the all-`n` congruence of Section 16.10, then, up to the fixed lift and
orientation convention,

```text
tau_n = (1-u^-1) z.
```

In the left-cycle coefficient convention, the actual class coordinate is the
Laurent involution of `tau_n`.

The exact identities `L*(1-u^-1)z=Q*(1-u^-1)z=0` show that multiplication by
`P_n` is independent of `n`.  It has nonzero entries only in the selected
`B_1,B_2,c` block-2 transport coordinates, where it reproduces the last
three nonzero polynomials above.  This is a statement about the reduced
class; no assertion about an omitted radical component is needed.

Moreover `r*tau_n=0`, so the all-`n` congruence satisfies
`U_n*tau_n=tau_n`.  Equivalently, the project-convention change
`V_n=conjugate(U_n)` fixes the left-cycle coordinate
`conjugate(tau_n)`.  Thus the certified reduced-form isometries also identify
the marked lifted rim-torus classes.  The new class detects the difference
between the two middle-level spheres, but it does not distinguish the
different total spaces.

Let `W_-` again denote the lower five-dimensional 2-handle cobordism.  Since
the attaching circle is nullhomotopic, `pi_1(W_-)=pi_1(X_n)=Z^2`, and the
relative universal-cover chain complex has one free `Lambda`-generator in
degree two and no degree-three generator.  Thus

```text
H_2(Xtilde_n) -> H_2(Wtilde_-)
```

is injective.  The sphere `B_n` bounds the 3-dimensional cocore in `W_-`,
whereas pushing the compression caps of `A_n` through the 2-handle identifies
its image with `[Ttilde_n]`.  Their images are therefore different, so

```text
A_n and B_n are not homotopic in M_n.
```

This is an `exact_external` conclusion: the Laurent and word calculations are
machine checked, while the matching-thimble and round-handle identifications
are ordinary geometric arguments.  It closes the direct canonical
light-bulb route, because one necessary hypothesis of Gabai's theorem fails;
the common-dual question is no longer relevant for this pair.  It does not
prove either diffeomorphism or nondiffeomorphism of `X_n` and `X_(n+1)`, since
an unrelated diffeomorphism need not arise from isotopy of these two sphere
cores.

### 16.6 Type-III and ordinary reduced-lattice audit

For the identity-glued sum `X_0`, use the source model

```text
Y=(S^2 x T^2)#4 CPbar^2,
[Sigma]=2A+B-E_1-E_2-E_3-E_4,
A={point} x T^2,
B=S^2 x {point}.
```

The ordered fiber-sum basis is

```text
(Sigma,G,R_1,...,R_4,S_1,...,S_4,R_a,Sigma_b,R_b,Sigma_a),
G=A#A', R_i=E_i#A', S_j=A#E'_j.
```

The only nonzero pairings in the first ten coordinates, apart from symmetry,
are

```text
Sigma.G=1,
Sigma.R_i=Sigma.S_j=1,
R_i^2=S_j^2=-1.
```

The last four coordinates give two hyperbolic pairs.  The full matrix has
determinant `-1`.  For the classifying map `c:X_0->T^2`, the exact degree
vector in this basis is

```text
delta=(2,2,1,1,1,1,1,1,1,1,0,0,0,0).
```

Its reduction modulo two equals the diagonal of the intersection form.
Therefore, for the generator `omega` of `H^2(T^2;Z/2)`,

```text
w_2(X_0)=c^*(omega).
```

This class is nonzero and pulls back trivially to the universal cover, so
`X_0` has type III.  The one-stable theorem transports the type to every
`X_n`, since `S^2 x S^2` is spin.

The integral vector

```text
K=(2,-6,1,1,1,1,1,1,1,1,0,0,0,0)
```

satisfies `QK=delta`, `K^2=0`, and `delta(K)=0`.  An explicit unimodular
change of basis sends the first ten coordinates to
`<1> direct-sum 9<-1>` and sends `K` to `3h-e_1-...-e_9`.  The roots

```text
e_i-e_(i+1), i=1,...,7; h-e_1-e_2-e_3
```

have negative-`E_8` Gram matrix of determinant one and, with `K`, form the
degree kernel.  Consequently

```text
ker(c_*:H_2(X_0)->H_2(T^2))/<K> = -E_8 direct-sum 2H.
```

This is an ordinary degree-reduced lattice only.  It is not an isometry or
extension calculation for the reduced equivariant form over `Z[Z^2]`.

### 16.7 Secondary relation-module and unframed slide screen

Let `Lambda=Z[u^+/-1,v^+/-1]` be the group ring of the exact quotient in
Section 16.2.  Fox differentiation of the source-locked free words gives

```text
Fox(c)=(v/u)Fox(B_0)-(v/u)Fox(B_1)+Fox(B_2),
Fox(d)=(v+1)Fox(B_0)-(u^2+v)Fox(B_1)+(u^2+u)Fox(B_2).
```

There is a stronger nonabelian reduction.  After setting `x_1=1` via `B_0`,
write `b=x_2`, `z=x_4`, and eliminate `x_3` via `B_1` as `x_3=z*b^2`.
Then

```text
B_2 -> q,
c   -> q,
d   -> z*b^2*z^-1*b^-2,
q=b^-1*z*b*z^-1,
d=(b*q*b^-1)(b^2*q*b^-2).
```

Consequently the two reduced relators supplied by `B_2,c` admit an exact
unframed Andrews--Curtis move replacing the `c` copy by `d`.  The simplest
framing test rules out this displayed candidate.  Augmenting the group-ring
coefficients gives

```text
c over (B_0,B_1,B_2): (1,-1,1),
d over (B_0,B_1,B_2): (2,-2,2),
d-from-c core over (B_0,B_1,B_2,c): (1,-1,1,1).
```

All four source handles have odd `-1` relative-surface framing.  Since cross
terms occur twice in a self-pairing, the displayed core has framing parity
zero, while a positive Lefschetz-framed `d`-handle has parity one.  Therefore
this exact unframed candidate cannot itself be the required framed handle.
The calculation audits only this core class: it does not classify all framed
embedded disks, rule out some other extension of `t_d`, or show that the
stabilization cancels.

The exact ordered-thimble refinement of this candidate is

```text
H = ((-1,-2,-2, 0),
     ( 0,-1,-2, 0),
     ( 0, 0,-1, 0),
     ( 0, 0, 0,-1)),
v=(1,-1,1,1),
v^T H v=-2.
```

This is a formal ordered-thimble self-value, not an embedded-disk theorem.
The standard Hopf-annulus extension criterion requires relative framing
`+/-1`; the standard tube trick requires a planar, relative-zero annulus.
Thus neither source-locked criterion applies to this displayed `-2`
candidate.  Even parity alone must not be used to claim that `t_d^2`
extends, and the calculation does not exclude a different embedded
realization.

The following refinements are exact but retain the same evidence boundary.
With

```text
R=x_1*x_2^-1*x_3*x_4^-1*x_1^-1*x_2*x_3^-1*x_4,
g=x_1*x_2^-1,
B_0=x_1,
```

direct free reduction gives

```text
d=(g^-1*R*g)*(x_2*x_1^-1*x_2^-1)*x_1.
```

This is a chain-level handle lead only.  It is not an embedded band, framed
disk, or Kirby-slide certificate.  Separating the two actual `B_0` handles
in the common-whisker model gives a relative chain

```text
p=B_0^(1)-u*B_0^(2)+u*R,                  <p,p>=-2,
q=p-(B_0^(1)-B_0^(2))=(1-u)*B_0^(2)+u*R,
<q,q>=-2+u+u^-1=-(1-u)(1-u^-1).
```

Both chains have boundary `d`.  The augmentation of `<q,q>` is zero, but
the Laurent polynomial is nonzero.  Thus the ordinary square-zero value is
cancellation between deck translates and is not a planar-disk certificate.
The artifact records three bounded falsification screens with no
zero-pairing witness: 15,625 constant adjustments in the six-dimensional
kernel coefficient box `[-2,2]`; 2,028 single signed-monomial adjustments
with both exponents in `[-6,6]`; and 46,950 three-duplicate-monomial
adjustments with both exponents in `[-2,2]` and ordinary square zero.  These
finite domains do not prove nonexistence outside them.

In the calibrated exact `S_(0,6)` model, `d` descends as the square of the
twist about a lamination `delta`, and the downstairs geometric intersection
numbers are

```text
i(B_0,delta)=0, i(B_1,delta)=2, i(B_2,delta)=4,
i(source-c-support,delta)=2.
```

These are lamination intersections, not disk-framing data.  In particular,
the disjointness of `B_0` from `delta` does not turn its `-1`-framed
Lefschetz thimble into a relative-zero annulus.  Since `d` is separating
upstairs, no closed curve meets it once, so the standard once-intersection
propagation criteria do not directly apply.  Hirose's original tube
deformation, like the source-locked Lawande--Saha criterion, starts with the
standard planar annulus; neither source supplies an arbitrary-even-framing
extension theorem.

There is a stronger fixed-handlebody obstruction.  The word `R` above is the
attaching word of the product-framed surface 2-handle in `Sigma_2 x D^2`.
In column order `(B_0,B_1,B_2,c,R)`, the entire kernel of
the Fox boundary matrix over `Lambda` is generated by

```text
s_c=(-v/u, v/u, -1, 1, 0),
s_R=(-(1+v/u), u+v/u, -(u+1), 0, 1).
```

Completeness follows because the `(0,1,3)`-row minor of the first three
columns is `1-v^-1`, so those columns are independent over the Laurent
fraction field, while the `c`- and `R`-coordinates of the two displayed
syzygies are units.  A particular solution for a `d`-core is

```text
a_d=(1-u,0,0,0,u),
Fox(d)=(1-u)Fox(B_0)+u Fox(R).
```

Augmentation on the first four, odd-framed handles gives parity zero on
`a_d`, `s_c`, and `s_R`; the `R`-handle is even.  Duplicate vanishing handles
only duplicate these columns up to Laurent-unit basing changes, whose
augmentation is one.  Therefore every possible `d`-core obtained by
2-handle slides among the eight Lefschetz handles and the surface handle has
even framing parity.  No such slide sequence can yield a positive
Lefschetz-framed `d`-handle.  This statement keeps the one-handlebody fixed
and does not cover new canceling handle pairs, a different handlebody, or a
non-slide extension of `t_d`.

For the unaggregated common-whisker column order

```text
(B_0^(1),B_1^(1),B_2^(1),c^(1),
 B_0^(2),B_1^(2),B_2^(2),c^(2),R),
```

the universal-cover two-handle boundary has a free `Lambda`-kernel of rank
six.  A basis is given by the four duplicate differences together with the
first-copy lifts of `s_c` and `s_R`.  This is proved over `Lambda`, not just
its fraction field: the first three coordinate vectors followed by those six
cycles form a `Lambda`-basis of `Lambda^9`.  The four second-copy
coordinates, the `R`-coordinate, and the sum of the two `c`-coordinates give
an explicit inverse coordinate map.

This computes only the chain kernel of the fixed disk-piece 2-skeleton.  It
does not determine its equivariant intersection pairing; handle order,
framings, equivariant linking, and closing-handle data must be supplied
separately.

### 16.8 Formal identity-sum thimble screen

For the identity sum, retain all sixteen ordered Lefschetz handles
`(B_0,B_1,B_2,c)^4` and the product-framed surface handle `R`.  In the
coefficient ring `Lambda=Z[u^+/-1,v^+/-1]`, the homotopy-intersection matrix
of the chosen cover generators is

```text
B = ((0, u, v, v/u^2),
     (-1, u-1, u+v-1, u-1+v/u^2),
     (-1, -1, v-1, v-1+v/u^2),
     (-1, -1, -1, -1+v/u^2)).
```

The pairing must be evaluated with distinct left and right Fox derivatives:

```text
eta(a,b)=sum_(r,s) partial_r(a) B_(r,s) partial^s(b).
```

Let `Q` be the formal ordered-thimble matrix with `-1` on the first sixteen
diagonal entries, `eta(delta_i,delta_j)` above that diagonal, and zero entries
involving the product-framed `R`-handle.  Let `K` have as columns the twelve
block differences and the two first-block lifts of `s_c,s_R`.  The exact
formal form is

```text
H=K^T Q conjugate(K).
```

The checker must verify all of the following:

- every column of `K` is killed by the Fox boundary;
- `H` is Hermitian;
- two explicitly recorded Laurent vectors are independent and killed by
  `H`;
- the minor on cycle indices `2,...,13` has determinant
  `u+2+u^-1=(u+1)(u^-1+1)`.

The last two bullets prove that `H` has rank exactly twelve over `Q(u,v)`.
They do not prove that the displayed vectors are a saturated basis of the
integral Laurent radical.  Under augmentation, `H` has rank twelve, its
recorded radical has rank two, and the same minor has determinant `4`.  This
is the index-two ordinary shadow of the unimodular reduced lattice in
Section 16.5.

The claim level of this calculation is `formal`.  It describes the relative
two-skeleton/thimble lattice only.  The full reduced equivariant form still
requires compatible `Lambda`-lifts of the augmentation-only cap/section data
and closing three-handle image from Section 16.8, together with an integral
saturation proof.  Inverting `u+1`, quotienting only over the fraction field,
or inferring unstabilized homeomorphism from this screen is forbidden.

#### 16.8a Exact primitive-cuff screen in the fixed disk-piece kernel

Restrict the ordered-thimble form to the six-element free kernel basis

```text
(B_0_difference, B_1_difference, B_2_difference,
 c_difference, c_syzygy, surface_syzygy).
```

The checker must verify that this Hermitian matrix has rank four over
`Q(u,v)`, that all `5 x 5` minors vanish, and that its right radical contains
the independent vectors

```text
(u(u-v), -u^2+v, v(u-1), 0, 0, 0),
(-u(v+1), u+v, 0, v(u-1), 0, 0).
```

It must also verify the following two sequences of leading principal minors:

```text
indices (0,1,4,5): (-2, P, -P, P),  P=2-u-u^-1,
indices (2,3,4,5): (-2, Q, -Q, Q),  Q=2+u+u^-1.
```

On a unitary character, `P=4 sin^2(theta/2)` and
`Q=4 cos^2(theta/2)`, so at least one displayed principal block is negative
definite.  Since all `5 x 5` minors vanish, every unitary specialization has
signature `(0,4,2)`.  Consequently, an identically isotropic Laurent vector
is radical: evaluating its self-pairing on the unit torus puts it in the
pointwise radical, and Laurent-polynomial density then gives `Hx=0`.

Exact row reduction of `Hx=0` gives

```text
x_4=x_5=0,
x_0+x_1+x_2+x_3=0,
(u+v)x_0+u(v+1)x_1+u(u+1)x_2=0.
```

After augmentation, the first three coefficients sum to zero.  Modulo two,
write `u=1+p`, `v=1+q` and retain first-order terms.  The last equation gives

```text
epsilon(x_0)=epsilon(x_2),
epsilon(x_0)=epsilon(x_1) mod 2.
```

Together with the augmented sum, every one of the first three augmentations
is even.  Therefore no exactly equivariantly square-zero closed chain in this
fixed model has odd `B_0_difference` coefficient.  In particular, the
primitive one-pair `B_0` cuff sought in the Niu model does not arise from
these thimble-chain operations.

The claim level is `formal`: this is an exact obstruction in the displayed
common-whisker two-skeleton.  It does not rule out a changed handlebody, a new
cancelling handle pair, or an embedded cuff not encoded by this chain model.
Do not replace this theorem by a larger bounded coefficient search.

#### 16.8b Relative-straightening stop and section-completed cuff beam

The common-dual Dax argument is conditional on the image section and the
standard section sharing a fixed geometric-dual ruling sphere.  Do not infer
that hypothesis from equality of homology classes.  Even after granting the
favorable normalization near the standard torus section, removing its
neighborhood turns the dual-sphere problem into rel-boundary isotopy of
meridional disks in T^2 x D^2.  Its boundary T^3 has no sphere geometrically
dual to the essential meridian, and the punctured Matsumoto bisection is
genus-positive and meets the ruling disk twice.  Consequently the available
common-dual/disk-light-bulb theorem does not apply.  Record this as a stopped
proof route, not as evidence that E={0}.

The elementary alternative of tubing the square -2 matching sphere once to
a ruling sphere is also excluded.  Every spherical root orthogonal to the
Matsumoto fiber is, up to sign, E_i-E_j or B-E_i-E_j and pairs trivially with
B; adding a ruling class cannot erase its exceptional coefficients or
produce square zero.

The successful changed-handlebody construction uses Hamada's type-IIA lift
in Mod(Sigma_2^4):

    t_delta1 t_delta2 t_delta3 t_delta4
     = t_B0,1 t_B1,1 t_B2,1 t_C1
       t_B0,2 t_B1,2 t_B2,2 t_C2.

Do not use the raw B_0,1/B_0,2 pair.  Baykur--Hamada Hurwitz-transport the
second factor to

    B'_0,2=t_C2^-1 t_B2,2^-1 t_B1,2^-1(B_0,2)

and state textually that B_0,1 and B'_0,2 are disjoint.  After capping
delta_3,delta_4 put K=t_B1 t_B2 t_C.  The transported curve is K^-1(B_0).
The faithful B_6 model verifies that its twist is not t_B0 in
Mod(Sigma_2^2), while the calibrated closed model verifies equality after
the last two caps.  Baykur--Hamada's printed classes give

    [B_0]+[B'_0]=delta_1+delta_2 mod 2.

The only complementary two-boundary possibilities are {1,2} and {3,4};
the partial-cap non-equality excludes {3,4}.  Therefore B_0,1, B'_0,2,
delta_1,delta_2 bound a Sigma_0^4, and the complementary component is a
Sigma_1^4 containing delta_3,delta_4.  The matching sphere R consequently
meets E_1,E_2 geometrically once each and misses E_3,E_4.

Order the annular sweep so the two cap centres lie on opposite sides of the
chosen B_0 equator.  Resolve the first matching disk with the signed E_1 and
the second with the signed E_2.  Each relative framing is then

    -1 + (-1) + 2 = 0.

Thus the completed square-zero sphere retains a clean B_0 equator and has
relative-zero caps on both sides.  The normal to B_0 inside Sigma, viewed as
a normal field to the matching disks along their boundary, extends over both
caps; opposite push-offs give two disjoint framed cuffs with equators
B_0^+,B_0^- inside Sigma.  A framed arc in the pair of pants P gives the standard
thickened barbell.  Slide the one extra transverse Sigma intersection in
each hemisphere into a polar collar.  Niu Proposition 2.6 permits a
representative literally identity on smaller polar collars, so the active
surface component is P and the extra disk components are fixed.

The barbell restriction is

    t_delta^(+/-1) t_B0^q, q in {-2,0,2}.

Since t_B0 extends by Matsumoto monodromy, cancel its power and invert if
necessary.  The resulting pair diffeomorphism restricts to d=t_delta.
Therefore the full extension subgroup is

    E=Z.

The exact cap comparison and 24-root completion are machine checks.  The
matching-sphere, relative-resolution, intersection-slide, and adapted
barbell-neighborhood steps are ordinary differential-topological proofs and
must not be described as Lean formalization.

### 16.9 Exact ordinary cap/section completion

At augmentation the first three vanishing-handle boundaries satisfy

```text
boundary(B_1)=boundary(B_0)+boundary(B_2),
q=-B_0+B_1-B_2 in ker(boundary_2).
```

The identity self-sum has boundary lift `F^2=t_delta^2`, hence a distinguished
section `S` of square `-2`.  In the standard sectioned Lefschetz handle
decomposition, with `R` denoting the fiber handle,

```text
R.S=1, S.S=-2, S.(every vanishing thimble)=0.
```

Use eighteen two-handles in the order

```text
(B_0,B_1,B_2,c)^4, R, S.
```

An integral basis of `ker(boundary_2)` consists of the twelve block
differences, the augmented syzygies `q+c` and `2q+R`, the augmentation-only
cycle `q`, and `S`.  The first `B_0,B_1` coordinate vectors followed by these
sixteen cycles form a basis of the full two-handle lattice with determinant
`-1`.

Extend the augmented ordered-thimble matrix by the displayed fiber/section
pairing.  The resulting symmetric sixteen-cycle form has exact inertia
`(3,11,2)`.  Its two recorded radical vectors are primitive: the coordinate
vectors on cycle indices `2,...,15` followed by those vectors have determinant
`1`.  The form on that fourteen-coordinate complement has determinant `-1`
and exact inertia `(3,11,0)`.

There are four closing three-handles and `b_3=b_1=2`, so their image has rank
two and is contained in the cycle-form radical.  Since `H_2(X_0;Z)` is
torsion-free, the image is primitive.  It therefore equals the recorded
primitive rank-two radical.  The quotient is the actual ordinary
intersection lattice of `X_0`, of rank fourteen and signature `-8`.

This is an `exact_external` augmentation-level result.  It does not give a
Laurent lift of `q` or `S`, an equivariant three-handle image, an isometry of
reduced `Z[Z^2]`-forms, or an unstabilized homeomorphism/diffeomorphism.

### 16.10 Section-completed equivariant family and homeomorphism theorem

Retain the section handle `S` in the common-whisker Laurent model.  Its
geometric identification uses the standard Lefschetz handle decomposition:
Hamada--Hayano Appendix A supplies the fiber, vanishing, section, and closing
handles; Auroux supplies the ordered-thimble pairing; and the
Massuyeau--Turaev homotopy-intersection Fox pairing is its deck-labelled lift.
Choose the section core through the common cap basepoint.  It has zero
boundary, is disjoint from all vanishing thimbles, pairs once with `R` at the
identity deck element, and has square `-2`.  Changing its lift multiplies the
basis vector by a Laurent unit.  This geometric step is `exact_external`.

Let `J_L=I+N_L` and `J_R=I+N_R` be the left and right Fox Jacobians of `d`.
The audit must verify

```text
N_L^2=N_R^2=0,
N_L*B+B*N_R^T=0,
N_L*B*N_R^T=0,
```

where `B` is the homotopy-intersection generator matrix in Section 16.7.
Since `d` acts trivially on the exact `Z^2` quotient, the Fox chain rule then
gives

```text
J_L(d^n)=I+n*N_L,
J_R(d^n)=I+n*N_R
```

for every integer `n`.  For the independent boundary-row matrix

```text
A=(Fox(B_0),Fox(B_1),Fox(B_2))^T,
```

the checker records an explicit square-zero matrix `M` satisfying

```text
A*J_L=(I+M)*A,
T_n=I+n*M.
```

For `W_n=F F^(d^n)`, use the eighteen two-handles

```text
(B_0,B_1,B_2,c)^2,
(B_0^(d^n),B_1^(d^n),B_2^(d^n),c^(d^n))^2,
R,S.
```

The twelve transported block cycles, the `c`-syzygy, the surface syzygy, and
`S` form a free rank-fifteen kernel basis.  The first three `B`-handle
coordinate vectors complete it to a Laurent basis of the rank-eighteen
two-handle module with unit determinant.

Let `H_n` be the resulting formal fifteen-cycle Hermitian matrix, and let
`P_n` be its principal submatrix on indices

```text
(0,1,2,3,4,5,6,7,8,12,13,14).
```

The thimble and cycle matrices are linear in `n`; the exact third forward
difference of `H_n` vanishes.  Therefore

```text
P_n=P_0+n*Delta_1+binomial(n,2)*Delta_2.
```

Every entry has degree at most two in `n`, so `det(P_n)-1` has degree at most
twenty-four.  Exact Laurent determinant evaluations at all integers from
`-12` through `12` must equal one.  The resulting twenty-five-root
certificate proves

```text
det(P_n)=1 for every n in Z.
```

The augmentation is independent of `n`, even and unimodular, with inertia
`(2,10)` and ordinary type `-E_8 direct-sum 2H`.  After localization,
cellular Poincare duality and Euler characteristic give middle-dimensional
rank twelve, so `P_n` is a unit nondegenerate summand and the complementary
rank-three part is radical.

Write

```text
P_n=P_0+n*L+n^2*Q,
Q=Delta_2/2,
L=Delta_1-Q.
```

The artifact records an explicit Laurent row `r`, columns `x,z`, and
`alpha=1-u^2`.  For

```text
A=x*r,
B=alpha*z*r,
U_n=I+n*A+n^2*B,
```

the checker and an independent implementation must verify

```text
r*x=r*z=0,
A^2=A*B=B*A=B^2=0,
L=A^*P_0+P_0*A,
Q=A^*P_0*A+B^*P_0+P_0*B,
A^*P_0*B+B^*P_0*A=0,
B^*P_0*B=0.
```

These coefficient identities prove for every integer `n`

```text
U_n^(-1)=I-n*A-n^2*B,
U_n^* P_0 U_n=P_n.
```

Thus all `P_n` are Laurent-unimodularly congruent without a `GL(2,Z)` change
of quotient variables.

Let `C_n=ker(d_2)`, with its certified free rank-fifteen cycle basis.  Since
`P_n` is unimodular, `C_n=P_n direct-sum P_n^perp`.  Localization and
Poincare duality show that the full cycle pairing has rank twelve, so
`P_n^perp` is its rank-three radical.  Since `im(d_3)` lies in this radical,
passing to `pi_2=C_n/im(d_3)` and then quotienting by the radical leaves
exactly the nonsingular form `P_n`.  No explicit closing three-handle matrix
is required for the reduced form.

Every `X_n` has `pi_1=Z^2=B(1)`, type III, and Kirby--Siebenmann invariant
zero.  Hambleton--Kreck--Teichner Theorem A therefore realizes the displayed
reduced-form isometry by an orientation-preserving homeomorphism.  Hence all
`X_n` are orientation-preservingly homeomorphic.  This does not prove that
they are diffeomorphic.

### 16.11 Ordinary Seiberg--Witten basic classes

For every integer `n`, the ten ABP internal-sum surfaces

```text
Sigma, G, R_1,...,R_4, S_1,...,S_4
```

persist under the `d^n` gluing, with star intersection matrix `Q_10`.
Because `d` is Torelli, Mayer--Vietoris gives the same primitive rank-two
rim subgroup for every `n`; it is represented by Lagrangian square-zero
tori.  The two complementary classes are needed only as algebraic duals and
must not be asserted to remain embedded tori after twisting.

For a basic class, adjunction to the rim tori removes the algebraic-dual
coordinates.  In the remaining notation

```text
beta=a*Sigma+b*G+sum(r_i*R_i)+sum(s_j*S_j)+rho,
rho in Rim,
```

characteristic parity, generalized adjunction, and simple type give

```text
a,b even; r_i,s_j odd,
|a|<=2,
|b+sum(r_i)+sum(s_j)|<=2,
|a-r_i|<=1,
|a-s_j|<=1,
0=2*a*(b+sum(r_i)+sum(s_j))-sum(r_i^2)-sum(s_j^2).
```

The complete finite solution set modulo rim classes is

```text
(a,b,r_1,...,r_4,s_1,...,s_4)
  = +(2,-6,1,1,1,1,1,1,1,1)
  or -(2,-6,1,1,1,1,1,1,1,1).
```

The actual symplectic canonical class `K_n` lies in the positive affine rim
coset.  Since rim tori are Lagrangian, every translate in this coset has the
same symplectic area.  Taubes's strict inequality therefore leaves only
`K_n`; applying it after changing sign leaves only `-K_n`.  Thus

```text
Basic(X_n)={K_n,-K_n},
SW(K_n)=1,
SW(-K_n)=-1
```

with the symplectic homology orientation.  The last sign uses
`(e+sigma)/4=1`.  The artifact independently replays only the finite integer
calculation.  Persistence of the surfaces, the rim-torus decomposition,
generalized adjunction, and the Taubes step are ordinary geometric inputs.
This theorem closes ordinary Seiberg--Witten invariants as a distinguishing
mechanism but does not by itself prove the unstabilized diffeomorphism; the
separate pair-extension theorem in Section 16.8b does.

The marked integral-lattice orbit is also constant.  For every `n`, the
ordinary intersection lattice is the odd unimodular lattice `I_(3,11)`.
The class `K_n` is characteristic and square zero.  It is primitive because
adjunction on a persistent square-`-1` symplectic torus gives
`K_n.R_i=1`.  Wall's transitivity theorem applies since
`14-|(-8)|=6>=4`, so all primitive characteristic square-zero vectors lie in
one integral isometry orbit.  Equivalently, choose `y` with `K_n.y=1`,
normalize it to `y^2=1`, split off the odd plane generated by `y` and
`K_n-y`, and identify the even unimodular orthogonal complement as
`-E_8 direct-sum 2H`.  Consequently the packages

```text
(H_2(X_n), Q_n, {+/-K_n}, SW)
```

are pairwise isomorphic.  This removes a possible rim-component/lattice-orbit
loophole but is not by itself a diffeomorphism theorem.

There is a further intrinsic marking coming from the fundamental group.  Let

```text
c_n:X_n->B pi_1(X_n)=T^2,
u_n=c_n^*(eta), eta a generator of H^2(T^2;Z).
```

After choosing the signs of `eta` compatibly, the exact result is

```text
K_n=u_n for every n in Z.
```

For `X_0`, adjunction on the ordered geometric basis gives the canonical
pairing vector

```text
(2,2,1,1,1,1,1,1,1,1,0,0,0,0),
```

which is exactly the classifying-map degree vector.  Since the ordinary
intersection form is unimodular, this proves `K_0=c_0^*(eta)`; both Poincare
duals have the vector

```text
(2,-6,1,1,1,1,1,1,1,1,0,0,0,0).
```

For an adjacent fibered Luttinger surgery, write `C_n` for the common torus
complement.  Both the original torus and the core torus are nullhomologous.
The pair exact sequence and Thom isomorphism therefore make each restriction

```text
H^2(X_n;Z)->H^2(C_n;Z),
H^2(X_(n+1);Z)->H^2(C_n;Z)
```

injective: its kernel is the image of the Thom class `PD[T]`, which is zero.
The two filling kernels in `pi_1(C_n)` are `<<mu_T>>` and
`<<mu_T^(+/-1)d>>`; they agree because `d=1` in the complement.  Hence the
two classifying maps restrict to the same map to `B Z^2`.  The relative
canonical classes also restrict equally, using the common canonical-bundle
trivialization in the Luttinger-surgery model.  Injectivity transports the
base equality through every adjacent surgery, and inverse surgery covers
negative exponents.

Intrinsically, without orienting `pi_1=Z^2`, the theorem is

```text
{+/-K_n}={+/-c_n^*(eta)},
Basic(X_n)={+/-c_n^*(eta)}.
```

Thus the canonical/classifying-space marked ordinary Seiberg--Witten package
also fails to distinguish the family.  This is not evidence that the
stabilization cancels.

The fixed-complement family also determines the complete ordinary
Morgan--Mrowka--Szabo contribution of the common zero surgery.  Distinguish
the exponent-zero member `X_0` from

```text
Z=(X_0)_(T,d)(0),
```

whose filled meridian is `d`.  Since `d=0` in `H1(C;Z)`, this filling retains
the extra meridian in `H1(C)=Z^3`; torus surgery preserves Euler
characteristic and signature.  Therefore

```text
b1(Z)=3, b2(Z)=16, (b2_plus(Z),b2_minus(Z))=(4,12).
```

For every relative characteristic correspondence class, the MMS formula is

```text
SW_X_n(k_n)=SW_X_0(k)
  +n*sum_i SW_Z(k_Z+2i*PD[T_Z]).
```

The complete basic-class theorem forces the orbit sum to vanish.  For a
noncanonical correspondence all filling invariants are zero.  For either
canonical correspondence their absolute values are one; applying the affine
formula at both `n=1` and `n=-1` forces the coefficient to be zero even if the
common-complement homology-orientation signs have not been identified with
the symplectic ones.  Hence

```text
sum_i SW_Z(k_Z+2i*PD[T_Z])=0
```

for every correspondence class.  This is orbit-sum vanishing only.  It does
not prove the individual terms vanish, since nonzero terms could cancel along
the core-torus orbit; nor does it compute a relative Floer invariant of the
marked complement.

For `q>=2`, the subgroup `q Z^2 < pi_1(X_n)=Z^2` is characteristic, so any
diffeomorphism between two family members lifts to the corresponding
degree-`q^2` covers.  Covering multiplicativity and `b1=2` give

```text
e=12q^2, sigma=-8q^2,
(b1,b2_plus,b2_minus)=(2,2q^2+1,10q^2+1).
```

The surgery torus has trivial image in `pi_1(X_0)`: its `d` generator is
trivial by the exact Matsumoto quotient, and its base-loop generator bounds
in a section.  It therefore lifts to `q^2` disjoint tori, and the cover of
`X_n` is obtained from the cover of `X_0` by simultaneous coefficient-`n`
surgery on that deck orbit.  Because `q Z^2` is characteristic, the
unstabilized diffeomorphisms from Section 16.8b lift, so all corresponding
covers are diffeomorphic.  The one-torus
Morgan--Mrowka--Szabo theorem gives sums over all Spin-c extensions of a
relative class; iteration requires relative data for intermediate partial
zero surgeries.  The downstairs orbit-sum vanishing above does not determine
the individual terms or their multi-torus lifts.  Munoz's genus-at-least-two
gluing formulas also supply specified sums and extremal sectors, not this
missing full relative package.  Thus equality follows geometrically, while a
direct gauge-theoretic computation of the common cover invariant remains
absent.

### 16.12 Smooth-enhancement feasibility boundary

The lifted rim-torus class is not an unmarked total-space distinguisher.  In
the right-pairing convention its reduced coordinate is
`tau_n=(1-u^-1)z`, and `r*tau_n=0`; hence the certified congruence satisfies
`U_n*tau_n=tau_n`.  In the project cycle convention the actual left-cycle
coordinate is `conjugate(tau_n)` and is fixed by
`V_n=conjugate(U_n)`.  Thus all reduced marked pairs are isometric.

For the unmarked closed manifolds, Section 16.8b settles the comparison.  Any
proposed smooth refinement is now relevant only to the displayed surgery
torus or marked complement and must be audited against two requirements:

1. it is a genuine invariant of the chosen marked pair or complement; and
2. it is computable from the fixed-complement data currently established.

Ordinary Seiberg--Witten theory is constant.  Characteristic-cover invariants
are also forced to agree by the lifted diffeomorphisms, although a direct
simultaneous-surgery calculation needs unavailable relative data.  An
invariant of the embedded pair `(X_n,T_n)` is a marked-pair invariant and can
still distinguish the displayed tori.  Relative Donaldson,
monopole-Floer, and instanton-Floer approaches likewise require a boundary
state for the complement that has not been computed.

For Bauer--Furuta theory, Khandhawit--Lin--Sasahira provide unfolded relative
invariants and a gluing theorem for general three-manifold boundaries.  Their
discussion explicitly includes log transforms and other operations along
`T^3`, but presents the computation of Bauer--Furuta invariants for such
operations as a long-term goal.  The theorem therefore identifies, rather
than supplies, the missing input here: the unfolded relative invariant of the
fixed complement.  The local source is
`tmp/matsumoto_total_space_sources/kls_2018/source.tar`, SHA-256
`800bf565c69e10193db78f3d13e1421f20b1f0d54bf159d402e27159e19bcc34`;
after decompression, see lines `228--282`.

This is a finite feasibility screen over the named candidates.  The unmarked
smooth type is already settled by Section 16.8b.  A gauge-theoretic return is
therefore useful only for the marked pair or complement and requires a
genuinely new relative `T^3`-boundary calculation.

Claim levels:

- `exact_external`: the adjacent fibered-Luttinger description, the exact
  slope calculation, nullhomology and complement homology, and the
  conventional null-slope round-handle proof of the one-stable theorem;
- `exact_external`: the identity member is the standard elliptic surface
  `E(1,1)`, by the source branched-cover model and identity quotient gluing;
- `exact_external`: for every nonzero `k`, no elliptic deck involutions from
  the two standard Matsumoto pieces patch across the literal `d^k` gluing;
  this is not a theorem that `X_k` admits no other elliptic structure;
- `exact_external`: the even framing parity of the displayed
  relation-module/Andrews--Curtis core and its mismatch with a positive
  Lefschetz `d`-handle;
- `formal`: the displayed core has ordered-thimble self-value `-2`; this
  fails the known Hopf-annulus and planar-annulus hypotheses but is not a
  nonextension theorem;
- `formal`: the exact free identity expressing `d` through a conjugated
  surface relator and two oppositely oriented `B_0` relators is a chain-level
  handle lead, not a framed Kirby construction;
- `exact_external`: the calibrated downstairs lamination witnesses and
  intersection numbers for the support of `d`; these do not encode a
  compression-disk framing;
- `bounded_search`: the three explicitly delimited zero-pairing adjustment
  screens; failure to find a Laurent-chain witness is not nonexistence of an
  embedded planar disk or smooth extension;
- `exact_external`: the full fixed-one-handlebody Fox-kernel calculation and
  the resulting obstruction to every 2-handle-slide realization of a
  positive Lefschetz `d`-handle;
- `exact_external`: the unaggregated nine-column chain kernel is free of rank
  six over `Lambda`, with the explicit basis and basis completion recorded in
  the deterministic artifact; no pairing claim is made;
- `formal`: the identity-sum relative thimble matrix is Hermitian of
  fraction-field rank twelve and has a certified nondegenerate minor
  `(u+1)(u^-1+1)`; this is not the full reduced equivariant form;
- `exact_external`: the section-completed family identifies the actual
  reduced equivariant form with the quadratic rank-twelve unit block `P_n`,
  and the explicit all-`n` Laurent matrices `U_n` give every pairwise
  congruence;
- `exact_external`: the ordinary cap/section completion has primitive
  rank-two radical equal to the closing three-handle image and unimodular
  rank-fourteen quotient of signature `-8`; no equivariant lift follows;
- `exact_external`: every `X_n` has type III and the identity sum's ordinary
  degree-reduced lattice is `-E_8 direct-sum 2H`;
- `exact_external`: all `X_n` are orientation-preservingly homeomorphic by
  the HKT classification;
- `exact_external`: the transported type-IIA matching pair, its exact
  `(E_1,E_2)` incidence, the two relative framing corrections, and the adapted
  Niu barbell prove the full pair-extension subgroup `E=Z`; the cap comparison
  is machine checked, while the matching-sphere and neighbourhood steps are
  ordinary differential topology;
- `exact_external`: absorbing the extending power into one summand makes all
  `X_n` orientation-preservingly diffeomorphic to `X_0=E(1,1)` as unmarked
  smooth four-manifolds;
- `exact_external`: every `X_n` has ordinary Seiberg--Witten basic-class set
  exactly `{K_n,-K_n}`, with unit coefficients; the checker covers the
  complete coefficient arithmetic and not the geometric theorems;
- `exact_external`: the marked ordinary Seiberg--Witten lattice packages are
  pairwise isomorphic, by primitivity from adjunction and Wall's integral
  lattice-orbit theorem;
- `exact_external`: `K_n=c_n^*(eta)` after compatible generator choices, by
  the identity-sum adjunction vector and injective restriction across each
  nullhomologous Luttinger surgery;
- `exact_external`: the all-integer family is the set of `1/n` fillings of
  one fixed torus complement, and every ordinary MMS zero-surgery core-torus
  orbit sum vanishes; individual zero-surgery terms remain unresolved;
- `exact_external`: the characteristic `q Z^2` cover has the displayed
  arithmetic and is a simultaneous `q^2`-torus surgery problem; the base
  diffeomorphisms lift and prove the covers pairwise diffeomorphic, although
  existing MMS orbit sums do not directly compute the common invariant;
- `exact_external`: the canonical adjacent round-handle trace has relative
  integral chain differential zero between its single 3- and 2-handles, so it
  is not an `h`- or `s`-cobordism; no assertion is made about the existence of
  a different smooth `s`-cobordism between the same endpoints;
- `exact_external`: the applicable abelian stable-rigidity theorem is stable
  smooth only, and the applicable virtually-abelian cancellation theorem is
  topological; neither supplies unstable smooth cancellation for this family;
- `exact_external`: the lifted surgery torus has nonzero universal-cover
  class detected by `eta(B_1,d)=1-u^-2`, and the two canonical middle-level
  sphere cores are not homotopic; this closes only the direct Gabai route;
- `exact_external`: the all-`n` reduced-form congruences fix the marked
  lifted rim-torus class, so the marked reduced package is also constant;
- `conjecture`: whether the unmarked diffeomorphisms preserve any displayed
  fibration, section system, fiber-sum neck, or surgery torus;
- `conjecture`: classification of the displayed embedded pairs `(X_n,T_n)`
  and their complements.

The deterministic artifact is `search/matsumoto_total_space.json`.  It
supports the encoded algebra and arithmetic only; the round-handle and
Seiberg--Witten geometric arguments remain ordinary mathematical proofs.

## 17. Matsumoto repair-class obstruction and current extension boundary

The precise old fixed-disk obstruction is stated independently in
reports/MATSUMOTO_COCORE_OBSTRUCTION.md. The structural repair results
and source/hypothesis audit are in reports/MATSUMOTO_BARBELL_NO_GO.md
and reports/MATSUMOTO_EXTENSION_REPAIR.md.

Current claims, all ordinary exact_external arguments with stated
topological/source inputs, not Lean geometry:

- For $V_r=\natural_r(S^2\times D^2)$, a boundary-fixed diffeomorphism
  has additive skew-symmetric variation
  $A_f:H_2(V_r,\partial V_r)\to H_2(V_r)$.
- If $D$ records the relative classes of preserved proper surface
  components, $A_fD=0$. If they span rationally, $A_f=0$.
- Strictly outside-supported corrections act identically on moved disks
  inside the barbell. Multiplication on either side by surface-preserving
  maps cannot turn a non-pair-map into a pair map.
- For arbitrary words of boundary-fixed conjugates of the Niu model
  preserving a common active pair of pants, the exponent sum controls both
  cocore variation and the central slice multitwist. Preserving the old
  disks forces both to vanish. Known monodromy prefix/suffix corrections
  then cannot produce a nonzero power of $d$.
- In a blow-up of an irrational ruled surface, every square-zero
  spherical class is a multiple of the ruling fiber. A single nonzero
  barbell power preserving an oriented multisection of nonzero degree
  must have both cuffs null-homologous. This applies to Matsumoto's
  degree-two bisection independently of the handle presentation.

These statements exclude neither overlapping multi-barbells outside the
common-slice class nor alternative null-homologous-cuff embeddings.
Zero variation is necessary, not sufficient for relative disk isotopy or
for preserving the active pair of pants and normal framing.

Use $E_{\mathrm{pf}}$ for product-framed extensions and $E_{\mathrm{pair}}$
if that condition is omitted. We have only
$\{0\}\subseteq E_{\mathrm{pf}}\subseteq E_{\mathrm{pair}}\subseteq\mathbb Z$,
each an integer subgroup, with neither a nonzero member nor arbitrary
nonzero nonextension established here. The ruling-preserving and
known-monodromy subclasses contain no nonzero $d$ power.
Do not infer $2\in E_{\mathrm{pf}}$ from even framing, or $E=0$ from
the class obstruction.

The closed classification $W_m\sim_{H,\mathrm{conj}}W_n$ iff $|m|=|n|$
remains separate. The all-integer unstabilized diffeomorphism assertion
is withdrawn/open, not disproved. Only a valid product-framed extension
would justify its earlier gluing proof.

The symbolic linear certificate is search/matsumoto_cocore_certificate.json,
with versioned operation registry matsumoto-cocore-linear/v1.
The generator and independent stdlib polynomial replayer certify the
encoded matrix and slice-exponent arithmetic, not embeddings or
geometric compositions. Its operations must never be represented as
Hurwitz moves or a geometric isotopy certificate.

Publication update (2026-09-08): matsumoto-proof remains the focused
dependency-closed extraction. The existing matsumoto-genus2-classification
repository is now the named DOI-publication base: its working tree contains
the surviving classification, standalone paper, source ledger, replay
certificates and withdrawal audit. Its old working tree and Git history were
recoverably backed up before cleanup; its old extension commit is not a
publication-ready commit. Neither folder may advertise a repaired barbell
extension. Public release is a separate gate requiring the actual reserved
DOI, final checks and the exact release commit; preparing a folder does not
establish that a push or DOI publication occurred.

## 18. Fresh Matsumoto augmentation and absorption audit

The ordinary proof in reports/MATSUMOTO_FRESH_AUDIT_AND_FOLLOWUP.md
extends the source-locked closed classification. Let b=B2,
u_0=d, u_(r+1)=u_r b u_r^-1 b^-1, and V_(r,n)=F F^(u_r^n).
For r,s>=0 and m,n integers, its claim level is exact_external:

```text
V_(r,m) ~_(H,conj) V_(s,n)
iff (m=n=0) or (r=s and |m|=|n|).
```

The new ingredient is the R-augmentation filtration of the exact generated
Torelli image, not a lower-central-series assertion about I_2. In the orbit
O=R s_d the splitting stabilizer is <rho(B0)>. The character sending rho(B2)
to 1 and rho(B0),rho(J) to 0 yields a Laurent-polynomial witness for the
exact augmentation order r+1. A global conjugator is not assumed to fix
this character: the invariant is the full augmentation filtration, which
is preserved semilinearly after support comparison forces preservation of O.

For q=(12345)^2 and P=F^q, raw B6 equality gives q c q^-1=d. The elementary
absorption proof gives F^(d^n) P ~_H F P, for every n. Thus W_n P ~_H F F P.
For C=F P, it also gives V_(r,n) C ~_H F^3 P, since every u_r is a word
in the factors d,b contained in C. These identities lift to Sigma_2^2;
the central full twist maps to the two-boundary multitwist.

The resulting infinitely many displayed complete prime cut systems in a
fixed fibration are distinguished only under fiber-preserving ambient
diffeomorphisms by the proved capped-side fibration invariants. Arbitrary
ambient inequivalence is not established. In the four-block case both
central sides have 16 critical points; they are distinguished by common
homological fixed-space dimensions 2 and 0, not by different factor counts.

Finite data: search/matsumoto_followup.json. Four full pure-Hurwitz replay
logs: certificates/matsumoto_absorption_{minus1,minus2,plus1,plus2}.json.
scripts/replay_matsumoto_absorption.py is an independent stdlib Artin
replayer with no generator/project imports. These check finite algebra;
they do not prove the imported Torelli theorem, the all-integer argument,
or the four-dimensional geometric interpretation. No novelty claim is made.

Polynomial refinement in the same report: if mu(u)=p(rho(B2))e_(s_d),
the projected module has Laurent image ideal (t-1)p(t). A possible global
conjugator preserving the orbit acts on this ideal by t -> t^(+/-1) and
a monomial unit. The proof uses the primitive stabilizer image in the free
part of R_ab; it does not assume a preferred character is fixed.

For a in {0,2,3,...}, define u_(0,a)=d B2 d^(-a) B2^-1 and
u_(r+1,a)=[u_(r,a),B2]. For nonzero m,n, the resulting words
F F^(u_(r,a)^m) and F F^(u_(s,a')^n) are equivalent exactly when
(r,a,|m|)=(s,a',|n|). All zero exponents give F F. This is an ordinary
exact_external proof, with profile (1-t)^r(1-at); it is not an assertion
that arbitrary Torelli words are classified by their Mess polynomial.
These words all lie in the same four-Matsumoto stabilization class as above.

## 19. Consolidated Matsumoto proof export (2026-10-20)

The user-requested GitHub-ready subfolder is the existing matsumoto-proof/,
now consolidated rather than duplicated. Its docs/ESSENTIAL_PROOFS.md
combines the original closed exponent classification, the polynomial family
of Section 18, the higher-Torelli tower from the current research report,
and their common central-product stabilization. Detailed proof notes,
source inputs, exact finite audits and eight full replay logs are included.

For the higher family e=B2 d B2^-1, v_1=d, v_(k+1)=[v_k,e], the
ordinary exact_external argument classifies F F^(v_k^n) by (k,abs(n))
when n is nonzero; all zero exponents give F F. Its key additional gate is
the proved split injection (H intersect I_2)_ab -> (I_2)_ab and the resulting
strict lower-central intersection, not a visible commutator alone. Finite
Magnus checks run through degree six and do not formally discharge that
all-degree argument. The surface Johnson membership bound 2k is distinct
from the exact degree k in the free Torelli lower central series.

These are source-dependent conventional proofs awaiting specialist review,
not complete Lean formalizations or novelty assertions. The specified
two-labelled-section lifts and fiber-preserving cut-system lower bounds
are tracked separately from arbitrary ambient neck equivalence and the
withdrawn unstabilized total-space claim. Unfinished equal-nonzero-profile
ideas are not included as results. The package has no parent imports or
bundled source PDFs; provenance and a checked manifest record its payload.
Preparing the local folder/archive does not imply a push or public release.

The subsequent user-requested consolidation adds Sections 21-27's
completed full-S classification and positive braid capping-kernel theorem
to that same folder. The combined entry point now covers those results
and the specified two-labelled-section braid-family upgrade. Four
dependency-closed independent checkers, the original finite census and
the 308-step free-group generation certificate accompany the proofs.
The ongoing peripheral/pointed interpretation is excluded. Historical
statements that the earlier export was frozen describe their checkpoint,
not the refreshed payload. No remote publication is implied.

## 20. Equal nonzero Mess profiles: a mod-p counterexample

The separate ordinary proof reports/MATSUMOTO_EQUAL_NONZERO_PROFILE.md
shows that equal nonzero Laurent profiles do not classify arbitrary
Matsumoto partial-conjugation words. With b=B2 and e=b d b^-1,

```text
F F^(d^3) is NOT equivalent to F F^(d^3 [d,e])
```

under Hurwitz moves and arbitrary oriented closed global conjugation.
Their integral Mess polynomials are both 3, and their entire integral
generated Torelli images both equal Z[O_c] + 3 I(O_d).

For an odd prime p, define D_2^(p)(I)=I^p[I,I], not gamma_2(I).
The split base abelianization gives N intersect D_2^(p)(I)=D_2^(p)(N).
The canonical degree-two augmentation tensor, projected onto the profile
{1,1} splitting labels, gives the exact image D_R(lambda_2^(p)(u)).
It vanishes for u=d^3 at p=3, but not for u=d^3[d,e]. Profile labels are
defined modulo two in surface homology, while tensor coefficients are
modulo p in the infinite Mess module. Homology alone does not see this.

The same proof applies to u_0=d^N and u_1=d^N[d,e]^q whenever p divides
nonzero N and does not divide q. No classification between the different
nonzero q cases is claimed. Both unstabilized examples have type (12,4),
fundamental group Z^2 and the specified two labelled sections of square -2;
both are absorbed by the common C=F F^((12345)^2). Arbitrary ambient neck
equivalence and the unstabilized smooth total spaces remain open.

Finite audit: search/matsumoto_equal_profile.json, generated and independently
checked by the equal-profile scripts. It contains two actual sixteen-factor
words and 48 arithmetic rows. It is not a Hurwitz log, a search exhaustiveness
claim, or a formal proof of the infinite subgroup argument. The exported
matsumoto-proof folder is unchanged by this research continuation.

## 21. Exact closed graph-product subgroup

The ordinary exact_external proof in reports/MATSUMOTO_GRAPH_PRODUCT_STRUCTURE.md
identifies S=<H,d> in the actual closed group. With a=B0,b=B2,j=J,

```text
S = <a,b,c,d,j | j^2=1, [j,a]=[j,b]=[j,c]=1, [a,d]=1>.
```

This is an injective presentation, not a group quotient inferred only from
relation checks. Its proof lifts R=F(rho(a),rho(b)) x C2 as <a,b,j>, uses
the actual stabilizer relations [j,c]=[a,d]=1 to index literal conjugates,
and applies Mess freeness and their distinct abelianization labels to prove
free independence. The closed Torelli kernel is the free group on
R/<rho(j)> disjoint union R/<rho(a)>, acted on by actual basis permutations.

The index-two subgroup obtained by forgetting j parity is
F(b,c) * (Z_a x F(d,j d j^-1)); j swaps the last two free generators.
This gives a deterministic word normal form on S, now implemented and
independently calibrated in the graph-product scripts and finite table.
The calibration covers 1,111 signed words through length three, 488 actual
closed states and 111 involution controls. It does not replace the ordinary
embedding proof. Compact multiplication/inversion preserve large integer
exponents without expanding them into generator strings.
It does not itself decide Hurwitz equivalence or ambient conjugacy in Gamma_2.

The distinction from the boundary-sensitive braid model is essential:
j^2 and [j,c] are nonidentity in raw B6 even though trivial after capping.
No boundary/section equality follows from this closed normal form, including
by an assumption that only a central ambiguity was forgotten.

## 22. All-word monodromy subgroup types and intrinsic block recovery

The ordinary exact_external proof in reports/MATSUMOTO_ALL_WORD_SUBGROUP_TYPES.md
classifies K(u)=<H,uHu^-1> for every u in the free subgroup <b,d>.
After free reduction and removal of outer b-powers, the middle word is:

```text
empty:             K=H,             index-two group F3,       chi_virt=-1;
d^N, N nonzero:    K=H *_<a> H,     index-two F4 * Z^2,       chi_virt=-2;
with internal b:   K=H * H,         index-two F7,             chi_virt=-3.
```

The exact rank-five free-group core has two internally disjoint paths
labelled u and tau(u), with b,c loops at their endpoints. It is already
folded after stripping outer b-powers. Its d0,d1-only subgraph determines
the full stabilizers and orbit coincidence, proving the whole index-two
kernel computation. This is not inferred from just the displayed H-copy
intersection or a finite search. Finite data in search/matsumoto_core_types.json
checks all 1,457 reduced words through length six (13/292/1,152 types) and
six longer stress graphs with no state cap or heuristic pruning.

The latter two groups have exactly two involution conjugacy classes with
centralizers the displayed H factors. Hence an arbitrary closed ambient
conjugator g between K(u) and K(v) lies in the necessary union
K(v) C_G(J) union K(v) v C_G(J). No sufficiency or preservation of S by an
ambient conjugator is assumed. This recovers block groups intrinsically
instead of assuming Hurwitz moves preserve the displayed block partition.

Consequently F F^(d^N) and F F^(d^N[d,b d b^-1]^q) are inequivalent for
all nonzero integers N,q, removing the earlier mod-p divisibility condition.
They still have identical entire integral Mess subgroup images. The middle
stratum is classified by abs(N); the mixed stratum is not fully classified.
All-word source/embedding and geometric statements remain ordinary proofs;
the new graph data are finite witnesses, not Hurwitz replay logs or Lean
formalizations. Boundary lifts and total-space comparison remain separate.

At the 342-test checkpoint, the stronger literal-word Hurwitz classifier
in reports/MATSUMOTO_WORD_CLASSIFICATION_WORKING.md was still a conjecture.
That pass did not discharge its additional normalizer/support and
double-coset gates. The subsequent ordinary proof and verification are
recorded in Section 23, not retroactively inferred from that earlier pass.

## 23. All-word Matsumoto Hurwitz classification

Section 22's closing candidate status describes the earlier checkpoint.
It is superseded by the ordinary exact_external proof in
reports/MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md. For all finite words u,v
in the actual free subgroup F(b,d), let r(u) be its freely reduced middle
after stripping outer b-powers and put f(u)=min_lex(r(u),r(u)^-1). Then

```text
F F^u ~_(Hurwitz, closed global conjugation) F F^v
iff K(u) and K(v) are conjugate in the full closed Gamma_2
iff f(u)=f(v).
```

The proof first recovers both H blocks intrinsically on the mixed H*H
locus and aligns them by a common inner adjustment. Uniform leading
Torelli tensor support recognizes O_d even for zero Mess profiles.
The full O_d-preserving part of the elliptic centralizer is
H< t3, iota >, by an integral plane-parity calculation. Its remaining
partial-inner action is rigid on the normalized b,d words. Empty and
pure-power strata are handled by the already proved subgroup types and
Mess content. This is not an assumption that arbitrary ambient conjugators
normalize the small graph-product subgroup.

Sufficiency strips outer b-powers and exchanges the two central-product
blocks when inverting the middle; these operations hold in raw B6 and
preserve the specified two labelled (-2)-sections. The associated oriented
sectioned fibration correspondence remains an external geometric input.
No classification of other lifts, all genus-two fibrations, underlying
smooth total spaces or arbitrary embedded necks is implied.

The number of classes represented through b,d word length N is exactly
1+(3^N-(-1)^N)/4. The finite table records all 1,457 reduced inputs
through six, 183 classes, 2,555 action rows, eight source equalities and
eleven signed plane witnesses. These finite checks do not prove the
infinite normalizer or support arguments.

The three new normalization logs use a faithful raw B6 representation by
Mod(S0,7) with the seventh puncture fixed, together with the integer Artin
exponent sum. The sphere kernel is <Delta6^2>; its exponent 30 restores
the entire center. This is distinct from closed genus-two/S0,6 capping.
The independent replayer verifies every local operation and product as
literal reduced free words and endpoint equality through fresh SB7 code
plus exponent sum. It shares external flipper and is not stdlib-only.
Small input calibrations compare the new model with faithful Artin actions
and include a nontrivial-center negative control. The frozen publication
export remains unchanged; the new ordinary proof is not formalized in Lean.

## 24. Three-generator Matsumoto normal form

The ordinary exact_external proof in
reports/MATSUMOTO_THREE_GENERATOR_CLASSIFICATION.md extends Section 23 to
all words in the actual free group F(b,c,d). Strip outer A=F(b,c) words.
The remaining middle r is classified by inversion and the single simultaneous
action alpha: d fixed, each internal A block conjugated by (bc)^-1.
Equivalently: generalized closed Hurwitz class, full closed generated-group
conjugacy, and the deterministic canonical fingerprint agree on this family.

The new whole-subgroup invariant uses P_j=1-(1-pi)^tensor j, where pi selects
all profile-11 Mess labels. This keeps tensor words with at least one such
letter, rather than requiring all letters to have that profile. Inside the
proved free T=S cap I, N=H cap I is the free factor on O_c. Its actual
retraction removes the base part of a Torelli conjugator by a right H
multiplier. Strict lower-central intersections give a first nonzero tensor
with no pure-O_c component and exact projected subgroup image D_R(w).
Its profile-11 letter support recovers O_d under every ambient conjugator.
The auxiliary retraction is not asserted to extend to I or be natural;
the final whole-subgroup image is natural. The support lemma holds for
S outside H, but the complete classification is asserted only for F(b,c,d).

The two-path core proof remains folded with internal b,c runs and still
recovers the whole generated group and its intrinsic H blocks. After the
same full-normalizer reduction as Section 23, free-product normal forms
give precisely r(v)=alpha^q(r(u)^epsilon), epsilon=+/-1. In basis b,z=bc,
the first non-z-power block has a unique leading z exponent. Setting it
to zero supplies an exact anchor, not a search over a bounded interval.

Raw B6 action identities on b,c,d and the four-move s=t3 stabilizer are
independently checked. Removing outer b/c letters, optional block exchange,
and simultaneous alpha transport give elementary replay logs with specified
boundary-fixed lifts. Thus the iff statement also holds for the canonical
two labelled (-2)-sections. No arbitrary lift, total-space, or ambient neck
classification follows; the geometric correspondence remains an external input.

Finite checks enumerate all 23,437 reduced three-generator inputs through
six (only adjacent inverse exclusions, no cap), 2,605 distinct middles/core
witnesses and 1,211 classes. Four full normalization certificates have
82,9,66,113 elementary/global operations. Independent prefix normalization,
graph checks, raw-source checks and local/product/endpoints replay support
the ordinary proof without replacing it. The frozen export is unchanged.

## 25. Full-S closed Matsumoto gluing classification

The ordinary exact_external proof in
reports/MATSUMOTO_FULL_CLOSED_CLASSIFICATION.md settles the two-block
closed problem for every u in S=<H,d>, not just F(b,c,d). It does not
automatically extend the specified-section theorem of Section 24.

The needed whole-group recognition uses the actual Bass-Serre tree of
S=H *_C (C x <d>), C=<a>. For any h in H outside C, the edge join
V=<C,hCh^-1> is C if h lies in <a,j>, otherwise free rank two; crucially
h is not in V. These local coset injections give an immersed path graph
of groups between the two H vertices. If r is its number of free gates,
the embedded path envelope is H*_C H when r=0, otherwise H*F_(r-1)*H.
The endpoint groups generate K=H*H in the latter case, not the whole
envelope if r>1. Thus the three full-S types are H, H*_C H and H*H,
according as u lies in H, in H<a,j,d>H outside H, or outside that double
coset. Its two intrinsic involution-centralizer blocks are the natural H's.

A separate common-inner alignment proof for H*_C H uses the same path
argument and the proper odd-index reflection subgroup in C2*C2. Together
with the already proved relative O_d support lemma and complete elliptic
normalizer, this proves for all u,v in S:

```text
F F^u ~_(Hurwitz, closed global conjugation) F F^v
iff K(u) and K(v) are conjugate in the full closed Gamma_2
iff v in H alpha^q(u^epsilon) H for some q in Z, epsilon=+/-1.
```

For a deterministic fingerprint, normalize the H double coset in
L=F(b,c)*(Z_a x F(d0,d1)), removing endpoint a-powers and final j parity.
Only tau swapping d0,d1 remains from the odd H coset. Anchor alpha's
common (bc)-conjugation on the first non-(bc)-power F(b,c) syllable and
compare the four finite images under tau and inversion. This is not a
bounded normalizer or Hurwitz search.

Finite census: all 73,811 freely reduced signed five-generator inputs
through length five, with j aliases retained and no cap, give 21,960
exact closed states and 408 fingerprint classes. Local folded graphs
independently check 1,865 H coset gates; finite dihedral controls illustrate
the all-integer index 2k+1. These are input/path witnesses, not Hurwitz logs.
The source embedding, immersion and converse remain ordinary proofs.

Boundary scope is explicit. In raw B6,
[j,c]=(45)^6(21)^-6 is a nonidentity exponent-zero noncentral element.
Its two separating curves bound a four-holed-sphere complement with the
two original boundaries; capping makes that complement an annulus. The
conjugate d[j,c]d^-1 is closed identity but gives different raw F^u and F
tuples. This is a capping-kernel control, NOT marked Hurwitz inequivalence.
The general section-preserving classification remains unproved. The earlier
F(b,c,d) sectioned construction is unaffected; the export remains frozen.

## 26. A noncentral boundary-kernel factor-double-coset obstruction

Keep the canonical raw lift F=(a,B1,b,c)^2, j=a B1 b c=Delta6,
H_tilde=<a,b,c,j>, r=[j,c], u=d r d^-1. The ordinary exact_external proof
in reports/MATSUMOTO_BOUNDARY_KERNEL_OBSTRUCTION.md establishes

```text
H_tilde u^m H_tilde = H_tilde u^n H_tilde iff m=n, for all integers m,n.
```

This is a statement about the actual lifted factor subgroup, NOT the full
pure-Hurwitz stabilizer or arbitrary two-boundary global conjugators.
All u^n cap to identity; FF^(u^n) has boundary product
t_delta+^2 t_delta-^2 and displayed section squares (-2,-2).

The based-sphere Artin action on P=F(x1,...,x5), with
x6=(x1...x5)^-1, has j-coinvariants Q=F(X,Y)*C2(t). The exact quotient map
is (X,Y,Y^-1 X^-1 t,t Y^-1 X^-1,X Y X^-1). Every source generator of
H_tilde acts trivially on Q. The map u induces inner conjugation by
g=v^-2, where v=X^-1 Y^-1 X^-2 Y^-1 X^-1 t X^2 Y X^2 Y.
The normal forms of g^n have length 26 abs(n); Q is centerless, so these
inner actions and hence the factor-subgroup double cosets are distinct.
The witness has zero abelianization. This is a nonabelian all-integer
proof, not an extrapolation from sampled powers.

The universal based-sphere coinvariant quotient of the whole generated
group <H_tilde,u^n H_tilde u^-n> is nevertheless Q for every n. Thus it
cannot distinguish those groups, prove their conjugacy, or obstruct full
marked Hurwitz equivalence. Q uses extra downstairs branch/basepoint
structure and is not identified with the total-space fundamental group.
The exact word artifact and independent stdlib Artin/free-product checker
are finite corroboration, not Hurwitz logs or a formal geometric proof.
This quotient argument alone did not settle the larger stabilizer or the
sectioned classification. Section 27 supplies the missing positive kernel
argument for the specified braid lifts. The publication snapshot is unchanged.

The known raw stabilizers p=15,q=24,s=3 already remove the detected Q
action. The kernel element k=p^2 s^-1 c^-1 b^-1 has point loop
(x1 x2 x3 x4)^-1 and Q image XY. Conjugating it by q,pq,q^2 realizes
the inner elements B=tY^-1,C=tX^-1,D=tYtX besides A=XY. Products give
the even-subgroup Schreier basis X^2=C^-1 A^-1 C^-1 D, XY=A,
YX^-1=B^-1 C,tX^-1=C. Hence every even inner Q action is realized by
known capping-kernel pure-Hurwitz stabilizers. An explicit basis word
matches u's action; its residual has a length-100 based loop with trivial
Q image. That argument alone did not prove residual factor/stabilizer
membership; Section 27 now proves it.
Do not expand finite orbit balls or promote the coarse double-coset
distinction into a full marked inequivalence claim.

## 27. Positive capping-kernel generation and the two-sectioned braid family

The ordinary exact_external theorem in
reports/MATSUMOTO_CAPPING_KERNEL_STABILIZER.md proves, for q:B6->Gamma2,
N=ker(q), H_tilde=<a,b,c,j>, and the raw pure-Hurwitz stabilizer A_tilde,

```text
N subset A_tilde = N_B6(H_tilde) = q^-1(M),
M = N_Gamma2(H) = the full closed pure-Hurwitz stabilizer.
```

The exact kernel sequence is 1-><z>->N->P_even->1, where z=Delta6^2,
P=F(x1,...,x5), and P_even is the index-two subgroup with all meridians
odd. Its nine Schreier basis elements are x1^2, xi x1^-1, x1 xi (2<=i<=5).
Twenty-four certified factor-subgroup commutator pushes/conjugates and
four known stabilizer-kernel lifts generate this entire free rank-nine
group. The positive certificate gives nine expressions, with 308 ordered
free-group multiplication replay steps. It does not rely on a bounded
failed membership search or on the Nielsen discovery algorithm.
The missing full-twist power is recovered by exponent sum, exp(z)=30.

Consequently all braid capping-kernel elements are actual Hurwitz
stabilizers of F; this does NOT make them identity as raw braids.
For the exact factor-kernel intersection, normality plus the four-element
free quotient gives (H_tilde intersect N)/<z> = ker(P->Q), with Q and
psi from Section 26. The length-100 Q-neutral residual is therefore a
factor word. The control u=d[j,c]d^-1 is a stabilizer but not a factor
word. The older pointed candidate k=[1234554321,t1] is likewise a
stabilizer but outside the factor subgroup; its expression needs z^-1.

For braid conjugators u,v with q(u),q(v) in the known closed subgroup S,
the Section 25 closed fingerprint now classifies their specified
two-labelled-section FF^u and FF^v as well. Sufficiency lifts the closed
M double cosets through A_tilde; necessity caps any boundary-group
equivalence. Thus the classification remains correct even if arbitrary
Gamma2^2 global conjugators are allowed for testing these displayed
tuples. Isomorphisms preserve base/fiber orientations and both labels.

The boundary kernel in this theorem is the BRAID-model kernel. We have
not asserted that B6 is the entire Gamma2^2, classified arbitrary
factorwise lifts or arbitrary sections, or proved total-space constancy.
The generation logs and stabilizer expressions are not full elementary
Hurwitz replay logs, and the all-kernel/geometric deductions are ordinary
proofs, not a complete Lean formalization. The frozen export is unchanged.

The stabilizer quotient is now identified as A_tilde/H_tilde =
F4 semidirect SL(2,Z). The exact sequence has kernel
N/(N intersect H_tilde)=Q_even. It splits by p=15 and q0=24 because
the braid relation holds raw and (p q0)^6=c j c j^-1 is an actual raw
identity in H_tilde. The closed quotient maps this section isomorphically
to SL(2,Z), so no extra section relation is assumed.
In the free basis (X^2,XY,YX^-1,tX^-1), the action tuples are
p: (f2 f3,f2,f1 f2^-1,f4 f1 f2^-1) and
q0: (f1,f4 f3^-1,f1^-1 f4^-1 f2^-1,f4).
The raw relation and free-group action relations are independently checked;
no geometric identification of this semidirect product is inferred yet.

## 28. Peripheral geometry and the full one-point/one-boundary stabilizer

The ordinary exact_external proof in
reports/MATSUMOTO_ELLIPTIC_QUOTIENT_AND_POINTED_STABILIZER.md identifies
the even subgroup of Q=F(X,Y)*C2(t) with the actual thrice-punctured
elliptic quotient. Its positive peripherals X^2,Y^2,(Y^-1 X^-1 t)^2
are f1, f3 f2, f2^-1 f4 f3^-1 f1^-1 f4^-1. With h1=f1 f3,h2=f4,
their product is [h1,h2], and (h1,h2,mu1,mu2) has an explicit two-sided
free-basis inverse. Filling the three peripherals therefore gives the
actual group Z^2, not merely abelianized data. The source p=15,q0=24
actions positively permute peripherals and are the three-strand Artin
action on X,Y,Z. Their cube is the deck action Ad_t and the filled
matrices are the standard upper/lower unipotents; Ad_t fills to -I.

The braids tau_i=(m_i R m_i^-1)R^-1, R=1234554321,
m_i=sigma_(i-1)^-1 ... sigma_1^-1, 2<=i<=5, have based inner loops
xi x1^-1. Their surface pushing loops are a2 a1^-1,a3 a1^-1,a4 a1^-1,
a1^-1 a2 a3^-1 a4 a1^-1. They have an exact two-sided free-basis inverse
before the closed surface relator is killed. Their pointed actions are
independently checked against inner conjugation on every generator.
Thus B6 surjects onto the FULL one-marked-point group. The raw full twist
maps to the remaining positive boundary twist, so the map after capping
only the other boundary also surjects onto the FULL one-boundary group.
Neither statement promotes B6 to the full two-boundary group or identifies
this map with the standard five-branch B5 injection.

For *=one marked point or one boundary, with fixed image tuple F_* and
its factor group H_*, the full pure-Hurwitz stabilizer and full normalizer
are exactly the preimage of the known closed stabilizer M. This follows
from surjectivity and the preceding all-kernel theorem. The whole surface
point-push kernel, or framed boundary capping kernel, is therefore absorbed.
The factor-group intersection with point pushing is exactly the kernel of
pi1(Sigma2)->pi1(T)=Z^2, via the actual filling diagram and the retained
ker(psi) theorem. Hence A_*/H_* = Z^2 semidirect SL(2,Z), with its
standard action; the pointed Torelli stabilizer is the preimage of the
closed H intersect I2. The quotient of that Torelli stabilizer by its
factor-group intersection is Z^2.

The closed full-S fingerprint consequently classifies the two-block words
for arbitrary conjugators in the FULL one-boundary group lying over S,
preserving the one specified section of square -2. This is distinct from
arbitrary factorwise lifts/sections. The two-boundary theorem keeps its
previous braid-family restriction. No universal-elliptic-family, new smooth
total-space, arbitrary ambient neck or complete Lean theorem is asserted.

The versioned finite registry is matsumoto-elliptic-marking/v2: t^2=1,
the literal orbifold Artin actions, the stated cap-a5 relation, and the
fixed boundary word B=a1 a2^-1 a3 a4^-1 a1^-1 a2 a3^-1 a4. The independent
checker accepts no alternative relations. search/matsumoto_peripheral.json
is a finite exact word/action audit, not an elementary Hurwitz certificate.
The covering/Birman/full-stabilizer deductions remain ordinary proofs.

The exact source comparison kernels are now also identified:
ker(B6->Gamma2^1)=normal_closure(R^2 z^-1) and
ker(B6->Gamma_(2,1))=normal_closure(z,R^2), with R=1234554321.
The raw identity R^2=z^2(2345)^(-10) makes the first relator the
standard pants multitwist t_delta+ t_delta- t_gamma^-1, where gamma
bounds the four-chain's genus-two neighborhood. Its exponent -10 proves
raw nonidentity/noncentrality. The actual one-boundary Aut(F4) images
of both R^2 and z are Inn(B), the positive unit boundary action; their
outer images alone would lose this framing. Six conjugates of the
relator have inner loops xi^2, including x6^2. Normal generation of the
filled punctures and the surviving infinite-order boundary center prove
the kernel formulas for all words. No finite normal-closure search or
new presentation priority claim is involved. The full two-boundary
stabilizer outside the symmetric braid image remains uncomputed.

## 29. A genuine two-section obstruction outside the braid image

The ordinary exact_external proof in
reports/MATSUMOTO_TWO_SECTION_OBSTRUCTION.md disproves the proposed full
two-boundary stabilizer-preimage extension. For an actual framed push
P_gamma of delta_- along a capped-surface loop gamma, kappa(P_gamma)=1.
If the previously proved elliptic quotient Lambda([gamma]) is nonzero
modulo two, FF^(P_gamma) and FF are not generalized-Hurwitz equivalent
in the full Gamma2^2, even permitting boundary-label permutation. Their
one-boundary images are literally identical. Hence one fixed sectioned
Matsumoto self-sum has at least two inequivalent choices of a disjoint
second section, both square -2, under oriented fibration isomorphisms.
This does not distinguish underlying fibrations or arbitrary ambient
four-manifold diffeomorphism classes of section pairs.

The invariant is the order of the entire generated monodromy image on
ORDINARY H1(Sigma2^2;F2), dimension five, not capped H1 and not relative
homology H1(Sigma,partial Sigma). The source group has order 8. The
two-block join after pushing has order 8 if Lambda([gamma])=0 mod2,
and order 32 otherwise. This invariant is natural under the full boundary
mapping class group; no naturality of the earlier auxiliary Q under
nonsymmetric classes is assumed. Homology is used only for obstruction:
zero detection is NOT an equivalence claim.

In the five-generator even-cover basis the three nonseparating source
matrices modulo two are I+vi ell_i, where v0=e1,v1=e2+e5,v2=e3+e4,
ell1=e2*+e5*,ell2=e3*+e4*,ell0=ell1+ell2. Their three independent
nilpotents have pairwise zero products, giving order 8. The disk push
acts by I+r eta, r=v0+v1+v2, eta=g^T J cap. Its effect adds
epsilon_i r ell_i, with epsilon=(x,x+y,y) for Lambda(g)=(x,y) mod2.
Nonzero (x,y) adds exactly two independent radical shears, making a
five-dimensional square-zero space and a group of order 32. This is
an all-loop linear algebra proof, not inference from the sixteen inputs.

Realization of the push shear uses the standard framed Birman sequence
and the two side twists of a pushed loop, differing in homology by one
boundary class. Any framing power is a boundary twist, invisible here.
The precise integral sign is immaterial to the mod-two obstruction.
The source chain action is derived before capping from the six-cone
Artin action. The paired source/push description, not arbitrary matrix
realizability, supplies the actual mapping classes used in the theorem.

Versioned registry: matsumoto-boundary-homology/v1, literal orbifold
Artin actions, the fixed boundary/capping relations from Section 28,
and the stated disk-push transvection formula. The independent stdlib
checker rebuilds source matrices and checks finite groups by nilpotent
linear spans, unlike the producer's complete Cayley closure. JSON lists
all sixteen mod-two loops and every finite image element, without state
caps/pruning. These are finite representation audits, not Hurwitz logs.
No complete two-boundary stabilizer classification, zero-sector
sufficiency, ambient neck theorem, complete Lean proof or novelty claim
is made. The publication snapshot is unchanged by this research beam.

## 30. An infinite zero-elliptic-sector tower of second sections

The ordinary exact_external proof in
reports/MATSUMOTO_ZERO_SECTOR_SECTION_TOWER.md constructs an actual
framed second-boundary push P along a1, with Lambda(a1)=0 integrally.
For Z_n=F F^(P^n), differing p-adic valuations of m,n for any odd prime
p imply generalized
Hurwitz inequivalence of Z_m,Z_n in the FULL two-boundary group, even
allowing boundary-label permutation; v_p(0)=infinity. All cap literally
to the same one-boundary tuple. Thus one fixed oriented sectioned
Matsumoto self-sum has infinitely many inequivalent additional sections
of square -2, under base/fiber-orientation-preserving fibration maps.
No arbitrary ambient section or underlying total-space distinction is
claimed, and equal valuations are not a sufficiency assertion.

The faithful groupoid model retains both boundary frames. In the basis
(a1,a2,a3,a4,p), V=a1 a2^-1 a3 a4^-1, U=a1^-1 a2 a3^-1 a4,
B=VU, p=V a5, the transported second boundary is b=p^-1 B.
A pair (A,c) fixes p and maps b to c b c^-1, beta to c beta.
The standard bounded DNB theorem realizes these exact inverse actions;
the report also supplies the two-boundary framing-correction proof.
Raw braid generators G_i come from the six-cone Artin action, while
E_i extend their capped four-generator actions by fixing p,beta.
P=(E1 E2 E3 E4)(G5 E5^-1)^-1(E1 E2 E3 E4)^-1 caps to identity
and has cap(c^-1)=a1. The positive boundary twists are (Inn_p,p) and
(id,b^-1); their product is the actual raw full twist including arc.

The natural invariant uses Out(F5/(gamma3 F5 F5^q)), q any odd integer,
not a preferred downstairs quotient. In BCH coordinates (L,T), with
T=Q L^-1 modulo the inner maps v wedge -, its product is
(L,T)(M,S)=(LM,T+rho(L)S), rho(L)S=(Lambda^2 L) S L^-1.
Use the OLD cover basis for these logarithms. The source factors all
have outer T=0. For the actual push, L=I+N, N^2=0, rho(L)T=T;
N=(-1,1,-1,1,-1)^T(0,1,1,1,1). The canonical difference
D=T-rho(A_B1)T has row-(1,2), input-a1 coefficient 5 and
row-(1,4), input-a1 coefficient 1.
Hence P^n=(I+nN,nT), and its B1 conjugate has outer central part
n rho(L^n)D. At q=p^(v_p(n)+1), this part is nonzero, whereas a
power with larger valuation is identity in the quotient. Its joined
image strictly enlarges the finite source image, proving all parameters
without enumerating those larger groups.

On ordinary rank-five homology, [A_J,A_B0]=L^2 exactly; this is NOT a
mapping-class equality. Since L^q=I, every odd-modulus homology image
already contains L. Thus all Z_n have identical ordinary homology
monodromy images modulo every odd q. At q=3 the class-two source and
joined outer images have orders 216 and 5832; the augmentation space
has dimension three. Six arithmetic tower rows are corroboration only.

Registry: matsumoto-two-basepoint-class-two/v1. The deterministic audit
search/matsumoto_zero_sector.json records exact forward/inverse/arc
actions, four based pushes, rational matrices, the complete 216-element
linear group, its augmentation basis and finite power/valuation rows.
An independent stdlib checker reconstructs groupoids with tuple words
and all 25 quadratic Magnus coefficients, unlike the BCH producer.
These are exact algebra audits, not elementary Hurwitz replay logs or
Lean proofs of the geometric result. The complete two-boundary
stabilizer, equal-valuation classification, arbitrary factorwise lifts
and arbitrary ambient section equivalence remain open. No novelty is
claimed; the delivered publication snapshot is unchanged.

The unit coefficient in D supports every odd prime, not just the six
3-adic audit rows. Sign reversal Z_n~Z_-n follows from simultaneous
conjugation and central-product block exchange. The remaining exponent
comparison is the power-of-two gap; no full |n| classification is asserted.

## 31. Exact all-integer classification of the displayed section-push powers

Section 30's power-of-two gap is superseded by the ordinary exact_external
proof in reports/MATSUMOTO_SECTION_PUSH_POWER_CLASSIFICATION.md:
for the same actual framed boundary push P, all integers m,n satisfy
F F^(P^m) ~_(Hurwitz, full two-boundary global conjugation) F F^(P^n)
if and only if abs(m)=abs(n). Necessity allows boundary permutations;
sufficiency preserves both individual labels. Thus one fixed oriented
sectioned Matsumoto self-sum has a displayed family of additional
sections classified exactly by nonnegative integer |n|. This is not a
classification of all sections or arbitrary ambient diffeomorphisms.

The characteristic torsion-free quotient N=F5/gamma3(F5) has intrinsic
outer-IA kernel U=Hom(Z5,Lambda2 Z5)/{v wedge -}, free of rank 45.
The five signed-unit inner pivots make this an integral direct-summand
quotient embedded in its rational coordinates. No integral splitting
of the full automorphism extension is assumed. Every ambient mapping
class acts on U by an integral unimodular map, so the gcd of all
coordinates of an image-subgroup intersection with U is invariant.

Let A0,A1,A2 be the source B0,B1,B2 rank-five homology matrices,
Ac=I, Hlin=<A0,A1,A2>, and P=(L,T) in rational class-two coordinates.
Exact matrix words give L A0 L^-1=A0,
L A1 L^-1=A2 A0 A1 A0^-1 A2^-1,
L A2 L^-1=A0 A1 A0 A1 A2^3,
L^2=[A0 A1 A2,A0]. Therefore L normalizes Hlin integrally.
These are NOT mapping-class identities or normalization of the full
factor subgroup. The source image is (Hlin,0); P^n=(L^n,nT).

Write D_h=T-rho(h)T and D=span_Z{D_h:h in Hlin}. The three seed
differences are integral, and D_A1 has a coordinate 1. Since rho(Hlin)
is integral, D is an integral module of content one; saturation of D
is not asserted or needed. The generated class-two image is exactly
K_n=nD semidirect Hlin: conjugating the source gives all (h,nD_h),
and multiplication by (h^-1,0) gives every seed translation. Both
containments prove K_n intersect U=nD. Its coordinate gcd is |n|,
including zero, so arbitrary ambient conjugacy forces abs(m)=abs(n).
The positive sign symmetry is a global P^-n conjugation followed by
central-product block exchange (64 elementary inverse moves).

Registry: matsumoto-integral-outer-IA/v1. The deterministic audit
search/matsumoto_section_power.json hashes the preceding groupoid
audit and contains 23 complete matrix-multiplication replay steps,
unit inner pivots, integral seed matrices and content controls.
The independent checker reconstructs the previous tuple-groupoid/
Magnus data and verifies all new integral identities without producer
or project-model imports. These are finite algebra/replay checks,
not full Hurwitz logs or formal proofs of the all-parameter/geometric
argument. Sectioned geometry still uses the independently aligned
actual push and retained source monodromy correspondence. No novelty,
all-section, arbitrary ambient or new total-space theorem is claimed;
the delivered publication snapshot remains unchanged.

## 32. A homology-invisible second-section family and its exact module type

The ordinary exact_external proof in reports/MATSUMOTO_HOMOLOGY_INVISIBLE_SECTIONS.md
uses the actual framed commutator R=[Q1,Q2] from the calibrated push basis.
Its exact pushing loop is [a1,a2], its one-boundary capping is identity,
and its ordinary integral rank-five homology action is identity. Thus
every Y_n=F F^(R^n) has the SAME ordered factor-by-factor integral
homological monodromy as FF. This includes the uncapped boundary fiber,
not only closed homology or the generated homology group.

In the natural torsion-free class-two outer action R=(I,S), S is a
nonzero integral outer-IA vector. Its full source augmentation module
D_R=span_Z{S-rho(h)S:h in Hlin} has integral basis u=D_A1,v=D_A2.
The source actions on this basis, with columns the images, are
A0: [[-1,-2],[2,3]], A1: [[1,-2],[0,1]], A2: [[1,0],[2,1]].
They have determinant one; the seed/orbit/closure argument proves
equality of the entire integral module, not a sampled or mod-p rank.
A nonzero two-column minor is -2 (not an embedding-saturation proof),
and u has coordinate 1 at wedge (1,2), input a3. Hence content(D_R)=1.

For the preceding P family, the full integral module has basis
(D_A1,D_A2,rho(A0)D_A1), rank three, also certified by explicit origins,
integral seed coordinates and every generator/inverse action. Its
nonzero three-column minor is -12; no primitive embedding is inferred.
The combined five-column rank is five, a fixed-marking rational
direct-sum observation, NOT a mixed-word classification.

The actual monodromy image K^Y_n has K^Y_n intersect U=nD_R by the
same exact whole-image kernel argument as Section 31, now with L=I.
Thus the union of the two displayed families is classified by intrinsic
outer-IA rank/content: common zero (0,0), P powers (3,|n|), R powers
(2,|n|) when n is nonzero. Equivalence permits arbitrary two-boundary
global conjugation and boundary permutations. Necessity follows from
the natural integral lattice; sufficiency is sign symmetry by an actual
global conjugation and central-product block exchange, preserving labels.

All cap literally to F1F1, so these are inequivalent additional-section
data on one fixed oriented sectioned Matsumoto self-sum, not different
underlying fibrations or arbitrary ambient four-manifold classes.
No classification of all sections or mixed P^a R^b words is asserted.

Registry: matsumoto-IA-commutator-module/v1. The deterministic audit
search/matsumoto_commutator_section.json hashes its two prerequisite
audits, replays four actual groupoid multiplications, and stores the
precise loop/forward/inverse/arc data, integral outer-IA vector and
complete integral module-basis certificates. The independent stdlib
checker uses exact rational Gaussian elimination, unlike the producer's
SymPy calculation, and reconstructs the preceding actual groupoid and
Magnus data without producer/model imports. These are groupoid/module
audits, not expanded Hurwitz logs or complete Lean/geometric proofs.
No novelty claim or change to the frozen publication snapshot is made.

## 33. Mixed pushes form a graph lattice; Smith data are necessary only

The ordinary exact_external proof in reports/MATSUMOTO_MIXED_SECTION_GRAPH.md
computes F_(a,b)=F F^(P^a R^b) for all integers a,b. rho(L)S_R=S_R
exactly, so the class-two image of the ORDERED mixed word is
(L^a,aT+bS_R). The actual pushes do NOT commute: the based pushing-loop
homomorphism sends [P,R] to the nonempty reduced [a1,[a1,a2]], even
though its class-two outer image is identity. Neither nonidentity of
that conjugator nor quotient commutation proves a Hurwitz conclusion.

The full integral source modules are matched by the equivariant
surjection Phi:D_P->D_R, matrix [[1,0,-1],[0,1,2]], kernel Z(1,-2,1).
It matches every seed and commutes with every source generator/inverse
action. Hence the actual whole-image outer-IA intersection is
D_(a,b)={a*x+b*Phi(x):x in D_P}. This is a rank-three graph for a!=0,
rank two for a=0,b!=0, and zero at the origin, NOT an independent
rank-five sum. The monodromy image is D_(a,b) semidirect Hlin.

The combined embedding's row lattice in Z5 has basis
[[2,0,0,0,0],[0,1,0,0,0],[1,0,1,0,0],[1,0,0,1,0],[0,0,0,0,2]],
of index four. Every source row is an integral combination of these,
and these are integral combinations of actual source rows numbered
48,44,43,14,45 (zero-based), whose determinant is -4. Both containments
are independently checked, not inferred from rational rank.

After multiplying by the mixed coefficient matrix (aI3;bPhi), the
inclusion's nonzero Smith factors are those of
[[2a,0,0],[0,a,0],[a,0,a],[a+b,0,-b],[0,2b,4b]]. For a!=0 they are
(g,epsilon*g,epsilon*abs(a)), g=gcd(a,b), epsilon=gcd(abs(a)/g,2).
For a=0,b!=0 they are (abs(b),2abs(b)); the origin has no nonzero factors.
The all-parameter proof computes determinantal ideals:
Delta1=g; Delta2=gcd(a^2,ab,2b^2)=g^2*epsilon;
Delta3=gcd(2a^3,2a^2*b,4a*b^2,a^2*(a+2b))
      =abs(a)*g^2*epsilon^2.

These are intrinsic Smith invariants of the integral outer-IA image
kernel, so any full two-boundary equivalence (including label swaps)
forces (abs(a),gcd(a,b)) to agree. This is NECESSARY ONLY. At a=1 the
Smith data are constant for every b and do not prove image-group
conjugacy or actual Hurwitz equivalence. For fixed a, every factor's
integral homology matrix is independent of b. The examples a=6,
b=1,2,3,6 are therefore inequivalent despite the same homological
tuple; all cap to the same one-section fibration. No equality of their
section H2(X) classes or arbitrary ambient inequivalence is asserted.

Registry: matsumoto-mixed-graph-Smith/v1. The deterministic audit
search/matsumoto_mixed_sections.json hashes its prerequisite audit,
records exact intertwiner/row-lattice containments, an actual ordered
mixed product and the noncommutation control, and checks all 289
arithmetic pairs -8<=a,b<=8. This is not a Hurwitz search or a proof by
sampling. The independent stdlib checker reconstructs the actual prior
groupoid/module data and computes all small minors, unlike the producer's
Smith routine. The geometric, whole-kernel and all-parameter deductions
remain ordinary proofs, not Lean theorems. Mixed positive equivalences,
all sections, arbitrary ambient classes and novelty remain unclaimed;
the separately delivered publication snapshot remains unchanged.

## 34. Integral parity of a prescribed rational mixed transport

The ordinary exact_external proof in
reports/MATSUMOTO_INTEGRAL_TRANSPORT_PARITY.md concerns the COMPLETE
class-two subgroup images K_(a,b), not actual Hurwitz equivalence.
With Q=I+X, X=(1,-1,0,0,1)^T(0,0,1,1,0), X^2=0, exact identities
give QA_i=A_iQ, rho(Q)x=x+Phi(x) on D_P and rho(Q)y=y on D_R.
Thus the rational outer element (Q,0) conjugates K_(a,b) to K_(a,b+a).
This does not assert an integral splitting of the full outer extension.

An actual boundary-group word C=R^-1 T3 T4^-1 g0^2 has class-two image
(Q^2,0), where g0=Q3^-1 G3^-1 Q3, and T_i are the specified extensions
of tau_i=m_i(1234554321)m_i^-1(1234554321)^-1. Here m_i is the descending
inverse chain (i-1)^-1 ... 1^-1. Five exact groupoid composition steps
retain inverse words and the arc prefix. They are NOT Hurwitz moves.
Therefore C^j conjugates the MODEL images K_(a,b) to K_(a,b+2ja), for
all integers a,b,j. No stabilization of the actual factor tuple by C
or actual mixed-word substitution identity is claimed.

For the actual lift g0=(Q,V0), a mod-two dual on concatenated source
coboundaries has zero-based support
{3,6,11,12,13,16,18,28,31,73,77,105}. It annihilates the coboundaries
of all 45 primitive integral outer-IA basis vectors, and all 15 placements
of the combined five module basis vectors, but evaluates to -1 on
Delta(V0). Since every integral outer lift of Q is (Q,V0+Z), Z in U_Z,
no such lift can conjugate any K_(a,b) into another family image. Using
the actual even word reduces every odd Q-power to this obstruction.
The cyclic rational transport meets the integral outer group and the
actual mapping-class image in exactly its even powers.

This is a prescribed-linear-part theorem, NOT full integral subgroup
nonconjugacy or a mixed Hurwitz classification. Section 35 supplies a
different-linear-part geometric conjugator for the first pair's
class-two subgroup images, not an actual Hurwitz decision. The new
registry is matsumoto-prescribed-transport-parity/v1. The deterministic
audit and independent stdlib tuple-groupoid/full-Magnus checker verify
all finite identities and reject altered records. The all-parameter
conjugacy and nonconjugacy deductions are ordinary proofs; the parent
Lean build does not formalize them. The publication snapshot is unchanged.

## 35. An actual conjugator for the first class-two subgroup collision

The ordinary exact_external proof in reports/MATSUMOTO_CLASS_TWO_COLLISION.md
settles subgroup-image conjugacy for K_(1,0),K_(1,1), NOT the actual
mixed Hurwitz problem. An explicit boundary-labelled geometric word g
has class-two image (L,S), L rows
(-1,1,3,-1,-1),(2,-1,-4,1,1),(-2,0,1,-1,1),(2,1,1,1,-2),(-2,1,3,0,1).
Six positive source matrix words prove LHL^-1=H in both directions.
The integral kernel basis transport is [[4,2,1],[-5,-2,-1],[2,1,1]],
of determinant one. The three original source displacements of S
have target coordinates (0,0,0),(-1,0,0),(0,-1,0). The cocycle law
extends them to H; canceling these displacements with the whole target
translation subgroup proves BOTH whole-subgroup inclusions.

With p=G1 G5,q=G2 G4 and the specified extension point pushes T_i from
Section 34, write g=h g_* where
h=[Q1,Q2]^6 [Q1,Q3]^-2 [Q2,Q3] [Q2,Q4]^2 T2 T3 T4^-2 T5,
g_*=Q1^3 Q2^-4 Q4^2 p^-4 q^-1 (B2^-1 B0^-1)^2.
These are actual mapping-class words; no commutation in the full group
is assumed. Their 225 primitive representation compositions are NOT
Hurwitz moves or full free-groupoid-prefix certificates. The independent
checker reconstructs exact framed geometric primitives and quadratic
Magnus images and replays all representation and source-normalizer steps.
Registry: matsumoto-realized-subgroup-conjugacy/v1.

The odd prescribed Q-power obstruction of Section 34 remains true;
the new conjugator has a different linear part. Thus that obstruction
does NOT extend to full subgroup nonconjugacy. Every functorial further
quotient of the SAME class-two representation inherits the conjugacy,
so larger congruence moduli cannot rescue that subgroup invariant.
This says nothing about Hurwitz/Nielsen equivalence of ordered tuples,
even in the quotient, nor conjugacy of the full geometric subgroups.
Restored based/peripheral/arc data, a higher surface-group quotient or
tuple-level information can supply a distinct gate. This does not exhaust
all framed class-two information. The actual mixed equivalence problem, all sections,
arbitrary ambient claims and full Lean formalization remain unproved;
the standalone publication snapshot remains unchanged.

## 36. The restored two-object class-two collision and actual framing kernel

The ordinary exact_external proof in
reports/MATSUMOTO_FRAMED_CLASS_TWO_COLLISION.md restores the BASED
class-two action and connecting arc, retaining both positive boundary
twists as distinct nontrivial units. For (A,c) with A(p)=p,
A(b)=c b c^-1, store the inverse arc a=c^-1; composition is
(A,a)(A',a')=(AA',a A(a')). No inner projection is applied to the based
degree-two correction T=Q L^-1.

On ACTUAL mapping-class images the based-to-outer kernel is Z Inn_p,
since p has primitive nonzero homology. The source monodromy F supplies
that unit. Any factorization subgroup containing a canonical F block
or its actual conjugate is therefore the full preimage of its outer
image in the based image group; an actual outer-image conjugacy lifts
automatically to based images throughout that family. A multiple of
the unit would not suffice. The framed-to-based kernel is exactly the second boundary
twist: if A=Id modulo gamma3 then A fixes B=pb in gamma2 modulo gamma4,
forcing [c,b] in gamma4. Writing c=b^m d, d in gamma2, the degree-three
tensor [homology(b),degree2(d)] is zero; its explicit 125-by-10 matrix
has a unit maximal minor, so d is in gamma3. Thus the actual framed-to-
outer kernel is the central Z2 of the two unit boundary twists. This
is NOT the kernel of the full mapping-class representation, nor the
larger kernel of all abstract truncated-compatible automorphisms.

The raw factor subgroup commutes with the deck swapping the two frames;
its kernel over its linear image H is exactly the primitive diagonal
unit z=t_delta+ t_delta-. For each displayed mixed subgroup, normalize
conjugated source generators using the positive rho(P)-normalizer words.
Its COMPLETE homology kernel in the restored image is the integral
source-orbit module generated by z and these IA seeds. The natural
51-coordinate truncated IA group is abelian; no claim that all its
elements are geometric is made. Two module witnesses, each rank four,
give 29 actual origins, both lattice containments, signed-generator
integral stability and nonzero minors (4 and 16, not saturation proofs).
Their outer rank is three and their frame kernel is the diagonal unit.

The same actual g of Section 35 has determinant-one kernel transport
[[3,-6,0,2],[-2,5,-1,-3],[2,-4,0,1],[-2,4,1,0]], and source residual
coordinates 0,(82,-81,79,-78),(7,-7,5,-4). Exact kernel transport,
source membership and full projection H prove both whole-subgroup
inclusions. No splitting of the central extension is assumed.

Registry: matsumoto-framed-class-two-kernel/v1. All 225 framed prefix
steps project to the earlier outer replay. The independent stdlib
checker uses full quadratic Magnus data and verifies lattice witnesses
without Hermite/Smith or producer imports. A boundary-compatible central
arc control is proved nonprolongable by the next-degree tensor condition.
The geometric kernel and all-group deductions remain ordinary proofs,
not a Hurwitz replay or full Lean formalization. Ordered tuples, original
fibrations, all sections and arbitrary ambient claims remain unresolved.
The next distinct gate is class three or ordered-tuple information;
the standalone publication snapshot remains unchanged.

## 37. Actual framing kernels at all levels and degree-three diagnostics

The ordinary exact_external proof in
reports/MATSUMOTO_ALL_LEVEL_FRAMING_KERNEL.md works in the ACTUAL
boundary-labelled mapping-class images on N_r=F5/gamma_(r+1), r>=2.
The based-to-outer kernel is Z Inn_p, the framed-to-based kernel is
the primitive second boundary twist, and the framed-to-outer kernel is
the central Z2 of the two independent positive boundary twists.
These are kernels BETWEEN IMAGE GROUPS, not faithfulness assertions
for a finite nilpotent mapping-class representation.

The free-group input is: for primitive x, [w,x] in gamma_(q+1) forces
w in <x> gamma_q. Its proof uses the centralizer of a degree-one letter
in the free associative algebra and the free-Lie leading tensor. An
actual A trivial on N_r fixes gamma2 modulo gamma_(r+2). Since p b=B
lies in gamma2 and p is fixed exactly, the boundary equation forces
[c,b] in gamma_(r+2), excluding the spurious central arcs allowed by
the truncated equations alone. Both p and b are primitive in F5.

The Matsumoto product supplies the primitive based kernel unit at every
level. Thus an actual outer-image conjugator automatically lifts to
based subgroup images for any displayed subgroup containing F.
Raw source groups have diagonal framing kernel by the deck involution.
The two mixed groups retain their audited diagonal kernel at all higher
levels by projection to class two. If an actual conjugator matches their
outer images at a level, their framed lift discrepancy is a character
of the common outer image into Z2/diagonal Z = Z; no splitting of the
extension is assumed. Outer-image conjugacy at class three remains open.
More sharply, actual inter-level framed kernels map isomorphically to
inter-level outer kernels: the constant central unit lattice supplies
a unique correction. For the known actual g which already matches the
complete framed class-two mixed subgroups, equality of higher outer
subgroup images is equivalent to equality of their higher framed images.
Lift two elements with the same outer image; their central difference
projects into the old diagonal and hence is diagonal at every level.
This is for g (or another actual conjugator satisfying the class-two
hypothesis), not all possible outer conjugators automatically.

The new integer standard-Magnus model stores 155 positive-degree
coefficients through degree three, inverse maps and the inverse arc.
An independent stdlib sparse-convolution implementation reconstructs
the actual primitives. All 225 known-g prefixes reduce exactly to the
previous framed class-two calculation. Source c=(21)^6 and raw
[j,c]=(45)^6(21)^-6 are class-two identity but have primitive nonzero
cubic action, with coefficients -1 and +1 at X1 X2^2 on a1. One fixed
old source expression has a residual with trivial class-two image and
cubic coefficient 29 at X1^2 X2 on a1. This is failure of that expression,
NOT failure of subgroup membership or of all possible conjugators.
The separating factors P c P^-1 and PR c (PR)^-1 still coincide here.
More generally, all integer P^a R^b conjugates of c have class-three
image independent of b: R has linear identity, c has trivial class-two
based action, and degree counting makes their commutator based-trivial
at class three. Its class-two framed image is trivial as well, so the
constant primitive framed-to-based kernel forces full framed triviality.
This ordinary all-integer deduction does not assert that actual P,R
or R,c commute in the full mapping-class group.

Registry: integral-magnus-three-two-object/v1. The JSON is a finite
diagnostic artifact, not an elementary-Hurwitz certificate or whole
higher-kernel presentation. Negative membership requires the ENTIRE
new image kernel; positive expressions could instead prove inclusion.
No mixed Hurwitz classification, underlying-four-manifold theorem,
full Lean formalization or publication-snapshot change is asserted.

## 38. Complete finite degree-three collision by a geometric correction

The exact_external finite theorem and ordinary completeness argument in
reports/MATSUMOTO_FINITE_DEGREE_THREE_COLLISION.md concern the actual
two-object standard-Magnus representation over F2 through degree three.
It is not naive reduction of rational BCH coordinates. Source c remains
nontrivial here, so this is not homology-only evidence.

For K0=<H,P H P^-1> and K1=<H,PR H (PR)^-1>, the entire lower quotient
has 4096 states, with all 65,536 signed directed edges processed. Literal
lower based/arc coefficients give exact canonicalization; there is no
pruning and the 65,536-state cap is not reached. With left Cayley edges,
RIGHT errors t_(sq)^-1 s t_q generate the WHOLE elementary-abelian top
kernel by the rewriting s(t_q n)=t_(sq) e_(s,q) n. Its rank is 26 for
both groups, hence each complete finite image has order 2^38.

The known actual g fails six of eight memberships in each direction.
For h=[Q2,[Q1,Q3]][Q2,[Q2,Q3]][Q3,[Q2,Q4]], the actual g-sharp=h g
matches both complete finite images. All eight original generators in
each direction are checked. The correction has 30 primitive letters;
the supplied g-sharp has 255, NOT 255 Hurwitz moves. It is an actual
disk-push word, is integral framed class-two identity, and caps to
one-section identity. No abstract tensor realization is assumed.

Registry: mod-two-magnus-schreier/v1. The independent stdlib verifier
uses C_g(f)=a_g A_g(f) on a 156-dimensional binary tensor space, not
the producer's augmentation formulas. It independently recomputes all
quotient states/edges and checks supplied kernel bases by span/rank.
Finite edge digests are not full-state elementary-Hurwitz replay logs.

Integral class-three image conjugacy remains open. Selected integer
actual-origin lattices and an affine correction test were exploratory
lower bounds, not whole kernels, and their failed mod-four test is not
nonmembership or nonconjugacy. No original tuple/fibration equivalence,
underlying-four-manifold theorem or full Lean proof follows. Freeze
this finite subgroup quotient for the pair; prioritize an exact integral
kernel presentation or ordered/peripheral data. Publication unchanged.

## 39. Complete integral class-two source presentation

The ordinary exact_external proof in
reports/MATSUMOTO_INTEGRAL_SOURCE_PRESENTATION.md presents the ACTUAL
INTEGRAL FRAMED CLASS-TWO SOURCE IMAGE, not the full geometric subgroup.
With a=B0,b=B2,j=B0 B1 B2 c,u=[j,a],v=[j,b],z=j^2, its presentation is

```text
z central, j^2=z, u=[j,a], v=[j,b], [u,v]=z^-8,
a u a^-1=u,        a v a^-1=z^-4 u^-2 v,
b u b^-1=z^4 u v^2, b v b^-1=v,
j u j^-1=u^-1,     j v j^-1=v^-1.
```

Each element has UNIQUE normal form z^t u^m v^n w(a,b) j^epsilon,
with integral t,m,n, reduced free w, epsilon=0 or 1. Completeness is
not inferred from relation tests. The active linear matrices are
[[1,-2,0],[0,1,0],[0,0,1]], [[1,0,0],[2,1,0],[0,0,1]], and
[[-1,0,0],[0,-1,0],[-2,-2,1]]. A projective ping-pong argument makes
the first two free; the translations have independent rows (0,-4),(4,0).
Thus the uncharged presentation is the exact linear image. Quotienting
the charged presentation by its central z gives that linear group, while
z's nonzero inverse-arc homology proves infinite order. This proves the
charged presentation injective as well as surjective.

The kernel over F(a,b) x C2 is the Heisenberg group [u,v]=z^-8.
The full source image is torsion-free, so its extension over that C2
does not split. Its source-to-linear kernel is exactly the diagonal <z>.
No arbitrary truncated realization or global integral splitting is used.
The registry is matsumoto-integral-source-central-extension/v1. The
independent stdlib checker reconstructs full integer Magnus states,
checks all thirteen relations/central charges, five nonzero cubic lifts,
and evaluates finite normal-form witnesses without importing the collector.
The all-word proof remains ordinary mathematics, not a complete Lean proof.

Adjoining the known Z4 module, source actions and diagonal identification
gives a presentation of each mixed class-two image: reduction to module
times source plus source-kernel identification proves injectivity. Lifting
the COMPLETE relators normally generates the new integral cubic kernel.
The working cubic calculation now reports stable rank-44 modules and
positive membership for the corrected g, but independent integer-basis
and full inverse-arc witnesses remain REQUIRED before promoting it.
Selected rational origins must not substitute for integer-basis stability.
No integral cubic/Hurwitz/fibration theorem is asserted by this section.
Publication remains unchanged.

## 40. Complete integral framed cubic subgroup collision

The ordinary exact_external proof and independent replay in
reports/MATSUMOTO_INTEGRAL_CUBIC_COLLISION.md close the integral gap left
in Sections 38-39. Let K0 and K1 be the COMPLETE integral framed class-three
images of <H,P H P^-1> and <H,PR H(PR)^-1>, where P=Q1,R=[Q1,Q2].
The actual gSharp=h*g, with the earlier 225-letter g and

```text
h=[Q2,[Q1,Q3]] [Q2,[Q2,Q3]] [Q3,[Q2,Q4]],
```

has 255 primitive mapping-class letters, is the same corrected word as
in the finite theorem, and conjugates K0 onto K1. These are representation
operations, not 255 Hurwitz moves. The correction is identity in the
entire framed class-two action. Every cubic comparison retains five
generator images plus the inverse connecting arc, all 750 integer entries.

All complete source/module presentation relators lift to actual origins.
Each closure round records both integer basis containments, a nonzero
independence minor and actual signed-generator conjugation recipes.
The final rank-44 bases are stable under all sixteen signed original
generators of each group. The final expansion has indices four and two
despite equal rational ranks; selected rational origins are insufficient.
The ordinary presentation/normal-closure argument identifies the whole
new kernels. More directly, all eight original generator inclusions in
EACH direction are positive word-power witnesses in the other group,
so they prove full image conjugacy without relying on kernel completeness.
The rank-44 kernel transports are also integer inverses.

The independent stdlib checker reconstructs actual origins by sparse
Magnus arithmetic; its top action uses C'=(L tensor L tensor L) C L^-1 and
z'=(L tensor L tensor L) z-C'v, independently controlled by full compositions. It imports
no producer, group model, SymPy, Hermite or Smith implementation. The
registry is actual-origin-integral-cubic-module/v1. Exact witness JSON,
not a projection or rank, keys any in-process verification cache.

This closes the subgroup-image invariant and every congruence/based/outer
quotient of this same representation for this pair. It does NOT prove
ordered-tuple equivalence, Hurwitz equivalence, full geometric subgroup
conjugacy or an isomorphism of the original sectioned fibrations. No
arbitrary top tensor is declared geometric. No full Lean formalization,
novelty assertion or publication-snapshot change is made. The remaining
distinct route is exact Birman/peripheral or ordered-tuple data, not an
automatic increase to degree four.

## 41. Marked abelianizations of the mixed image groups

The ordinary exact_external presentation argument and independent replay
in reports/MATSUMOTO_MARKED_ABELIANIZATION.md identify the marked
abelianizations of both complete integral framed mixed images at levels
two and three. This is the abelianization of the GENERATED IMAGE GROUP,
not the surface homology action or the full geometric generated subgroup.
The eight classes are alpha,beta,gamma,zeta and their primed counterparts.
At level two the complete relations are zeta=zeta'=0, alpha'=alpha,
2(beta'-beta)=2(gamma'-gamma)=0, and 8(alpha+beta+gamma)=0. The quotient
is Z^2 plus cyclic torsion 2,2,8. At level three the relations are
alpha'=alpha, 4(beta'-beta)=4(gamma'-gamma)=0, and
2((beta'-beta)+(gamma'-gamma)+(zeta'-zeta))=0. The quotient is Z^4
plus cyclic torsion 2,4,4. The marked relation lattices agree literally.

The complete source/module quotient presentation must retain ZERO cubic
relators. For an actual extension with free abelian kernel T, quotient
relators lifted to T and signed conjugation actions present the whole
group: any presentation-kernel element lies in T, where the actual basis
is independent. Adjoining actual word definitions T_j=w_j(X) gives all
abelianized relations [r_i]-E*c_i and E*(I-A_x), with E the actual
free-word exponent matrix. Every exponent transport and relator lift
is independently replayed, including the full inverse-arc coordinates.
Both integer lattice containments and an explicit unimodular split are
checked; HNF or Smith output alone is not evidence of completeness.

The SAME actual gSharp and inverse from Section 40 match the factor
classes by permutation (0,6,5,7,4,2,1,3), zero-based. All eight original
generator images are evaluated from their certified inclusion words and
the differences have integer target-relation coordinates. The lower-level
match follows by reduction. This is stronger than an unrealized abstract
marked isomorphism, but does NOT prove internal nonabelian conjugacy,
Hurwitz equivalence, fibration isomorphism or full geometric-group
abelianization equality. The registry is
marked-image-abelianization-from-actual-origins/v1. No full Lean proof,
novelty claim or publication change is made. Freeze this invariant and
prioritize nonabelian factor/peripheral data, not a higher surface degree.

One narrow full-source corollary is valid: the ACTUAL source subgroup
generated by the four twists in the two-boundary group, and likewise
its raw braid source, has abelianization Z^4 with these twists a basis.
The surjection Z^4 -> H_geom_ab followed by its map into K_(0,3)_ab
is injective because the four source classes are independent there.
This does not imply source-group freeness, faithfulness of the cubic
representation, or the same abelianization for the full mixed groups.

## 42. Displayed internal cubic factor classes and partial ambient transport

The ordinary exact_external argument and independent replay in
reports/MATSUMOTO_INTERNAL_FACTOR_CLASSES.md give the COMPLETE internal
class partition of the eight displayed generator types at cubic level:
{0,4},{1},{2},{3},{5},{6},{7}. Each type occurs twice in the sixteen-factor
tuple, so the multiplicities are (4,2,2,2,2,2,2). Marked abelianization
separates all but the B0 pair; K0's pair is literally equal, and an
actual T^(nB)*[J,B0]^3 conjugator in K1 matches its pair. No general
conjugacy classification of either whole group is inferred.

The SAME ambient gSharp has positive internal factor-class transporters
for source indices 0,3,4,7 to target 0,7,4,3. The two separating
transporters are U^-1 V^-1 B2^2 and V B2^2, with U=[J,B0],V=[J,B2].
A rank-two tensor-support plane and its graph over the source fixed
plane find those words; full independent replay then checks all based
images AND inverse arcs. Support equality alone is not a full tensor
or geometric curve equality. The registry is actual-cubic-factor-class-transport/v1.

The remaining source indices 1,2,5,6 are UNRESOLVED. Failed fixed-lift,
top-kernel or tested lower-centralizer equations do not exclude all
internal or ambient conjugators. Six positive transporter records are
replayed with positions, exact inputs/outputs and checker flags. A
separate full free-curve probe hit intermediate length 100000, with
no conclusion; cyclic reduction is safe for this curve-only evaluation
but did not remove the operational cap. No original Hurwitz/fibration
equivalence, full geometric factor match, formal Lean proof or novelty
claim is made. The separately delivered publication snapshot is unchanged.

## 43. Complete lower centralizers and the cyclic lift-defect criterion

The four arithmetic cases described as open at this section's original
checkpoint are now resolved by the parity proof in Section 44. The
complete centralizer/cocycle reduction itself remains valid.

The ordinary exact_external proof in
reports/MATSUMOTO_LOWER_CENTRALIZERS_AND_COCYCLE.md shows that the source
linear centralizer of each nonseparating h is Z^2=<h,[j,h]>.
The faithful affine quotient is translations 4Z^2 over F(a,b) x C2;
the free-word centralizer is cyclic, and row congruences exclude the
additional -I coset. The primitive translation rows for a,B1,b are
(0,-4),(4,-4),(4,0). Their source lifts commute at class two, with
[j,B1]=z^4 u v. Consequently the WHOLE mixed class-two centralizer is
M^h semidirect <h,[j,h]>, with M^h=ker_Z(I-Ad_h|M). Primed source
copies give the same statement because P normalizes the linear group.
The actual g transports the entire source centralizer; using a fixed
target j instead need not give its primitive generator.

For the cubic extension kernel T=Z44, actual old-IA lifts centralize T:
their linear part is I and arc homology is m*s, while cubic C*s=0 by
the fixed boundary. After a verified lower alignment x0 with y,
let e=y*x0^-1, A=Ad_x0|T and Delta=(I-A)T. Quotient T further by
defects of an INTEGER basis of the old fixed kernel M^x0, obtaining Q.
Its defect image is invariant under the transported primitive generator
tau. If B and d are tau's action and defect on Q, all internal
conjugators are covered by the SINGLE integer condition e_bar=Phi(q),
Phi(0)=0, Phi(q+1)-Phi(q)=B^q*d. If (B-I)^N*d=0, then
Phi(q)=sum_{k=0}^{N-1} binomial(q,k+1)*(B-I)^k*d, including q<0.

This is an ordinary complete reduction for the SPECIFIED ambient g,
not a completed solution of the four cyclic arithmetic instances.
Exploratory polynomial gcd/root data require separate independent
centralizer-kernel and polynomial witnesses before any negative claim.
No statement excludes every other ambient conjugator or proves original
Hurwitz inequivalence. No full Lean proof or publication change is made.

If e_bar,d_bar are torsion in Q, the affine action v -> B*v+d has a
finite orbit from zero; a full return-to-zero cycle covers all integer
q, including negative powers. The current four-case free-part probe
suggests this torsion situation, but rational containments, the integer
relation lattice and the complete affine orbit still need independent
certificates. No bounded failed solve or unverified root/gcd result is
promoted to an all-power obstruction.

## 44. A complete parity obstruction for the specified cubic conjugator

The ordinary exact_external proof in
reports/MATSUMOTO_CYCLIC_PARITY_OBSTRUCTION.md, with twelve independently
replayed operations in search/matsumoto_cyclic_parity.json, resolves the
four source indices 1,2,5,6 for the specified g^sharp: none is internally
conjugate in the target cubic image to its abelian-forced target type.
This is an ALL-INTERNAL-conjugator result for one ambient g only.

For each case the complete old fixed kernel has rank three. Its
unimodular 4-by-4 completion, integer inverse, full constraint product,
and primitive basis are certified. Actual full based-and-arc states give
e=y*x0^-1, d_l=[m_l,x0], d=[tau,x0], A=Ad_y|T, B=Ad_tau|T. An explicit
chi:T=Z44->Z/2 satisfies chi(I-A)=0, chi(d_l)=chi(d)=0, chi B=chi,
chi(e)=1. Every lower-centralizer lift has zero chi-defect, by the
complete centralizer theorem and the crossed defect formula. An internal
transporter would have defect e, a contradiction. No bounded search,
rational-span exclusion or unchecked HNF/root output is used.

Registry actual-cubic-cyclic-parity/v1 defines exactly the operations
unimodular-fixed-kernel, actual-cubic-defects, and
mod-two-centralizer-character in the report. Their exact positions,
inputs, outputs, flags and source hashes are hard checked. The independent
stdlib replayer checks the entire 750-coordinate basis/arc data, actual
old actions and full top-kernel actions without producer/SymPy imports.

Thus subgroup conjugacy plus ambiently matched marked abelianization
does NOT make this particular g a decorated internal-class match. The
four earlier positive matches remain valid. No conclusion excludes all
ambient normalizers, proves original Hurwitz or sectioned-fibration
inequivalence, or formalizes the full theorem in Lean. The exploratory
two-state orbit was superseded by this simpler certified parity argument;
its HNF ranks/orders are not additional independent theorem claims.
The frozen publication folder is unchanged.

The negative factor equations also pull back through the genuine cubic
action homomorphism: in the source-locked TWO-BOUNDARY model, the
specified original word g cannot match those four factor classes by any
internal target factor word. No faithfulness of rho3 is needed to pull
back a proved inequality. This does not prove full actual subgroup
conjugacy, a closed capped inequality, or an all-global-conjugator result.

## 45. Complete actual four-push nilpotent images

The ordinary exact_external proof in
reports/MATSUMOTO_COMPLETE_PUSH_IMAGE.md proves that the class-two image
of the specified Q1,...,Q4 is the free class-two nilpotent group N_(4,2).
The four additive linear actions are independent; the six commutators
are central and independent in the full based-and-arc IA data. Collection
and independence prove the presentation faithful, not merely a quotient.

The 24 complete centrality relators [Qi,[Qj,Qk]], j<k, have actual cubic
lifts. Their integer orbit closure has ranks 24 then 30 and is the
ENTIRE kernel of the cubic push image onto N_(4,2). Every origin is
an actual push word; both lattice containments and every signed push
action are independently replayed on all 750 coordinates.

For the four positive actions A_i on this kernel, all (A_i-I)(A_j-I)
vanish. Their combined image is primitive rank ten, certified by an
integer unimodular completion and both bracket-lattice containments.
Thus the cubic PUSH IMAGE has class FOUR, with free lower-central
quotients of ranks (4,6,20,10). Equivalently it is a nonsplit central
extension of N_(4,3) by Z10. The filtration of the source push group
must not be confused with surface-group Magnus degree.

Registry actual-push-nilpotent-images/v1 consists of
free-class-two-push-presentation, actual-push-integral-orbit-closure,
and primitive-fourth-lower-central-lattice. Exact fields, positions,
input hash, origin words, actions, primitive completions and checker
flags are hard checked. No full untruncated push-group presentation,
full ambient normalizer or formal Lean theorem is inferred.

Separately the upstream full cap/inverse-arc identities give a based
loop homomorphism P->F4 sending each Q_i to its corresponding free
generator. This is a left inverse to the defining surjection F4->P,
so this SPECIFIED untruncated subgroup is free F4. Consequently
ker(rho2|P)=gamma3 P, gamma5 P is properly contained in ker(rho3|P),
that kernel lies properly in gamma4 P, and its quotient by gamma5 P is
Z50. Indeed P3/gamma4 P3=N_(4,3), and the free degree-four source
lattice Z60 surjects onto the certified Z10. No explicit 50-word basis
or claim about every geometric framing/push direction is made.

## 46. A different push correction matches all cubic factor classes

The positive exact_external certificate in
search/matsumoto_push_transport.json and ordinary proof in
reports/MATSUMOTO_PUSH_CORRECTED_FACTOR_MATCH.md give g_flat=v*g_sharp.
In the section-45 actual top basis indexed 0,...,29,
v=V5^3 V8^2 V9 V11 V12 V18 V19 V27. Each V has actual word origins;
only their IMAGE is asserted abelian. Eight full integer commutator
memberships show v normalizes the WHOLE target cubic subgroup; hence
g_flat conjugates the two entire integral framed subgroup images.

For pi=(0,6,5,7,4,2,1,3), eight target-internal recipes k_i satisfy
g_flat*x_i*g_flat^-1=k_i*y_pi(i)*k_i^-1. All eight types and sixteen
occurrences match on the full based-and-arc state. The prior parity
theorem excludes g_sharp, not this different outer-normalizer correction.
No negative artifact has been rewritten or retrospectively generalized.

The nine operations in registry actual-push-normalizer-factor-transport/v1
are actual-push-normalizer followed by eight internal-factor-class-transport
steps. Exact actual-origin recipes, full input/output states, positions,
hashes, flags, target memberships and conjugacy equations are independently
checked without producer, dense model, SymPy, HNF or Smith imports.
These are representation logs, not elementary Hurwitz replay logs.

This closes the present cubic subgroup/marked-internal-class obstruction
branch positively. It does NOT show the ordered tuples Hurwitz equivalent,
identify full geometric subgroups/curves, or prove sectioned-fibration
isomorphism. No full Lean proof, complete all-normalizer classification
or novelty claim is made. The frozen publication folder is unchanged.

## 47. Integral central symmetric square with full arc naturality

The ordinary exact_external proof in
reports/MATSUMOTO_CENTRAL_SYMMETRIC_SQUARE.md identifies the entire
actual gamma4 push image C with Sym^2 H, H=H1 modulo the peripheral
radical. The primitive basis (h1,...,h4,p) and SAME connecting arc are
retained. Omega is the degree-two handle boundary tensor. For a standard
symmetric-square coefficient s, set M=sum s_ij(ei ej^T+ej ei^T), so its
diagonal is even. The full top pair is
D(h)=ad_p^2(M Omega^-1 h), D(p)=0,
z=sum Mij [hi,[p,hj]], with z the INVERSE-arc tensor. All 750 stored
coordinates agree with the actual central basis by an integer matrix
and integer inverse. This is not merely a rational-span identification.

For an actual labelled boundary-pointwise g, its linear action is
L=((A,0),(r,1)) and inverse-arc homology (w,m). The boundary relation
forces A Omega A^T=Omega and w=A Omega r^T. Under full conjugation
D'=L^3 D L^-1, z'=L^3 z-D'v. The extra ad_p^2(A M r^T) terms cancel,
giving precisely M'=A M A^T. This proves universal naturality, while
28 signed primitive checks independently audit the conventions. An
arc-only calculation would fail for the nonzero shear of a push.

Allowing all symmetric integer M gives the divided-square formula
lattice Gamma^2 H, the integral saturation in the rational paired-tensor
subspace. Its endpoint arc coefficients give a unit minor. The actual
image doubles the four diagonal generators, giving index 16 and the
natural quotient H/2H. Equivalently it is the even-diagonal sublattice
of integral infinitesimal symplectic endomorphisms E=M Omega^-1.
No geometric realization of every saturated vector is asserted.

Registry full-peripheral-symmetric-square/v1 consists of
peripheral-symmetric-square-formula, actual-integral-central-identification,
and full-based-and-arc-naturality. Exact positions, boundary/basis/arc,
input hashes, paired coefficients, integer inverses and all corrections
are hard checked. The independent stdlib replayer uses closed monomial
formulas instead of the producer's Lie brackets/dense groupoid model.

These nonzero elements are not boundary multitwists: the two boundary
exponents are jointly detected already by the based and arc data at
class two, whereas C is class-two trivial. Centrality is only in the
push IMAGE, not the full mapping class group; the free source subgroup
does not acquire rank-ten commuting directions. No section-square,
new-fibration, full-Hurwitz, complete-Lean or novelty claim follows.
The prior repaired cubic-image match and frozen publication remain intact.

## 48. The full degree-four source map is endpoint contraction

The exact_external proof in reports/MATSUMOTO_SOURCE_CONTRACTION.md
identifies the entire source map L4(H)=gamma4(P)/gamma5(P) to the
central cubic push image with Phi Theta, where
Theta([a,[b,[c,d]]])=<a,d>bc-<a,c>bd and the pairing is Omega^-1.
Endpoint contraction C14 of the associative Lie expansion equals the
integral symmetrization nu Theta, with nu(bc)=b tensor c+c tensor b.
Right-nested brackets span integrally; hence this formula is defined
on the free Lie lattice, not merely on bracket expressions over Q.

For each c a dual d with <c,d>=1 gives Theta([c,[b,[c,d]]])=bc.
Ten actual preimages give an integral surjection. Consequently
ker(rho3|P)/gamma5(P)=ker Theta is primitive rank 50, and the entire
represented push group is N_(4,4)/ker Theta, with that relation lattice
in the degree-four center. No source rank-ten abelian subgroup follows.

The source contraction's norm image forces the four even diagonals,
explaining the index-16 distinction from the formal divided-square
saturation. No geometric realization of every saturated vector is made.
The equality rho3(U)=rho3(V), for U=[Q1,[Q2,[Q1,Q3]]] and
V=[Q2,[Q1,[Q2,Q4]]], has a NONTRIVIAL untruncated source difference:
their leading free-Lie multidegrees differ. Positive represented
identities are still not mapping-class, section or Hurwitz identities.

Registry integral-source-endpoint-contraction/v1 uses
full-source-fourfold-contraction and primitive-symmetric-square-preimage.
All 256 elementary tensor inputs are checked on full based-and-arc
coordinates; multilinearity and the previous lower-central theorem,
not sampled arbitrary words, promote this finite-basis identification.
The producer uses actual-origin lattice matrices, while the independent
stdlib checker composes actual sparse groupoid commutators and expands
eight associative terms. Exact input hashes, positions, bracket order,
integral normalization and outputs are hard checked. This is a finite
algebraic replay, not an elementary Hurwitz log or full Lean theorem.
Only the abstract contraction extends to general symplectic rank;
no other-genus geometric image theorem is asserted. Snapshot unchanged.

For a source push word with Magnus terms T1,...,T4, its cubic image is
identity exactly when T1=T2=T3=0 and C14(T4)=0. This follows from the
free class-three quotient and the injective norm/Phi factorization. It
is an exact word-problem criterion, not a benchmark or an implemented
optimized checker; source degree four is not surface truncation four.

The same formula proves the full center Z(P3)=gamma4(P3), not merely
centrality of that term. On L3(H) the joint bracket map is identified,
using the unimodular pairing, with
eta([b,[c,d]])=bc tensor d-bd tensor c. It is injective because
D eta=3I for D(bc tensor d)=[b,[c,d]]+[c,[b,d]] and L3(H) is
torsion-free. A central element first maps into gamma3 of N_(4,3),
then eta forces its remaining degree-three class to vanish. Thus the
upper center series is (gamma4,gamma3,gamma2,P3). No integral inverse
or primitive embedding for eta is inferred, and the source free group
still has trivial center.

For subfield context, the four-term expansion also gives
Theta composed with bracket = sigma C12 on H tensor L3(H).
Kawazumi--Kuno Section 5.4 (arXiv:1112.3841) define the Morita trace
Tr_k=(-1)^k sigma C12, so their Tr3 is minus this composite. It
vanishes on the bracket kernel. This is a precise algebraic comparison,
not a claim that the present two-boundary action is that paper's
geometric Johnson map or that a new trace invariant has been found.

## 49. Full two-boundary stabilizer via the marked centralizer

The ordinary exact_external proof and bridge audit in
reports/MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md and
reports/MATSUMOTO_FULL_STABILIZER_BRIDGE_AUDIT.md extend the BRAID
stabilizer theorem to the full pointwise two-boundary group. They use
the previously proved closed centralizer C2 x C2 and standard marked-
surface theory; the finite source controls do not formalize that geometry.

Cap both boundaries but RETAIN the two centers, and compute centralizers
in the orientation-preserving marked group allowing their exchange.
The factor-generated group's centralizer is exactly the deck C2.
The deck swap is NOT the raw palindrome 1234554321, which fixes both
centers and is a different marked lift of the same CLOSED class.

Irreducibility follows because an invariant curve enclosing both marks
would put the entire positive identity word in an injectively embedded
genus-two boundary group, contradicting right veering. A centralizer
element killed by forgetting both marks is neither nontrivial periodic
(periodic realization/Lefschetz), nor pseudo-Anosov (it commutes with
a twist), nor infinite reducible (its canonical reduction system would
be invariant). Hence that centralizer injects into the closed Klein
four. Any larger subgroup containing the swapping deck would have a
nontrivial pure elliptic element. It must preserve the marked c-curve
and a point off it, so cannot swap its sides. But both closed elliptic
alternatives swap the source c-splitting planes. The exact two-chain
plane and +/-J matrix controls certify that last finite input.

Every full boundary normalizer therefore preserves the deck class.
Periodic centralizer/Birman--Hilden theory identifies its pure marked
image with B6/<z>, and the boundary capping kernel is Z2. The previous
braid normalizer theorem then proves
A_full=N_full(H_tilde)=ell(A_tilde)*<T_plus,T_minus>
isomorphic to A_tilde times one extra infinite cyclic boundary unit.
This supersedes the earlier 'full two-boundary stabilizer uncomputed'
status, NOT the counterexample to an unrestricted closed-preimage claim.

For the chosen source push P_w, membership is equivalent to exact
outer commutation with the deck on the full rank-five free group.
The implementation constructs full automorphisms and uses a complete
inner-conjugator test, never a word ball. A necessary condition is
w=1 in the closed surface group, but it is NOT sufficient: P_B
stabilizes while P_(h1 B h1^-1) does not. Thus A_full intersect P is
nonnormal; arbitrary push conjugation cannot be used for saturation.

By the framed Birman sequence every element of ker(kappa_minus) is
P_w*T_minus^m, since the Q_i lift the actual free loop basis and the
remaining tangent-framing kernel is the primitive boundary unit.
Thus this source-word criterion decides membership for EVERY framed
boundary push with the given loop, independently of tangent framing.

For P_star=[Q1,[Q2,[Q1,Q3]]]*[Q2,[Q1,[Q2,Q4]]]^(-1), the full
cubic groupoid image is identity, yet its closed pushing loop is
cyclically Dehn reduced of length 40. The symmetrized length-eight
surface relator has maximal piece one; no cyclic length-five window
matches a relator. Every nonzero power survives the closed surface
group, hence fails to commute with the marked deck. Therefore the
generated marked groups of F F and F F^(P_star^n) have centralizers
of order two and one, respectively, for every n!=0. This obstructs
generalized Hurwitz equivalence even allowing boundary-label exchange.
All ordered cubic tuples agree and the first-section capping is
literally F1 F1. The geometric distinction is second-section data;
there is no pairwise classification among nonzero n or arbitrary
ambient four-manifold inequivalence claim.

Registry full-source-stabilizer-controls/v1 has
full-framed-braid-push-identity, cyclic-dehn-cubic-kernel-control,
closed-elliptic-separating-plane-exchange and exact-outer-deck-commutation.
The 15 operations include full based/inverse/arc states and the -2
framing correction, exact cyclic word checks, plane matrices and full
free-group innerness controls. The stdlib independent checker uses
different tuple composition/innerness code, not producer/project model
imports or SymPy. These are finite source-algebra audits, not elementary
Hurwitz logs or formal proofs of the geometric bridges. The publication
snapshot remains unchanged.

## 50. No finite surface-nilpotent cutoff for additional sections

The ordinary exact_external proof in
reports/MATSUMOTO_NO_FINITE_SECTION_CUTOFF.md applies to the actual
framed capping kernel K=ker(kappa_minus), not just four sampled pushes.
Let rho_r retain the full based/inverse-based action and inverse arc
on F5/gamma_(r+1), for r>=1. In the unchanged-arc basis (h1,...,h4,p),
give handle variables weight one and the first-boundary variable weight
two. Capping p=B, with B-1 starting in degree two, forces every actual
K action to be identity on the weighted associated graded. Retain the
arc as the linear operator S_g(f)=a_g*A_g(f), with a_g=c_g^-1.
Its composition law is a_gh=a_g*A_g(a_h). BOTH A_g-I and S_g-I raise
weight by at least one.

Operators of shifts i,j have commutator shift at least i+j. The finite
ORDINARY degree-r tensor algebra has maximal surviving weight 2r.
Consequently rho_r(K) is torsion-free nilpotent of class AT MOST 2r,
and gamma_(2r+1)K lies in its kernel. This is not a sharp class formula
or an Andreadakis equality. Ordinary degree, weighted fiber degree and
the lower-central degree of the SOURCE group are distinct. The integral
paired commutator [Q1,Q2] at r=1 has identity based matrix but inverse-arc
homology (0,0,0,0,-2); omitting arcs or reducing modulo two loses it.

Actual-boundary refinement: for r>=2 the class is at most 2r-2, and
gamma_(2r-1)K lies in the kernel. At that depth the based difference
has weight at least 2r. Below ordinary degree r nothing survives; at
degree r only p^r could survive, but a leading free-Lie term supported
on one letter is zero in degrees at least two. Hence the based state
is identity. Section 37's actual arc-kernel theorem then makes the
remaining arc a boundary power; its already zero linear term kills
that power. This uses the exact boundary equation one degree higher,
not arbitrary truncated compatibility. It matches the known source
classes at r=2,3, but sharpness at every r is not asserted. The finite
artifact retains the valid conservative depth rule 2r+1.

Set u_1=Q2 and u_(k+1)=[Q1,u_k]. Its SOURCE leading tensor is
sum_j (-1)^j binom(k-1,j) X1^(k-1-j) X2 X1^j, with a unit coefficient.
The exact length-eight closed surface relator B has maximal piece one,
and every length-five relator window uses a generator outside h1,h2.
Thus the free pair h1,h2 embeds in the closed surface group, and every
u_k^n with n!=0 has a nontrivial closed pushing loop.

For EVERY fixed r>=1, Y_(r,n)=F F^(u_(2r+1)^n) has literally the SAME
ordered full rho_r tuple as F F for all integers n. For n!=0 the full
marked join centralizer has order one, versus two for F F, by Section
49's marked-centralizer theorem and the injective point-pushing map.
Thus these are genuinely inequivalent sectioned fibrations, even
allowing the two labels to be exchanged. Capping the second boundary
gives literally F1 F1 in every case, so one fixed genus-two type-(12,4)
fibration with its first square--2 section has additional square--2
sections that each specified finite level fails to classify.

Keep the quantifiers: for every r there is a possibly DIFFERENT pair,
not one fixed pair invisible at every level or pairwise distinctness
of all nonzero parameters. Indeed the intersection of all rho_r kernels
on K is trivial: full Magnus faithfulness kills the inverse arc; its
capped source loop kills the free push; the remaining boundary unit is
then zero. This is faithfulness on pushes, not an inverse-limit theorem
for Hurwitz/conjugacy orbits. No arbitrary ambient four-manifold or
general non-nilpotent-quotient claim is made.

Registry weighted-paired-push-filtration/v1 records eight signed actual
generators, paired composition, the integral r=1 arc control, the
closed-free-pair relators and eight recursive source leading tensors:
19 operations total. The independent stdlib checker uses tuple groupoids
and recursively multiplied group series. Exact finite hypotheses and
malformed-input rejection are distinct from the all-level operator,
Dehn and geometric proofs. The curated publication snapshot is unchanged.

An additional COMPLETE zero-orbit criterion follows for EVERY g in K:
F F^g is generalized-Hurwitz equivalent to F F (even allowing label
exchange) iff F F^g is pure-Hurwitz equivalent to F F iff F^g is
pure-Hurwitz equivalent to F iff pi(g) commutes with the marked deck.
Necessity uses centralizer order two for the untwisted join; if the
deck conjugate differs, the intersection of the two order-two groups
is trivial. Sufficiency uses Section 49's full stabilizer, because
g in K has closed image identity. Thus the existing exact source-word
decision also decides untwisting for all framed pushes; central boundary
framing does not change the conjugated tuple at all. This does NOT
classify two arbitrary nonzero members or all second sections. Both
P_B and P_(h1 B h1^-1) have trivial closed loop, but only the first
untwists, so the symmetry condition cannot be replaced by a coarse
closed-loop test or an unsupported normal subgroup quotient.

## 51. Absorbed source pushes as a Weierstrass filling kernel

The ordinary exact_external proof in
reports/MATSUMOTO_ABSORBED_PUSH_GEOMETRY.md identifies L=A_2 intersect P,
where P=F4 is the specified free push complement and A_2 is Section 49's
full two-boundary pure-Hurwitz stabilizer. If W is the six-point fixed
set of the actual deck and Pi=pi1(Sigma2), then

L is isomorphic to C=ker(pi1(Sigma2 minus W)->Pi), hence free of
countably infinite rank. A_2 intersect ker(kappa_minus)=L x <T_minus>.
The module C_ab is Z[tilde W], a free rank-six Z[Pi] module for the
deck action. This is NOT a P/L group action: L is nonnormal in P.

The proof retains the correct covering and central units. With N the
braid closed-capping kernel and J=ker(B6->Gamma2^1), the two vertical
central kernels in the capping diagram are generated by z and the
positive primitive remaining-boundary twist. The induced map J->C
is injective because z has nonzero unit framing, and surjective by
subtracting that unique central exponent. Section 49's direct product
then identifies J with L by the actual source loop. No quotient-kernel
identity is inferred merely from ranks or closed vanishing.

The full symmetric Birman kernel allows label exchange and is F5;
its label-fixing part is the EVEN F9, the punctured genus-two surface
group. Forgetting just one marked point is exactly the NONABELIAN
filling map to Pi. The six meridian squares normally generate C in
F9. Filling five eliminates five free letters; the sixth gives the
closed surface relator, not its abelianization. The pulled-back universal
cover is the plane minus tilde W, proving both free infinite rank and
the integral deck module. The extension F9->Pi does not split.

For R=1234554321, h=R^2 z^-1 and m_i=sigma_(i-1)^-1...sigma_1^-1,
all six full source identities are
ell(m_i h m_i^-1)=P_(k_i B^-1 k_i^-1) T_minus^-2,
with the explicit k_i table in the report. Forward/inverse based images,
the unchanged connecting arc, first capping and downstairs sphere
meridians are all checked. These six words are NOT a finite group
basis and do not normally generate L inside the full source P.

The relative-homology epsilon kernel is strictly larger: it is the
preimage of [Pi,Pi] under filling, so (ker epsilon)/C=[Pi,Pi]. The
commutator of two retained even-cover generators is an explicit
epsilon-zero, nonabelian-nonzero control. This source intersection is
also different from the earlier elliptic three-puncture quotient.

The marked subgroup is exactly the deck-symmetric Brunnian two-strand
push group: deleting either point kills it; symmetry equates the two
deletion conditions. From the source four-chain relation the framed
peripheral h is T_plus T_minus t_gamma^-1. Its marked image is a negative
disk twist enclosing both points, not a new section-square contribution.
Arbitrary Brunnian pushes need not be symmetric or absorbed. Infinite
rank also excludes a finite Stallings core in the SOURCE P, without
invalidating the complete full-word membership decision.

More precisely L=Fix_D(T) in the marked model, where T=ker(P->Pi)
is the Brunnian subgroup. The involution acts on T, not on all P.
Section 52 proves the free-factor refinement inside T, not inside P.
The framed filling presentation is
E=<h1,...,h4,z | z central, B=z^-2>, obtained from the actual peripheral
lift exponents (-1,-1,-1,-1,-1,3) in the nine-generator N splitting.
It recovers Euler number -2 and E_ab=Z4 plus Z/2; z itself has infinite
order. In the actual source group, first-boundary capping sends P_B
to T_minus^-2. The full based formula is Inn_(a) A with a=c^-1, then
p=1; it gives Inn_(B^-2) on all four generators. This is standard
tangent framing, not an additional section-square invariant.

Registry absorbed-push-filling-controls/v1 has 18 finite operations:
nine actual even-cover/marked forgetting generators, six full framed
peripherals, the filling presentation, the positive boundary unit and
the epsilon negative control. Independent stdlib tuple and Schreier
arithmetic checks the finite data. The rank/module/geometry theorem is
an ordinary proof, not Lean-formalized, a Hurwitz log, or classification
of arbitrary nonzero push pairs. The publication snapshot is unchanged.

## 52. The actual Brunnian involution and the free-factor refinement

The ordinary exact_external proof in
reports/MATSUMOTO_BRUNNIAN_FREE_FACTOR.md uses T=ker(P->Pi), the actual
Brunnian free group, NOT a Torelli group. The actual marked deck gives
an involution tau of T with L=Fix(tau). Tolstykh arXiv:math/9711203v1,
arbitrary-rank convention and Theorem 2.1 on printed page 3 (Dyer--Scott),
provides a canonical basis whose fixed part generates L. Therefore
T=L*R with a nontrivial invariant free complement R. No exact rank,
computed infinite canonical basis or effective retraction is asserted.
In particular L is a free factor and malnormal subgroup of T, but
neither a free factor nor malnormal in the finite-rank whole source P.

The source action retains the swapped objects and connecting arc.
With ell=B^-1 and delta=Inn_(U^-1) d_new, the exact equations are
delta(p)=b, delta(b)=ell p ell^-1, delta^2=Inn_ell and delta(ell)=ell.
The actual deck sends beta to beta^-1 ell. For g=(A,c), put
q=ell^-1 delta(c)^-1; then DgD has based action
Inn_q delta A delta and arc prefix q delta A(ell). Delta is not itself
a based involution. The formulas define an honest full groupoid
conjugation with D^2=1, commute with raw signed braid generators and
swap the primitive boundary units.

For w in T, first normalize the genuine remaining-boundary power
T_plus^e in D P_w D, detected in Aut(F4), not just an outer quotient.
Read the source loop only after that normalization, and check the
remaining second unit by FULL equality. This gives
D P_w D=T_plus^e P_tau(w) T_minus^f. The source map is an involutive
automorphism; e(tau w)=-f(w), f(tau w)=-e(w). In particular tau(B)=B
with (e,f)=(-2,2), so omitting framing would fail even on this fixed word.
The implementation validates letters before caching and rejects words
outside the Brunnian domain. It is not an involution on all P or all
of the framed capping kernel.

Two useful conclusions have elementary proofs independent of Dyer--Scott.
For v in T, 1!=a in L, and v a v^-1 in L, c=v^-1 tau(v) centralizes
a. Its cyclic-centralizer generator is fixed by unique roots, so c
is fixed, while the involution also sends c to c^-1. Torsion-freeness
gives c=1 and v in L. Also if w^n lies in L for any w in P, n!=0,
torsion-freeness of Pi first puts w in T. Then tau(w)^n=w^n and unique
roots imply w in L. Thus L is root-closed throughout P.

Consequently for EVERY framed g in K=ker(kappa_minus), n!=0,
F F^(g^n) is generalized-Hurwitz equivalent to F F iff F F^g is.
These are CONJUGATOR powers, not repeated factorizations or fiber-sum
cancellation. For v in T and nontrivial a in L, F F^(P_(v a v^-1))
is equivalent to F F iff v belongs to L. This uses the complete
zero-orbit criterion and allows all global conjugations and label swaps;
it does not classify arbitrary nonzero members against each other.

The original k=(-4,3,-2) is outside T by closed homology, yet
k B^-1 k^-1 is absorbed. This is an explicit malnormality counterexample
in P, not in T. Infinite rank excludes a free-factor claim in P.

There is also an exact factorwise label-exchange identity for w in T:
D (F F^(P_w)) D^-1=F F^(P_tau(w)), since D commutes with every raw
factor and both framing units in the transport are central. This
gives UNLABELED-section equivalence, not a claim preserving both labels.
The product T_plus^2 T_minus^2 is fixed by that particular swap.
Combining with the standard inverse-conjugator/block-exchange operation
gives a sufficient four-parameter orbit under inversion and tau, not a
complete classification of arbitrary nonzero words. No new Hurwitz log
or arbitrary global product-preservation assertion is made.

Registry actual-Brunnian-deck-controls/v1 has 23 finite operations:
actual deck/arc data, ten signed raw controls, two boundary swaps,
four full normalized source/return controls, composition, four reduced
FREE-SOURCE power controls and the larger-source boundary example.
The independent stdlib checker uses separate tuple and innerness code.
The PDF source lock records external mathematics, not a proof of it.
Canonical-basis, universal group and geometric deductions remain
ordinary proofs, not finite extrapolations, elementary Hurwitz logs,
full Lean formalization or arbitrary ambient four-manifold results.
The curated publication snapshot is unchanged.

## 53. Section-marking rigidity and the exact framed centralizer

The ordinary exact_external proof in
reports/MATSUMOTO_MARKED_CENTRALIZER_RIGIDITY.md audits Section 49's
geometric dependency and states its ANY-FINITE-MARK generalization.
Let S be closed oriented of genus at least two, P a finite marked set,
and F a nonempty positive Dehn-twist tuple. Assume its curves remain
essential on the closed surface, its product is identity in Mod(S,P),
and the closed factor-generated group's centralizer is finite. Then
the marked factor group is irreducible, and forgetting P is INJECTIVE
on its full marked centralizer, even allowing permutations of P.
This gives at most one centralizing lift of each closed symmetry,
not surjectivity or an algorithm classifying all section choices.

The irreducibility proof uses a positive invariant multitwist. Every
component must cap inessentially, hence bound a disk with at least
two marks. All closed-essential vanishing curves lie in its boundary
complement. Paris--Rolfsen Corollary 4.2(iii) makes this inclusion
injective; forget any other marks there to contradict the absence of
a nonempty positive identity in a boundary-fixed group by right
veering. Canonical-reduction equivariance excludes infinite reducible
centralizer elements, while a preserved twist excludes pseudo-Anosovs.
Periodic realization and negative closed Lefschetz number exclude
nonidentity periodic classes in the forgetful kernel.

Both positivity and MARKED identity matter. Standard five-chain
generators outside a disk containing at least two marks have finite
closed centralizer, but the disk boundary twist is an infinite-order
invisible marked centralizer. The tuple of those generators followed
by their reversed inverses violates only positivity. The positive
word (12345)^6 has marked product that disk boundary twist, not
identity; its closed product is identity. Neither contradicts the
stated theorem.

For Matsumoto's two marks the full marked centralizer is the deck C2
and its pointwise-pure subgroup is trivial. Consequently the FULL
pointwise-boundary factor centralizer is exactly <T_plus,T_minus>=Z^2,
not a finite quotient or just a computed subgroup. The normalizer's
conjugation action on the factor group is faithful modulo this
boundary lattice. With deck-compatible boundary permutation coordinates,
the extended centralizer is Z^2 semidirect C2 swapping the two units.
Intersecting the pointwise centralizer with the raw braid image gives
the diagonal <Delta_6^2>, so the full raw braid factor centralizer is
exactly the braid center. This differs from both the trivial pure
marked centralizer and the closed Klein four; the raw half-product
and palindrome do NOT centralize the source factors literally.
This does not compute the diffeomorphism group of the total space.

There is also no one-pointed factor centralizer. Section 28's complete
one-point normalizer contains every surface point push. Such a push
conjugates a centralizer element to another with the same closed image;
the new injectivity forces equality. The element therefore centralizes
all point pushes, and Birman injectivity plus pointed DNB faithfulness
make it identity. Consequently the one-boundary centralizer is exactly
the remaining boundary twist Z. The two-point deck causes no conflict:
because it swaps the labels, forgetting just one mark is not defined
on a subgroup containing that element.

The marked symmetric-representative bridge is now explicit. Choose a
deck-invariant complex structure and the unique extremal quasiconformal
representative of a class commuting with the deck in the MARKED group.
Composing on either side with the conformal deck gives extremal maps
in the same marked class, hence the same map. This adapts the proof
of Birman--Hilden Theorem 3, whose original statement is unmarked.
Brendle--Margalit Theorem 2.3 directly matches the exchanged marked pair.
The Birman--Hilden erratum leaves Theorems 1--4 and the hyperelliptic
case intact; arbitrary cyclic-cover surjectivity is not assumed.

Six primary PDFs are source-locked in the report. No new computational
artifact, Hurwitz path or formal geometric proof is asserted. The
remaining arbitrary nonzero-pair and arbitrary-section classification
problems are unchanged, as is the focused publication snapshot.

## 54. The elliptic centralizer inside the marked factor group

The ordinary exact_external proof in
reports/MATSUMOTO_ELLIPTIC_FACTOR_CENTRALIZER.md computes C_Hhat(j_hat),
NOT Section 49/53's ambient C_Ghat(H_hat). The raw half-product j
satisfies j²=z. Its elliptic marked image fixes BOTH section points,
which are exactly its two ramification points. The actual hyperelliptic
deck D instead exchanges them and centralizes every factor.

Birman--Hilden symmetric isotopy for the regular genus-two-to-torus
double cover makes forgetting these ramification points an ISOMORPHISM
on the full elliptic centralizer, onto M=C_Gamma2(J). A symmetric
isotopy preserves the finite ramification set. This is not the case
of adding extra NONBRANCH points for D. Centrality of D_cl and this
injectivity make D central in the marked elliptic centralizer; its
pure part is therefore in B6/<z> and maps isomorphically to
M^+=ker(chi), where chi permutes the elliptic fixed points.

Chi is defined through the UNIQUE J-SYMMETRIC marked lift of a closed
class, not through an arbitrary raw factor lift. Raw c is pure but
nonsymmetric; its different symmetric lift exchanges the two points.
Thus the nonzero chi-values below do not contradict source purity.

The pure source p,q,s commute with j. The closed identity
D_cl=c^-1(pq)^3 gives chi(c)=1. The p,q Hurwitz symmetries conjugate
a,B1,b to one another; chi(J)=0 and J=aB1bc force all four factor
characters to be one. Thus H^+=H intersect M^+=F5 x C2, with basis
x0=c², x1=ac^-1, x2=bc^-1, x3=ca, x4=cb, and central J.

The known positive-kernel theorem gives A_hat/H_hat=F4 semidirect
SL2 and A_hat=H_hat C_pure(j_hat). Restriction to H^+ maps ONTO F4,
with kernel the closed image of C_Hhat(j_hat). It kills J and x0;
the actual symmetric lift of x0 is u=cjcj^-1, NOT the raw c².

Put v=p²s^-1, va=p^-1q^-1vqp and zeta=(pq)^3. The actual normalizer
lifts h1=va u^-1, h2=v u^-1, h3=zeta va zeta^-1, h4=zeta v zeta^-1
commute with j and have closed images x1,...,x4. Their F4 quotient
images y1=f1^-1f4^-1, y2=f2, y3=f4, y4=f4f1f3f4^-1 have the literal
inverse f1=y3^-1y1^-1, f2=y2, f3=y1y4y3, f4=y3. Hence the WHOLE
kernel is <<x0>> in F5, times C2, not a rank-only necessary condition.

For every reduced four-letter word t, set ut=ht u ht^-1, where ht
is that word in the hi. The ut form an explicit free basis of the
source centralizer's free DIRECT factor. Consequently C_Hhat(j_hat) is
F_infinity x C2 and C_Htilde(j) is F_infinity x Z, with j generating
the latter Z and j²=z. Both are proper and self-normalizing INSIDE
their factor groups. No malnormality is asserted. Neither the closed
recognition identity C_H(J)=H nor a normalizer-of-centralizer shortcut
therefore recovers the marked block.

H/<J> is modeled by a four-punctured sphere with peripherals
(a,B1,b,c), all odd under chi. Its even cover is a torus with four
punctures; killing x0 fills the c-peripheral. The three other squared
peripherals map to the INVERSES of the earlier torus peripheral
classes, with explicit conjugators in the report. This auxiliary
surface identification reverses orientation; no orientation-reversing
fibration map or four extra sections are inferred. This F5 is not
the based-sphere or groupoid F5.

Forgetting one section retains the same pure ambient elliptic
centralizer, but its factor centralizer has kernel N1=ker(F5->F4->Z²),
instead of N0=<<x0>>. The second arrow fills the three known torus
peripherals. The centralizer inclusion is proper and normal, with
quotient ker(F4->Z²). For instance k=h1h3 has quotient f1^-1, so is
outside the raw factor group, but its one-boundary image belongs to
H1. It was a full Hurwitz stabilizer already; no new inequivalence
or section-square invariant follows from this factor-group distinction.

The minimal candidate <a,b,c,j | j²=1,[c,jcj^-1]=1> is FALSE despite
a passing 1810-state radius-four calibration. The known s transport
w=c^-1b^-1cbc forces the raw identity [w,jwj^-1]=1, while its candidate
normal form has 17 syllables. Registry elliptic-factor-centralizer-controls/v1
has 15 fixed operations: all eight original p,q,s Hurwitz moves,
four actual lifts, four indexed controls and a two-sided nonabelian
basis inverse. The stdlib checker uses faithful Artin and exact
even-inner closed tests, not homology alone. Its fixed JSON audit
is not a new elementary Hurwitz log. The geometric character, BH
and infinite-kernel deductions remain ordinary, not Lean-formalized.
No whole marked-factor presentation, full nonzero two-block theorem,
or change to the focused publication snapshot is asserted.

## 55. Source-factor intersections of marked elliptic centralizers

The ordinary exact_external proof in
reports/MATSUMOTO_CENTRALIZER_INTERSECTIONS.md uses the definitions of
Section 54: C=C_Hhat(j_hat), C_tilde=C_Htilde(j), j²=z, and
u=c(jcj^-1). For every n!=0, C intersect c^n C c^-n=<u_hat>,
whereas C intersect x^n C x^-n=1 for x=a,B1,b. Raw intersections
are respectively <u,z>=Z² and <z>. The groups are centralizers
INSIDE the factor groups, not the full ambient stabilizer.

The exact ORDERED raw identity a(jaj^-1) gamma=m z has
m=(234)^4 and gamma=(2345)^10; reversing a and jaj^-1 is false.
Standard branched-disk odd/even chain relations identify m with two
boundary twists and gamma with one. Margalit, A lantern lemma,
Theorem1 identifies the support of a,jaj^-1 as the complementary
four-holed sphere, with geometric intersection2. His LEFT convention
requires inverting the relation and reversing its two-factor order.
The local PDF SHA256 is
d0974366460b80274644a2ebe03488d075762b797a8ccef13c14dd494372eb75.

The separating commutator c^n(jcj^-1)^-n is a signed multitwist;
support/exponent uniqueness fixes its two distinct marked curves.
The nonseparating commutator a^n(jaj^-1)^-n has slope matrix
((1+4n²,2n),(2n,1)), trace2+4n² and determinant1. It is irreducible
on the four-holed sphere; canonical reduction boundaries cap to a.
This slope action is NOT genus-two homology. The prior injectivity
on the pure elliptic centralizer and the F4 quotient image
a²->f1^-1 then give the exact upper bounds. The j factor is excluded
because it inverts the infinite-order commutator. The known pure p,q
normalizer transports give B1,b without additional figure encodings.

The pants correction h=z gamma^-1=R²z^-1, R=1234554321, is
noncentral and nonidentity, but vanishes after capping one boundary,
INCLUDING its remaining framing. Full based Aut(F4) verifies this;
z remains nonidentity. The earlier witness k=h1h3 equals m z^-1
as a raw braid, with nontrivial quotient f1^-1. Thus m is outside
the raw factor group although it already centralizes j and both
nonseparating twists. Capping makes it a_p(j_p a_p j_p^-1) inside
the one-pointed factor group. This is a membership/support change,
not a commutation failure or a mere central ambiguity.

For the one-pointed factor centralizer Cp, all four source-factor
intersections Cp intersect x_p^n Cp x_p^-n are cyclic, generated by
x_p(j_p x_p j_p^-1). The squared peripheral classes all lie in the
N1 kernel of Section54. After the first cap the relevant sphere is
a pair of pants, giving two distinct disjoint marked curve classes.
Forgetting the remaining point collapses those distinctions further.

C is therefore self-normalizing but not malnormal: its distinct
c-line conjugates have the same cyclic pairwise intersection; its
a-line conjugates have trivial pairwise intersections. No incidence
tree, complete factor-group presentation, arbitrary two-block theorem,
new section-square invariant or new inequivalent fibration follows.
The curated publication snapshot is unchanged.

There is a general constraint for arbitrary h in Hhat outside C:
C intersect h C h^-1 is free of at most countable rank. The only
nonidentity torsion element of C is j_hat; membership of j_hat in
that intersection would force h to commute with j_hat. Projection
to the free direct factor is therefore injective. Raw proper
intersections are F_r x <z>, since the resulting central extension
of a free group splits. No effective rank formula is claimed.

ALL these marked centralizers nevertheless have the SAME closed
image N0 x <J>: N0 is normal in H^+, and conjugation by c preserves
its normal generator c²; these generate the whole closed H. For
h=a the actual intersection is trivial while the intersection of
the closed images is the entire infinite-rank group. Injectivity
on each centralizer separately does not preserve intersections.
This blocks a closed-image shortcut to marked incidence recognition,
without refuting the previously established closed classification.

Registry centralizer-intersection-controls/v1 has13 fixed operations:
ordered lantern/wrong-order controls, exact noncentral kernel and full
framed cap, identification of the old symmetric witness, p/q transports,
eight signed-power controls and an all-n polynomial identity. The
stdlib script reuses earlier independent tuple kernels, not a discovery
or project group model. Its fixed JSON is not an elementary Hurwitz
log. The covering, lantern, canonical-reduction-system and infinite
centralizer deductions remain ordinary proofs, not Lean formalization.

## 56. Intrinsic involutions, the torsion-generated core and its raw lift

The ordinary exact_external proof in
reports/MATSUMOTO_INTRINSIC_INVOLUTION_ORBIT.md uses the actual
two-pointed Hhat of Section54. Every nonidentity finite-order element
is an involution, and all such elements form one Hhat-conjugacy orbit
of j_hat. The capping kernel is a subgroup of the known free F9, so
it has no torsion. A lift v of an involution satisfies v²=z^ell;
ell even would give identity by braid-root uniqueness, while ell odd
normalizes to (v z^(-k))²=z=j². Gonzalez-Meneses Theorem1.1 gives a
BRAID CONJUGATOR, not equality of roots. Its closed image centralizes
J, so the full stabilizer preimage theorem places it in Atilde;
Ahat=Hhat C_pure(j_hat) then makes the conjugator a factor-group one.

The inspected root source is AGT3 (2003)1103-1118, Theorem1.1 p1104,
papers/gonzalez_meneses_2003_braid_roots.pdf, SHA256
0b66b08fdf8591fe0dc9194ff9fff0d4a332c42ca7bda9e597dec043fbfdb15c.
The source composes braids left-first; the abstract root/conjugacy
statement is unchanged in the opposite group. No new source-word
transport is inferred from that convention.

Let T_inv be generated by all involutions of Hhat. It is characteristic
and equals ker(Hhat->H->F3), where F3=F(a,b,c). Killing j_hat leaves
a quotient generated by a,b,c which maps onto the same preferred free
basis, hence is exactly F3. The raw preferred a,b,c split this map.
Thus Hhat=T_inv semidirect F3. This T_inv is NOT the earlier Brunnian
free group called T in the section-push reports.

In the FULL pure two-pointed ambient mapping class group, normalizers
of T_inv and of its involution set both equal Ahat. A map preserving
the involution set takes j_hat to an Hhat-conjugate; multiplying by
that factor conjugator reduces it to the full pure ambient elliptic
centralizer. This recovers the FULL STABILIZER, not the factor group
from a single centralizer, and not arbitrary two-block factorizations.

T_inv-conjugacy classes of involutions are T_inv\Hhat/C, hence
F3/N0=F(a,b)*C2(c). Here c in this quotient is the image of the
source factor, NOT j_hat. N0=<<c²>> is normal in the whole F3 by
Section55. The quotient's free-product normal form exactly classifies
these INTERNAL involution orbits; all merge in Hhat.

Let K0=ker(q|Hhat). It is free, index2 in T_inv, and has no fixed
element under ANY involution of T_inv, since forgetting is injective
on C and all involutions are Hhat-conjugate. The arbitrary-rank
Dyer--Scott canonical basis recorded in Tolstykh Theorem2.1 gives
T_inv=C2 * F(Z) * (*_x(C2 x F(Y_x))). Fixed parts and all Y_x vanish
by the preceding centralizer condition; F(Z) vanishes because T_inv
is generated by torsion. Hence T_inv is the free product of countably
infinitely many C2's, one per internal involution orbit. K0 is free
of countably infinite rank. The rank<=1 cases are first excluded
directly: their split extensions have at most two involution classes.

This uses the already source-locked arbitrary-rank Tolstykh PDF
50591d092351e259cd016eeeb75830609800378f10fb0453c75c1b0b077eae13,
Theorem2.1 printedp3 and the arbitrary nonabelian-rank convention in
the introduction/Section1. The canonical basis has not been computed.
Choosing arbitrary representatives of its involution classes does NOT
automatically give free-product generators or an effective basis.

The raw preimage of T_inv in Htilde has an ACTUAL presentation
<z,(s_i) | s_i²=z>, with countably many roots. Normalize each chosen
factor lift's odd central square to z. The presentation maps onto the
raw core, its central quotient is the proven free product, and any
remaining kernel is central; exp(z)=30 makes that kernel zero.
All raw periodic elements in Htilde are Htilde-conjugate to a unique
power j^n, with n determined by exp(j)=15. Periodic means a nonzero
power is central, not finite raw order.

Only the action of F3 on the CONJUGACY CLASSES of these factors is
explicit, by left translation through F3->F(a,b)*C2. Its actual
action on a computed factor basis remains open; inner corrections
cannot be discarded. No whole marked-factor presentation, incidence
tree, new fibration, novelty claim, full Lean proof or change to the
publication snapshot is asserted. Existing finite controls support
the inherited algebraic inputs, not these imported infinite theorems.

## 57. Constructive marked/raw factor-group normal forms

The ordinary exact_external proof in
reports/MATSUMOTO_MARKED_NORMAL_FORM.md resolves Section56's explicit
core-basis/action gap. ALL inverse images here are inside B6/<z>,
not the full pure two-pointed mapping class group. Let P=F(x1,...,x5)
be the based sphere pushing kernel, x6=(x1...x5)^-1. Its ACTUAL
Ad(j) has canonical free basis (x1,x6,x1x2x1^-1,x5,x1x2x3), with
swap/swap/invert action. A literal two-sided free inverse is supplied,
not just a rank calculation. Thus W=<P,j_hat> is exactly C2*C2*F2,
on j_hat,s=(x1x2x3)^-1j_hat,X=x1,Y=x1x2x1^-1.

The closed-J preimage E has index2 in W. Its Schreier generators
j0=j_hat, j1=s j_hat s, L1=Xs,L2=sX,L3=Ys,L4=sY give the EXACT
presentation C2(j0)*C2(j1)*F(L1,...,L4). Under the actual stabilizer
quotient Ahat/Hhat its free images are f4^-1,f4f1,
f2f1^-1f4^-1,f4f1f3, with literal inverse f1=L1L2,f2=L3L2,
f3=L2^-1L4,f4=L1^-1. Consequently E intersect Hhat is precisely
the normal closure of j0,j1, not an inferred quotient-zero subset.
Its true free-product factor basis is w j_epsilon w^-1 for all
reduced w in F(L1,...,L4), epsilon0/1. This uses a proved free
complement, NOT arbitrary representatives of conjugacy classes.

Literal raw lifts use R=1234554321 and
Ri=(sigma_(i-1)^-1...sigma_1^-1) R (sigma_1...sigma_(i-1)),
i=1,2,3. Their inner loops are xi. R caps to the hyperelliptic
class but is NOT the actual point-swapping deck. Set
S=(R1R2R3)^-1j, Y_tilde=R1R2R1^-1. The six E lifts are
j,SjS^-1,R1S,SR1,Y_tilde S,SY_tilde, with charges15,15,-5,-5,-5,-5.
The second root equals c^-1jc in actual B6. Every indexed conjugate
root has square z and charge15. Raw S must NOT be treated as an
involution; only its marked image s is one.

For each signed source a,b,c, the actual based Artin action phi_g
and unique even defect loop beta_g for gjg^-1j^-1 specify
A_g(j)=beta_g j,A_g(X)=phi_g(x1),A_g(Y)=phi_g(x1x2x1^-1),
A_g(s)=phi_g(x1x2x3)^-1 beta_g j. Six finite automorphism tables
of E, all inverse identities and identity action on the free quotient
are exact. The source c sends (j0,j1) to (j0j1j0,j0); this is a
Hurwitz-type BASIS automorphism, not a new eight-factor certificate.

Core-prefix rewriting of A_g(w j_epsilon w^-1) supplies the FULL
indexed action including inner corrections. Hence
Hhat=(*_(F4 x {0,1}) C2) semidirect F(a,b,c) has an explicit complete
recursive presentation and unique two-coordinate normal form.
The raw normal form adds k=(exp(input)-15*core_length-exp(free))/30.
The known kernel <z> and exp(z)=30 prove its integrality and uniqueness.
The raw action on a root with marked image of length ell has extra
factor z^((1-ell)/2). This is a full all-word proof, not a census
extrapolation, and avoids the additional root/canonical-basis inputs
of Section56 while retaining the earlier stabilizer/kernel theorem.

Conjugation on E is also a faithful nonhomological representation:
its kernel centralizes the contained P_even=F9, hence fixes xi² in
the faithful based sphere action. Free-group unique roots fix every
xi, so the marked element is identity. Braid charge restores the raw
center. The entire braid preimage q^-1(H) is the finite-presented
container E semidirect F3 with those finite actions. Finite
presentability of Hhat in its original four generators is NOT claimed.

Registry marked-factor-normal-form-controls/v1 has18 fixed operations.
The stdlib audit derives actions by direct conjugation of each of the
six raw E generators, uses a syllable reducer and a right-to-left
sweep, independently of the production four-generator formula,
letter reducer and left-to-right sweep. All1814 reduced inputs through
source length4 replay in the faithful pointed action, with1810 exact
states. Alphabet a±,b±,c±,j; only adjacent inverses and j² are omitted;
there is no beam, pruning, state cap or Hurwitz-search assertion.
The all-word proof justifies canonical hashing. Tests reject altered
registry rows, types/actions/claims, and replay raw representatives
and indexed roots in faithful Aut(F6). No full Lean proof, arbitrary
braid membership, conjugacy or general Hurwitz classification, new
fibration/section invariant, or publication update is asserted.

## 58. Marked factor-group homology and non-finite-presentability

The ordinary exact_external proof in
reports/MATSUMOTO_MARKED_FINITENESS.md settles the finite-presentation
question left open in Section57. Put G=Hhat,T=T_inv,F=F(a,b,c),
N=normal closure(c²) in F,Q=F/N=F(a,b)*C2(c). The F-set of
T-conjugacy classes of involutions is precisely F/N: the whole
elliptic centralizer projects onto N. Consequently H_q(T;Z) is
the permutation module (Z/2)[F/N] for positive odd q and0 for
positive even q. This discards inner conjugation ONLY on homology,
not at the level of source automorphisms or pair stabilizers.

The homological extension spectral sequence has only columns0,1
because F is free. Shapiro gives H_2d(G;Z)=H_1(N;Z/2) for d>=1,
and H_(2d+1)(G;Z)=Z/2. A true Schreier spanning tree for
F->Q yields the free basis r c² r^-1 for all reduced Q-words r
not ending in c. Thus all positive even integral homology groups
of G are countably infinite direct sums of Z/2, while H1(G;Z)
is Z³ direct-sum Z/2. Naturality of the Shapiro map also proves
that inclusion C_G(j)->G induces an integral homology isomorphism
in every degree>=2. This does not recover G from its centralizer
or determine conjugate intersections. Rational homology in these
degrees is zero, so rational rank would miss the obstruction.

Finite presentability, and even type FP2 over Z or F2, would force
finitely generated H2 with the corresponding trivial coefficients.
Both are therefore impossible. The raw central extension has an
H2 surjection onto the marked integral H2, since its next five-term
map lands in Z and hence kills that torsion group. Over F2 its next
target has dimension1. The same non-FP2 conclusions follow for
Htilde. This rules out ANY finite presentation of these subgroups,
not just an earlier four-generator candidate. It does not obstruct
the established recursive word algorithm, finite ambient Artin
relations, or a finite presentation of the larger container.

The raw central extension is exactly the parity pullback
{(h,n) in G x Z : chi(h)=n mod2}, chi(j)=1,chi(a,b,c)=0.
The integral character is t=(braid_exp-e(free_projection))/15,
e(a,b,c)=(1,1,12); t(z)=2. Do not use braid_exp/15 alone.

Registry matsumoto-finiteness-controls/v1 has9 fixed operations:
426 class indices,636 signed source transports, exact Schreier
graph/tree/two-gon controls through radius6, and raw character
controls. The graphs are finite induced cover subgraphs, not finite
models of G or Hurwitz searches. Their normal-form alphabet is
a±,b±,c; only the defining free-product cancellations are used,
without cap/beam/heuristics. The infinite homology and non-FP2
arguments use standard ordinary homological theorems, source-locked
to Loeh's2019 notes; they are not formalized by these finite controls
or the project's Lean build. No new fibration, novelty or publication
snapshot change is claimed.

The known centralizer C=F_infinity x C2 also excludes a minimal
simplicial G-tree (without inversions) with C as a vertex stabilizer
and all edge stabilizers finitely generated. Minimality and finite
generation make the quotient graph finite; the graph-of-groups
finite-generation criterion then forces every vertex group finitely
generated. Thus no naive cyclic-edge centralizer tree follows from
the source-power intersections. This does not rule out other trees,
larger edge stabilizers or incidence complexes with cycles, and does
not determine arbitrary pair intersections. The report gives the
normal-form proof and the precise Gitik Lemma10(1) reference.

## 59. Paired-twist centralizers and internal self-commensuration

The exact_external ordinary proof in
reports/MATSUMOTO_PAIRED_TWIST_RIGIDITY.md works INSIDE G=Hhat
and its raw lift, not the full ambient mapping class group. Put
u=c(jcj^-1),j0=j,j1=c^-1jc,p=j0j1,A=<j0,j1>=C2*C2.
In the actual E=A*F(L1,...,L4), Ad(u) fixes A and sends Li to
p^epsilon Li p^epsilon, epsilon=(1,-1,1,-1). Both powers have
the SAME sign; this is not conjugation of Li by p.

Iteration gives exponents n epsilon for every integer n. In a
reduced relative word containing any L-letter, its first coefficient
changes by a nonzero p-power. No inverse L-letter pair can cancel:
an intervening nontrivial A-coefficient is conjugated, not killed.
Thus Fix_E(u^n)=A for every n!=0, by an all-word argument.
The closed free centralizer of c^(2n), together with the preferred
c-lift, gives C_G(u^n)=<c,j>=Z² semidirect_swap C2. The two
commuting Z generators are c,c'=jcj^-1, with c(c')^-1=p.
The raw centralizer is Z² semidirect_swap Z(j). A possible central
commutator is excluded by braid charge; the raw center is <u,z>.

For the SPECIFIED free basis u_t=h_t u h_t^-1 of C_G(j)'s
free direct factor, h_t commutes with j and normalizes G but may
lie outside it. Its closed images are free words on ac^-1,bc^-1,
ca,cb, a free complement in the even F3 subgroup. Modulo normal
closure(c²) this complement is exactly Q_even in Q=F(a,b)*C2(c).
For nonempty t its image does not centralize c. The base involution
classes are1,c; h_t fixes the first and takes the second to
v_t c v_t^-1, different from both. Retraction of the ACTUAL core
free product onto j0,j1 kills that second root. Combined with
closed cyclic malnormality, this proves for all s!=t and m,n!=0:
C_G(u_s^m) intersect C_G(u_t^n)=<j>. In raw groups it is the
infinite cyclic <j>, not merely <z>. Arbitrary noncyclic subgroups
need not contain powers of two selected basis elements; no such
generalization is inferred.

A finite-index subgroup of C does contain two basis powers. Its
centralizer in G is consequently <j>, so a conjugate C intersecting
C in finite index must equal C. Hence Comm_G(C)=C, with the
analogous raw statement. Every proper conjugate intersection has
infinite index on both sides, although cyclic intersections already
disprove malnormality. This is internal commensurator rigidity,
not full ambient block recognition, arbitrary pair-intersection
classification, a new fibration or a full Lean theorem.

Registry paired-twist-rigidity-controls/v1 has8 fixed operations:
direct raw conjugation of each E generator and inverse, six signed
power controls including zero, raw centralizer relations and the
c² capping distinction, four actual normalizer transports and
core-retraction checks, and excluded-parameter negative controls.
The50 new tests also compare separate production compositions and
all911 reduced E inputs through length3 for five nonzero powers.
These are finite controls, not the all-word fixed-subgroup proof.
The source-dependent model and ordinary free-product/quotient
arguments remain explicit mathematical inputs to the theorem.

There is also an exact FULL-HURWITZ-STABILIZER corollary, distinct
from an unrestricted ambient commensurator. The previously proved
product Ahat=G D, D=C_Ahat(j), and normality of G imply D normalizes
C. Writing g=h d gives g C g^-1=h C h^-1; hence
Comm_Ahat(C)=N_Ahat(C)=D. The same holds for Atilde,Ctilde before
quotienting z, since its additional known generators p,q,s centralize
j. The full framed stabilizer A2=ell(Atilde) x <T_-> then has
Comm_A2(ell Ctilde)=ell C_Atilde(j) x <T_->. Retain this independent
boundary-framing unit. No claim is made for ambient conjugators
outside those actual Hurwitz stabilizers.

## 60. Ambient virtual-centralizer recognition with both marks retained

The ordinary exact_external proof in
reports/MATSUMOTO_AMBIENT_COMMENSURATOR.md now removes Section59's
stabilizer restriction. Work in the ENTIRE orientation-preserving
two-pointed group Ghat, allowing the two marks to be exchanged.
They are the full fixed set of the actual elliptic j. Let D be
the actual hyperelliptic deck exchanging them, NOT the point-fixing
raw palindrome with the same closed image. Put C=C_Hhat(j)=C0 x C2.

For every finite-index subgroup L<=C, whether or not it contains j,
C_Ghat(L)=<j,D>=C2², and its pure ambient centralizer is <j>.
Consequently Comm_Ghat(C)=N_Ghat(C)=C_Ghat(j), and similarly in
the pure subgroup. Even ONE-sided finite-index conjugate intersection
forces equality. Proper intersections therefore have infinite index
on both sides throughout the ambient marked group.

The new geometric gates are explicit. The closed H-orbit of the
separating curve of c fills: otherwise its filled support would
have H-invariant essential boundary, contradicting finite C(H).
A finite filling family gives an irreducible level3 subgroup of
N=normal closure(c²). The standard irreducible-subgroup theorem
supplies a pseudo-Anosov. Its virtually cyclic centralizer, together
with preserving the c-curve, makes C_Gamma2(N) finite. This group
is H-normalized; a Dehn twist normalizing a finite group centralizes
it, since a power does and twist-power uniqueness removes the power.
Thus C_Gamma2(N)=C_Gamma2(H)=<J,Dcl>. A finite subfamily already
detects this finite group; no explicit family is claimed computed.

Even H-orbit representatives have actual j-symmetric pure marked
lifts in the known stabilizer. Their positive paired u-conjugates
give a finitely generated witness B<=C0 with that exact closed
centralizer. If B were marked-reducible, its canonical reduction
system, preserved by j, could only be a disk curve enclosing BOTH
marks. Its twist would commute with j and vanish under forgetting,
contradicting the previously proved ramification-marking injectivity
on C_Ghat(j). Thus B is irreducible. Nielsen--Thurston and the
genus-two Lefschetz argument make forgetting injective on C_Ghat(B);
the paired twist u excludes a pseudo-Anosov in that centralizer.
Hence its marked centralizer is exactly the actual Klein four.

Finite index supplies powers of every positive paired generator of
B. Commuting with such a power preserves its signed support and
commutes with the original generator, yielding the same Klein four
for every L. It has only one nonidentity pointwise-pure element,j.
An arbitrary ambient conjugate of j centralizing a finite-index
intersection must therefore be j itself. Conversely the full marked
j-centralizer normalizes Hhat and C by the prior stabilizer product
and the actual deck swap. No prior stabilizer membership of the
ambient conjugator is assumed in this argument.

For the full pointwise-boundary group Gamma2² and each finite-index
Ltilde<=ell Ctilde, C_Gamma2²(Ltilde)=<j,T_->=Z². The root j is
the UNIQUE element there with square T_+T_-. A possible boundary
commutator defect j T_+^r T_-^s is killed by squaring and the
torsion-free boundary lattice. Thus the ambient commensurator of
ell Ctilde is C_Gamma2²(j)=ell C_B6(j) x <T_->; in B6 itself it
is C_B6(j). Boundary-permuting and orientation-reversing categories,
one-mark variants and general monodromy-join classifications are
not included.

The new imported subgroup/centralizer inputs were checked in
Nakamura2014 Sections4.1--4.2 (Theorem10 and canonical reduction)
and McCarthy's1994 author revision,Theorem1 (applied only CLOSED).
The report locks their local PDF hashes. No production code, test,
or registered certificate changed; the inherited1974-test/artifact/
Lean3017 checkpoint remains the algebraic support. It does NOT
formalize the geometric proof or supply an explicit filling witness.

The same ambient normalizer/commensurator formula holds for the
positive paired-twist free subgroup C0: it has index2 in C and
equals C intersect the normal ambient preimage of Torelli. Hence
its normalizer is also C_Ghat(j). C0 itself contains no involution;
the elliptic symmetry is recovered from its ambient centralizer.
Do NOT transfer this finite-index claim to the raw free factor:
Ctilde=F(u_t) x Z(j) makes that raw index infinite.

## 61. Explicit closed filling and two-paired-twist ambient recognition

The ordinary exact_external proof in
reports/MATSUMOTO_EXPLICIT_FILLING_WITNESS.md replaces Section60's
existential finite witness by B=<u,u_(-3,4)>. Let a=B0,b=B2,c=(21)^6,
h=a^-1b and gamma be the closed separating curve of c. The actual
j-centralizing marked/raw transporter is hbar=h3^-1h4, using the
source-locked lifts with closed images ca,cb. Its closed image is h;
the raw word h itself does NOT commute with j and is not hbar.
Put u=c(jcj^-1),u_*=hbar u hbar^-1.

In the pinned SB6 triangulation the base and image normal vectors are
(0,0,1,1,0,1,1,1,0,1,0,0) and (1,2,3,2,2,1,0,1,1,1,1,1).
The four-operation source checker calibrates five right half-twists,
identifies the base by its right sphere twist SQUARED equalling c,
applies the literal source h, and checks the actual marked lift with
independent raw Artin controls. Identifying a curve merely by which
punctures lie on one side is forbidden. Source coordinates share
flipper0.15.6 and remain exact_external, not independent software.

A separate stdlib-only rational normal-arc overlay has13 ordered
registered operations. It checks the connected closed oriented sphere,
vertex links, triangle face partitions, edge-interval gluing, two simple
connected curves, four crossings and six disk regions with one branch
point each. Sphere face lengths are2,4,2,4,2,2; no bigon is empty.
The ordinary branched-cover and bigon arguments give closed intersection8
and six disk faces with lengths4,8,4,8,4,4. Thus the pair fills CLOSED
Sigma2, without a punctured-surface proxy or unsupported capping step.
The wrong-sign h=ab has two crossings and branch multiplicities1,1,2,2,
so is explicitly not filling. No final PA classifier is used.

All24 vertex permutations and four curve-orientation choices give four
colored oriented ribbon actions. Alexander straightening and one-marked
disk isotopy bound the sphere stabilizer by4 and its closed genus-two
preimage by8. This is a BOUND, not an assertion that the exact closed
centralizer or each marked lift has been identified by graph enumeration.

B is marked-irreducible: a hypothetical canonical reduction system has
only one curve bounding a disk containing both marks, since its positive
multitwist must disappear in the finite closed centralizer. The actual j
would preserve that class. A marked j-invariant hyperbolic metric gives
an invariant geodesic representative. Removing small invariant disks
around both fixed points from its disk side yields a pair of pants with
a free involution, impossible since its Euler characteristic is odd.
Thus equivariant curve straightening is justified, not assumed. The prior
ramification-marked injectivity provides a separate alternative argument.
Nielsen--Thurston
and Lefschetz make forgetting injective on the marked B-centralizer.
That finite group has order4 or8 and contains actual <j,D>=C2².
Its pure subgroup is cyclic by finite marked realization and the faithful
derivative at a common fixed point. An order4 root of j fixing both marks
would have exactly two order4 branch stabilizers and no others, forcing
-2=4(2-2g0)-6, impossible for integer g0. Thus the pure centralizer is
<j>, and the full marked centralizer is <j,D>. The marked hypothesis and
the order bound are both essential to this last step.

For ALL nonzero M,N, the ambient common centralizer of u^M and u_*^N
is the same Klein four, with pure part <j>: signed multitwist support
uniqueness removes nonzero powers. This supplies the explicit witness
needed in Section60; its commensurator and full boundary consequences
follow unchanged, retaining the separate framing unit. The new proof
avoids irreducible-subgroup PA existence and PA virtually cyclic
centralizers, but not ordinary covering, Alexander, reduction, realization
or fixed-point theory. Kerckhoff1983 SectionsIV--V, printed255--257,
was inspected for the marked realization input and locked in the report.

The85 targeted tests pass, including malformed registry/position/checker
rejection, scope/lift tampering and independent endpoint placements.
The post-change broad regression also passed:2059 tests1041.32s,
all selected non-search artifact/certificate checks and Lean3017.
The unchanged79-file focused publication manifest passes. None of these finite
controls formally proves the covering or marked theorem. No arbitrary
monodromy-join classifier, new fibration or total-space conclusion follows.

A further ordinary argument determines the CLOSED centralizer exactly:
all four ribbon actions extend over the one-branch disks, induce distinct
permutations of those disks/branch points, and lift to the genus-two cover.
Thus its order is8, not just at most8. The finite marked two-power lemma
bounds its J-centralizer by4, so the closed group is nonabelian; its Klein
four rules out the quaternion case. It is dihedral of ORDER8. Exactly its
index2 subgroup <J,Dcl> admits marked lifts centralizing the specified B;
the other four elements conjugate J to Dcl J. The report gives all six
dart-face cycles and four face permutations for direct checking. These
closed realization/marked lifting assertions are ordinary proofs, not
inferred from graph enumeration alone or an additional Lean theorem.

## 62. A finite capping preimage and characteristic factor reconstruction

The ordinary exact_external deduction in
reports/MATSUMOTO_INTRINSIC_FACTOR_RECOVERY.md distinguishes the actual
factor Hhat from its WHOLE preimage U=q^-1(H) in B6/<z>. This is NOT
the preimage in the full two-pointed mapping class group. With the
already proved E=q^-1<J>=C2*C2*F4 and core T, the actual preferred
F3=<a,b,c> splits U=E semidirect F3. All source actions induce IDENTITY
on E/T=F4, giving U/T=F4 x F3 and U=Hhat semidirect F4. Thus U/Hhat
is free of rank4 and the displayed membership predicate in U is exactly
zero F4 projection. No arbitrary-braid membership algorithm is asserted.

Every finite-order U element lies in E and its torsion core T. Hence
T is characteristic in U. Each factor of F4 x F3 is characteristic:
project the images under an automorphism to either free coordinate.
Two commuting nontrivial normal subgroups cannot generate a nonabelian
free group, since a nontrivial normal subgroup has trivial centralizer.
Thus coordinates are preserved or swapped, and unequal ranks exclude
swap. Hhat, the preimage of the rank3 factor, is CHARACTERISTIC in U.
Abelian rank7 alone would not recover that rank3 summand.

An equivalent stronger intrinsic characterization is available:4 is
the maximal rank of a free quotient of U, and EVERY epimorphism U->F4
has exactly kernel Hhat. A free quotient kills T; the two commuting
normal coordinate images in the nonabelian free target force one
coordinate trivial. F3 cannot surject onto F4, and an epimorphism
F4->F4 is an isomorphism by Hopficity. Raw epimorphisms kill the
central z in the centerless target, so the same unique-kernel statement
holds for Utilde,Htilde. Neither statement asserts anything about
non-surjective maps or arbitrary larger monodromy joins.

U has the explicit nine-generator/twenty-relation finite presentation
E semidirect F3. The report prints all18 positive finite action words.
The original factor Hhat remains NOT finitely presentable; a normal
subgroup with free quotient need not inherit finite presentability.
The raw whole preimage Utilde has center exactly <z>. Its quotient is
U and Htilde is the characteristic preimage of Hhat. A complete raw
finite presentation has10 generators27 relations: the two root squares
equal z, z commutes with four L generators and a,b,c, and all18 actual
source conjugations retain their charge corrections in powers of z.
These corrections were checked by literal faithful Artin equality.
No minimal-presentation claim is made.

The first coarse block-recognition attempt fails: Hhat and U have
the SAME torsion set/core, closed image, pure ambient normalizer Ahat,
and full marked ambient centralizer <D>, despite infinite index and
different finite-presentability. The source k=R1 R3^-1 R2^-1 R1^-1
satisfies kz=L1 j and has nonempty even point loop(1,-3,-2,-1),
but nonzero F4 coordinate. This is not a central ambiguity. U itself
is not a join of the two original blocks: if such a join had closed
image H, its second elliptic involution would have to equal H's unique
nonidentity torsion element J. The already proved full stabilizer
preimage theorem would then make the actual join just Hhat.

For an actual join Khat, the vertex WHOLE preimages belong to the
saturation q^-1(q(Khat)), not necessarily to Khat. When the closed
blocks are recognized, their whole preimages canonically recover the
marked factors by the characteristic rank3 construction, independently
of the chosen braid lifts. This is a structural block-lifting rule,
not recognition of those preimages inside an arbitrary saturation and
not a new all-gluing Hurwitz classification. The positive kernel and
exact core/action results remain inputs, not re-proved circularly here.

No production code, test or registered artifact changed. The terminal
2059-test/all-selected-artifact/Lean3017 baseline is unchanged; fresh
independent normal-form/elliptic/finiteness replays pass. Read-only
controls check24 E/F3 commutators,18 raw charge-corrected identities,
18 transcribed action rows and the explicit kernel witness. The all-word
finite presentations and characteristic reconstruction are ordinary
proofs, not finite-control extrapolations or new Lean formalizations.

## 63. Full raw monodromy and uniform braid-gluing absorption

The exact_external ordinary proof in
reports/MATSUMOTO_FULL_MONODROMY_STABILIZATION.md determines the ACTUAL
group of P=F F^(12). Put A=B0,B=B1,C=B2,D=(12)A(12)^-1,
E=(12)B(12)^-1. The literal identities t1=D^-1 A D,t2=E^-1 B E,
t4=E C E^-1,t5=D B D^-1 and C=(2112)3(2112)^-1 express ALL
five standard generators in five actual P factors. These independently
replay in full faithful Artin F6; no finite permutation, homology or
one-relator quotient is used to infer raw equality. Thus P generates
B6 and has central product z². Its closed image generates Gamma2;
its two-pointed image is the specified braid image, not the entire group.

For any Q of CENTRAL product, the standard central-factor lemma gives
P Q^h ~H P^h Q^h=(P Q)^h ~H P Q for every braid h. Both arrows
expand into adjacent Hurwitz moves, not primitive global conjugations.
Induction gives P F^h1 ... F^hr ~H P F^r for every finite list,
or any fixed list of central-product Qi. This absorbs their gluing
conjugations, not arbitrary internal tuple differences. The raw boundary
injection preserves two labelled sections of squares -(r+2); type is
(6r+12,2r+4). Arbitrary full Gamma2² gluings are NOT covered.

Two Matsumoto summands are minimal for UNIFORM absorption within this
class: a single F cannot equate F² (proper monodromy) with F F^12
(full B6). This is NOT minimality for W_n, where an earlier tailored
single Matsumoto summand already absorbed d^n. The earlier absorption,
noncancellation and infinite fiber-preserving cut orbits are not new.
The old C0=F F^((12345)^2) has vanishing-lattice index3, versus index1
for P, although both have full S6 branch image. Adding F versus F^t1
to C0 gives pi1=Z3 versus1, so C0 is not a uniform absorber. Homology
computes pi1 here ONLY after the known abelian Matsumoto fiber quotient.

Registry source-artin-generation/v1 has6 ordered operations with exact
positions, inputs, outputs and checker results. The independent stdlib
checker imports no producer/project/flipper and uses full rank6 Artin.
The signed compiler emits adjacent position PLANS, explicitly not move
certificates. Two raw diagnostics each replay1444 moves, checking EVERY
local/full ordered product and endpoint. They are not saved standalone
Hurwitz logs. Frozen tests number86 new cases. The broad post-change
checkpoint is recorded separately; no new formal infinite/geometric
Lean theorem is claimed. Auroux2005 Lemma6 and its opposite conjugation
notation were inspected in the rendered author PDF pages4--5.

The post-change broad checkpoint is terminal success:2145 Python tests
in1152.79s, all57 selected non-search artifact/certificate targets and
Lean3017. The86 new cases are included, not additional to that total.
The cyclic-tail follow-up changes only ordinary reports; its additional
raw and symbolic controls remain separate from the finite move probes.

## 64. Cyclic-tail stabilizations and a simply connected cut-system example

The ordinary exact_external proof in
reports/MATSUMOTO_CYCLIC_NECK_STABILIZATION.md refines the PRIOR
tailored-stabilization family. Set q=(12345)^2,tau_k=4^k 3 q,
Rk=F^tau_k. Actual source shift q c q^-1=d and raw [3,d]=[4,d]=1
give tau_k c tau_k^-1=d for ALL INTEGER k. Hence Rk contains d and
W_n Rk ~H F² Rk for every integer n,k. One TAILORED summand suffices;
it need not have full monodromy. The fixed Xk=F² Rk has type(18,6),
product z³ and two labelled sections of square-3.

Since the source Matsumoto fiber quotient is abelian Z², total pi1
is the integral quotient by the columns L and rho(tau_k)L:
(1,0,1,0),(0,1,0,1),(-2,0,1,-k),(-1,-1,1,-k).
The first two eliminate a2,b2, the last-column difference gives b1=a1,
and the remaining relation is(k-3)a1=0. Thus pi1(Xk)=Z/(3-k), with
zero modulus meaning Z. The eliminations have unit coefficients.
The transvection has N²=0, proving its linear k action for ALL integers,
not just sampled values. Raw controls and symbolic identities were
checked separately from the ordinary pi1/cut-system interpretation.

For each fixed k, transport the native16+8 necks by the raw equivalence
into Xk. A fiber-preserving ambient map cannot exchange unequal critical-
point counts; capping gives W_n~W_m and the retained classification
forces |n|=|m|. Thus nonnegative n give infinitely many such neck orbits.
The complete systems F|F^d^n|Rk have THREE Matsumoto prime summands,
indecomposable by Baykur--Korkmaz Proposition9. The W_n edge is intrinsic:
its capped two-block side has homological fixed-space dimension2, whereas
the OTHER edge's two-block side F^d^n Rk has dimension0 (k!=3) or1
(k=3), since its vanishing rank is4 or3. This prevents edge exchange
and proves infinitely many COMPLETE prime-system orbits as well.

Equivalence is ambient FIBER-PRESERVING diffeomorphism preserving BOTH
base and fiber orientations; it need not preserve the two sections.
Arbitrary ambient maps and simultaneous orientation reversal are not
classified, and no exhaustive decomposition classification is claimed.
The simply connected case is k=2,tau_2=443(12345)^2. All cyclic groups
occur by k=3-r,r>=0. The earlier infinite-cut mechanism was already in
this repo; the refinement controls pi1. No smooth diffeomorphism type
of X2 or mutual diffeomorphism of the original unstabilized W_n totals
is inferred. These geometry results remain ordinary, not Lean proofs.

## 65. Marked Luttinger complement of the cyclic-tail family

The ordinary exact_external deduction in
reports/MATSUMOTO_CYCLIC_SURGERY_COMPLEMENT.md identifies Xk=F² Rk
with ONE fixed fibered Luttinger-surgery complement C in X0. The torus
is c4 x gamma, with gamma enclosing R0, disjoint from both sections.
The Lagrangian framing/coorientation is fixed so that a positive shear
inserts right twist t4. ADK Section2.1 supplies the all-integer local
maps phi_j phi_k=phi_(j+k), meridian mu -> mu+k lambda, and the
mapping-torus interpretation. Adjacent surgery alone would not prove
the fixed-complement statement. Reversing coorientation reverses all k.

The full complement group is proved abelian BEFORE using a matrix.
For the drilled collar V=(Sigma2 x I) minus nu(c4 x midpoint), its
group is generated by the lower surface and a meridian; the upper/lower
copies of the cut surface S=Sigma2 minus nu(c4) agree, and a crossing
loop differs by that meridian. If pi1(S) surjects onto the lower disk
group A, the upper surface surjects onto the ENTIRE drilled complement
after imposing lower relations. An abelian upper disk quotient therefore
forces an abelian complement. Here A=Z², and the cut-surface homology
ker(intersection with b2)=<a1,b1,b2> surjects onto A; abelianness of A
is why this homology check establishes group surjectivity. A section
kills the additional base-circle generator. Abelian disk groups alone
would not suffice without that cut-surface surjectivity gate.

In coordinates(a1,b1,a2,b2,mu), the four relations are
(1,0,1,0,0),(0,1,0,1,0),(-2,0,1,0,1),(-1,-1,1,0,1).
Unit elimination gives pi1(C)=Z<u> with peripheral images
mu=3u,lambda=-u,eta=0. Filling coefficient k kills(3-k)u.
This recovers pi1(Xk)=Z/(3-k) from marked peripheral data, not from
an unjustified claim that H1 determines general complement groups.

For the filling core Tk, the cohomology exact sequence and Thom
isomorphism identify <PD[Tk]> with Z/(3-k). At k=3 the homology
sequence also gives a class intersecting Tk once, so Tk is primitive
and infinite order. For k!=3 it has exact torsion order|3-k|,
including integral nullhomology at k=2,4. Any primitive meridian
p mu+q lambda+s eta gives filled pi1=Z/(3p-q); arbitrary such fillings
are NOT asserted symplectic or fibered. The two simply connected
members are not smoothly compared. The infinite prime-cut theorem
retains precisely its fiber-preserving, base/fiber-orientation-preserving
category. This is a new ordinary complement proof, not a new Lean
theorem or a change to the frozen publication package or source code.

The standard geography deduction uses BK Lemma4, Proposition6 and
Theorem13: type(18,6) gives e20,sigma-12,c1²4,chi_h2. At k=2,4
simple connectivity gives b+=3,b-=15; the square-3 section makes
the form odd. Freedman's classification gives the homeomorphism
class3CP²#15CPbar². This is NOT a smooth identification of those
members with each other or with any particular published fibration.

## 66. Infinite arbitrary-ambient prime cut systems in one three-block sum

The ordinary exact_external proof in
reports/MATSUMOTO_INFINITE_AMBIENT_PRIME_CUTS.md uses ONLY the standard
central-factor lemma, the known abelian Matsumoto disk quotient, and
BK Proposition9 indecomposability. It does NOT depend on the hard W_n
classification, the drilled-torus complement lemma, or full monodromy P.

Set alpha=1123, q=(12345)^2, Rk=F^(4^k 3 q), Rstar=F^(alpha^-1).
The literal factor alpha^-1 B1 alpha=4 lies in Rstar. With all block
products z central, tailored central-factor Hurwitz transport gives
Rk Rstar ~H R0 Rstar in RAW B6 for every integer k. Both conjugations
expand into Hurwitz moves, not primitive global-conjugation operations.
Thus F Rk Rstar represents ONE fixed sectioned fibration Y for all k,
type(18,6), product z³ and two labelled sections of square-3.

The primitive vanishing lattices are L(F) as before,
L(Rk)=<(-2,0,1,-k),(-1,-1,1,-k)>, and
L(Rstar)=<(0,1,2,0),(0,-1,-2,1)> from the literal alpha^-1 action.
Every relevant disk subword contains a full conjugate of F, whose
quotient is abelian, so these lattices compute FULL disk-piece groups.
Unit elimination gives pi1(F Rk)=Z/(3-k), pi1(Rk Rstar)=Z5,
and pi1(F R0 Rstar)=1. All single-block disk groups are Z².
These are the ACTUAL cut-open manifolds, with no capping or retained
fiber slope required for the inequivalence invariant.

For r>=2 put k=3-r and transport the native complete system
F | Rk | Rstar to Y. The summands are three mutually isomorphic
Matsumoto prime fibrations. For EACH individual neck, cut only it,
leaving the other neck in place in the appropriate component. The
multiset of unordered pairs of complementary manifold groups is
{{Z²,Z5},{Zr,Z²}}. Any arbitrary ambient diffeomorphism carrying
the complete UNLABELLED neck union to another union preserves this
multiset: it may permute necks and interchange sides. The multiset
of finite side orders is {5,r}, with multiplicity; it recovers r.
Hence ONE fixed simply connected fibration has infinitely many
pairwise ambient-diffeomorphism-inequivalent complete prime systems
into the SAME three summands, and infinitely many individual neck
orbits. Orientation preservation is not needed for this obstruction.

The total Y is minimal symplectic by BK Proposition6. This Y is not
asserted isomorphic to X2 or X4 of Section64. The theorem neither
classifies all decompositions nor proves old W_n total-space constancy.
It is an ordinary proof requiring expert review, not a Lean theorem,
new computational artifact or novelty claim.

Fresh controls:21 r values2..20,100,1000 pass all relevant lattice
Smith-divisor checks and all8 neck/side permutations, including r5.
Independent stdlib Artin diagnostics for k=+1 and-1 each replay328
elementary moves on the full24-factor tuples, preserving EVERY local
and whole product and reaching FR0Rstar. These diagnostics are NOT
saved standalone certificates or a formal proof of the geometry.
No production code/tests/Lean changed in this report-only deduction;
the earlier2145-test/57-target/Lean3017 checkpoint is inherited for
the unchanged code, not advertised as a new formal geometric result.

## 67. Source-native ambient cuts in all four published triple sums

The ordinary exact_external proof in
reports/BAYKUR_KORKMAZ_PUBLISHED_TRIPLE_CUTS.md applies the mechanism
DIRECTLY to BK Section5.2 widehatW1,...,widehatW4. It does not prove
the custom Y of Section66 is isomorphic to any published model.
Write F1=W1,F2=W2 in the SOURCE Gamma2^1, phi=t_c1^-1 t_c4,
Ri=Fi^phi. The four words are Ri Fi Fj for(i,j)=(1,1),(1,2),(2,1),(2,2).

Keep the source basis(a1,b1,a2,b2), not the different raw-model basis.
Printed equations24--27 give primitive lattices
L(F1)=<(1,0,2,4),(0,1,0,1)>,
L(R1)=<(1,1,6,4),(0,1,1,1)>,
L(F2)=<(1,0,1,0),(0,1,0,1)>,
L(R2)=<(1,1,1,0),(0,1,1,1)>.
Both source fiber quotients are separately known abelian Z², generated
by a2,b2. Choose ACTUAL source cycles beta1=x4,beta2=B2. Their printed
relators have homology beta=b1+b2; the conjugated relations give
v=[phi(beta_i)]=b1+a2+b2. Then v.beta=1 and its image in EITHER
Fi quotient is the primitive a2. No figure-to-braid curve identity
or identification of curves from equal homology is being asserted.

The twist ti=t_(phi(beta_i)) is a literal factor of Ri. The standard
central-factor lemma gives Fj Fi^(ti^k) Ri ~H Fj Fi Ri ~H Ri Fi Fj
for every integer k, using only Hurwitz moves in Gamma2^1. Thus each
fixed PUBLISHED fibration has the same source one-boundary section
for all k. Its square is-3: every triple factors t_delta³. The v2
Section5.2 blanket t_delta² sentence is a local exponent typo for
the first four three-block words, not permission to assign square-2.
No extra two-labelled-section lift of a published diagram is claimed.

When i=j, the twisted block adds exactly k*a2=0 to Z², since all
new relations are multiples of k*v and beta has pairing1. Hence
pi1(Fi Fi^(ti^k))=Z plus Z/k. When i!=j, in the prefix Fj quotient
the two columns are(k+1,4),(k,0) for(i,j)=(1,2) and
(-1-2k,-4),(k,0) for(2,1). Unit column operations give the same
relations a2+4b2=0,k*a2=0. Thus the mixed group is Z/(4k).
At k0 this mixed group is Z. Abelianness precedes the lattice step.
The OTHER two-block side Fi^(ti^k) Ri is always simply connected,
by the tailored Hurwitz equivalence and BK Theorem16's two-block sums.

For k>=2 transport the complete prime system Fj | Fi^(ti^k) | Ri
to the published fixed fibration. Its actual unlabelled one-neck
side-group multiset is{{Z²,1},{G_ij(k),Z²}}. For repeated blocks,
the free-rank1 side has torsion order k; for mixed blocks the unique
nontrivial finite side has order4k. Both recover k under ARBITRARY
ambient maps, including all neck/side interchanges. BK Proposition9
supplies prime summands. Each fixed published fibration therefore
has infinitely many such complete embedded prime systems with the
same summand types: totals(12,9),(14,8),(16,7),(18,6). No exhaustive
cut classification or novel-fibration/novelty claim follows.

Fresh stdlib integer controls verify the source action, primitive
image, pairing1, unit two-block determinants, and all84 ordered-pair/
signed-parameter cases k=-10..10. These are finite algebra controls,
not the all-integer or geometric proof. No production code, test,
certificate or Lean theorem changed. The source .tex hash is locked
in the report. The original W_n total-space question remains open.

## 68. Relative boundary action and one common outer neck

The ordinary exact_external proof in
reports/RELATIVE_PRIME_NECK_BOUNDARY_ACTION.md works in the SOURCE
Gamma2^1 of Section67. Let Ei=E(Fi Ri), ti an actual Ri factor with
class v, and Ni0 the native Ri neck. A sectioned automorphism Di has
outer boundary ti x id; its powers move Ni0 to Ni(k).
All these necks are equivalent if that boundary may move, while their
integral kernels Ki(k)=ker[H1(boundaryEi)->H1(outer component)]
are T_v^k L(Fi) and recover EVERY signed k in the fixed marking.
Consequently boundary-fixed arbitrary ambient equivalence occurs iff
k=l within this displayed family. The complementary manifolds are
abstractly diffeomorphic for all k; their groups are Z³ and Z².

Pointwise OUTER-boundary normalization is an extra argument, not an
automatic conclusion of the older selected-neck relative lemma.
Require pure Hurwitz in Gamma_g^1, the SAME literal t_delta^p product,
unchanged based fiber marking and one chosen pointed boundary
trivialization. The remaining gauge loop lies in Diff0(Sigma_g,p),
whose pi1 vanishes by Baykur--Hayano Lemma3.6 for g>=2. A regular
collar adjustment kills this loop. No prescribed proper disks or
pointwise entire section-tube condition is included.

The closed families in Section67 can therefore be arranged with ONE
common outer neck and the changing inner neck inside Ei. The boundary
power ti^m cannot extend across either fixed Fj cap for m!=0: it
moves beta in L(Fj) to beta+m v, whose cap image is m*a2 !=0.
Nonextension of this one canonical map alone would NOT exclude every
other ambient map; the independent closed actual-side invariant does.
Signed-relative classification does not settle the closed k versus-k
question. No original separating-d extension is recovered.

## 69. Prescribed base Dehn twist and boundary conventions

The ordinary exact_external report
reports/PUBLISHED_TRIPLES_LIFTABLE_BASE_TWISTS.md places the selected
ti last inside Ri and takes Gamma_i to enclose all but that one value
in the two-block base disk (13 or15 enclosed points). Its interior
monodromy is t_delta² ti^-1. Under the project forward Hurwitz action,
Di can be chosen over bi=T_(Gamma_i)^-1, with based naturality
rho o bi_*=ti rho ti^-1 and boundary ti x id.
This is a CHOICE of the earlier transport, not a property of every Di.

Jackson2510.04389v2 eq2.5 requires a DISK lift to be identity on the
ENTIRE horizontal boundary. Thus bi is boundary-FREE locally liftable
but no nonzero power is liftable in that strict disk group, as Ki(k)
are distinct. Extending bi by identity across the Fj base cap gives
a cyclic subgroup whose intersection with the closed liftable subgroup
is trivial: k0 and every nonzero k have different actual-side H1 ranks.
This gives an explicit infinite-index witness, not the whole subgroup.
Keep BASE critical-value mapping classes distinct from the fiber B6
model and from configuration-space spherical braids. The resulting
infinite-index property also follows from Jackson's existing Lemma5.2
criteria on these examples; no new general index theorem is claimed.

## 70. Homology-only rank-jump criterion for infinite ambient cuts

The ordinary exact_external proof in
reports/HOMOLOGY_RANK_JUMP_PRIME_CUTS.md removes the full-pi1 and
boundary-normalization dependencies from the infinite-cut conclusion.
For every separating neck in a system cut ONLY that neck and leave
the others uncut. The product Theta of |Tor H1| over its two actual
sides and over all necks is invariant under arbitrary ambient maps;
the corresponding sum R of b1's is invariant as well.

For three positive prime sectioned blocks A,B,C with central boundary
products, an ACTUAL factor t_gamma of C absorbs B^(t_gamma^k) by pure
Hurwitz. In ONE fixed fibration ABC transport A|B^(t_gamma^k)|C.
Always H1(E(U))=H1(Sigma_g)/L(U) for disk pieces, without assuming an
abelian fundamental group. Three of the four actual single-cut side
homologies are fixed; only coker M(k) varies, with
M(k)=[L(A),T_v^k L(B)]=M(0)+k v q^T.

If rankM(1)=rankM(0)+1=r+1, EVERY maximal minor is k times its value
at1. Rank is r+1 for all k!=0 and the torsion order is d|k|, where
d>0 is their gcd at1. Thus Theta=c*d|k| with fixed positive c, proving
infinitely many arbitrary-ambient complete prime systems with the
SAME three summand types. No cyclicity or full pi1 assertion follows.
The C-end individual necks are distinguished in the same way by
their two actual sides. Adding the Betti-sum invariant distinguishes
k0 as well: its value is one greater than for every k>0.
Equivalently v lies outside L(A)_Q+L(B)_Q and pairs nontrivially with
their intersection. This is sufficient, not necessary for all families.

For all four source pairs A=Fj,B=Fi,C=Ri the shared beta has pairing1
and v is outside the rational sum. Repeated pairs have ranks2->3,d1;
mixed pairs ranks3->4,d4; c1 throughout. Their (R,Theta) values are
(6,1) at0 and(5,k) for k>0 in repeated cases, and(5,1) at0 and
(4,4k) for k>0 in mixed cases. This detects all displayed k>=0, not
signed closed equivalence or every possible cut. The source's stronger
pi1 calculations remain separate facts, not prerequisites here.

Fresh controls check all maximal minors and divisors in412 signed
source cases, including +/-10^6; negative controls reject dropping
the rank jump or inferring cyclic torsion. Base free-group controls
check both full-twist directions on14 and16 meridians, not fiber B6.
No production code/tests/Lean or frozen publication package changed;
the earlier broad code checkpoint is inherited, not freshly rerun.

## 71. A precise first-homology limit for the repeated-triple sign question

reports/PUBLISHED_TRIPLES_SIGN_HOMOLOGY_LIMIT.md constructs integral
anti-symplectic involutions A_i for i1,2 preserving L(Fi),L(Ri) and v.
In adapted basis(lambda_i,beta,U_i,v), they act by
lambda1->lambda1-2beta,lambda2->lambda2+4beta,beta->-beta,
U1->-U1+14v,U2->-U2+4v,v->v. Thus A_i T_v^k=T_v^-k A_i and
the entire decorated FIRST-HOMOLOGY object for the REPEATED triples
admits k<->-k. Pairing this fiber reversal with eta->-eta is consistent
with product-boundary orientation preservation; it does not assert
orientation reversal or any diffeomorphism of the closed total space.

This is exact integer algebra, NOT a realization theorem. It proves
that this linear object alone cannot settle signed closed equivalence.
No matrix is extended over a Lefschetz block; no curve/twist identity,
sign-equivalence, or mixed-triple collision is concluded. The displayed
candidates fail to preserve the other cap lattice, but no exhaustive
mixed transporter search or nonexistence theorem is claimed.
Independent source-basis controls check all matrix identities and824
signed basis-vector/transvection cases. The all-integer proof is the
anti-symplectic conjugacy identity. Production code remains unchanged.

## 72. Complete rank-one abstract-homology growth/periodicity test

reports/RANK_ONE_SMITH_DICHOTOMY.md proves the ordinary integer
arithmetic theorem for M(k)=M0+k*u*q. Every minor is affine. Generic
rank is exactly max(rankM0,rankM1), since a linear minor vanishing at
both0 and1 vanishes identically. For generic-rank minors a_j*k+b_j,
put D=gcd|a_i*b_j-a_j*b_i|. If D>0, rank is constant and EVERY Smith
divisor divides D; all are periodic moduloD, so the ENTIRE abstract
cokernel is periodic. Equal torsion orders alone would not suffice.

If D0, the nonzero coefficient pairs lie on one primitive integer
line c_j*(a,b). With c=gcd|c_j|, a0 gives constant torsion c and full
cokernel period c. For a>0 the torsion order is c|a*k+b| except at
the single possible INTEGER root, where rank drops by exactly one
and torsion must be recomputed from lower minors. The zero generic-
rank case is a constant free group. Thus infinitely many abstract
cokernel types occur iff the primitive common affine factor is
nonconstant, equivalently a rational generic-rank drop exists.

For partial transvections let U=L(A)_Q,V=L(B)_Q,S=U+V,I=U intersect V.
Exactly TWO cases yield growth: (I)v outside S and v.I!=0, with drop0;
(II)v in S, v.I=0, ell(v)!=0, where ell(a+b)=v.b is well-defined onS,
with drop -1/ell(v). All other cases are periodic ABSTRACT homology.
This says nothing about peripheral inclusions or geometric equivalence.
Rational parameters are not fractional mapping classes; integral
columns remain needed for contents and periods. StanleyTheorem2.4
and Chen--Li--SamTheorem4.6 are primary algebra context, not a novelty
claim. The rank-one proof here supplies an explicit all-integer period.

This extends Section70's fixed-ABC prime-cut sufficient criterion:
any growing affine law gives infinitely many actual ambient orbits
on an integer half-line. Primitive slope a>=3 makes |a*k+b| injective
on ALL signed integer k, since a collision would require a divides2.
No such slope is attributed to the earlier slope-one examples.

Fresh controls:126 pencils,33 growing/93 periodic,2915 signed parameter
occurrences; ALL minors and full Smith-invariant periods checked.
180 independent rational span cases44/43/93 match the coefficient
test. Four published pairs are caseI; the custom cyclic-tail pair is
caseII with ell(v)=-1/3, in its DIFFERENT raw-model basis. No code,
test, certificate, Lean or frozen publication file was changed.

## 73. One actual all-signed three-Matsumoto cut family

reports/MATSUMOTO_ALL_SIGNED_CYCLIC_CUTS.md applies the preceding
criterion using only the ALREADY source-locked raw Matsumoto word F.
Set q=(12345)^2,alpha=1123,Rstar=F^(alpha^-1),Rp,k=F^(4^k 3^p q).
For fixed positive p every triple F Rp,k Rstar is pure-Hurwitz
equivalent in actual B6 to F Rp,0 Rstar, since Rstar contains the
LITERAL factor4. The specified five-chain map to Gamma2² gives two
labelled sections of square-3, not merely a capped equality.

In the RAW-model basis L(Rp,k)=<(-2,0,1,-k),(-p,-1,p,-pk)>.
The known abelian Matsumoto fiber quotient is a separate gate before
using these lattices to compute FULL disk-piece pi1. Unit elimination
gives pi1(F Rp,k)=Z/(3-pk) and pi1(Rp,k Rstar)=Z/(p+4).
In the latter quotient adding F imposes BOTH3a=0 and4a=0, so the
total Yp is simply connected for every p, not just p coprime to3.
Prime summands and total minimality use BKProps9 and6, reread in
the locked primary source. All three summands remain Matsumoto.

At p4 the actual-side multiset is{{Z²,Z8},{Z/|4k-3|,Z²}} for all
signed integers k. Theta=8|4k-3| and the individual-neck torsion
product |4k-3| recover k: equal absolute values at different integers
would require4(k+l)=6. Thus the displayed systems and moving
individual necks are ambient-equivalent iff k=l within this family.
No fibration/section/orientation/gluing preservation is needed for
the obstruction. Positive odd n recovers k=(n+3)/4 for n1mod4 and
(3-n)/4 for n3mod4. No old-family sign equivalence, all-neck census,
novelty or new smooth manifold is claimed. The separate Section74
now proves Y4=Y1 in the specified two-labelled-section lift.

Fresh independent controls check q and alpha^-1 from chain actions,
all699 signed source-lattice parameter cases including large values,
and the residue inverse on2001 signed k. The all-integer proof is
the explicit transvection/unit-elimination argument, not those finite
controls. Source/code/tests/Lean and frozen package remain unchanged;
the geometric proof remains ordinary and requires specialist review.

## 74. A proper complement containing standard middle B4; all Yp coincide

reports/MATSUMOTO_MIDDLE_B4_ABSORBER.md proves actual RAW B6 identities
for Q=F Rstar, Rstar=F^(alpha^-1),alpha=1123. Four actual factors at
zero-based Q positions(1,2,9,10) are A=B1,B=B2,T=4,D=alpha^-1 B2 alpha.
With u=T A T^-1, the literal identities are
2=u B u^-1,3=u^-1 D u,4=T. The standard middle B4=<2,3,4> therefore
lies in the factor-generated group G(Q). All factor permutations
preserve{1,6}; generators1 and5 do not. Hence G(Q) is PROPER in B6.
Its permutation image has order48, not a presentation of the full G(Q).

The uniform algebraic statement is Q K^h ~H Q K for ANY central-
product tuple K and every h in this B4; geometry still needs an actual
positive source lift. It cannot extend to all B6: QF has pi1 Z2,
whereas QF^q is simply connected, q=(12345)^2. In the known abelian
F quotient, Rstar leaves b1=2a1 and2a1=0, and q's first vanishing
column adds3a1=0. Thus these two closed total spaces are not even
diffeomorphic. This is a scoped geometric obstruction, not a complete
description of the absorbable subgroup.

A conventional proof uses a=1²2, a²=(12)^3 central in B3(1,2),
b=1²21^-2, a^-1 2a=b and u=a3a^-1=b3b^-1. Adjacent braid and
commutation relations give uT and u2 braid, then the displayed2/4
identities; D=3^-1u3=u3u^-1 gives the3 identity. Thus the theorem
does not rely on finite-quotient membership or computational reachability.

The central-factor lemma absorbs EVERY h in this actual B4 with Q
as complement. Fixed central block exchanges prove
F (F^q)^h Rstar ~H F (F^q)^3 Rstar for all h in<2,3,4>, q=(12345)^2.
All moves are pure Hurwitz in raw B6, so the specified Gamma2² lift
retains TWO labelled sections of square-3. In particular ALL custom
Yp,k=F F^(4^k3^p q) Rstar coincide with the earlier Y1, not merely
their total-space geography. They are the fixed simply connected
minimal symplectic type(18,6) sectioned fibration previously constructed.
No identification with a published same-geography model is supplied.

For p>=4,k>=3 the ACTUAL unlabelled one-neck side-group multiset is
{{Z²,Z/(p+4)},{Z/(pk-3),Z²}}. Since p+4<pk-3, the smaller finite
order a and larger b recover p=a-4,k=(b+3)/(a-4). Thus the displayed
complete prime systems are arbitrary-ambient equivalent iff both
parameters agree. All have the SAME three Matsumoto prime summands.
The finite box4<=p<=P,3<=k<=K gives(P-3)(K-2) inequivalent systems
in ONE fixed sectioned fibration. This is not all-cuts classification
or a converse for individual necks with colliding products pk.

## 75. Middle-B4 generation witness, compiler and independent verification

search/matsumoto_middle_absorber.json is an ordered5-operation source
generation witness in registry source-middle-absorber/v1. Every row
has exact zero-based position,input,output,checker. Central products,
the three standard-generator words and properness data are checked
in actual B6. It is NOT a saved elementary-Hurwitz certificate.
The producer src/huang_hurwitz/matsumoto_middle_absorber.py also
expands arbitrary signed2/3/4 words and emits each move position for
Q-prefix absorption under explicit central-product hypotheses.

scripts/verify_matsumoto_middle_absorber.py is stdlib-only and imports
neither producer nor project. It reconstructs source words, compares
all six faithful free-group Artin images and rejects unknown,
misordered, source-altered or scope-altered rows. Its permutation
checker abelianizes Artin images independently of the producer's swap
implementation. Optional raw move diagnostics check EVERY local and
whole ordered product and exact endpoint; these are not saved logs.

The exploratory mod4 group enumeration visited24576 matrices and
closed without pruning or hitting cap100000. The positive candidate
was independently checked in RAW B6 and conventionally proved above.
No result depends on treating a finite image as the actual group.
Focused/full Python, deterministic artifact and Lean-build results
are recorded only after terminal success in the investment ledger.
No formal geometry or frozen-package change is claimed.

Fresh terminal checkpoint:2229 Python tests PASS as an exactly checked
disjoint partition84 new+2145 remaining. The focused shard took922.63s;
the remainder1144.78s. All58 selected non-search artifact/build targets
PASS, including Lean3017 jobs. Raw new diagnostics independently replay
4180 and760 elementary moves with EVERY local/full product and endpoint
checked. Their generation witness is not a saved Hurwitz certificate;
the geometry remains an ordinary proof requiring specialist review.

## 76. Colored linking and the strict limit of mod-four recognition

reports/MATSUMOTO_COLORED_LINKING_OBSTRUCTION.md works in the SAME
actual raw B6 source Q=F F^(alpha^-1),alpha=1123. The colored subgroup
C preserves the pair{1,6}. Its integer mixed-linking homomorphism ell
is the winding number of the red-blue resultant, equivalently half
the signed mixed-crossing count. Every nonseparating source factor has
ell=0, and each separating source factor has ell=4. Consequently
ell(G(Q))=4Z and G(Q) lies in the index60 subgroup ker(ell mod4).
Equality with that container, finite index of G(Q), and its complete
integral symplectic image are NOT asserted.

For capped genus2 homology v=b1+b2, chi(A)=<v,Av-v>/2 mod2 is a
well-defined homomorphism on the mod4 symplectic stabilizer of v mod2.
On C it equals ell mod2. It is the sign character of the permutation
of eight lifts of the four blue points in the annular double cover
branched ONLY at the two red points. The relation to the four-root
cover of colored configuration space does not give a section or
boundary-monodromy invariant of a four-manifold.

The actual source's mod4 image is precisely ker chi, order24576.
Necessity follows from the character; sufficiency is a POSITIVE
nine-dimensional congruence-kernel witness plus the known48-element
mod2 image. The entire symplectic mod4-to-mod2 kernel has dimension10.
The report's stdlib-only arithmetic block independently reconstructs
all source words, checks the nine words/masks, their independence,
the mod2 closure and all75 pair/generator cocycle edges. It is not
an elementary-Hurwitz certificate, and no large search is required.

The concrete pure braid sigma1^4 has ell=2 but identity capped mod4
homology. Thus it is outside the ACTUAL factor group although inside
the full inverse image of its computed finite image. This positively
disproves mod4 saturation, without deciding the full Hurwitz stabilizer
or geometric absorption outside the standard middle B4.

This is a report-only addition. The preceding2229-test/58-target/
Lean3017 checkpoint is inherited for UNCHANGED source, not a fresh
run or an enlargement of the test count. The embedded arithmetic,
source-convention and domain-rejection controls are checked separately.

The capping map here is B6 -> Gamma2² -> Gamma2, standard five-chain
followed by capping BOTH boundaries. Put D=1234554321 (closed
hyperelliptic involution) and kappa=1 D1^-1 D^-1. The actual closed
image of kappa is identity; raw kappa is nontrivial and noncentral,
and ell(kappa)=-2. Since every closed-kernel element has chi=0,
ell(C intersect ker(capping))=2Z exactly. Hence only parity of this
integer character descends to the closed image: ell mod4 does NOT.
In the injective two-boundary lift, noncentral kappa is not merely
a boundary multitwist. This does not prove sectioned-fibration
inequivalence, identify section classes, or transfer the raw index60
bound to the capped group. Faithful raw and closed checks are separate
from the homology-only arithmetic block.

Stopping boundary: ell alone cannot distinguish nonempty products of
C-conjugated Matsumoto blocks; conjugation in C preserves each source
factor's value, so every such factor group again has ell image4Z.
Do not turn this subgroup-membership obstruction into a classifier of
the colored gluing family. Further quotient work requires a concrete
varying geometric target, not merely a finer finite image.

## 77. Arbitrary middle-gluing side groups and all-odd noncyclic realizations

reports/MATSUMOTO_NONCYCLIC_CUT_SIDE_GROUPS.md uses the SAME source
F,Rstar,q and standard middleB4 as74. For any h in that B4, R(h)=F^(hq)
and F R(h)Rstar describes the SAME sectioned Y by actual pure Hurwitz.
Use the RAW basis, L=<(1,0,1,0),(0,1,0,1)>,
U=qL=<(-2,0,1,0),(0,-1,0,0)>,
Lstar=<(0,1,2,0),(0,-1,-2,1)>.
The quotient maps are PF(x)=(x1-x3,x2-x4) and
Pstar(x)=(x1,x3-2x2). The two actual two-block groups are cokernels
A=PF rho(h)U and B=Pstar rho(h)U. FULL pi1 uses the independent
known abelian Matsumoto fiber quotient, not homology alone.

Every middle h fixes v=(0,1,0,1) integrally. Modulo EVERY prime,
v lies in L but not U; equality hU=L is impossible. Thus the entry
gcd of A is1 and the first two-block group is ALWAYS cyclic (possibly
infinite). Mod2 v also lies in Lstar, so B is not zero mod2; its
entry gcd, hence first Smith divisor, is ALWAYS odd. These are
all-h proofs, not outcomes of a word-ball search.
For h in the WHOLE actual factor group G(F Rstar), the preserved-pair
image still fixes v modulo2. Thus both first Smith divisors are odd
throughout that larger absorbed family. Only the middleB4 assertion
uses integral fixed-v to force the stronger left-side cyclicity.

For odd n>=3,t>=1 put epsilon=+1 if n=3mod4 and -1 otherwise,
N=epsilon*n and h=3^(nt-2)4^((N-1)/2)2^(-(N+1)/4)3^-4.
The two actual groups are Z/(3n+2epsilon) and
Z/n + Z/(n(nt-2)). Direct source-column/transvection multiplication
and entry-gcd/determinant proofs give these formulas for ALL parameters.
Every positive odd first divisor occurs, including1 in old examples.
No complete range classification of BOTH Smith factors is asserted.

Transport native F|R(h)|Rstar to ONE fixed Y, one chosen transport per
pair. The unique finite noncyclic actual side group recovers n=d1,
t=(d2/d1+2)/d1. Consequently BOTH the displayed complete prime
systems and their displayed individual noncyclic-side necks are
arbitrary-ambient equivalent iff(n,t) agrees. No fibration, section,
orientation or neck-side preservation is imposed on the obstructed
ambient map. No claim covers all necks or different chosen transports.
These necks are disjoint in orbit type from the old cyclic-side family.

The individual-side order alone fails: (n,t)=(3,59) gives Z3+Z525,
(5,13) gives Z5+Z315, both order1575. Full Smith type distinguishes.
Their COMPLETE systems also have different other cyclic side orders,
11 and13; the collision is specifically in the individual-neck detector.

Independent stdlib arithmetic reconstructs q,alpha^-1 and all sources,
checks full4x4/two-block and4x6/triple Smith divisors and total triviality
in262 parameter controls, separately from the all-parameter proofs.
All1555 signed middle words of length<=4 also pass entry-gcd controls,
with no identifications, pruning or cap; this covers ONLY that finite
word list and is not an exhaustive group or geometry classification.
Production Python/tests/Lean/certificates remain unchanged; the prior
2229test/58non-search-target/Lean3017 checkpoint is inherited, not rerun.
Baykur--Korkmaz Remark18 already realizes rank-two abelian groups by
varying gluing; novelty of such abstract groups is NOT claimed. Here
the statement concerns actual embedded cuts in ONE sectioned fibration.

## 78. Coherent noncyclic cuts with a fixed outer neck

reports/MATSUMOTO_COMMON_OUTER_NECK_NONCYCLIC.md proves a MODIFIED
family, not an automatic common-neck upgrade of every77 embedding.
Let g=B0, v=b1+b2 and theta_n=h_(n,1) from77, R_n=F^(theta_n q).
Use E_n=E(F R_n), with the INNER disk containing F and the OUTER
annular piece containing R_n. A separate fixed Rstar cap lies outside
E_n. The selected moving inner neck must not instead surround R_n:
that would give different actual complementary groups.

Because g is an ACTUAL factor of F, F R_n^(g^s) ~H F R_n for all
signed s by pure central-factor transport:14 moves conjugate F by g,
30 moves conjugate the whole16-factor tuple by g^-1, stripping one
power. For negative powers use reversed signs. This is an explicit
algorithm, not a saved state-by-state certificate.

The two-labelled-section based disk maps can be normalized to identity
on the CLOSED-FIBER horizontal outer collar. Baykur--Hayano Lemma3.6
applies to BOTH marked points, giving pi1(Diff_0(Sigma2,p+,p-))=0;
the inverse boundary gauge isotopy extends across a regular collar.
Literal powers of both boundary twists agree. No pointwise section-
tube or proper-disk extension is asserted.

Global fiber relabeling by g followed by inner-F normalization gives
C1:E_n -> E_n(1), boundary g, preserving the selected native neck.
Compose with a based H1:E_n(1)->E_n to obtain ONE sectioned fibration
automorphism D_n, boundary g x id. Its powers define N_n(s).
D_n^s C_s^-1 identifies the native pair for F R_n^(g^s) with
(E_n,N_n(s)), boundary identity, and extends by identity over the cap.
Thus for EACH n there is one fixed outer neck O_n and fixed cap.
Across n all examples are in the same Y via the prior middle-B4
theorem, but the embedded cap/outer neck are not asserted common
for different n. Both labelled sections have square-3 after capping.

Put epsilon=+1 if n3mod4, -1 otherwise, M=3n+2epsilon,
beta=2+2epsilon-epsilon*n. The disk group is Z/M. The actual other
side of N_n(s) has relation matrix
B_n(s)=((-n,n*beta),(n*(1+epsilon)-2s,n*(epsilon*(n-4)-2))).
Its first Smith divisor is d=gcd(n,s), determinant
n[n(n-2)+2beta*s], never zero because the bracket is odd.
Therefore its FULL group is Z/d + Z/(n|n(n-2)+2beta*s|/d), after
the separate abelian Matsumoto quotient gate. The inner side is Z².

Before capping the abstract pieces are fixed by D_n^s, with groups
Z² and Z³, and all necks lie in one boundary-moving orbit. Their
annular-side outer-boundary kernels K_n(s)=T_v^s U_n are distinct
for EVERY signed s: v has infinite order modulo U_n, and the first
column pairs1 with v. Its unique vector x with a1=-n and v.x=1
recovers s=x_b1+2l, l=(epsilon*n+1)/4. Thus the displayed relative
orbits are distinct under arbitrary boundary-H1-trivial ambient maps.
No nonzero boundary power extends over Rstar: Pstar T_v^s(0,1,2,0)
=(0,4s). That one nonextension alone is not a closed inequivalence
proof; the varying actual side groups provide the stated closed result.

For n=7, M23 and beta=-3, the moving finite side order is
7|35-6s|, injective for ALL signed integers. Hence both displayed
individual necks and complete prime systems are arbitrary-ambient
equivalent iff s agrees, with no orientation/fibration/section/side
preservation required. The same signed statement holds for all
n>=7 with n3mod4, by the odd divisibility of n-4 into8 obstruction.
For every odd n>=3, the ray s=sgn(beta)*n*j,j>=0 has actual group
Z/n + Z/(n(n-2+2|beta|j)); its Smith factors recover n,j. No INDIVIDUAL-
neck converse is claimed at other signed collisions, and no all-necks
classification or coherent whole-B4 action is asserted.
The subsequent signed-index theorem79 resolves COMPLETE systems at
those collisions, not individual inner necks after forgetting the outer.

The ORIGINAL77 family has normalized boundary map
q_(n,t)(x)=x1-x3+(1-2nt)(x2-x4) modM. Its kernels agree iff t=t'modM.
For other residues this obstructs a based boundary-identity disk map,
despite constant abstract pi1 and the known F^3~F four-move symmetry.
It does NOT disprove every possible common-neck realization of that
original family. The new construction deliberately uses the factor B0.

Both report reproducibility blocks pass:1066 signed pencil controls,
286 rays,650 source boundary-character checks/3250 period comparisons,
501 signed n7 cases, exact extraction and cap obstruction; four
independent raw diagnostics(n3/n7,g/g^-1),44 moves each, with EVERY
local/full product and endpoint. These are finite controls and ordinary
geometry, not formal Lean theorems or saved certificates. Production
code is unchanged;2229test/58non-search-target/Lean3017 checkpoint
is inherited rather than rerun or enlarged by these report controls.

## 79. Signed peripheral symplectic index beyond identical side groups

reports/MATSUMOTO_SIGNED_PERIPHERAL_INDEX.md proves an intrinsic
ordinary topological invariant of the complete systems from78. For
T=Sigma2 x S1 the image Z_T of the characteristic center of pi1(T)
is a primitive rank1 subgroup of H1(T). The quotient V=H1(T)/Z_T
is the abelianization of a surface group. Its cup pairing determines
a unimodular alternating form omega up to sign. Every boundary
diffeomorphism acts on V symplectically or anti-symplectically, even
if it shears fiber classes by the central circle. No chosen fiber
sublattice of H1(T) is assumed characteristic.

For two nondegenerate rank2 planes A,B spanning V rationally, orient
each by omega and V by omega². Define delta(A,B) as the determinant
of their concatenated POSITIVELY oriented integral bases. This signed
index is independent of omega's sign, all bases, the ordering of the
planes, and EVERY boundary diffeomorphism. Anti-symplectic maps
reverse both plane orientations and preserve the rank4 orientation,
so their signs cancel. Its absolute value is [V:A+B]; retaining the
sign is essential. With areas a,b and cross-pairing matrix C, direct
alternating-form expansion gives delta=a*b-det(C).

At the actual fixed outer neck O_n, the projected inclusion kernels
of the Rstar cap and annular P_n(s) are A=Lstar and B=T_v^s U_n.
They have areas2,2. These are ACTUAL peripheral kernels, not plane
labels imposed through a chosen connecting arc or independent block
conjugation. The source quotient lifts followed by the Lstar basis
have determinant-1. Consequently
delta_n(s)=-n[n(n-2)+2beta_n*s], beta_n=2+2epsilon-epsilon*n.
It is nonzero with nonzero affine slope for EVERY odd n>=3.

For fixed n, an arbitrary ambient map of complete systems MUST retain
O_n: its finite side order M_n=3n+2epsilon is coprime to n, whereas
the other neck's finite side order is divisible by n. At O_n it must
also retain the cap side (Z² versus finite Z/M_n). Thus it acts on
exactly these two peripheral planes. Equality of signed index forces
s=s'. This proves arbitrary-ambient equivalence of the DISPLAYED
complete systems iff s agrees for ALL signed s and EVERY fixed odd n.
It does not assume fibration, section, orientation or side preservation.

The n3 pair s0,s-3 has IDENTICAL whole actual-side group multisets:
Z²/Z11 and Z²/(Z3+Z3), but signed indices-9,+9. The n5 pair s1,s-4
similarly has Z²/Z13 and Z²/Z125, but indices-125,+125. This is
more than an order or abstract complement-group obstruction.

The individual inner-neck collisions remain OPEN when the outer
neck is forgotten; it need not be retained by a map of one neck.
No across-all-n signed unlabelled classifier or all-cut theorem is
asserted. The earlier n7 individual classification is unchanged.

Independent stdlib controls reconstruct all source columns and check
1586 signed source/determinant/Pfaffian/recovery cases, both whole-group
collisions,64 arbitrary plane-basis changes and888 symplectic/anti-
symplectic covariance controls. The all-diffeomorphism theorem is the
ordinary characteristic-center/cup-product proof, NOT these samples.
No production Python/tests/Lean/certificates changed. The existing
2229test/58selected-target/Lean3017 checkpoint is inherited, not rerun
or enlarged by these report controls. No formal geometry or novelty claim.

## 80. Full individual-neck group-diagram blindness at the n3 reflection

reports/MATSUMOTO_INDIVIDUAL_NECK_PERIPHERAL_BLINDNESS.md gives an
ordinary exact stopping theorem, NOT equivalence of individual necks.
For n3, s'=-3-s and q=2s+3, the actual outer two-block complement has
surface relation lattice W_s=U_s+Lstar. Its quotient matrix is
B_s=((-3,3),(6-2s,-9))=C_q P,
C_q=((-3,0),(9,q)), P=((1,-1),(-1,0)) unimodular.
C_-q=C_q diag(1,-1), so W_s=W_s' EXACTLY, not only equal Smith type.
The explicit lift is U_s'=U_s V+Lstar X, with
V=((-1,0),(-2,1)), X=((2,0),(3,0)); the four-column basis change
has determinant-1. It keeps the total lattice and reverses its
signed symplectic two-plane decomposition index, explaining79.

Both single-neck side groups are ABELIAN by the independent Matsumoto
quotient gate. The inner map from Pi=pi1(Sigma2)x<eta> sends
(a1,b1,a2,b2,eta) to(A,B,-A,-B,0) in Z². The outer group is
G_q=<x,y abelian |3x=9y,qy=0>, and its inclusion sends those
generators to(x,-2y,y,0,0). The section kills eta on BOTH sides.
Replacing q by-q leaves the actual presentations and generator maps
unchanged. Thus the full group-and-inclusion diagrams agree under
the identity native boundary marking for EVERY reflected pair.
The boundary's intrinsic surface cup data agrees as well. No invariant
constructed solely from that diagram, including higher nilpotent/
solvable/finite quotients, can distinguish these pairs. Vanishing-cycle
lists, 4D cellular/intersection data and smooth types are NOT covered
by that blindness statement.

The actual two-block disk pieces have a standard LF two-complex handle
model with cell counts(1,4,17), Euler14. Their finite universal cover
has group G_q of order3|q|. Averaging rational representations and
the cellular Euler identity yield H2(cover;Q)=Q[G]^13 + I_Q(G)
as actual rational G-modules; equivariant Hurewicz gives the same
rational pi2-module statement. For G=C3xC3 the cover b2 is125,
ordinary rational b2 is13 and each nontrivial complex character has
twisted b2=14,b0=b1=0. These are ordinary handle/Euler/averaging
proofs, not conclusions from an integer dimension check. Integral
pi2-modules, equivariant pairings, chain torsion and relative
fundamental classes are not identified by this argument.

Reading boundary: Park Theorem3 addresses type(26,2); Proposition34
conditionally restricts the summand total-space types of his type
(12,4) Z4, not a relative orbit of an embedded cap. Baykur Theorem3
excludes genus2 and concerns summand types for a given count, not
boundary-relative cap recognition. Neither cited result supplies that
missing hypothesis; no absence-of-other-literature claim is made.

To transfer79 to individual necks one possible sufficient input would
be a boundary-fixed cap-orbit correction inside the actual two-block
complement. No such correction/uniqueness theorem is proved. Equality
of full diagrams is NOT a diffeomorphism of complements or an ambient
map of the individual necks. All prior individual-neck collisions stay
OPEN; complete-system79 remains unchanged.

Independent stdlib source controls PASS501 reflected full-lattice
identities, explicit unimodular lifts and whole-group types, boundary
generator tables, and dimension arithmetic. The all-s/full-group and
rational-module statements are proved separately above. No production
Python/tests/Lean/certificates changed; prior2229test/58target/Lean3017
checkpoint is inherited, not rerun or enlarged by these report controls.

## 81. Integral-cover and equivariant intersection detector boundaries

reports/MATSUMOTO_INTERSECTION_DETECTOR_BOUNDARY.md gives ordinary
proofs for actual two-Matsumoto disk pieces Z with finite pi1, not a
geometric equivalence theorem. Closing by a regular fiber cap gives
M with Euler12, signature-8, a primitive square-zero fiber F and a
section S of square-2 with FS=1. Their span is unimodular hyperbolic.
The orthogonal rank8 quotient K is negative definite and odd: a
separating singular-fiber component C has square-1, and C-(CS)F
lies in K with the same square. Griess Theorem3.4 gives K=-I8.
The Thom sequence identifies the image of H2(Z) in H2(M) with F-perp;
modulo the disk radical the integral form is K. The 2-complex model
gives b2(Z)=13 and a primitive rank5 radical. Thus the UNMARKED
integral disk form is -I8+0_5, not merely a rational form.

In the odd-order families, every connected degree-ell finite cover
extends over a product regular cap. Closed-cover multiplicativity
gives Euler12ell and signature-8ell; the lifted section is primitive.
The nondegenerate quotient is odd (a lifted separating component has
negative ODD square) and unimodular. For ell>1 its ordinary integral
form is I_(2ell-2,10ell-2)+0_(2ell+3), by odd indefinite unimodular
classification. At ell1 use the rank8 definite theorem, not an
indefinite classification. These forms FORGET deck and boundary data.

For any finite G=pi1(Z), let R=R[G], I=its augmentation module.
The universal-cover REAL G-form has positive module2I, negative
module8R+2I and radical2R+R^3. Its entire real equivariant isometry
class is forced. The radical is H2 of the connected product boundary
cover, and the free closed cover has signature character-8regular
by Atiyah-Singer III Theorem6.12. Removing a hyperbolic TRIVIAL
G-plane (fiber and averaged section) gives the disk quotient. No
signature-multiplicativity claim is made directly for a manifold
with boundary; the closed cap is indispensable to this argument.

For ONLY the smallest n3 pair s0,s-3, G=C3xC3 with the SAME native
boundary quotient map from80, the RATIONAL G-forms agree as well.
Q[G]=Q+Q(zeta3)^4. The invariant quotient is transfer of -I8 scaled
by9, rationally -I8. Each Eisenstein part has Hermitian dimension12,
signature(2,10). At every inert p!=3 the self-adjoint idempotents
(denominators9) split the actual unimodular integral G-lattice;
the unramified trace pairing is perfect, including at p2. Thus its
Hermitian determinant is a local norm. Split places are automatic
and the real place has positive determinant. The existence product
condition forces the ONLY remaining place p3 to have norm determinant.
Landherr uniqueness (Gross Section3/Theorem3.1) identifies every part
with diag(1,1,-1x10). This is an ordinary arithmetic proof, not a
computed rational matrix or a theorem for all reflected parameter pairs.

Moreover at every p!=3 their full integral paired H2 lattices over
Z_p[G] are isometric: unramified self-dual Hermitian lattices form one
orbit (Gross Theorem7.1, valid at residue characteristic2); split
character lattices are perfect dual pairs; transfer/3 identifies the
invariant lattice. The radical is the same actual boundary-cover
module, and averaging a Z_p splitting is allowed because9 is a unit.
No averaging at p3, integral G-isometry, full integral pi2 comparison,
cap recognition or ambient individual-neck equivalence is inferred.

Independent report controls reconstruct actual source cycle columns
and use verified unimodular Smith decompositions to get SATURATED
integer kernels.125 cases n3,5,7,9,11 and s=-12..12 pass exact
inertia(0,8,4), eight unit Smith factors/four zeroes, odd parity, and
the predicted actual H1 factors. The fiber adds the fifth radical.
These finite controls do not prove the ordinary all-parameter results
or Landherr argument. No production Python/tests/Lean/certificates
or frozen publication changed; the earlier full checkpoint is inherited.

## 82. Actual cover Fox models and all-power unpaired three-adic blindness

reports/MATSUMOTO_THREE_ADIC_UNPAIRED_MODULE.md proves an ordinary
local-algebra theorem, not an actual paired or geometric equivalence.
Let B=Z3 (3-ADIC integers) or Z/3^a, a>=1, A=B[C3xC3]. For ANY
finite connected two-complex T with pi1=C3xC3 and Euler chi,
H2(cover;B)=Omega_A^3(B)+A^(chi-2) as ACTUAL unpaired modules.
In the present chi14 case this is Omega3(B)+A^12, and Hurewicz
gives the same unpaired pi2 tensor statement. No global Z[G]
cancellation, paired isometry or boundary-radical identification follows.

Proof: A is local with maximal ideal(3,X-1,Y-1). The tensor cyclic
periodic resolution of B has first free ranks1,2,3,4,... and is
minimal. Put u=X-1,v=Y-1,NX=1+X+X²,NY=1+Y+Y². Its d1=(u v),
d2=((NX,-v,0),(0,u,NY)), and d3 columns(u,0,0),(v,NX,0),
(0,-NY,u),(0,0,v). Exactness follows from the split coefficient-
module cyclic resolutions and their tensor product, valid over Z3
and finite3^a, NOT a numerical extrapolation from modulo3.
For a finite module over a local ring, every surjection A^r->M
splits by elementary source changes into a minimal cover and zero
columns; Nakayama and lifting show minimal covers unique. Collapse
a maximal tree of T, giving C1=A^l,C2=A^r. The first kernel is
Omega2(B)+A^(l-2), with minimal cover rankl+1 and kernelOmega3(B).
The second kernel is therefore Omega3(B)+A^(r-l-1), proving the
formula since chi=1-l+r. No merely stable cancellation is assumed.

reports/diagnostics/matsumoto_mod3_cover.py independently reconstructs
the six-meridian orbifold cover and actual source vanishing words.
The determinant-one free-cover-to-RAW bridge is
((0,-1,-1,0),(1,1,0,0),(0,0,0,-1),(1,1,1,1)); it intertwines
all five chain generators. The surface two-cell is
(1,-2,3,-4,-1,2,-3,4). Source curves are (1),
(1,-2,1,-4,3,-2,1),(1,-2,3,-2,1,-4),(1,-2,3,-1,2,-3).
These are FREE-generator words, distinct from braid notation.
The separate full single-Matsumoto quotient is abelian Z².
For s0/s-3 the extra relation matrices in the actual cap quotient
are ((3,0,-3,0),(-9,-3,6,0)) and ((3,0,-3,0),(-9,3,12,0)).
Their full relation lattices are3Z²; thus the cover group really
is C3xC3, not an arbitrary chosen quotient or inferred from H1 alone.

The actual cover boundaries have sizes9x36 and36x153. Integer
d1*d2=0, closed attaching words, augmentation, inverse/Artin
identities, preservation of the surface relator and deck covariance
all pass. Corrupted chains and nonclosing relations are rejected.
Mod3 ranks are8,28, H1=0,H2dim125. Actual kernels and the explicit
resolution model share Loewy image dimensions125,109,79,38,12,0,
fixed dimension15, and cyclic Jordan counts(0,1,41) on all four
order3 lines. Those finite controls alone are NOT the all-power theorem.

reports/diagnostics/matsumoto_mod3_pairing.py was initially a SEPARATE
FORMAL paired-model diagnostic, status assumption; Section83 supersedes
that geometric status, not the non-isometry scope. A common alpha
relabeling puts the fixed cap block in the F frame. It inputs the
existing surface homotopy-pairing generator matrix and ordered
thimble recipe. For a*eta*bar(b), the ordinary Gram block must be
the TRANSPOSE of regular left multiplication by eta, because the
identity coefficient uses eta_(h-g). The wrong convention was
rejected: nonsymmetric rank111 instead of symmetric rank104.
With the correct convention, weak Fox skewness, killed surface
pairings, G covariance, rank104 and radical21 all pass. Actual
geometric identification of the entire equivariant handle form,
including the surface handle/framing, was NOT discharged by these gates
alone; the independent surface computation and ordinary proof in83 do so.

The formal paired-model radical and nondegenerate quotient have
Loewy dimensions(21,16,12,6,2,0) and(104,90,64,30,8,0), fixed
dimensions5 and14. Ranks on J^iH2 are104,76,24,0,0,0; radical
intersections21,19,15,8,4,0. All match for both parameters. This is
only a finite profile collision, not a paired-module or decorated-
module classification, nor an exhaustion of possible mod3 invariants.
Both standalone diagnostics emit deterministic JSON; NumPy2.4.6 is
already pinned. Production modules, tests, dependencies, Lean,
Hurwitz certificates and the frozen publication remain unchanged.

## 83. Actual covered-fiber pairings and the three-curve partial twist

reports/MATSUMOTO_COVERED_FIBER_PAIRING_AUDIT.md identifies the actual
integral G-forms of the two pieces Z0,Z-3 individually, for G=C3xC3.
This is an ordinary source-dependent handle proof (exact_external),
with independent exact controls and specialist review outstanding;
NOT a Lean geometric theorem or an isometry between the two forms.

The actual common9-sheeted reference fiber has genus10, with cell
counts(9,36,9). Saturated integral cohomology is obtained by verified
unimodular Smith changes. Ordered barycentric cup product and an
antisymmetrized polygon formula agree on cocycles; their ambient
twice-matrices differ by the face-boundary outer product. The closing
face has orientation OPPOSITE the remaining boundary word R; the
ONE base calibration matches the already declared RAW intersection
form before either parameter is examined. The resulting cup form is
integral alternating unimodular. Evaluation and duality give every
lifted vanishing-cycle intersection, independently of the registered
Fox-pairing table. ALL144² entries agree over the integers for EACH
piece, maximum discrepancy0. Deck covariance and integral cohomology
basis-change controls pass.

With actual cellular D2:Z153->Z36, define Q with diagonal-1 on the
144 thimbles, their intersection numbers strictly above the diagonal,
and zero face rows/columns. Then (kerD2,Q restricted) is the ACTUAL
integral H2 G-form. The relative pair sequence maps H2 onto the
null-homologous thimble combinations with kernel the fiber line.
That line comes from the boundary and is radical. Thus changing the
surface-chain filling does not change intersections. The ordinary
ordered-thimble rule on the actual genus10 fiber and relative-1
framing prove the assertion. Zero face rows are a valid BILINEAR
EXTENSION off the cycle module, NOT a claim that individual open
surface handle cores are geometrically disjoint from all thimbles.
Together with actual deck permutations the ordinary invariant form
recovers the group-ring pairing lambda(x,y)=sum_h (x dot h*y)h.

Each base separating curve has9 disjoint NONSEPARATING lifts spanning
rank8. Both torus-side groups surject ontoG; each side lifts to one
genus1 surface with9 boundary circles. The two-vertex nine-edge dual
graph gives exactly8 independent neck classes. Base homological
invisibility of separating twists is not being imposed upstairs.

In the common alpha frame the difference is t_gamma^-3, with gamma
image(1,0) of order3. Its annulus lifts to3 degree3 annuli; the
canonical supported lift is one negative twist in each. Their classes
span a primitive isotropic rank3 lattice L. With fiber intersectionJ,
T=I-LL^tJ is symplectic, (T-I)^2=0 and rank(T-I)=3, also mod3.
It carries all72 first-block classes for0 to those for-3, while the
72 second-block classes remain fixed. The ordered chain extensions
differ by rank3 (full skew intersection difference rank6). The actual
cycle kernels differ; no paired-isometry conclusion follows.

An optional full125-dimensional integer Gram Smith calculation was
stopped after coefficient/memory growth; no completed reduction is
claimed. The independent surface proof does not require it. Production
source/tests/dependencies/Lean and the frozen publication remain
unchanged. A fresh full-suite or geometric formalization is NOT claimed.

Section6 of the covered-fiber report now gives an explicit integral
radical embedding. Write A for the20x144 lifted cycle-class matrix,
J for the genus10 fiber form and Q for the thimble block. A has an
exhibited unit20x20 minor (det-1 at0,+1 at-3), with checked integral
right inverse. V=-Q^-1 A^tJ has rank20, QV=-A^tJ, V^tQ=JA, AV=0.
It satisfies the stronger cellular identity D2_thimble*V=0. Hence
the positive fiber(0,-ones9), together with(V,zero9), generates the
ENTIRE primitive rank21 radical, equivariantly for actual deck maps.
Proof: on kerA symmetry follows from Q-Q^t=A^tJA; its radical is
Q^-1 imA^t. Surjectivity ofA and unimodularity ofJ,Q make this
precisely imV, primitive. Pull back through the fiber-line exact
sequence to get the full radical. Expanding detQ in a basis of imV,
a complement in kerA, and an integral section ofA also proves that
the nondegenerate rank104 quotient is unimodular, without computing
a full125-dimensional Gram Smith form. Each72-cycle block separately
has identity monodromy and variation rank18. In the partial-twist
frame V_-3_first=V_0_first*T^-1, V_second unchanged, rank(V_-3-V_0)=3.
Boundary sweeping identifies V with the boundary-torus map MODULO
the fiber line (common sweep-orientation sign). The chosen zero-face
splitting alone was NOT an audited identification of the FULL native
boundary marking; Section84 supplies the missing proper-section
normalization rather than inferring it from those linear identities.

reports/diagnostics/matsumoto_mod3_quadratic_flags.py adds a FINITE
stronger detector: dimensions, ranks and determinant square classes
of restricted forms in70 labelled canonical-subspace tests per piece
(repeated spaces count by label;30 distinct spaces are counted exactly).
These are the6 augmentation powers, and for each of4 cyclic lines
and powers1,2, the kernel, image and6 intersections of that kernel
with the augmentation powers. ALL70 profiles collide at0,-3; each
cyclic-line kernel-square restriction has rank34 and nonsquare
determinant2, so this is not a constant determinant test. The exact
quadratic routine passes1296 exhaustive controls (27 symmetric2x2
forms times48 GL2 elements), plus malformed-input rejection. This
does NOT exhaust all submodules, flags, mod3 invariants or possible
paired isometries, and supplies no ambient map or inequivalence.

## 84. Full native-boundary mod-three paired isometry for the smallest pair

reports/MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md proves that the
actual G=C3xC3 cover modules M_s=H2(cover Z_s;F3), s0,-3, have an
explicit paired G-module isometry L retaining the SAME native
boundary inclusion. In the fixed125-dimensional cellular-kernel
coordinates, L*rho0(h)=rho-3(h)*L, L*Bdry0=Bdry-3 and
L^t*Gram-3*L=Gram0. All21 boundary columns and both deck generators
are checked, together with a saved two-sided inverse. Status
exact_external: exact finite-field witness and independent replay,
with ordinary source-dependent input/geometry proofs and specialist
review outstanding. No Lean geometric theorem is claimed.

The boundary normalization retains an ACTUAL source section. The
remaining cap disk R contains its point, and the9 face disks lift
this cap. All thimble attaching homotopies can be chosen outside
those centers. Intersection with each proper lifted section is
minus its cap-face coefficient; the positive fiber(0,-ones9)
evaluates1. Native boundary tori avoid the section boundary loops,
so evaluate0. Their already proved thimble sweep V_s differs from
(V_s,zero9) only by a fiber; evaluation forces that difference0.
This fixes the FULL native boundary inclusion, not only modulo fiber.
It uses genuine absolute/relative intersection, not an intersection
form on two noncycle cores. Exact free-group source controls give
F=Inn(R), not Inn(R^-1), and two-block actionInn(R²); all gluing
conjugators preserveR, retaining the section framing before capping.

Over A=F3[G], the norm-twisted symmetric form Gram*N_G has rank8,
determinant square class1 in both pieces. Eight chosen generators
and their translates span an explicitly nondegenerate free A^8
block. Orthogonal projection splits it off. The COMMON marked
boundary radical decomposes as A²+F3³. A coinduced retraction
p_i(x)=sum_h phi_i(h^-1 x)h splits its free radical A², killing
the chosen3 trivial boundary vectors, WITHOUT averaging by1/9.
The actual full change of basis gives dimensions72+18+35; the
35-dimensional core has radical3 and form rank32. Entire Gram,
deck actions and native boundary decomposition are checked.

The two free rank8 Hermitian forms are explicitly isometric:
match their8-dimensional residue forms, then correct in the nilpotent
augmentation ideal J, J^5=0. In this case ONE congruence correction
suffices; the full72-dimensional paired map is independently checked
by direct multiplication in the construction.

For the core, A^6 covers dimension35 with an F3-relation kernel of
dimension19 (NOT19 independent A-relations). Thus the linear maps
use210 scalar variables. Boundary-fixed exact linear solves give
S:core0->core-3 and C in Aut_G(core0), fixing its3 boundary vectors,
with Gram0*C=S^t*Gram-3*S and C=I+N, ranks(N,N²,N4)=(17,10,0).
Symmetry implies C^t*Gram0=Gram0*C. Characteristic3 gives C9=I,
so S*C4 is a paired isometry preserving the boundary vectors.
Combine it with the matched free block and identity free radical
to get the full L. No converse projective cancellation is claimed.

The saved paired WITNESS (not a Hurwitz replay log) is
reports/diagnostics/matsumoto_mod3_native_boundary_paired_witness.json,
matrix SHA256 b485f2dc8bba749d7e43b7452c3eb7cf2f47c9ec8ef00e0a7fa53e5d7656b131.
The independent replayer imports no extension/projective solver;
it rebuilds native sweeps by ordered transvections, not triangular
back substitution, and uses the separately audited registered form.
Shared source-word/surface primitives are disclosed, not claimed
to be independent implementations of everything. Negative controls
reject bad encoding, bad inverse, an equivariant invertible map
with wrong native boundary, and a nonpaired boundary-linear map.

Therefore EVERY invariant depending solely on this paired F3[G]
homology diagram is blind, not merely the previously listed70 flags.
Section85 subsequently supplies a coefficient9 isometry after changing
the selected reduction. Nothing here gives a3-adic/integral isometry,
chain/Postnikov equivalence, a relative cap recognition theorem or an ambient map of
individual necks. The complete-system signed theorem is unchanged.
Production modules/tests/dependencies/Lean, saved Hurwitz certificates
and frozen publication are unchanged; no fresh full build is claimed.

## 85. Mod-nine paired boundary equivalence and a removable pointwise obstruction

reports/MATSUMOTO_MOD9_EXTENSION_COMPATIBILITY.md proves an explicit
paired native-boundary isometry over A=(Z/9)[C3xC3] for Z0,Z-3.
The actual cellular source, nine deck transformations and ALL21
native boundary columns are retained. Full125-dimensional matrix
and two-sided inverse are saved and independently replayed. Status
exact_external: finite exact algebra with ordinary source-dependent
geometric/section input and specialist review outstanding, not Lean
geometry or any3-adic/integral/ambient equivalence.

The OLD specific b485... mod3 matrix provably has no paired9 lift:
a dual on5432 linearized equations has269 nonzero coefficients,
weighted coefficient gradient0 and weighted RHS1 overF3. This is
an independent finite dual proof, not a failed search. A linear9
native-boundary lift exists but fails pairing. The dual replayer
imports no lifting solver and uses direct unit Gaussian inverses
and a weighted polynomial gradient, not the producer's Hensel
inverse and row-reduction trace. Semantic negative controls pass.

The actual D2:Z153->Z36 has28 unit Smith factors since its image
is kerD1 and the universal cover is simply connected. Unit-minor
kernel lifting gives125 coordinates modulo9 reducing to the old
mod3 basis. Ordered chain form, native section-normalized boundary
and deck operators are lifted together; every displayed equation
is checked. Merely matching an unpaired higher-precision module
would be redundant by82 and is not the result being used.

The nonsingular rank104 quotient forms ARE equivariantly isometric9.
For the induced module liftT, C=H0^-1*T^t*H1*T reduces toI mod3,
is self-adjoint and equivariant, and C³=I mod9; T*C is the quotient
isometry. Compatibility with the radical extension is a separate
condition. For the common native radicalR and quotientK_s, let
e_s=[0->R->M_s->K_s->0] in Ext1_A(K_s,R). The STANDARD exact
criterion is: a native-boundary paired map exists IFF some quotient
isometry phi satisfies phi^* e_-3=e_0. A map gives the extension
diagram; conversely equality gives a middle-module isomorphism,
automatically paired because its form is pulled back fromK.
This class is not identified with a Postnikov k-invariant.

Constructive repair: coinduction splits the free native radical A²,
leaving a107-dimensional module and3 trivial radical vectors. For a
fixed quotient map, extension amounts to3 systems with common208x104
coefficient matrix overZ/9. Unit rank90 and Schur three-rank4 are
measured; a speculative three-rank6 was rejected, not assumed.
Allow ALL first-order unitary quotient adjustments I+3H, whereH
is an equivariant skew-adjoint F3 endomorphism of the104-dimensional
quotient. Fourteen generator images and its22-dimensional FIELD
relation kernel encodeH. Unit elimination leaves42 more extension
coordinates:1498 unknowns,4406 field equations, coefficient rank868.
A particular solution (tangentH rank28) gives the repaired map.
This is a complete feasibility test for that fixed quotient MOD3
reduction, not a classification of all mod9 isometries or all orbits.

The new mod9 matrix has SHA256
53a3d78808b96e3a6e84f487aab3acca817970871493e7d54b8c58c06ea3fd82.
Its mod3 reduction DIFFERS from the old matrix by a rank3 square-zero
radical shear, killing the native radical and with image in the
target radical. It does not contradict the old no-lift theorem.
The paired replayer checks both inverse equations, all9 deck
elements,21 native boundary columns, full Gram congruence and the
shear. It imports no lift/repair solver; shared source/surface
primitives are disclosed. Four negative controls include the actual
linear-only9 lift falsely relabelled as paired, and an equivariant
invertible scalar change with the wrong boundary map.

Thus EVERY detector of the full paired boundary diagram modulo9
is blind. A nonliftable chosen representative did NOT distinguish
the objects; changing its radical shear and quotient lift repaired
compatibility. No coefficient27,3-adic/integral isometry, relative
chain/Postnikov equivalence, relative cap recognition or ambient
individual-neck map follows. Complete-system signed results remain
unchanged. Further work should analyze the extension orbit or a
finite-precision lifting criterion, not blindly escalate precision.

## 86. Finite precision for a paired lattice with its primitive radical marked

reports/MATSUMOTO_PAIRED_FINITE_PRECISION.md proves the following ordinary
algebraic theorem (exact_external, not Lean): let p be odd, O=Z_p,
G finite and e=v_p(|G|). Two finite O-free G-lattices with invariant
symmetric forms, a COMMON exact O[G]-marked primitive full radicalR,
and unimodular quotient forms are marked equivariantly paired-isometric
IFF their reductions modulo p^N are, for any N>=max(1,2e).

Proof: choose ordinary splittings and lift the finite map with itsR
mark EXACT. The first rational group average is integral and congruent
to the input through q=N-e digits; q>=1 gives invertibility. It is
exactly equivariant and marked. On the perfect quotient, the self-adjoint
equivariant Gram ratioC=I+Z has Z divisible by p^q. The p-integral
convergent binomial inverse square rootU=C^(-1/2) corrects the quotient.
LiftU ordinarily by diag(I_R,U), then average AGAIN. Since q>=e,
the second average is integral, fixesR exactly and inducesU exactly.
Invertibility follows from its invertible radical and quotient maps,
NOT from a modp identity assertion (invalid at q=e). The composite
is the desired marked paired map. Converse is reduction.

This is an OBJECT-existence result: at N=2e even its first residue
digit need not equal that of the given input map. It does not contradict
the prescribed-parent no-lift dual of85. The construction guarantees
agreement through N-2e digits only when N>2e. No minimality of the
bound is asserted, and p=2, nonprimitive marks, nonunimodular quotients,
or varying finite-only identifications are outside this theorem.

The native boundary covers agree integrally by the actual group-diagram
theorem. Prior integral radical/right-inverse and section-normalization
proofs give the common primitiveR rank21 and unimodular quotient rank104
inside actualH2 rank125. Thus the full paired native-boundary Z3[C3xC3]
diagrams are isometric IFF they are isometric MODULO81. Section87 now
supplies the actual81 witness and closes this existence gate positively.
No integral, relative-chain/Postnikov, homotopy or ambient equivalence
follows. Source-to-geometry hypotheses still require specialist review.

For an extensionepsilon of O-freeK byR, the integral norm of an ordinary
section lifts |G|*id_K, so p^e*epsilon=0. If p^t*epsilon=0 is known,
N>=e+max(1,t) suffices: lift p^t*id_K by an integralG-map s_t and
liftU=I+p^qD by V=I+p^(q-t)*s_t*D*pi. This fixesR and inducesU.
Both ACTUAL native extensions in this pair have EXACT ORDER9. Small
coefficient9 duals independently show3*epsilon nonzero: an invariant
rowlambda onR pushes out the splitting equations to A*t=b withA208x104;
the saved16-support dualw has w*A=0 and w*b=3 mod9 for BOTH pieces.
A Z3 splitting would reduce to one modulo9; the norm gives the upper
bound9. Same order is NOT an obstruction between the two objects, nor
a proof that81 is sharp. It rules out t=1 in this particular refinement.

The dual checker imports neither producer nor its lifting/elimination
solvers, reconstructs actual native data via the disclosed independent
source replayer, and rejects four false/malformed controls. Forty-eight
small exact synthetic two-average constructions (including nontrivial
radical action), two compatible working precisions and four invalid
hypothesis controls pass; these are not actual81 evidence or a formal
proof. The next named target is an actual source-locked paired81 map
or a complete object-level obstruction. Production modules/tests,
dependencies, Lean, frozen publication and Hurwitz certificates remain
unchanged by this beam; no fresh full production build is claimed.

## 87. Actual paired81 witness, adic comparison and profinite detector stopping

reports/MATSUMOTO_ADIC_PAIRED_BLINDNESS.md combines an independently
replayed actual81 paired matrix with86 to prove that the actual Z0,Z-3
native-boundary paired Z3[C3xC3] H2 diagrams ARE isometric. Their
125-dimensional modules, ALL21 native boundary columns and all9 deck
elements are retained. Matrix and two-sided inverse are saved in
reports/diagnostics/matsumoto_mod81_native_boundary_paired_witness.json;
matrix SHA256668584a947bcb918f78d710d92281ddea084bcc4c6abfa013a7b3ca06ab2c77c.
Status exact_external: finite exact matrix replay plus ordinary algebra
and source-to-geometry proofs, specialist review outstanding, not Lean.

The81 producer lifts the actual orthogonal free rank8 group-ring block
and the native radical free rank2 splitting, reducing125=72+18+35.
The core radical is trivial rank3 and quotient32. A marked core-linear
map81 exists. Its quotient Gram ratio is corrected by an integral polar
polynomial, but the quotient map must still match the radical extension.
A direct adjoint lift of one chosen map fails; no object obstruction
is inferred. Instead solve equivariance, skew-adjointness and the marked
extension equations for phi*(I+3H) jointly:288 unknowns,1220 equations
overZ81, unit-layer ranks203,19,2,0. The true unitary correction is
the Cayley transform Psi=(I-3H/2)^(-1)*(I+3H/2). It differs from I+3H
by9 times an EXACT equivariant endomorphism. Norm annihilation of the
target extension by9 implies equal pullback classes. The TRUE extension
equations forphi*Psi are re-solved (layer ranks26,4,2,0), rather than
assuming that a linearized surrogate is already paired. The assembled
full map, native marking, deck actions and Gram congruence are checked.

General ordinary lemma: over O=Z_p orZ/p^a for oddp, if the target
marked extension is killed byp², a quotient isometryphi and an EXACT
equivariant skew-adjointH satisfy: phi*(I+pH) has a marked module lift
IFF phi*Cayley(pH/2) has a marked paired lift. The difference is p²D
withD equivariant, and Ext pullback is additive. Do NOT impose only
residue-field equivariance or claim that this parametrizes all possible
finite unitary maps. No novelty assertion is made for this lemma.

The independent81 replayer imports neither producer nor prime-power/core
lifting/repair solvers. It reconstructs integer sources using the prior
independent word/Fox form and ordered-transvection boundary sweeps;
it uses direct unit Gaussian inverses, not producer Hensel updates.
Shared source-word, covering-surface and registered-pairing primitives
are disclosed. It rejects bad coefficients, bad inverses, an invertible
equivariant wrong-boundary map, and an invertible equivariant boundary-fixed
nonpaired map. This is a finite matrix certificate, NOT a Hurwitz log.

The old saved9 map has a separately replayed NO BOUNDARY-LINEAR27 lift:
a133-support dual on3125 affine equations has coefficient gradient0
and RHS1 overF3. This is prescribed-map nonliftability, NOT object
nonisometry; the new81 map uses another representative. Neither it nor
86 asserts that the displayed81 map itself is the reduction of the
resulting3-adic map. At the threshold86 may change every residue digit.

For everyp!=3 the earlier quotient-form theorem applies, INCLUDING2.
Since9 is a unit there, average a section of the primitive radical
extension and combine the quotient isometry with the IDENTITY of the
common nativeR. Thus the FULL marked paired diagrams agree at EVERY
prime. The rational argument likewise retains the marking. Taking the
product yields isometry overZhat[G], and CRT gives every coefficient
Z/N for every positiveN. They lie in the same marked arithmetic genus.
ALL detectors depending only on these finite paired-H2 diagrams are
therefore blind to this pair; stop increasing local precision here.

This does not supply a GLOBAL integer marked-lattice isometry, relative
chain/Postnikov match, homotopy equivalence, diffeomorphism or ambient
individual-neck map. Those questions remain OPEN. It neither treats all
reflected pairs nor changes the complete-system signed theorem. The next
research gate is integral genus/patching or additional relative geometric
data, not more finite-coefficient homology profiles. Production modules,
tests, dependencies, Lean and the frozen publication are unchanged.

## 88. Global fixed quotient and boundary-fixed local action lifting

reports/MATSUMOTO_FIXED_FACTOR_PATCHING.md proves ordinary algebraic
results (exact_external, specialist review outstanding, not Lean) for
the actual pair. LetK=M/R andJ=K^G. The GLOBAL integral fixed lattice
J has form -9I8 on BOTH sides. Restriction of paired Z3[G]-automorphisms
ofM fixing the nativeR POINTWISE ontoO(J tensorZ3) is SURJECTIVE.
For ANY chosen integral fixed-lattice isometryT, all existing prime-local
native-boundary paired comparisons can be chosen to restrict toT_p.
This is not a global integer extension theorem forT or a geometric map.

General lemma: for oddp, finitep-groupG, A=Z_p[G], and invertible
HermitianH overA, augmentation U(A^r,H)->O(Z_p^r,epsilonH) is onto.
The augmentation idealI has a power contained inpA and is topologically
nilpotent. For a constant liftP of an orthogonal augmentation map,
C=H^-1*P^**H*P has epsilonC=1 and is H-self-adjoint. The convergent
integral inverse-square-root series producesU=C^(-1/2) with epsilonU=1;
P*U is unitary and retains the EXACT prescribed augmentation. This is a
complete-ring polar argument, not a claimed new unitary theorem or a
finite polynomial identity over the uncompleted integer group ring.

The actual unit Gram72 freeA8 block lifts from the source modulo3 to
Z3 and splits orthogonally. It lies offR and carries ALL rank8 fixed
directions ofK, by the already proved rational transfer dimension8.
The complementary quotient is O-free and has zero rational fixed part,
hence no O-fixed vector. Norm orbit vectors have Gram9*epsilonH, so
their full orthogonal group is the same as for epsilonH over the DOMAIN
Z3. Extend a lifted free-block unitary by identity on its orthogonal
complement to fix nativeR. This proves actual restriction surjectivity.

Completion is flat and commutes with the integral fixed-lattice kernel.
At3 the fixed form divided by9 is unimodular; away3 this follows from
transfer with3 a unit. It is globally integral, unimodular, negative8,
and odd at2. Griess3.4 gives -I8 for the divided form, hence J=-9I8.
Compose local3 maps with the target automorphisms just constructed to
impose any chosenT. Away3, integral central idempotentN_G/9 splits off
the fixed quotient; replace its map byT_p and lift through an averaged
radical splitting. This includes2 and does not ignore the native mark.

Twelve actual81 controls, all with nonidentity fixed action mod3, check
the full125-dimensional map, inverse,9 deck actions,21 boundary columns
and pairing against the independently reconstructed source. I^5 subset3A
forC3² gives I^20=0 mod81, so20 polar terms suffice. The UNSCALED
augmentation form is checked at81: checking only9h would lose two digits.
These are proof controls, not exhaustive finite automorphism classification.

An integer control extracts the17 constant orbit columns of the actual
cover cells. Its base boundary Smith factors1,1,3,3 give a rank13 INTEGER
fixed-cycle kernel. The divided fixed form has8 unit Smith factors and5
zeros; an integral complement is odd, negative definite and unimodular.
The finite H2 fixed space modulo3 instead has dimension15, so it is NOT
the reduction of the rank13 integral fixed lattice. No step commutes
fixed points with finite reduction or replaces integral kernels by mod3
rank. Smith identities and changes of basis are checked exactly.

The global fixed form ALONE cannot distinguish the pair, and no chosen
fixed identification is locally obstructed. Global extension ofT and
its compatibility with the nontrivial components, determinants and
integral gluing remain OPEN. Failure for ONE chosenT would not exclude
otherT. No preservation of additional relative section-disk classes,
relative-chain/Postnikov matching, homotopy equivalence, diffeomorphism
or ambient-neck map is claimed. Production code/tests, dependencies,
Lean, Hurwitz certificates and frozen publication remain unchanged.

## 89. Conductor gluing and the actual nonprimitive normalized boundary

reports/MATSUMOTO_CONDUCTOR_GLUING.md proves explicit order arithmetic
and a marked gluing criterion (standard mathematics, not a novelty claim).
ForLambda=Z[C3²], Gamma=Z plus four Z[zeta3] factors. Characters are
(1,0),(0,1),(1,1),(1,2), with zeta²+zeta+1=0. The9x9 Fourier matrix
has determinant-3^7, Smith1^3,3^5,9, and inverse denominator9. The
normalization conductor is f=9Z plus four(1-zeta)^3 ideals. Isolated
component Fourier integrality gives9|n and, forz=a+b*zeta,
2a-b=-a-b=-a+2b=0mod9. These conditions prove maximality, not just
containment. [Gamma:Lambda]=3^7, |Gamma/f|=3^14, |Lambda/f|=3^7.

Actual integer source preparation checks selected cellular28-minor
determinants-1,+1; its rank125 bases are genuinely overZ, not onlyZ3.
Native21 boundary columns, all9 deck actions and the integer Gram equations
are checked with explicit array-product overflow bounds. No new curve
encoding or geometric assumption is introduced by the arithmetic layer.

Actual normalized lattices are GammaM insideM tensorQ, not an assumed
flat tensor construction. Both have [GammaM:M]=3^91 and[GammaR:R]=3^14.
AlthoughR is primitive inM, GammaR is NONPRIMITIVE inGammaM, with
Sat(GammaR)/GammaR=C3 plus C9². Its Gamma-action is supported ONLY on
the trivial factor. The saturated boundary overlattices match under the
pointwise native marking, verified by their common boundary coordinate
lattice, not inferred merely from equal Smith groups. The quotient index
[GammaK:K]=3^72 follows from91=14+5+72. In particularGammaM/GammaR
has torsion and cannot silently be replaced byGammaK.

The actual normalization certificate gives H withGammaM=(H/9)Z^125.
The independent checker proves BOTH span inclusions: H^-1*A is integral
forA generating9GammaM, andA*X=Hmod9. Explicit9I columns supply the
missing integer correction in the reverse inclusion. It also verifies
Gamma-stability, conductor inclusion and integrality of9 times the
normalized pairing. An original integer left inverse certifies nativeR
primitivity before normalization. ForGammaR it checksC=E*A_R withE
integer and a UNIT coordinate minor, then a small21x21 unimodular Smith
identity with factors1^18,3,9,9. It uses no normalization HNF/Smith or
lifting solver; shared source/surface Smith primitives are disclosed.

Standard exact criterion: a paired native-markedLambda-isomorphism exists
IFF a pairedGamma-isomorphism ofGammaM objects fixes commonGammaR and
carriesT0 toT1 inGammaM/fGammaM, whereT=M/fGammaM. M is the inverse
image ofT. The actual finite ambient order is3^194 and |T|=3^103;
the actual matrices/presentations are now reproducible, but their GLOBAL
isometry orbit has not been computed. Local isometry images are not an
adequate substitute, since the profinite match is already known.

After the checked identification of SATURATED boundaries, normalized
marked pairedGamma-isomorphism reduces to isometry ofGammaK: quotient
modules are projective over the product of Dedekind domains, so split
the sequence at its saturated radical, NOT at nonprimitiveGammaR.
The trivial quotient is J^#=-1/9 I8: unimodularity ofK and primitivity
ofJ=K^G make projectionN_G/9 onto the integral dualJ^#. The remaining
four objects are fractional Eisenstein Hermitian lattices of rank12 and
signature(2,10). Their global classes have NOT been compared. In a chosen
Gamma-splitting the boundary-fixed automorphism group has unipotent part
Hom_Gamma(GammaK,SatGammaR), additive rank232, semidirect the fixed
signed-permutation group and the four GLOBAL unitary groups. Their finite
images needed for gluing have not been computed; no self-duality or
class-number-one shortcut is assumed for the fractional forms.

Separately, rank-one order units give U1(Gamma/f)/U1(Lambda/f)=C2^4+C3²
of order144. All2592 numerator unitary residues are enumerated; the18
denominator residues are precisely plus/minusG, since an integral
unitary unit has sum of coefficient squares1. Four relative signs and
two ternary character-line relations give the quotient coordinates.
This is NOT identified with determinants of higher-rank marked-lattice
isometries, not a monodromy invariant, and not144 possible lattice classes.

Order and actual-normalization witnesses have separate replayers and
four rejection controls each. The order checker is standard-library-only
and checks324 isolated trace cases and all2592 unitary residues. These
are finite integer certificates, NOT Hurwitz replay logs or Lean proofs.
No full integer paired equivalence, inequivalence, relative chain match,
homotopy, diffeomorphism or ambient-neck statement follows. Existing
complete-system signed theorems are unchanged. Production code/tests,
dependencies, Lean, Hurwitz certificates and frozen publication are untouched.

## 90. Global Eisenstein matching and integral paired blindness

reports/MATSUMOTO_GLOBAL_EISENSTEIN_COMPARISON.md and
reports/MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md supersede the remaining
global-isometry questions in Sections87-89 for the ACTUAL pair s=0,-3.
They give ordinary arithmetic existence proofs (`exact_external`), not
explicit integer comparison matrices or geometric/Lean equivalences.

Each labelled nontrivial factor ofGammaK has a genuine GLOBAL O-basis
overO=Z[zeta3], rank12 and signature(2,10). The new sparse witness records
all eight forms in quotient coordinates at the SATURATED marked radical.
The independent checker verifies the full104-dimensional change of basis
has determinant plus/minus1; no rational-basis or proper-sublattice shortcut.
Writingh=A+B*zeta, linear in the first variable, it checksTrh=2A-B and
Tr(zeta*h)=-A-B against actual integer-source forms. All9h are integral,
det9, with regularZ-cokernelC3^4 and rank8modlambda. Exact symmetric
elimination checks trace signature(4,20). Actual9h unit-norm vectors at3
have norms-11,-38,-74,-11 in each case, with the stored basis indices.

Kirschmer1904.04518v1, Cor3.6/Thm3.7/Lemma4.6/Remark4.8, gives global
normalized matching: Eisenstein classgroup1, the ONLY ramified prime3,
and globalunit-1 kill the possible special-genus determinant quotient;
indefiniteness gives one isometry class per genus. NeitherPID alone nor
matching signatures/determinants is used as a form-classification theorem.
The common marked SATURATED boundary is retained, its quotient isGamma-
projective and split, and the trivial quotient isJ#=-1/9I8. Thus a global
marked pairedGamma-mapPhi exists with any chosen integral fixed actionT.

New conductor lemma: if scaledh is integral at3 and represents a unit,
P_v(x)=h(x,v)/h(v,v)*v is integral and self-adjoint. For ANY norm-oneeta,
q_eta=1+(eta-1)P_v is unitary of determinanteta. Ifeta=1modlambda^3,
q_eta lies in that LEVEL kernel. Norm-one residuesmodlambda^3 are exactly
the six global rootsmu6. Correct a local determinant to a matching
GLOBAL root WITHOUT changing the conductor reduction. A rational
quasi-reflection realizes that root. At all other primes the unramified/
split local determinant groups are full, including2. SPECIAL-unitary
strong approximation (Kirschmer habilitationThm5.1.3) then matches the
finite reductions and preserves integrality at ALL primes, with all
denominator primes explicitly included. The real signature(2,10) is
isotropic and the rank12 satisfies the theorem's dimension hypothesis.
The printed codomain{+/-1} for the unitary determinant in itsDefinition
5.1.2 is a typo; only the actual determinant-one kernel is used.

Synchronize the3-adic comparison's fixed action toT bySection88 BEFORE
comparing withPhi. Their quotient acts identically onJ# and the saturated
radical; its four unitary components globalize at the conductor. The
radical Hom-shears also reduce surjectively since their components are
integer/O matrices. Therefore a globalGamma-autA has the SAME full
conductor reduction as the local difference. APhi carriesT0 ontoT1;
taking conductor inverse images gives an ORIGINAL integerZ[G] paired
isomorphismM0->M-3, fixes all21 native boundary columns and inducesT.
This proves integral paired-diagram blindness, not merely a local genus
match or a bounded search. Every chosen integral fixed action is allowed.

Sharp scope control: eta=(-5+3*zeta)/7 is norm-one, congruent1modlambda^3
but NOT congruent to ANYmu6 rootmodlambda^5. Its norm-line local map
cannot be a global unitary reduction atlambda^5, because every global
unitary determinant is inmu6. Thus the global approximation statement is
NOT arbitrary-depth surjectivity and does not lift a prescribed81 map.
The checker tests72 exact quasi-reflections over the eight actual forms,
this higher-level negative, and malformed/basis/norm-hypothesis rejection
controls. It imports no producer, Hermite/Smith/Euclid/LLL at this layer;
shared source and normalization dependencies remain disclosed.

No explicit global125-map, relative-chain/Postnikov equivalence, extra
proper-section-disk marking, normal/quadratic enhancement, homotopy,
diffeomorphism or individual ambient-neck equivalence is established.
These are the meaningful remaining targets. No new curve encoding,
production source/test/dependency, Lean source, Hurwitz certificate,
frozen publication, expert note or remote state is changed.

Additional ordinary normal form: every9h is -I8 orthogonal twoH_lambda
planes, H_lambda=[[0,lambda],[bar(lambda),0]]. Determinant valuation4
and rank8modlambda force four positive elementary valuations1. Local
Jordan splitting at3 gives a unimodular rank8 part and a lambda-modular
rank4 part. The latter has normideal lambda² and is hyperbolic by
KirschmerProp3.3; the former has square determinantmod3, hence the same
finite symmetric form as-I8, then lifts by the odd-prime polar correction.
Away3 both actual/model forms are self-dual, including at2; infinity
signature agrees. The genus theorem supplies the GLOBAL standardization.
The checker verifies the model profile, not actual-to-model matrices.

Next precise orbit, not a solved homotopy claim: the actual cellular
sequence0->M->Lambda^17->Lambda^4->Lambda->Z->0 givesH³(G,M)=Z/9,
and its Yoneda classkappa is a GENERATOR. Free-module acyclicity and
the invariant augmentation image9Z prove this by three connecting maps.
A boundary-fixed paired isometry sendskappa0 to ukappa-3 for one of
six unitsmod9. A kappa-preserving paired map exists IFFu belongs to
the image of the FULL boundary-fixed paired autgroup onH³. Neitheru
nor that group image has been computed. Preserving a chosen generator,
not merely its group/order, is the next algebraic question; full boundary
homotopy and smooth realization remain separate.

## 91. Native fiber, cellular generator and local/global class transport

reports/MATSUMOTO_BOUNDARY_CELLULAR_CLASS.md computes the actual integer
H³(G,R)=C3³ and its map toH³(G,M_s)=Z/9 for boths0,-3. The augmented
cellular ranks are17,4,1; the canonical Yoneda classkappa_s is a GENERATOR,
not an arbitrary element of an abstract cyclic group. The tensor cyclic
resolution is ordered in degreen byx-degree n-j, y-degree j. In that
resolutiongamma=(0,1,-1,0) generatesH³(G,Z)=C3. The actual NATIVE FIBER
F givesj_s*(F_*gamma)=3*kappa_s on BOTH sides. This fixes the class
modulo3 under any native-fiber-fixed G-module isomorphism, without even
requiring pairedness. Its possible generator units are1,4,7mod9. The
full boundary-fixed paired aut-image is therefore either trivial orC3;
the three possible units are NOT three inequivalent objects.

Integer cohomology certification: native delta³ has rank47, kernel rank37
inZ84. A kernel basisK has an INTEGER left inverse and a nonzero47-minor,
so spans the whole primitive integer kernel. An exact fillingdelta²*T=3K
and boundary-coordinate rank34mod3 proveC3³, with three verified integral
representatives. Both source class maps in that common basis are(3,0,0);
the native fiber cocycle also maps3. Actual integer degree2 lifts from
the cyclic resolution givekappa by their composite withd3. A mod9 dual
killsdelta² and evaluateskappa to1; primal fillings check each class-map
entry. ReductionH³(M)->H³(M/9) is injective because9H³(M)=0, so these
INTEGER cocycles give actual integral class identities, not just finite
cocycles. Seven rejection controls include a mod9 cocycle whose integer
differential is NONZERO9times the native fiber. A first tampered filling
lay in the differential kernel and remained VALID; controls were repaired
to change a certified nonzero differential column, not to reject valid
alternative witnesses. Separate replay uses no cohomology Smith or affine
solver at this layer; source/surface dependencies remain disclosed.

reports/MATSUMOTO_CELLULAR_LOCAL_GLOBAL_REDUCTION.md proves the following
ordinary refinement. Any actual local3 paired native-boundary comparison's
kappa transport can be realized by a GLOBAL integer paired marked map,
with any prescribed integral fixed action. Therefore a kappa-preserving
paired marked map exists overZ IFF it exists overZ3, and the global/local
aut-images onH³ agree. Neither the value of this image nor akappa-preserving
comparison has yet been determined. No relative homotopy or geometric
realization follows from this reduction theorem.

Inputs: in the explicitGamma-linear splitting at the SATURATED radical,
the FOUR actual norm-line projections on targetM-3 are integral onGammaM3.
For each, q_eta0=I+(eta0-1)P, eta0=(-5+3*zeta)/7, is an ACTUAL rational
3-integral paired native-boundary automorphism and FIXESkappa. Its inverse,
all9 deck equations, native21 columns, normalized projection integrality
and canonical-class primal filling/dual are checked independently from
two integer cycle vectors and the original Gram matrix. These are not
global integer matrices or presumed lifts of finite points.

Crucial ordinary bridge: norm-one units1modlambda³ are parametrized by
t in3Z3 usingeta(t)=(1+t*tau)/(1-t*tau), tau=1+2*zeta, tau²=-3.
The law is(t+s)/(1-3ts), and triplingt=3t*(1-t²)/(1-9t²) increases
its3-valuation exactly1. Thuseta(3)=eta0 TOPOLOGICALLY GENERATES this
whole principal group. Norm-line maps are a continuous homomorphism;
their finiteH³ action is continuous since9killsH³. Consequently all
principal corrections in these four chosen FULL-module lifts fixkappa,
not just the four tested scalar points. This is not a theorem about
every possible radical lift of the same quotient isometry.

Global patch: fixed-factor normalization acts only on a free group-ring
block and hence trivially on positive group cohomology. Normalize local
determinants to matching globalmu6 roots using the now-INVISIBLE principal
corrections. Approximate inSPECIAL unitary groups modulo9*f, retain
all denominator primes, fix the radical and compact quotient exactly,
and approximate all radical Hom-shears. Taking conductor inverse images
gives an integer map agreeing with the corrected local map modulo9M,
and thus with its kappa action. Arbitrary-depth FULL unitary approximation
is still FALSE; its determinant obstruction does not obstruct this class.

The full inherited production Python suite completed successfully on
2026-10-21 22:46UTC:2229passed1977.32s. Selected artifact checks and full
Lean3017-job build also pass. These production gates do NOT formalize
the new ordinary cohomology, procyclic or global geometric arguments.
Production/dependencies/Lean/Hurwitz and frozen/nested publication unchanged.

## 92. Paired canonical-class agreement and absolute homotopy equivalence

reports/MATSUMOTO_PAIRED_CELLULAR_EQUIVALENCE.md now closes the ACTUAL
kappa comparison left open inSection91. This is an ordinary proof with
independently replayed finite inputs (`exact_external`), not a constructed
global integer matrix, geometric Lean proof or relative-boundary map.

The saved paired81 matrixSHA668584a947bcb918f78d710d92281ddea084bcc4c6abfa013a7b3ca06ab2c77c
transports the CANONICAL cellular generator by UNIT ONE. A new primal
mod9 filling binds to that exact matrix, whose full form/G/native-boundary
equations are independently replayed against the actual integer model
reducedmod81. Its target canonical dual evaluates1. Rejection controls
cover matrix binding, a certified nonzero-image filling mutation, false
unit4 and malformed length. The earlier saved9-point lifting failures
remain valid; the new assertion does not lift the81 matrix itself.

Ordinary cohomologically faithful lift lemma: letA=Zp[G], |G|=p^e*u,
and0->R->M->K exact withK free overZp. Choose an ordinary sectionsigma.
OnFREEF=A tensor_Zp K, G acts only on the first factor. Both
i(k)=sum_g g tensor g^-1k andb(g tensor k)=g sigma(k) areG-linear,
andpi*b*i=|G|I. IfU=I+p^qD onK withq>=e, then
V=I+p^(q-e)*u^-1*b*i*D*pi
fixesR, inducesU and is invertible by its radical/quotient maps.
V-I factors throughFREEF. HenceV induces IDENTITY on EVERY positive
group-cohomology group, though it need not be identitymodp as a matrix.

In the original finite-precision paired proof, the first exact boundary-
marked average retainsN-e digits; the quotient polar correction is
I+p^(N-e)D. Lift it by the free-factor lemma. Thus the final PAIRED
map has the same positive cohomology action as the first average.
ForG=C3²,N4 input81, this retainsmod9 before the cohomologically invisible
lift. H³(G,M)=Z/9 has injective reduction intoH³(G,M/9), so the saved
point's exact mod9 class filling proves a genuine Z3[G] paired marked
isomorphism preservingkappa. No higher-precision search is required.

Section91's principal-unit/procyclic and special-unitary patch then gives
an ORIGINAL integerZ[G] isomorphismL fixing all21 native boundary columns,
preservingB andkappa, and inducing ANY prescribed integral fixed actionT.
This particular comparison no longer needs the full paired-aut-image
classification. No claim that every unit1,4,7 is realized is made.

Absolute geometric consequence uses the actual2-dimensional handle spines,
NOT a closedPD4 classification theorem. In the INTEGRAL ringLambda=Z[G],
choose a cellular mapf0 inducingpi1id andlet h=pi2(f0). Bothh andL
carrykappa0 tokappa1. The obstruction to extendingL-h fromM0 tofreeC2
is(L-h)*kappa0 inExt1_Lambda(B1,M1)=Ext3_Lambda(Z,M1), hence zero.
Alter the2-cell fillings by the resulting sphere classes to realizeL
onpi2. The lifted map of simply connected2-dimensional covers is a
homology isomorphism, hence a homotopy equivalence byWhitehead. Thus
Z0 andZ-3 are ABSOLUTELY homotopy equivalent, inducing the nativeG
identification and the paired pi2 map commuting with boundaryH2 inclusions.

This DOES NOT match the actual3-dimensional boundary maps up to homotopy,
extend prescribed proper section disks, give a homotopy equivalence of
boundary-marked pairs, construct a diffeomorphism or identify the embedded
individual necks. The earlier closedW_n unstabilized total-space constancy
claim stays withdrawn/open. Those relative structures are the meaningful
next research target; further plain paired or canonical-class detectors
cannot distinguish this pair. Source-to-geometry and all ordinary proofs
still require specialist review. No novelty or full formalization claim.

## 93. Boundary two-stage torsion and the finite translation reduction

reports/MATSUMOTO_BOUNDARY_TWO_STAGE_REDUCTION.md keeps the ACTUAL pieces,
nativeG=C3^2, product boundaryY=Sigma2 timesS1 and the fixed based mapq
toBG. The circle is killed; the connected boundary cover isSigma10 timesS1.
For either actual coefficient moduleM=pi2(Z), integral cohomology gives
H^1(G;M)=C3^2 andH^2(G;M)=0. WithR=H2(Yhat;Z), restriction/evaluation
H^2(Y;M)->Hom_G(R,M) has kernel EXACTLYTorH^2(Y;M)=C3^5, while
H^2(Y;M)=Z^289 plusC3^5. These are ordinary proofs, not Lean results.

Proof inputs: the augmented17,4,1 cellular extension; finite-group Tate
dimension shifting; Tor(M_G)=H3(G;Z)=C3^3 from homology dimension shifts;
surface inflation-restriction identifiesTorH^1(Sigma2;M)=H^1(G;M)=C3^2.
The trivial product-circle differential splitsH^2(Y;M) into those two
surface cohomology summands. Finite-cover rational transfer and the
torsion-free integral evaluation target identify the restriction kernel.
No integral surjectivity of restriction is asserted. The new diagnostic
checks exact group/cochain equations and Smith INVARIANTS ONLY against
both source modules; it does not compute actual boundary comparisons.

Lifts of the fixedq into a FIXED target two-type form anH^2(Y;M) torsor.
Those with a fixed realizable nativeH2 map form aC3^5 torsor. Since
H^2(G;M)=0, a given native-pi1/canonical-class-preservingpi2 comparisonL
determines its based-overBG two-stage map uniquely. Thus actual boundary
maps determineDelta_L inC3^5. The value is NOT computed.

LetA be the target paired native-boundary automorphism group preserving
kappa. For EVERYa inA, (a-I)*kappa=0 implies a-I extends acrossfreeC2,
so factorsM->Lambda^17->M overZ. H^2(Y;Lambda^17) is the free abelian
cohomology of the boundary cover, hence a actsIDENTICALLY onTorH^2(Y;M).
The displacementtau(a)=Phi_a b-b of the actual projected boundary map
therefore satisfiestau(ab)=tau(a)+tau(b). It factors through the mod3
abelianization ofA. ReplacingL byaL changesDelta_L by-minus tau(a).
Consequently the canonical obstruction class is inC3^5/im(tau), a vector
space of UNCOMPUTED dimension between0and5. It vanishes IFF some such
paired canonical-class-preserving comparison matches the boundary maps
AFTERprojection to the two-type, in this fixed native marking.

NEITHERim(tau) norDelta_L nor its quotient class has been computed; no
nonzero obstruction, 243geometric objects, full boundary-pair equivalence,
proper-section-disk extension, smooth equivalence or ambient-neck result
is claimed. Higher homotopy remains after a two-stage match. Existingj2
and section-evaluation matrices do not replace a source-derived boundary
chain map with attaching/nullhomotopy data and degree3 compatibility.

Concrete source model: the product boundaryCW cells are(1,5,5,1). Keep
the actual surface inclusion and contract the circle edge by the source
section disk. The four mixed2-cells then give sphere classes inM,
equivalentlyv:Lambda^4->M satisfyingv*D2_surface=0 by the3-cell. Their
class is inH^1(Sigma2;M); the known20 cover torus sweeps determine it only
moduloTorH^1(Sigma2;M)=C3^2. Thus after fixing the actual fiber inclusion,
the remaining invisible source sweep information has two ternary
coordinates. An arbitrary solution of these linear equations is NOT
certified as the actual source map. The other threeC3 coordinates concern
the fiber comparison; higher boundary homotopy remains separate.

Primary comparison: Conway-Kasprowski2510.18796Thm1.1 describes relative
k-invariants at the relevant two-stage level. Their2510.18836v2Thm1.1
requiresH1(Y;Lambda)^*=0, which FAILS: finite-group coinduction identifies
the Lambda-dual with the ordinary integral dual of rank21. TheirThm1.3
requires a torsion-free3-manifoldgroup, whichC3^2isNOT. No automatic
relative homotopy or homeomorphism classification is imported. The new
arguments and source-to-geometry inputs still await specialist review.

## 94. Source annulus tracks and actual boundary two-stage representatives

reports/MATSUMOTO_BOUNDARY_ANNULUS_RECONSTRUCTION.md closes the source-map
construction gate inSection93 at the TWO-STAGE level, using an ordinary
handle/asphericity argument with exact finite integer checks. It does NOT
compare the two representatives under an actual pairedL or computeDelta,
im(tau), relative-boundary homotopy, section-disk extensions or smooth maps.

At each of the16 source factors, an explicit rowS_i satisfies
T_i-I=D_vi*S_i andS_i*d_R=0. Rows are NOT chosen by solving these
equations. TheB0 primitive annulus insertsy1 beforey2,y3,y4, giving
row(0,1,1,1). Exact transportsalpha54u^-1 andbeta4354u^-1 withu1234
giveB1,B2 and their precise source words. The separating Nielsen basis
a=y1*y2^-1,b=y3*y2^-1,p=y1*y2^-1*y3,d=y4 makes the curve[a,b] and
the twist partial conjugation ofa,b. Its row is(1-rho(a),1-rho(b),0,0).
The boundary word in that basis isp*d^-1*p^-1*[a,b]*d. Outer source
conjugators transport all tracks without any figure-derived curve guess.

Ordinary geometric gate: the punctured fiber plus ONE vanishing disk is
aspherical. A primitive relator leaves a graph; the separating Nielsen
presentation isT² wedge two circles, with a tree-of-planes contractible
universal cover. Based graph-map components into these local spaces are
contractible, so the explicit disk nullhomotopy agrees with the local
Lefschetz handle track. Finite covers may still have nonsphericalH2;
chain equations alone do not select the actual homotopy. Capping uses
the aspherical closed fiber and the actualInn(R²) exponent2 source track.
These are ordinary source-dependent arguments awaiting specialist review,
NOT geometric Lean results or deductions from merely matching sweeps.

With rightmost-first actions, stackH_s rowsS_i*T_(i+1)*...*T_15.
Exact FREE monodromy isInn(R²); its Fox action minusI isd_R*C with
C=-2*d1. The mixed sphere matrix isV_s=(H_s;-C)=(H_s;2*d1), giving
D_s*V_s=0 andV_s*d_R=0 overZ. In boundaryCW cells(1,5,5,1),
I0=1,I1=(I4,0),I2=(last_surface_face,V_s),I3=0 defines the cellular
representative, with the native positive fiber minus the sum of faces.
Native sweep sign is+1 BOTH sides; raw max coefficient2,4. Coordinate
matrix hashes are9be558200953e1678061b3e89fbafe096d7848cdb6d0b9da36d5f429ed573fdd
and1792742fa8b24e0c61e75950f06ef3269e59385b0c16091f832bb29359ad983b.

New versioned integer annulus witness stores16 exact attaching words and
local four-generator columns per piece plus four mixed sphere images.
The separate checker imports NO producer, derives rows by signed disk
insertions rather than open Fox-Jacobian products, checks ALL free actions,
local chain equations, fixed faces, ordered product/cap, integral cycles,
all9 deck labels and ALL native cover sweeps. A spanning-tree UNIT minor
certifies the entire rank28 boundary graph-cycle lattice; no new Smith or
affine solver is used here. Seven malformed/altered controls are rejected.
These are finite integer chain witnesses, not Hurwitz move certificates.

Relative-class refinement: forF free overLambda, evaluation identifies
H³(BG,Y;F) withHom_G(R,F), since finite-group coinduction gives the free
integral boundary-coverH². The relativek-class evaluates to the nativej.
Thusf:M->F withf*j=0 kills the relativek-class. IfA-I factors through
suchf, it fixes the RELATIVE class. The quotient polar lift's first map
factors throughM/jR, so this correction is invisible relatively too.
The same argument applies overZp[G]. Do NOT assume an arbitrary free
factorization has first factor killingj, or that principal determinant
norm-line corrections are therefore invisible; those require new checks.
The next task is relative cone cocycles and actual comparison, with a
proved finite-coefficient detection bound. A SAFE bound is27: the relative
cohomology exact sequence has kernelH^2(Y;M)=Z^289+C3^5 and quotient
contained inH^3(G;M)=C9. Thus27kills all its torsion; reductionmod27
is injective on that torsion. An extensionC3->C27->C9 warns that9isnot
automatically enough. Actual first-averaged maps can be evaluated at
greater precision without a new finite-map search; the relative principal
determinant/global corrections remain to check. No ambient result follows.

Explicit first-average follow-up: the original boundary left inversep0
is already certified overZ. For savedL81 in integer residues, set
T0=j1*p0+L81*(I-j0*p0), thenT=(sum_g rho1(g)^-1*T0*rho0(g))/9.
T0fixesj exactly andequalsL81mod81; every summand differs by81times
an integer matrix, soT is an ACTUAL integer G-linear map retainingL81
mod9. It fixesj, is invertible at3 and has pairing error divisible9.
The new diagnostic constructs it, replays the saved finite witness and
checks all these identities. Maximum entry5374; coordinate hash
3826b17aa73329a3227518a841faab7094d344ce94185b191b688f22db489747.
This is NOT an integer unimodular/paired matrix or an actual relative
class calculation. It supplies a concrete comparator at arbitrary
precision without another finite-map search.

## 95. The actual relative first-k class and paired boundary two-types agree

reports/MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md proves an ORIGINAL
integerZ[G] paired native-boundary isomorphismL:M0->M-3 preserving the
RELATIVE firstk-class kappa^partial inH³(BG,Y;M), with ANY prescribed
integral fixed-quotient action. This is an ordinary obstruction/arithmetic
theorem with exact finite inputs, NOT a full geometric Lean theorem or
an explicit global integer isometry matrix. Source geometry and ordinary
proofs still await specialist review. Full boundary-pair/smooth/ambient
equivalence and proper-section-disk extension remain unproved.

Relative cocycles are actual INTEGER cochains. A common boundary map to
the tensor cyclic resolution sends the four surface edges to0,x,y,xy
paths and kills the circle. Itsq2 is filled with a unit minor; mixed
columns vanish andq3=0. Existing canonical source comparisonsalpha1,2
and an INTEGER homotopyH1 withD2H1=I1-alpha1q1 give
phi=alpha2q2+H1*D2Y-I2 inM. It is verified in the whole primitive cycle
lattice and satisfiesphi*D3Y=0 exactly. The cone cocycle is(alpha2d3,phi),
with the canonical absolute generator, perConway-Kasprowski2510.18796
Construction3.1. The map-toBG comparison and all chain squares are exact.

Detection: H²(G;M)=0,H²(Y;M)=Z^289+C3^5,H³(G;M)=C9 show relativeH³
is an extension of the boundaryH² by a subgroup ofC9. Its torsion is
3-primary and killed by27. Reductionmod27 is injective on that torsion.
Same nativej implies the actual relative-class difference has zero
rational cover evaluation, hence is torsion. Thus coefficient27 fillings
between the ACTUAL source cocycles prove integral orZ3-class equality;
no arbitrary finite cocycle/filling is presumed to lift integrally.

The new witness supplies cone fillings for the actual exact first-average
T and ALL FOUR actual rational3-integral principal norm-line generators
q_eta0, eta0=(-5+3*zeta)/7. They are not finite matrices presumed liftable.
The discovery surface system has unit ranks345,4,0 and mixed system110,2,0.
The separate checker imports NO relative producer/system builder/affine
solver. It verifies integer source cocycles FIRST, reconstructsT and the
norm-line maps, checks exact native marks and small form/character/unit
identities, then both cone equations by direct group-ring precomposition.
Eight rejection controls include a source cochain change by27 invisible
after reduction, certified nonzero-image filling mutations, bad modulus,
shape, map tag and schema. Prior source/surface dependencies disclosed.

The quotient polar correction's first free factor killsjR, soSection94's
relative free-coefficient lemma preserves the class while makingT paired
overZ3. Proved procyclic generation of the whole norm-one principal group
byeta0 and continuity at the justified27 detection level extend all four
generator checks to the ENTIRE chosen principal correction families.
Fixed-quotient normalization is supported on a free nondegenerate block
whose projection killsR; the same relative lemma makes it invisible.

Repeat SPECIAL-unitary/conductor patching at27*f, correcting determinants
to global roots BEFORE approximation, retaining radical Hom-shears and
every denominator prime. Conductor inverse images give original integralL
agreeing with the corrected local comparisonmod27M. Their same-j relative
difference is torsion, hence zero overZ3 by detection. The integral
difference is3-primary torsion and completion injects it, so is zero.
Flatness and finite-rank cochains justify commuting completion/cohomology.
No arbitrary-depth full-unitary surjectivity is claimed; its previous
determinant negative remains true.

Geometric scope: there is a paired two-type equivalencePhi with
Phi*c0*i0 homotopic toc-3*i-3, for the ACTUAL boundary inclusions and
native identity onG. An absolute homotopy equivalence realizesL and this
projected compatibility. The actualC3^5/im(tau) comparison obstruction
fromSection93 is ZERO for this pair; the entire translation image is
still unclassified and no longer needed here. Conway-Kasprowski2510.18796
Thm1.1/Cor1.3 also give the prescribed map on a relative3-skeleton.
Do NOT inferfi0 homotopic toi-3 in the actual target, an extension over
relative4-dimensional data, section-disk matching, smooth or ambient
equivalence. The primary relative pairing and secondary extension issues
in2510.18836 are DISTINCT and remain to examine; its convenient theorem
hypotheses still fail. No full obstruction-vanishing claim is made.

The next criterion IS applicable after a separate module-level check:
M_s iskerD2 in a free resolution head, extended by resolving its kernel.
Kasprowski-Powell-Ruppik gamma-computations5.pdf Prop6.1 and stable
invarianceLemma4.2 giveGamma(M_s)_G torsion-free forG=C3². This is NOT
their CLOSED4-manifold classification theorem applied to a boundary pair.
Thus Conway-Kasprowski2510.18836Thm2.8 finite-group hypothesis holds.
Full boundary-identity homotopy extension is equivalent to finding suitable
boundary-compatible two-type maps with zero primary pulled-back relative
pairing and zero secondary Hermitian orbit obstruction. Neither of these
two further conditions is computed here. Unlike the convenientThm1.1,
the generalThm2.8 has no boundary-dual-zero requirement.

## 96. Global integral boundary splitting and primary relative realization

reports/MATSUMOTO_PRIMARY_RELATIVE_PAIRING.md proves that the PRIMARY
pulled-back relative pairing can be made equal for suitable native-
boundary-compatible3-connected two-type maps, retaining the global
pairedpi2 comparison and its relativek-class. The secondary Hermitian
orbit obstruction remains unevaluated. No full boundary-pair homotopy,
proper-section-disk, smooth or ambient equivalence follows.

Key new exact integral input: withR=H2(Yhat;Z) andN=H1(Yhat;Z),
R=Lambda^2 plusZ^3 andN=Lambda^2 plusZ^3 overthe ORIGINAL integer
group ringLambda=Z[C3²]. NativeR basisr0..r20 hasr0the fiber; free
generatorsr1,r10 (zero-based) and their9 deck translates are completed
by three FIXED vectorsu,r0,v. The21-frame has max coefficient2, integer
inverse max1, checked BOTH ways and under all9 native deck labels in
EACH actual153-cell model. Independent replay imports no splitting
producer or new Smith/Hermite/inverse/affine solver. Seven invalid
witnesses are rejected, including an invertible but wrong-action frame;
a genuinely valid alternate GL3Z trivial frame is ACCEPTED. Source and
surface dependencies remain disclosed; these are not Hurwitz move logs.

Geometric check: integer quotient covectorsalpha=(0,1,0,1),beta=(0,0,1,1)
have native source cup pairing-1. This primitive symplectic pair extends
to an integral symplectic basis realized by a surface homeomorphism.
The quotient is supported on one torus handle. Its9-cover is a torus
with9 boundary circles, filled by9 copies of the other puncturedtorus.
Mayer-Vietoris givesH1(Sigmahat)=Z² plusLambda²; the product circle
adds the trivial fiber toR. No curve equality is inferred from a figure.
Boundary3-dimensional duality givesN=R^vee with the usual group-ring
involution; regular and trivial lattices are self-dual.

Finite-group H^i(G;Lambda)=0 fori>0 makes evaluation/duality identify
Q_s=H2(Z_s,Y;Lambda) withM_s^vee. The relative form is PERFECT there,
although the absolute form has radicalR. The exact marked diagram is
0->R->M_s->M_s^vee->R^vee->0. ExistingL preservingB andnativej thus
givesL^! dualinverse onQ and the IDENTITY onR^vee=N. This proves the
compatible triple, not just the absolute-form isometry.

Apply Conway-Kasprowski2510.18836v2 Prop7.7 SECOND bullet: piFINITE,
N free plusdual-zero plustrivial. Herefree rank2, dual-zero0, trivial
rank3. The compatible triple and relativek equality fromSection95 meet
the other hypotheses. The proposition realizes it by two-type maps with
equal pulled-back relative pairings. Its finite clause, not the stricter
free/dual-zero condition ofThm2.9, is essential. Lifting across trivial
summands is permitted byH^1(G;R)=0; projectivity handles free summands.
The allowed adjustment retains absoluteL but can change relative boundary
homotopy data. Do NOT assert every previously chosen homotopy is primary-
zero. This is an ordinary published-realization/duality application, not
a mechanically encoded relative fundamental class or a Lean theorem.
Specialist review of source geometry and the ordinary proof remains.

## 97. Secondary parity can be removed for the actual native pair

reports/MATSUMOTO_SECONDARY_PARITY_REDUCTION.md proves an ordinary
primary-preserving parity adjustment using Conway-Kasprowski2510.18836v2
Thm11.2's FINITE free-plus-trivial clause. The domain is
S=H^2(Y;Lambda)=H1(Yhat;Z)=N byPD, not the nativeH2 moduleR, even though
their module types agree. N=Lambda²+Z³ has exactly5 independent mod2
parity characters. Integer character rows have an IDENTITY minor at
0,9,18,19,20; F3 rank would not prove this F2 assertion. In BOTH actual
M_s the invariantw=N_G*e0 has integer norm-729 and ALL9 group-ring
norm coefficients-729. Integer liftsell:N->Z andell*w realize every
parity change. The resulting secondary form is weakly even and, on
Lambda²+Z³ with odd-orderG, algebraicallyq+q*. The particularpi2 map
may change by a radical shear; native marks and fixed quotient action
are retained. Do not claim the old particular homotopy was parity-zero.

The failed even shortcut remains a useful verified negative: visual
PDF audit confirms Thm9.4 concerns HOMOLOGY H_2(B;Lambda)=M, notM^vee.
H1(G;M)=C3² precludes projectivity, versusH1(G;I+Lambda13)=C9. Correct
mod3 fixed dimension15 differs from14 forI+Lambda13; the dual's16 is a
separate diagnostic. Failure of those sufficient hypotheses is NOT
failure of realization. Section98 now supplies a different valid bridge.
Deterministic parity log and actual integer controls are diagnostics,
not a geometric secondary-orbit certificate or a Lean proof.

## 98. Cohomological even transport and actual boundary-relative homotopy

reports/MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md proves an ORDINARY
orientation-preserving homotopy equivalencef:(Z0,Y)->(Z-3,Y) withf|Y=id,
native identity onG and full native boundary image fixed. This upgrades
the target from a Postnikov two-type to the ACTUAL disk piece, for THIS
PAIR ONLY. Source geometry, upstream arithmetic and ordinary arguments
still await specialist review. No homeomorphism, diffeomorphism,
proper-section-disk or smooth total-space constancy is concluded.

New cohomological lemma: for a finiteG cover of a closed orientedY with
H1(Yhat;Z) free abelian, and a two-typeB withM=pi2(B), H²(G;M)=0 lets
EVERY sesquilinear boundary formq be realized by an allowed loopH of
boundary homotopies. Finite-group-ring duality on lattices is integral
duality: R is reflexive and evaluation eY:H²(Y;Lambda)->R^* is an
isomorphism. Withp=PD:S->N andq(a,b)=conjugate(phi(b)(p(a))), as in
CKConstruction9.22, choosepsi:N->R
withpsi^*=phi*eY^-1. Setu=j*psi:N->M, retaining the actual boundaryj.

The ACTUAL degree-one Cartan-Leray sequence is
0->H¹(G;M)->H¹(Y;M)->Hom_G(N,M)->H²(G;M)->H²(Y;M).
Thusu has an INTEGRAL cohomology lifteta, not a rational/modular lift.
Useeta times the relative circle class inH²(YxS1,Y;M). Apply
Conway-Kasprowski PropC.1, which has NO pi1-isomorphism hypothesis,
to getH extendingcY onYx{1}, samepi1map andH_*=(j,u) onR+N.
Naturality givesphi'_H=u^*eB=psi^*j^*eB=phi*cY^*. Prop9.21 now
proves primary preservation; Construction9.22 givesqH=q; Prop9.23
gives translationq+q*. Homotopy extension givesXi(H), homotopic toid
ABSOLUTELY but not asserted relativeY. Do NOT apply the restricted
converse ofThm9.4 or useThmC.2 outside its pi1-isomorphism hypothesis.

Actual vanishing hypothesis has a short all-integer proof: the exact
resolution head0->M->Lambda17->Lambda4->Lambda->Z->0 gives, with
I=keraugmentation andK=kerd1, H¹(G;K)=0 sinceI^G=0 and positive
cohomology of regular free lattices vanishes. ThenH²(G;M)=H¹(G;K)=0.
I^G=0 follows since a nonzero norm multiple has nonzero augmentation.
No projectivity or augmentation-plus-free hypothesis is substituted.

AfterSections96/97 choose the negative half of the EVEN secondary form;
the lemma makes the full secondary form ZERO while preserving primary.
Gamma(M)_G torsion-freeness follows from the MODULE-levelKPRProp6.1,
Lemma4.2 applied to this free resolution head, not their closed-manifold
classification theorem. All hypotheses of CKThm2.8 FINITE clause now
hold, so the boundary identity extends to an actual homotopy equivalence.
The parity shear can change the particularL but preserves native marks
and any prescribed fixed-quotient action; even transport changes neither.

Exact diagnostic: disjoint coordinate orbits give FULL INTEGER bases
of sesquilinear forms(rank57) and Hermitian forms(rank31) onLambda²+Z³.
Symmetrization has Smith factors1^26,2^5; all31 even-basis generators
have explicit halves. All57 candidate homology maps land in the actual
radical and intertwine ALL9 deck labels in BOTH pieces. Actual group
cochains again giveH²(G;M)=0. These finite/integer checks DO NOT encode
geometric homotopies, compute the actual secondary matrix, or formally
prove the relative theorem in Lean. They support its algebra only.

## 99. Relative normal invariants and the TOP boundary-identity upgrade

reports/MATSUMOTO_RELATIVE_HOMEOMORPHISM.md proves an ORDINARY
orientation-preserving TOP homeomorphismPsi:(Z0,Y)->(Z-3,Y) withPsi|Y=id,
for this ACTUAL source-locked pair. Source geometry, upstream arithmetic
and ordinary proofs still await specialist review. No diffeomorphism,
proper-section-disk, fibration isomorphism, exotic-structure or original
all-parameterW_n constancy claim is made. Section98's particularf need
not be homotopic relY toPsi; an intervening Novikov pinch is allowed.

The groupG=C3² is finite and good, H2(G;F2)=0, Wh(G)=0 andL5^s(ZG)=0.
Goodness alone is not sufficient. Mod2 averaging contracts the positive
bar complex. Bouc-Romero1604.06306v2 Lemma3.3 gives freeWh rank0 and
Theorem3.7 gives SK1=(C3)^(4-4)=0. Both torsion and rational rank are
checked; do not infer Wh=0 from free rank alone. Bak odd-order vanishing
gives L5^s=L5^h=0 with standard untwisted involution, an EXTERNAL theorem
also recalled in Davis's primary odd-surgery paper. It is not proved by
the bar calculation. Wh=0 also removes the simple/homotopy decoration
distinction for this application.

View Section98'sf as a degree-one relativeTOP normal map. Its surgery
obstruction is0 becausef is a homotopy equivalence. Its RELATIVE
Kirby-Siebenmann defect is0 because both pieces and the specified
boundary identity are smooth. Khanmath/0702074v6 Hyp3.2 is automatic
since H2(G;F2)=0; Prop3.5 is explicitly boundary-relative and gives a
normal bordism tof and a Novikov-pinch self-equivalencep_alpha of the
target, relativeY. Thuseta(f)=eta(p_alpha) in[X/Y,G/TOP]. The pinch
X->XveeS4->XveeS3->XveeS2->X is boundary-fixed and acts identically
onpi1,pi2 and relativeH2; it need not be homotopic relY toid.

Apply the relative SIMPLE TOP surgery sequence
L5^s->S_TOP^s(X,Y)->[X/Y,G/TOP]->L4^s. Both f andp_alpha are simple
sinceWh=0. Freedman-Quinn Thm11.5, Section11.5.1 give that normal-
invariant fibers are L5 orbits; sinceL5=0 the two structure classes agree.
Use their HOMOTOPY structure-set version, justified for good groups by
the plus construction inSection11.4, not an unjustified identification
of arbitrary homology and homotopy cobordisms. The resulting relative
s-cobordism is a TOP product fixing the prescribed vertical boundary.
In the2013 reformatted primary source, the product theorem isSection7.1
Theorem7.2(pp105-106); numbering differs in the original book.

This yieldsPsi withp_alpha*Psi homotopic tof relativeY. ConsequentlyPsi
realizes the SAME pi1,pi2 andrelativeH2 maps asf, including native marks
and the prescribed fixed-quotient action; no claim that eta(f)=0 or that
f itself is homotopic relY to a homeomorphism is made. TOP product is not
smooth product in dimension5. Chosen interior section disks were never
part of the surgery data, even though their boundary circles are fixed.

For ANY fixed collared capC withboundary-Y, Psi unionidC is a TOP
homeomorphism ofZ0 unionC andZ-3 unionC fixingC POINTWISE. In particular
the native trivial fiber capSigma2xD2 gives homeomorphic capped total
spaces with that regular fiber neighborhood fixed. This is neither
an isomorphism of fibrations nor a theorem for every originalW_n.

Independent algebra replay imports no producer, inverse, Smith or equation
solver. It checks normalized bar dimensions8,64,512 and exact equations
d2s1=I8, d3s2+s1d2=I64, d2d3=0 overF2. Four cubic evaluations at the
projectiveF3 points give an integer determinant-1 frame and both inverse
products. Seven bad cases include altered contractions and an invertible
but WRONG source frame; a valid alternate contraction obtained by adding
a nonzero boundary is ACCEPTED. Deterministic witness/log contain only
these algebraic gates, not encoded normal bordisms, surgery, homeomorphisms
or Lean geometry. Primary PDF versions/hashes are locked in the report.

## 100. Relative smooth s-cobordism and finite interior stabilization

reports/MATSUMOTO_RELATIVE_SMOOTH_STABILIZATION.md proves an ORDINARY
smooths-cobordism between the ACTUAL Z0 andZ-3, retaining their ORIGINAL
smooth structures and the given vertical-boundary productYxI. For some
FINITEr>=0 there is also a diffeomorphismZ0#rH ->Z-3#rH, H=S²xS²,
identity on a native boundary COLLAR. No numerical bound, r=0, r=1 or
unstabilized cancellation is asserted. Source geometry, upstream arithmetic
and ordinary proofs still await specialist review; none is Lean geometry.

General sufficient principle: for a boundary-identified TOP homeomorphism
psi:M->N of compact oriented SMOOTH four-manifolds, H1(M;F2)=0 permits
the relative smoothing and finite stabilization conclusions. Actual
pi1(Z_s)=C3² gives this vanishing; the previous separate bar replay also
checksH1(G;F2)=0. No new figure encoding or group search is used.

Normalizepsi on a boundary collar by a TOP isotopy relboundary. On the
TOP productW=MxI prescribe the original bottom smoothing, psi-pullback
of the ACTUAL target smoothing on the top, and the fixed vertical product.
These fit near corners, which are rounded. Relative PL extension has its
only obstruction inH4(W,boundaryW;F2)=H1(W;F2)=0 byPL duality.
TOP/PL=K(Z2,3), and PL/DIFF is6-connected, so there are no further
smooth-lift obstructions in dimension5. FQ2013reformattedThm8.7 explicitly
integrates stable tangent lifts RELATIVE to a prescribed boundary smoothing
forn>=5, including four-dimensional boundary here. The product remains
a homotopy cobordism with zero torsion, hence is a SMOOTH s-cobordism.
This is not a smooth product conclusion or a uniqueness-of-smoothing claim.

The tangent-map Casson-Sullivan defect lies inH3(M,boundaryM;F2)
=H1(M;F2)=0. Thus a homotopy of the stable TOP tangent map to a smooth
bundle map exists relcollar. It does NOT itself makepsi a diffeomorphism.
Apply FQThm8.15(2) and the relative open-set clause on printedpp130-131:
the induced sum-stabilization is TOP CONCORDANT relcollar to a
diffeomorphism. The compact SIMPLY-CONNECTED isotopy refinement is not
used forC3². Stabilizing points are locally finite in the compact complement
of the collar, hence finite; target points are the source images, so the
numberr is equal at both ends. No effective bound is obtained.

The concordance gives a relative homotopy to the stabilizedpsi, retaining
its prescribed original algebraic actions and compatible added hyperbolic
summands. Stabilizations are entirely INTERIOR. Therefore gluing the
diffeomorphism toid on ANY fixed compatible SMOOTH capC is smooth and
fixesC POINTWISE; in particular the native regular fiber neighborhood may
remain fixed. Selected interior proper section disks were not prescribed,
so neither matching those disks nor section/fibration isomorphism follows.
This remains a theorem for THIS PAIR, not the full originalW_n family.

The source hash/edition is the one locked inSection99. Relevant complete
PDF pages were visually checked, especially the actual relative boundary
clause and concordance-versus-isotopy distinction. Computational verification
only supports existing algebraic inputs; no finite certificate encodes
smoothing, a smooth cobordism or the resulting stabilized diffeomorphism.

## 101. Canonical section exteriors and the changed boundary hypothesis

reports/MATSUMOTO_SECTION_EXTERIOR_GATE.md supplies an ordinary source/handle
identification of the CANONICAL proper section disk in each actualZ0/Z-3.
It is the cocore of the fiber-cap2handle Delta xD². Drilling replaces the
closed reference fiber bySigma2^1 and retains the SAME16 Lefschetz handles.
The source one-boundary8twist relation is t_delta; independent free-word
action isInn(R), and every positive/negative chain generator fixesR exactly.
The actual16twist lift has exponentTWO, not an arbitrary chosen boundary lift.
Source geometry and ordinary proofs still await specialist review.

In FREE4, the native four vanishing words first eliminatex1=1 and then
x3=x4*x2². Withp=x2,q=x4 both remaining relators areC=p^-1*q*p*q^-1.
The surface relator becomesC*(p*C*p^-1), hence is ALREADY in their normal
closure before capping. Every boundary-fixed conjugated full block has the
same property. Thus refilling the canonical section disk induces a pi1
isomorphism for any such word containing one full block. For THIS actual
pair the extra quotient relation matrices are[[-3,-3,0,0],[3,0,-3,0]] and
[[-3,3,6,0],[3,0,-3,0]]. All entries divisible3 plus a determinant9 minor
prove relation lattice3Z²; both actual exterior groups areC3² and meridians
are trivial. These equal groups are not disk-equivalence certificates.

Attaching the nullhomotopicR2cell gives an UNMARKED homotopy splitting
Z_s equivalentU_s wedgeS² overG, and a split exact sequence
0->pi2(U_s)->pi2(Z_s)->Lambda->0. Its last mapmu_s is intersection with
the labeled lifted cocores, or projection to the9 closing-face coordinates.
Ranks overZ are116,125,9. The existing native integer basis givesmu=(0 I9).
In BOTH pieces a small lift is-e0-e6+e10+e15-e18-e19+e144 in RAWzero-based
2cells; all9 deck translates are exact cycles with the native unit face.
These are cellular chains, not individually exhibited embedded spheres.
Matchingmu is an ADDITIONAL necessary marking equation, not known to hold
for the previous paired comparison. Failure of one chosen map would not
prove no map exists; solving this algebra alone would not match disks.

The drilled boundary isOB(Sigma2^1,t_delta²), notSigma2xS1. Its native
connected9fold cover has pagegenus10 with9 boundaries. Writecg for the
boundary classes andh=R^-2*t for the central mapping-torus circle. Killing
the9 conjugated base circles gives2cg+h=0; the page gives sumcg=0. The
20 handle generators remain free. The10x10 relation matrix[[2I9,1],[1T,0]]
has invariant factors1,1,2^7,18, witnessed by checked unimodular matrices.
ThusH1 of this induced boundary cover isZ20+(C2)^7+C18, NOT torsion-free.
This cover is not the universal cover of the boundary3manifold. Section98's
free-boundary-H1 hypothesis therefore FAILS here; this invalidates direct
reuse of that sufficient proof, not a possible different realization or
disk equivalence. Both examples have this same boundary homology.

The new deterministic witness is separately replayed by a standard-library
checker importing neither producer nor earlier cellular routines. It checks
the two reversible Tietze eliminations with expected states, the boundary
normal-closure identity, source free actions, actual quotient matrices,
a rank28 integer unit minor using only thimble columns, all9 cocore lifts,
and the small boundary diagonalization. Sixteen invalid controls fail;
different valid elimination/cycle witnesses pass. These are algebra checks,
NOT a mechanically encoded handle or ambient-equivalence proof. A redundant
dense116x116 Smith experiment was explicitly terminated after coefficient
growth; it yielded NO evidence or result and is not used. No new Hurwitz
search, unstabilized smooth constancy, all-parameter theorem or novelty claim.

## 102. Section adjoints, primitive augmentation lattice and fiber repair

reports/MATSUMOTO_SECTION_AUGMENTATION_LATTICE.md proves an ordinary exact
reduction of the ADDITIONAL canonical section marking, with separate integer
replay. WithLambda=Z[C3²], N=sumG andnativefiberf_s, mu_s(f_s)=-N and
mu_s vanishes on all20 native boundary sweeps. Thusmu induces an integral
surjectionK_s->Lambda/ZN on the existing unimodular quotient. Its adjoint
is a primitive G-equivariant embedding of the augmentation idealI, with
form-2 times its coefficient dot product. As an integer lattice it is
-2A8, Gram-2(I8+J8). This is an EMBEDDING datum with native labels, not
the isomorphism type of the abstract root lattice. Source/ordinary proofs
remain subject to specialist review, not Lean geometry.

For eachg!=identity the actual classesw_s,g satisfyB_s(w_s,g,v)=mu(v)_g
-mu(v)_identity. New exact lifts in EACH125coordinate model have maximum
coefficient6. B_s*W_s=(D*mu_s)^T andW_s^T*B_s*W_s=-2(I8+J8) are
directly replayed. Primitive left inverse is certified byW_s^T*B_s*Y=I8,
withYthe source columns117..124, rather than a rational or modular rank.
All9 deck labels act byw_g->w_ag-w_a modulo the ACTUAL native radical.
Geometrically these are differences of the9 disjoint lifted(-2)section
spheres, up to the common normal-orientation sign. Fperp/ZF of the closed
covered form isK_s. This explains the Gram without trusting a matrix match.

For any EXISTING native-boundary-fixed paired isometryL:M0->M-3,
its quotient matches the labelled embeddings iffD*mu_-3*L=D*mu_0.
If so, Delta=mu_-3*L-mu_0=N*eta uniquely for an INTEGRAL invariant
covectoreta vanishing onj0R. ThenL'=L+f_-3*eta satisfiesmu_-3*L'=mu_0,
fixes nativeR and retains the entire quotient action. L'=L*(1+f0*eta)
is invertible sinceeta(f0)=0, with inverse shear1-f0*eta. Radical values
preserve the pairing. Conversely fiber repair changes no quotient embedding.
A replayed nonzero actual invariant covector gives a fiber shear that fixes
the boundary and whole quotient but changesmu; equality of embeddings does
NOT make every such original map alreadymu-preserving. Neither relative
firstk preservation nor realization of this correction is asserted.

The exterior reduced lattice is integrally orthogonal to the embeddedI:
ker(mu)/(R intersectker(mu)) equalsiota(I)^perp. The denominator is the
20 native sweeps. Sinceiota(I) is primitive in unimodularK, its orthogonal
complement has the SAME abelian discriminant group, (C2)^7+C18, order2304,
and rank96. This independently recoversSection101's small open-book
boundary calculation, not a result of the canceled dense Smith experiment.
No uniqueness of primitive embeddings or complements follows from this.

Rational character complements have Hermitian rank11/signature(2,9) in
each of the4 nontrivial characters; fixed part is unchanged. The previous
unrestricted unitary approximation theorem did NOT prescribe these lines.
Local marked embedding orbits and their integral stabilizer/conductor image
must be checked before a new global existence claim. Existence of ANY
embedding-matching paired isometry is OPEN, as is a section-controlled
geometric comparison. The old boundary torsion warning remains in force.

Independent replay imports no NEW producer, adjoint/quotient/inverse/Smith
solver, but explicitly SHARES the earlier exact source constructor (and
that constructor's audited unit-minor routines). Eight invalid controls
fail, including wrong labels with the SAME Gram; a different radical-
shifted lift passes. The certificate checks actual adjoints, primitive
pairing left inverse, nativeG actions, small Gram diagonalization and a
nontrivial fiber-shear control. It does not construct a comparison between
the two embeddings, prove a relativek identity or realize disks. No new
Hurwitz search, frozen package, remote write or novelty claim is involved.

## 103. Global normalized section comparison and the retained fixed residue

reports/MATSUMOTO_NORMALIZED_SECTION_COMPARISON.md proves an ORDINARY
GLOBAL pairedGamma-map between the actual normalizedM0/M-3, fixing native
boundary and the FULL normalized section projection. HereGamma=Z+O^4,
O=Z[zeta3]. No map over the ORIGINAL integer group ring is concluded.
The fixed-quotient isometryT can be prescribed iff it preserves the
checked residual characterbeta toC3. Identity in the common fixed frames
is admissible. Source geometry, upstream arithmetic and ordinary proofs
await specialist review; no global matrix or Lean geometry certificate.

Actual new input, independently checked in ALL8 factors: the projected
section generatorv=lambda*u withu INTEGRAL of scaled9h-norm-2. Its exact
lambda content is1. Unitary normu=-2 is a UNIT at3, proving saturation
there; away3 primitivity follows from originalI embedding and the now
flat/maximal group order. Maximal-order extension must not be assumed
to preserve the original primitive embedding without this check.

The trivial normalized section evaluationa has image3Z on the SATURATED
radical, notZ and not the nativefiber's9Z. It yields a genuine fixed-
quotient residuebeta toC3. In BOTH actual frames its row is(0,0,0,0,0,0,0,1)
and the fixed Gram is the SAME. Its value on the other characters is0.
An actual FIXED saturated-radical vector ofvalue-3 is separately checked.
Dropping this residue would invalidate the final radical correction.

Local matching proof: equal unit norms at odd nonsplit places match by
the rank-one mapz->z-b(z,w)/a*w, withw=x-y,a=b(x,w) a unit; plus branch
usesx,-y. The identitya+bar(a)=b(w,w) proves unitarity and inverse via
bar(a). One denominatorc+-b(x,y) is a unit since2c is. Actual plus-branch
controlsx=u,y=zeta*u pass in all8 factors, with exact inverse and form
checks and no3 denominator. Split odd places reduce to a primitive vector
and dual covector with unit pairing underGL. At2, O2/Z2 is UNRAMIFIED
andL2 is unimodular. A primitive norm-2 vector has an isotropic partner
by residue-trace/Hensel lifting, giving a common unimodular2plane. Its
unimodular10-complement is classified by rank over this unramified ring,
by unit-norm splitting and norm surjectivity. No ramifieddyadic assertion.

For each finite place the vector stabilizer contains a unit-norm line
in its orthogonal complement: at3 residue rank7 after removingu; at2
the10-dimensional unimodular complement; elsewhere an11-dimensional
unimodular complement. Quasi-reflections on that line fixu and realize
ALL local norm-one unit determinants, and at3 retain congruenceI modlambda3
when the determinant is1 modlambda3. This is checked INSIDE the vector
stabilizer, not inferred from the unrestricted unitary group.

Global matching: use the previous unmarked globalO-isometry, then a
rational norm-matching map corrected to determinant1 insideu-perp. Local
integral matching maps can also be chosen determinant1 by the stabilizer
argument. Their differences from the rational map lie inSU(u-perp).
Complement rank11/signature(2,9) permits strong approximation away from
infinity. IncludeTWO and every denominator prime in the approximated set;
outside it, integral preservation ofL intersectu-perp extends toL because
normu=-2 is a unit there. This yields a global integral vector-matching
map. Actual source: KirschmerhabilitationThm5.1.3, printedp74, visually
inspected. Use the displayed det1 kernel, not its erroneous codomain+-1.

Lift the4 quotient maps plus an admissible fixedT overGamma by splitting
at the primitive SATURATED radical, which stays fixed pointwise. The
remaining section-map defect has only trivial component3*eta because
beta is retained. A fixed saturated-radical vector ofvalue-3 gives a
square-zero shear removing it; eta annihilates the radical. Thus FULL
normalizedmu agrees, not only its augmentation adjoint. Necessity of the
beta restriction onT is immediate. Neither fiber dividedby9 nor a
normalization with unit radical image is assumed.

Since[GammaM:M] is3-primary, the normalized result gives
ACTUAL native-boundary-and-section marked paired maps overZp[G] forALL
p!=3. At3, descent is STILL OPEN: originalM is the inverse image ofT_s
inGammaM/fGammaM, f=9Z+(lambda3O)^4. A section-preserving normalized map
must carryT0 ontoT-3. The conductor-level image of its FULL marked
stabilizer has not been determined. Even positive descent would leave
relativek and geometric realization, with drilled boundary torsion intact.

New direct replayer imports no new anchor producer or coordinate/inverse
solver; shared earlier exact source routines and oldO-bases are disclosed.
It checks cleared whole-native-coordinate anchor identities modulo the
actual saturated radical, norm/primitivity, residue ranks, commonbeta,
fixed radical correction, and actual rank-one symmetries. Nine malformed
or false controls fail, including a wrong norm-preserving anchor. It
does not mechanize Hensel, strong approximation, global maps, original
conductor descent or geometry. SourcePDFversions/hashes locked in report.

## 104. Actual original mod-three section-marked paired comparison

reports/MATSUMOTO_MOD3_SECTION_COMPARISON.md proves an actual finite-field
matrix theorem in the ORIGINAL unnormalized125-dimensional models: an
invertibleF3-mapA intertwines all9 nativeG=C3² actions, fixes all21 native
boundary columns, preserves the whole intersection form and satisfies
mu_-3*A=mu0 onALL9 section rows. This is not merely a normalized map,
sampled invariant collision or homological action on the original4-generator
fiber. It is not a Z3/integral descent, relativek or geometric theorem.
Source/geometry conventions still require specialist review.

General marked polar lemma: ifL preserves equivariance and both marks,
B0*C=L^T*B1*L, C fixes both marks andC^q=I for an ODDq, then
R=C^((q-1)/2) is an inverse square root andA=L*R preserves all marks
and the pairing. B0C symmetric gives C B0-selfadjoint even whenB0 is
degenerate. Mark retention must be imposed in the ADJOINT stage too;
a marked linear map alone does not make its polar repair marked.

Actual construction uses16 module generators/19 relation columns, with
2000 scalar unknowns for each linear system. First impose relations,
boundary, mu and the8 section adjoints modulo the actual radical; retain
only a paired FREE PROJECTIVE top action. The deterministic solutionL
has rank125. Solve the marked adjoint system next. Its actualC satisfies
(C-I)^10=0, (C-I)^9!=0 andC has EXACT order27. ThusR=C^13 andA=L*C^13.
Discovery coefficient ranks787/1764 and nullities1213/236 are diagnostics,
not independently recomputed by the final replayer. All exhibited matrix
identities and the final theorem ARE independently replayed.

An earlier prescribed ENTIRE oldtop action made a conditional system
inconsistent. Removing top constraints gave a consistent map but the
zero-free-coefficient choice had rank71 and nonunipotent adjoint. These
are failures of prescribed choices, not inequivalence. Allowing thecore
top to change while retaining the paired projective top yields the actual
positive solution above. No random choice or neighboring Hurwitz search.

Independence: replayer imports no new marked-linear, projective, adjoint
or binomial-root producer. It reconstructs actual source cycles, form,
boundary and section from earlier audited exact source/Fox primitives.
It checks BOTH inverse products, ALL9 deck labels, all boundary/section
marks, full form, BOTH intermediate stages, exact nilpotence/order and
finalA=L*C^13 using a DIFFERENT exponentiation algorithm. Nine invalid
controls fail. The old valid paired map is rejected SPECIFICALLY because
it changesmu; a different valid zero-mu radical-shear map is ACCEPTED.
Source primitives are disclosed dependencies, not Lean geometry proofs.

Becausemu has actual coordinates(0 I9), restriction gives an invertible
116-dimensional exterior-kernel map preserving its form and all20
inherited native boundary sweeps. The checker directly verifies those
restriction equations and inverse products. No boundary-pair homotopy
or actual embedded disk consequence follows from these finite matrices.

All isomorphism invariants of THIS complete markedF3[G] paired diagram
now agree, rather than merely the tested filtration profiles. This does
not cover other mod3 operations, relative Postnikov data or geometry.
OriginalZ3 descent remains OPEN: even a lift to mod9 is not asserted.
Next-digit pairing constraints can be linearized in corrections to the
16 generator images, retaining lifted source operators/relations and
mu. Failure to lift ONE residue map would not obstruct every residue map;
successful finite lifts still need a valid precision/lifting theorem.

## 105. Chosen section-marked lift obstruction and review artifacts

reports/MATSUMOTO_SECTION_LIFT_FRONTIER.md certifies that the PARTICULAR
paired markedF3 map ofSection104 has NO paired marked mod9 lift. Actual
higher-precisionG/form/nativej/fullmu data and a complete16-generator,
19-relation presentation give2000 correction unknowns. A dual combination
of5576 rows, support250, has zero gradient and right side1 inF3. This is
THISparent only, NOT all residue maps, Z3/integer nonexistence or geometry.
The independent gradient replayer imports no lift solver;12 bad witnesses
fail and a different valid dual passes. Producer/log regenerate identically.
Discovery rank919 is not independently recomputed or used as the proof.

Changing the residue gives an invertible marked LINEAR mod9 map, but the
chosen adjoint fails. A joint quotient-skew/section/extension solve fails
for its selected quotient (1768unknowns, diagnostic ranks284/864). These
are conditional construction failures, not all-map obstructions. Exact
final equations caught signed-before-uint8 conversion in the new joint
producer; the modular solver also normalizes the whole unit minor instead
of field-style back substitution.72 sampled signed systems passed all
assignments within each, at most729. Earlier replayers use neither solver.

reports/MATSUMOTO_CURRENT_SCOPE_AUDIT.md separates ordinary boundary-
relative homotopy/TOP/stabilizedDIFF arguments, extra section data, the
older independentW-block/closed classifications, and the WITHDRAWN barbell
smooth-constancy argument. Renewed targeted primary-source checks found
no new gap in the examined bridges; they do not independently reprove all
upstream arithmetic or source geometry. review/matsumoto-relative/PAPER.tex
isolates the integral relative-two-type comparison as a standing input.
Its app maps proof dependencies and markings, not source vanishing curves.
Code-level DOM contracts are not browser layout QA or a geometric proof.

reports/SZABO_XIAO_DEGREES_2026_READING.md source-locks2609.34042v1.
Types(6,7),(12,19) have3n-4s=-10,-40, whereas every positive literal
W-product has3n-4s=10a2+40a3+50a4>=0. This elementary invariant excludes
Hurwitz/global-conjugacy equivalence to such products, not other
substitutions or stabilization. It does not verify the source curves,
hexagon transports or the pointed section-lift assertion. No novelty claim.

## 106. Independent integral cellular-head exactness audit

reports/MATSUMOTO_RELATIVE_K_INPUT_AUDIT.md audits the torsion-detection and
relative-class-preserving corrections behind the original paired comparison.
The new direct cellular-head replay checks BOTH encoded complexes over Z[G]
for native G=C3 squared: all nine deck labels, augmentation and chain squares,
two-sided INTEGER inverses for rank8/rank28 minors and the full integer rank
factorization of D2. Primitive image and exactness follow over Z, not just
modulo3. The kernel has rank125. No rank, inverse or normal-form solver is
called in replay; disclosed source-word/Fox routines remain shared inputs.
Eleven bad controls fail, including an integral exact complex with the wrong
deck action, and reordered valid minors pass. Witness regeneration is exact.

The existing ordinary dimension-shifting/Kunneth proof gives H^2(G;M)=0,
H^3(G;M)=C9 and TorH^2(Y;M)=C3^5. Hence TorH^3(BG,Y;M) has exponent dividing27,
and coefficient27 reduction is injective on that torsion. This is not inferred
from Smith invariants alone. The audit finds no new gap in the examined
polar/principal-determinant/deeper-conductor patch arguments; it does NOT
independently certify all geometry/arithmetic, construct a global matrix,
identify canonical section disks or upgrade the theorem. The paper retains
StandingInput1.1 and the earlier all-parameter smooth claim stays withdrawn.

## 107. Paper-first manuscript and navigable expert review app

The user requested paper completion BEFORE review-app work. The paper
checkpoint records the reviewed nine-page manuscript and exact source/PDF
hashes before app revision. Source words and native quotient are explicit.
Input1.1 now lists source/encoded-data hypotheses; Proposition1.2 andSection2
DERIVE the integral relative-k comparison rather than assuming its existence.
The ordinary proof and relativeTheorem1.3 retain those hypotheses. No new
geometric theorem or source-encoding verification is claimed. Section6 has
the finite marked comparison and the prescribed-parent-only lift obstruction.
The appendix maps every finite input to its actual independent replay.

The app now has15distinct selectable claims/17occurrences in3topics, with
paper-page links, source reports, exact evidence and replay commands. Its
builder checks the reviewed paper hashes, reuses the visualization base kit,
and promotes the preview's inner document to a real standalone page. It has
NOsandboxed frame or remote scripts. Repository links are hidden in the
inline host, where their URL base is absent, but retained in the standalone.
Code-level interaction checks cover all46resource-link occurrences and12
replay-command occurrences. All20distinct resources pass local HTTP checks;
the served PDF bytes match the reviewed hash. This is NOT browser layout QA.
Supported browser discovery remained empty on this resumed goal turn.

Manuscript transcription correction: the chosen normalized norm-line
projections are integral at THREE, not asserted globally integral. Their
actual scaled norms need not be global units. Both uses in the manuscript
now retain this qualifier; a negative source control rejects its removal.
This does not change the underlying local determinant/relative-class proof.
The app builder was verified to reject the stale paper source hash, and
the corrected nine-page PDF was fully reviewed before app regeneration.
