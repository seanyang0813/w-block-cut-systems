# Substitution transport resolves the 26-factor pair

## Outcome

The Baykur--Korkmaz type `(22,4)` factorization

```text
hat(W)_6 = W_4 W_1
```

is **pure-Hurwitz equivalent** in `Gamma_2^1` to

```text
W_2 W_3.
```

The ordered replay has 77 elementary moves under the repository's declared
metric: 5 inverse moves followed by 12 and 60 forward moves. It uses no global
conjugation and no chain substitution during the path. The only source input is
the already published 2-chain equality `(t_c1 t_c2)^6=t_c`.

Because all four `W_i` have product `t_delta`, and `t_delta` is central,
`W_1W_4` first block-exchanges to `W_4W_1` in 133 forward moves. Hence the
survey's originally listed pair has the explicit 210-move path

```text
W_1 W_4  ~  W_4 W_1  ~  W_2 W_3.
```

Neither path is claimed shortest.

## The four words

Suppressing `t` from each Dehn twist, Baykur--Korkmaz define

```text
W_1 = e x_1 x_2 x_3 d c x_4,
W_2 = B_0 B_1 B_2 c B_0 B_1 B_2 c,

W_3 = e x_1 x_2 x_3 d (c_1 c_2)^6 x_4,
W_4 = B_0 B_1 B_2 c B_0 B_1 B_2 (c_1 c_2)^6.
```

Write

```text
R = B_0 B_1 B_2 c B_0 B_1 B_2,
P = e x_1 x_2 x_3 d,
Q = x_4,
x = t_c,
E = (t_c1,t_c2)^6,       product(E)=x.
```

Then the published word and the alternative are simply

```text
W_4 W_1 = R E P x Q,
W_2 W_3 = R x P E Q.
```

This is textual source data, not a reconstruction from a drawing.

## Universal block-shuttle lemma

Let `U,V,P` be ordered factor blocks in an arbitrary group and suppose

```text
product(U)=product(V)=H.
```

Then

```text
U P V  ~  V P U
```

by pure Hurwitz moves. If their lengths are `k,n,m`, respectively, one
explicit replay has

```text
n*m + k*m + m*(m-1) + k*n
```

moves. It consists of four standard operations:

1. inverse-exchange `P` and `V`;
2. forward-exchange `U` and `V`;
3. undo the factor-position full twist on the conjugated `V`; and
4. forward-exchange `U` and the conjugated `P`.

At the block level the intermediate conjugations are

```text
U P V
  ~ U V (H^-1 P H)
  ~ (H V H^-1) U (H^-1 P H)
  ~ V U (H^-1 P H)
  ~ V P U.
```

Every displayed block arrow expands to the exact zero-based elementary moves
stored in the certificate; none is used as an unnamed simplification.

For the Baykur--Korkmaz application, `U=E`, `V=(x)`, `P` has five factors,
and `(k,n,m)=(12,5,1)`. The `m(m-1)` phase is empty, leaving

```text
5 + 12 + 60 = 77 moves.
```

## Human proof in one line

The same specialization can be read without block notation:

```text
R E P x Q
  ~ R E x (x^-1 P x) Q
  ~ R x E (x^-1 P x) Q
  ~ R x P E Q.
```

The first arrow moves `x` left across `P`; the second moves `x` left across
the 12-factor word `E`, whose product is itself `x`; the third moves `E` right
across `x^-1Px`, cancelling the conjugation factorwise.

![Substitution transport diagram](substitution_transport.svg)

## Exact certification

Two ordered replay logs are stored:

- [`baykur_korkmaz_w4w1_to_w2w3.json`](../certificates/baykur_korkmaz_w4w1_to_w2w3.json):
  77 moves from the word actually published as `hat(W)_6`;
- [`baykur_korkmaz_w1w4_to_w2w3.json`](../certificates/baykur_korkmaz_w1w4_to_w2w3.json):
  210 moves for the pair originally listed in the repository survey.

Every step records its zero-based position, complete before/after state,
products, and successful checker result. Invalid positions and changed states
are rejected in tests.

The 77-move JSON also generates
[`Huang/Generated/SubstitutionTransport.lean`](../Huang/Generated/SubstitutionTransport.lean).
Lean computes the complete replay in `FreeGroup String` and proves product
preservation. This gives `formal` status to the symbolic 77-move replay; it
does not formalize the mapping class group or the source's 2-chain relation.

The 77-move certificate is checked in the universal presentation

```text
<R,P,Q,x,e_1,...,e_12 | e_1...e_12=x>.
```

Eliminating `e_12` makes this a free group, so reduced free words are faithful
normal forms for exactly the hypothesis used. The 210-move certificate uses
the similarly universal presentation with

```text
product(W_1)=product(W_2)=z,  product(E)=x,  z central.
```

Eliminating `Q`, the last `R` factor, and `e_12` gives `F_23 x Z`. Thus the
checker is not a lossy quotient of `Gamma_2^1`: it proves an identity that
specializes homomorphically to the mapping class group.

## Geometric interpretation

Each product has total `t_delta^2`, type `(22,4)`, 26 critical points, and a
distinguished section of square `-2`. Pure Hurwitz equivalence therefore gives
an isomorphism of the corresponding genus-two Lefschetz fibrations with that
section distinguished:

```text
(X_4,f_4) # (X_1,f_1)  ~=  (X_2,f_2) # (X_3,f_3).
```

The point is not merely commutativity of a fiber sum. The two sides pair
different summands: the 2-chain expansion is transferred from the Matsumoto
summand to the Baykur--Korkmaz summand.

## What is new versus standard

The block-shuttle identity is a standard consequence of the Hurwitz braid
action; Auroux's Lemma 6 records the closely related central-factorization
rules ([Geometry & Topology 9 (2005)](https://msp.org/gt/2005/9-1/gt-v9-n1-p06-p.pdf)).
No novelty is claimed for the abstract lemma. Its value is as a
recognizer and deterministic certificate generator for monodromy
substitutions.

Baykur--Korkmaz publish `W_4W_1` but do not state the comparison with
`W_2W_3`. Exact-expression and type `(22,4)` searches located no prior
classification of this pair. That absence is labeled `conjecture`: it is not a
proof that the application is new to the literature. The safe theorem is the
equivalence itself; a novelty claim should wait for an expert/author check.

## Broader test

This result strengthens the earlier block-transport survey. The same engine
now recognizes two distinct universal patterns:

1. factor-position full twists, which collapse all 16 published
   Sakallı--Van Horn-Morris rotation targets and the marked Matsumoto lift; and
2. equal-product block shuttles, which transfer an arbitrary chain, lantern,
   or other monodromy substitution between repeated occurrences without
   searching.

The next useful literature test is therefore not a deeper BFS. It is to scan
published long lantern/chain manipulations for the literal pattern `U P V`
with `product(U)=product(V)`, and replace each candidate calculation by the
four-phase replay above while keeping any figure-dependent identification
separate.
