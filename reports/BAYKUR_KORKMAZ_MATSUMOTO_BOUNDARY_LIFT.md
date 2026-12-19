# What the boundary-sensitive `B_6` distinction means

## Conclusion (updated after the pure-Hurwitz audit)

The reconstructed Baykur--Korkmaz word and Korkmaz's Matsumoto word do **not**
differ by a central full twist or by a boundary Dehn twist.  Their total
products are already equal in faithful `B_6`: both are

```text
z = (12345)^6.
```

The distinction is factorwise.  With the displayed order fixed, the four
factors in the second half differ by nontrivial, noncentral elements of the
capping kernel.  Modulo the disk full twist these elements are even point
pushes of the capped point at infinity.  Geometrically, this is marked
boundary/section-position data that disappears when the two boundary
components are capped and their centers are forgotten.

This fixed-presentation distinction is **not** a marked-fibration invariant.
The follow-up audit proves

```text
M = A A,                    R = A (H A H^-1),
H = product(A) = Delta,     H^2 = z,
```

and supplies a replay from `R` to `M` using twelve inverse Hurwitz moves.  Thus
the two section-bearing lifts are pure-Hurwitz equivalent, without global
conjugation or a permutation of the boundary components.  See the
[marked-lift equivalence report](MARKED_LIFT_EQUIVALENCE.md) and its
[certificate](../certificates/baykur_korkmaz_matsumoto_marked_equivalence.json).
Together with the closed depth-6 frontier this gives `7 <= d <= 12`; the exact
distance is not claimed.

## The two words

Write a digit `i` for the positive Artin generator `sigma_i`, concatenate for
left-to-right multiplication, and put `x^y = y x y^-1`.  Define

```text
q_0 = 1234,       B_0 = 5^(q_0)
q_1 = 1123,       B_1 = 4^(q_1)
q_2 = 2112,       B_2 = 3^(q_2)
c_L = (21)^6,     c_R = (54)^6.
```

Korkmaz's symmetric Matsumoto lift is

```text
M = (B_0, B_1, B_2, c_L, B_0, B_1, B_2, c_L).
```

For the reconstructed Baykur--Korkmaz lift, let

```text
psi = (454)^-1,
a_j = 12 (4512)^j,
b_j = (12)^-5 (4512)^(j+3),                 j = 0,1,2,
A_j = 3^(psi a_j),
D_j = 3^(psi b_j).
```

Exact Artin equality gives `A_j=B_j`, `psi c_L psi^-1=c_L`, and
`psi c_R psi^-1=c_R`, so the reconstructed endpoint is

```text
R = (B_0, B_1, B_2, c_L, D_0, D_1, D_2, c_R).
```

The literal signed-generator lists, without these abbreviations, are in the
[deterministic audit](../search/baykur_korkmaz_matsumoto_boundary_lift.json).
The 111 operations that reconstruct `R` from the five-chain word are a
separate ordered replay log in the
[rewrite certificate](../certificates/baykur_korkmaz_matsumoto_rewrite.json).

## The map and its kernel

The double cover of the six-punctured disk branched over its punctures is a
genus-two surface with two boundary components.  The project uses

```text
ell : B_6 = Mod(D^2,{1,...,6})  ~=  SMod(Sigma_2^2),
ell(sigma_i) = t_i,

q = cap o ell : B_6 -> Mod(Sigma_2)=H_2,
```

where `cap` fills both boundary components and forgets the two cap centers.
In the five-chain presentation, set

```text
r = 1234554321,             z = (12345)^6.
```

The Birman--Hilden presentation gives the precise kernel

```text
ker(q) = normal_closure(r^2, z, [sigma_1,r]),
q(r) = iota,
```

where `[a,b]=aba^-1b^-1` and `iota` is the genus-two hyperelliptic
involution.  The project checks `q(r)` by its `-I_4` homology action and checks
all three displayed normal generators as identities in the paired exact
closed-genus-two model.

There is a useful intermediate Birman exact sequence:

```text
B_6/<z> ~= Mod(S^2;{1,...,6},infinity)_infinity
                    |
                    | forget infinity
                    v
             Mod(S^2;{1,...,6}).
```

Its kernel is `pi_1(S^2-{1,...,6},infinity) ~= F_5`.  A meridian maps upstairs
to `iota`; therefore `ker(q)/<z>` is the even subgroup of this point-pushing
kernel.  This is why killing only the central element `z` does not remove the
observed distinction.

## The exact difference

There is no nontrivial single total-product difference:

```text
product(R) product(M)^-1 = z z^-1 = 1          in raw B_6.
```

The exact comparison of ordered factorizations is instead the relative tuple

```text
kappa_i = R_i M_i^-1.
```

For `i=0,1,2,3`, `kappa_i=1` in `B_6`.  The remaining components are exact by
the definitions of `D_j,B_j,c_L,c_R` above.  Their induced automorphisms of
`F_5` are common inner conjugations by the following reduced words:

| zero-based `i` | exact component | inner word `gamma_i` | result |
|---:|---|---|---|
| 4 | `D_0 B_0^-1` | `x_5^-1 x_4^-1 x_3^-1 x_2^-1 x_1^-2` | nontrivial, noncentral, in `ker(q)` |
| 5 | `D_1 B_1^-1` | `x_5 x_1 x_2^-1 x_1^-1` | nontrivial, noncentral, in `ker(q)` |
| 6 | `D_2 B_2^-1` | `x_4 x_1 x_2 x_3^-1 x_2^-1 x_1^-1` | nontrivial, noncentral, in `ker(q)` |
| 7 | `c_R c_L^-1` | `(x_1 x_2 x_3)^-2` | nontrivial, noncentral, in `ker(q)` |

Every assertion in this table is checked by the faithful Artin action, exact
sphere equality, the paired closed-genus-two checker, and a direct generator
that fails to commute with the component.  In particular, if
`rho_j=p_j r p_j^-1`, with `p_j=(j-1)(j-2)...1`, then

```text
kappa_4 = rho_6 rho_1^-1,
kappa_7 = (54)^6 (21)^-6.
```

Because multiplication is noncommutative, the `kappa_i` themselves should
not be multiplied naively.  If `P_i=M_0...M_(i-1)` and
`e_i=P_i kappa_i P_i^-1`, then the exact ordered cocycle closes:

```text
e_0 e_1 ... e_7 = 1.
```

This is the factor-level form of equality of the two raw `B_6` totals.

## Geometric interpretation

Let `C_L` and `C_R` be the disk curves enclosing branch points `{1,2,3}` and
`{4,5,6}`.  They determine different isotopy classes after the disk boundary
is capped **while the cap point remains marked**.  Once that point is
forgotten, they are the same `3+3` curve on the six-punctured sphere.  Hence

```text
kappa_7 = T_(C_R)^2 T_(C_L)^-2
```

is an even point push downstairs.  On the branched cover it is

```text
ell(kappa_7) = t_(c_R) t_(c_L)^-1,
```

where `c_L` and `c_R` become isotopic after both boundary components are
capped.  This gives a concrete geometric witness for the mechanism seen in
all four nontrivial components.

The fixed-coordinate statement supported by this audit is:

> **Boundary-lift proposition.** In the fixed five-chain convention, `R` and
> `M` are distinct ordered positive factorizations of the same boundary
> multitwist `t_delta+ t_delta-` in `SMod(Sigma_2^2)`.  They cap factorwise to
> the same ordered factorization in `Mod(Sigma_2)`.  Their relative tuple is a
> noncentral even point-pushing cocycle, with final component
> `t_(c_R)t_(c_L)^-1`.  Thus their distinction is noncentral marked-coordinate
> data and does not change the section squares `(-1,-1)`.

The later pure-Hurwitz audit strengthens and completes the
interpretation: the whole relative tuple consists of commutators `[H,A_j]` and
is removed by an explicit twelve-move Hurwitz full twist on the second factor
block. It is therefore
presentation-level, not an invariant of the marked section pair.

The first three sentences are `exact_external` computations once the textual
chain convention is fixed.  The point-pushing and section statements use the
standard Birman--Hilden and monodromy/section correspondences.

![Capping-kernel diagram](b6_boundary_lift_geometry.svg)

## What is standard and what was not found in the literature

- Korkmaz constructs Matsumoto's relation by lifting a braid relation and
  projecting to the closed hyperelliptic mapping class group
  ([arXiv:math/0103135](https://arxiv.org/abs/math/0103135)).
- Baykur--Korkmaz start from the two-boundary five-chain relation and say that
  their conjugated factorization is **a lift** of Matsumoto's factorization;
  they do not assert uniqueness of that lift
  ([arXiv:1510.00089](https://arxiv.org/abs/1510.00089)).
- Boundary Birman--Hilden lifting and the intervening braid/sphere quotients
  are standard
  ([Ghaswala--McLeay, arXiv:1804.10609](https://arxiv.org/abs/1804.10609)); the
  exact hyperelliptic presentation used for the kernel is also standard
  ([Endo--Kamada, arXiv:1508.07687](https://arxiv.org/abs/1508.07687)).
- A factorization of a boundary multitwist records sections, and the boundary
  exponents give their self-intersections.  This is the standard framework in
  the section and multisection literature
  ([Baykur--Hayano, arXiv:1309.2667](https://arxiv.org/abs/1309.2667)).
- Hamada explicitly studies several lifts and several maximal sets of
  `(-1)`-sections of the Matsumoto--Cadavid--Korkmaz fibration
  ([arXiv:1610.08458](https://arxiv.org/abs/1610.08458)).  Thus nonuniqueness of
  section-bearing lifts is already known in principle.

A targeted search of these primary sources did not locate the particular
four-component point-push cocycle above. Its explicit decomposition is a
project computation; no claim is made that it is literature-new. Baykur--Hayano's
precise marked-fibration equivalence theorem
([arXiv:1504.03051](https://arxiv.org/abs/1504.03051)) confirms that the
12-operation replay uses the strongest pure-Hurwitz equivalence relation.

## Secondary 26-factor pair

The point-push tuple above is explicitly destroyed by pure Hurwitz
equivalence, so it cannot distinguish the `W_1W_4` versus `W_2W_3` pair.
That pair has since been resolved by an independent structural argument:
`W_4W_1 ~ W_2W_3` in 77 pure Hurwitz moves, and `W_1W_4 ~ W_2W_3` in 210.
See
[`SUBSTITUTION_TRANSPORT_EQUIVALENCE.md`](SUBSTITUTION_TRANSPORT_EQUIVALENCE.md).
