# Exact representation comparison

## Decision

The primary `S_{0,6}` engine is **flipper 0.15.6** using its direct `SB_6`
surface. The independent secondary engine is an exact Artin action of braid
words on reduced free-group words. Section 5 uses the particularly simple
fixed-puncture chart `B_5`; general six-puncture checks require an explicit
outer-action quotient and must never be replaced by raw `B_6` equality.

This choice was made only after separate paper-transcription, flipper/Sage, and
Lean-kernel investigations had all reported. It is conditional on two gates:

1. an explicit multiplication/handedness calibration against the convention
   in `docs/MATHEMATICAL_SPEC.md`; and
2. independent combinatorial transcriptions of every figure-only curve.

The sphere model alone is not a faithful model of `Mod(Sigma_2)`: the
hyperelliptic involution is its kernel. Full genus-2 checks must additionally
track an integral homology action or an equivalent rigorously justified
central bit.

## Environment status

- Python 3.11.8 is available.
- SageMath and GAP are not installed in the development environment.
- flipper was initially absent; version 0.15.6 is the pinned target.
- The secondary Artin implementation is dependency-free Python so that exact
  Section 5 checks do not depend on a large Sage installation. Its conventions
  are cross-referenced to the Sage 10.8 braid-group API and can be rerun in
  Sage when available.

## Side-by-side comparison

| Criterion | flipper `SB_6` | Braid word + faithful Artin action |
|---|---|---|
| Exact object | Integral lamination coordinates on a fixed ideal triangulation; mapping classes are flip/isometry encodings | Signed Artin-generator words evaluated as automorphisms of an exact reduced free group |
| Curve equality | Literal coordinate equality on one triangulation | Equality of stored path/conjugator descriptions or equality of the induced twists; there is no canonical curve word without a chosen chart |
| Mapping-class equality | `Encoding.__eq__` checks images of key curves; `Encoding.identify()` supplies stable exact identifying data | Faithful and exact in raw `B_n`; exact sphere equality needs the quotient described below |
| Half-twists | `lamination.encode_halftwist(k)` for a twice-punctured-disk curve | `b sigma_i b^-1` for an arbitrary encoded arc |
| Dehn twists | `lamination.encode_twist(k)` | A conjugate of the appropriate full twist; a genus-2 separating factor descends to the square of the quotient-curve Dehn twist |
| Sphere handling | Native genus-zero, six-puncture surface; sphere relations are imposed | Raw `B_6` is a punctured-disk group and is too large; project to an outer action on the sphere group |
| Central elements | Native sphere equality kills the relevant spherical relations | The quotient layer must explicitly distinguish disk full twists, sphere relations, and the genus-2 hyperelliptic lift |
| Search key | Canonical tuple derived from `encoding.identify()`; never Python's process-dependent integer hash | Exact automorphism tuple in raw `B_n`; a canonical `Out(F_5)` search key is deferred until its normalization is proved |
| Figure encoding | Compact 12-integer vectors, exact once supplied | Human-auditable above/below/winding path or ambient braid words |
| Main risk | Upstream left/right terminology is inconsistent, so names alone cannot set handedness | A raw braid comparison produces false negatives for equal sphere mapping classes |

## A. flipper on `S_{0,6}`

The concrete surface is loaded as

```python
surface = flipper.load("SB_6")
triangulation = surface.triangulation
```

The pinned upstream construction has genus zero, six vertices, eight ideal
triangles, and twelve lamination coordinates. It supplies six adjacent
two-puncture curves and six cyclic adjacent half-twist mapping classes.

Required exact API operations are:

```text
T.lamination(coordinate_vector)  construct an exact curve/lamination
L.encode_halftwist(k)            encode a half-twist power
L.encode_twist(k)                encode a Dehn-twist power
f(L)                             exact image of a lamination
L1 == L2                         exact coordinates on a common triangulation
f == g                           exact mapping-class equality
f.is_identity()                  exact identity test
f.identify()                     stable identifying tuple for hashing
```

### Calibration gate

Method names and docstrings are not accepted as evidence of handedness. The
adapter must check, in the project's convention,

```text
H(a)^2 = T(boundary N(a))
T(f(c)) = f T(c) f^-1
(f g)(c) = f(g(c))
```

and compare an oriented adjacent half-twist with the secondary Artin action.
Only the adapter that passes this calibration may be called `right_half_twist`
or `right_dehn_twist`.

### Encoding Huang's curves

- A nonseparating genus-2 curve projects to an arc. flipper represents the
  boundary of a regular neighborhood of the arc as a twice-punctured-disk
  lamination, from which `encode_halftwist` is constructed.
- A separating genus-2 curve projects to a `3+3` closed sphere curve. The
  corresponding genus-2 twist acts downstairs as the **square** of the sphere
  Dehn twist.
- Every accepted manual curve record retains its twelve coordinates, type,
  puncture partition/endpoints, provenance, and an independent braid/path
  word. Rendering back is an audit aid, not a proof by appearance.

## B. braid words and the Artin action

For the punctured disk, the right Artin generator acts on
`F_n=<x_1,...,x_n>` by

```text
x_i     |-> x_i x_{i+1} x_i^-1
x_{i+1} |-> x_i
x_j     |-> x_j                 (j != i,i+1).
```

Exact free reduction makes the automorphism tuple a faithful equality check
for `B_n`. The project implements this formula directly and can optionally
cross-check it with Sage's `BraidGroup(n)` right action when Sage is present.

### Why raw `B_6` is not the sphere group

The six-puncture sphere imposes, in addition to braid/commutation relations,
the spherical relation

```text
r = 1 2 3 4 5 5 4 3 2 1 = 1
```

and the full-twist relation

```text
z = (1 2 3 4 5)^6 = 1.
```

Therefore exact inequality in `B_6` does not imply inequality in
`Mod(S_{0,6})`.

For a complete sphere checker:

1. evaluate the `B_6` Artin action on `F_6`;
2. impose `x_1...x_6=1` and eliminate `x_6`, obtaining automorphisms of `F_5`;
3. compare the resulting automorphisms in `Out(F_5)`, i.e. modulo one common
   inner conjugation.

Dehn-Nielsen-Baer supplies faithfulness on the peripheral-class-preserving
image. Equality testing may be implemented before a canonical outer-class
hash; search must not hash a noncanonical representative.

### Fixed-puncture specialization for Section 5

All Section 5 words use only generators `1,...,4`, so the sixth point is fixed:

```text
Stab(p_6) = B_5 / <Delta_5^2>,
Delta_5^2 = (1 2 3 4)^5.
```

Most displayed Section 5 equalities already hold in raw `B_5` and are checked
by the faithful Artin action. A quotient-only step must be explicitly named.
The exponent sum of `Delta_5^2` is 20, so a proposed central difference has a
uniquely determined power before the exact raw-braid check.

## Genus-2 central ambiguity

Birman-Hilden gives the exact sequence

```text
1 -> <iota> -> Mod(Sigma_2) -> Mod(S_{0,6}) -> 1.
```

Thus a sphere checker cannot distinguish `g` from `g iota`. In the Section 5
chain chart, `Delta_5^2=(1234)^5` lifts to the hyperelliptic involution, while
`(1234)^10` is the capped 4-chain identity. Quotienting by `Delta_5^2` is right
downstairs but too aggressive upstairs.

The implemented faithful genus-2 pair is

```text
(exact S_{0,6} mapping class, exact integral H_1(Sigma_2) matrix).
```

The central involution acts by `-I` on homology, so the second component detects
the kernel missed by flipper. The component is implemented and calibrated for
words in the chosen five-chain chart. Results derived from paper figures still
retain an explicit lift assumption because the software does not independently
construct those branched-cover lifts.

## The exact two-boundary capping map

For the Matsumoto and Baykur--Korkmaz boundary lifts, the relevant source is
not merely the six-punctured-sphere group. The double branched cover of the
six-punctured disk is `Sigma_2^2`, and boundary Birman--Hilden theory gives

```text
ell : B_6 = Mod(D^2,{1,...,6}) ~= SMod(Sigma_2^2),
ell(sigma_i)=t_i.
```

The project comparison map is

```text
q = cap_(delta_+,delta_-) o ell : B_6 -> Mod(Sigma_2)=H_2,
```

where capping includes forgetting the two cap centers. With
`r=1234554321`, `z=(12345)^6`, and `[a,b]=aba^-1b^-1`, the standard
hyperelliptic presentation gives

```text
ker(q) = normal_closure(r^2, z, [sigma_1,r]),    q(r)=iota.
```

The intermediate quotient `B_6/<z>` retains the capped point at infinity.
Forgetting it has the Birman point-pushing kernel
`pi_1(S^2-{1,...,6}) ~= F_5`; the kernel of `q`, modulo `z`, is its even
subgroup. Consequently, raw `B_6` differences killed by the paired closed
model need not be central. The exact Matsumoto audit and a concrete
separating-curve witness are documented in
[`reports/BAYKUR_KORKMAZ_MATSUMOTO_BOUNDARY_LIFT.md`](../reports/BAYKUR_KORKMAZ_MATSUMOTO_BOUNDARY_LIFT.md).

The capping-kernel tuple is not even invariant under pure Hurwitz equivalence.
Exact raw-`B_6` identities give `M=A*A` and `R=A*(H*A*H^-1)` for
`H=product(A)=Delta`, and the factor-position Hurwitz full twist on the second
copy of `A` identifies the two in twelve moves. The complete
transformation-law and candidate-invariant audit is in
[`reports/MARKED_LIFT_EQUIVALENCE.md`](../reports/MARKED_LIFT_EQUIVALENCE.md).

## Compact faithful raw-braid verification (2026-10-20)

The literal-word Matsumoto certificates use `DiskBraidSphereModel(6)`:

```text
B6 -> Mod(S0,7) x Z,
beta -> (sphere class fixing the seventh puncture, exponent sum).
```

This map is faithful. The sphere projection kills precisely the central
full twist, whose exponent is 30, so the integer coordinate recovers any
missing central power. It is not the coarser closed genus-two/S0,6 map.
This avoids expanding enormous free-group images of short braid words.
The exact Artin model remains available, with bounded action caching and
the two-image right-multiplication formula checked against generic free-group
substitution. Cache changes alone did not make the first new certificate
generation practical; the compact faithful representation was necessary.

Calibration compares sphere-plus-exponent partitions with faithful Artin
partitions on 1,072 reduced short inputs. Negative controls retain both the
full center and an exponent-zero noncentral relation killed by closed
capping. The separate word replayer verifies all local operations, recorded
states and products as literal freely reduced words, and checks initial
total product and final endpoints with fresh SB7 code plus exponent sum.
It has no producer/model imports but shares external flipper, and is not
stdlib-only. See `reports/MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md` for
the proof/model boundary and the resource-terminated runs.

## Search policy

- Primary search state: tuple-form flipper identifiers for the ordered factors.
- Secondary verification: Artin action for each candidate edge/endpoint where
  an exact braid/path encoding exists.
- No Python integer `hash()` values are serialized as canonical states.
- No outer-action object is used as a search key until simultaneous-inner-
  conjugacy normalization is proved.
- A figure-derived state is admitted only after its coordinate and braid/path
  encodings pass the independent transcription gate.

## Sources consulted

- [flipper documentation](https://flipper.readthedocs.io/en/latest/)
- [flipper `SB_n` construction](https://github.com/MarkCBell/flipper/blob/master/flipper/load.py)
- [flipper mapping-class equality](https://github.com/MarkCBell/flipper/blob/master/flipper/kernel/encoding.py)
- [flipper twist implementation](https://github.com/MarkCBell/flipper/blob/master/flipper/kernel/lamination.py)
- [Sage braid groups](https://doc.sagemath.org/html/en/reference/groups/sage/groups/braid.html)
- [Karoui-Vershinin, spherical braid/mapping-class presentations](https://arxiv.org/abs/0902.1178)
- [Bigelow-Budney, faithful genus-2 representations](https://arxiv.org/abs/math/0010310)
- [Ghaswala--McLeay, boundary Birman--Hilden theory](https://arxiv.org/abs/1804.10609)
- [Endo--Kamada, hyperelliptic mapping-class presentation](https://arxiv.org/abs/1508.07687)
- [Hamada, section-bearing lifts of the Matsumoto--Cadavid--Korkmaz relation](https://arxiv.org/abs/1610.08458)
- [Baykur--Hayano, Hurwitz equivalence with marked multisections](https://arxiv.org/abs/1504.03051)
- [Bell--Margalit, Braid groups and the co-Hopfian property, extra-puncture stabilizer](https://arxiv.org/pdf/math/0403145v2)
