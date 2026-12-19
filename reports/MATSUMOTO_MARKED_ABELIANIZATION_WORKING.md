# Marked generated-image abelianization: discovery checkpoint

Update: the full presentation and integer-containment replay now pass
independently, including the SAME actual conjugator's factor-class
transport. The current theorem is in [the marked abelianization
report](MATSUMOTO_MARKED_ABELIANIZATION.md). The pending statements below
are retained as the historical discovery checkpoint.

Date: 2026-10-20. **Not yet independently certified.** This is an adjacent
probe after the integral cubic subgroup-image collision, not a Hurwitz or
geometric theorem and not part of the publication snapshot.

For a tuple generating K, Hurwitz moves preserve the multiset of its
classes in K_ab: conjugation disappears and the two entries are swapped.
Simultaneous conjugation transports that marked abelian group. Thus this
retains tuple data discarded by the unmarked generated subgroup. It is
not the homology action on the surface.

`tmp/matsumoto_marked_abelianization_probe.py` abelianizes the complete
source/module presentation on the eight original generator types. It
then follows actual cubic basis-from-origin expressions to get the free
word exponent vectors of the final 44 kernel generators. Source relator
lifts give relations r_i-E_top*c_i; signed kernel actions give
E_top*(I-A_x). Zero cubic relators must be retained as well.

Discovery output: the two marked relation lattices agree literally,
without a permutation, at BOTH class two and class three. At class two
the output is Z^2 plus cyclic torsion of orders 2,2,8. At class three
the proposed quotient is Z^4 plus cyclic torsion of orders 2,4,4, with
the common relation basis (columns)

```text
[-1,  0,  0,  0]
[ 0, -4,  0, -2]
[ 0,  0, -4, -2]
[ 0,  0,  0, -2]
[ 1,  0,  0,  0]
[ 0,  4,  0,  2]
[ 0,  0,  4,  2]
[ 0,  0,  0,  2]
```

Because each generator type occurs twice in the actual factorization,
literal equality on the eight types would also identify the displayed
sixteen-entry abelianized factor multiset. This is stronger than matching
abstract Smith factors, but weaker than internal conjugacy classes or a
Hurwitz orbit.

Next gate: independently audit the lifted extension presentation and
produce both integer containments for the proposed relation lattices.
Do not call this invariant blind until those checks pass. If it passes,
freeze marked abelianization at these levels and move to nonabelian
factor-conjugacy/peripheral information, not more tests of the same lattice.
