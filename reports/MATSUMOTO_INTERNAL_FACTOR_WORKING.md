# Internal factor conjugacy: first positive cubic probe

Update: the B_0 witness and the complete seven-class displayed profile
now pass the production independent replay. Four positive ambient
factor-class matches are also recorded. See the [current report](MATSUMOTO_INTERNAL_FACTOR_CLASSES.md).
The integration-pending statements below describe the older checkpoint;
the four beta/gamma ambient matches remain unresolved.

Date: 2026-10-20. Exploratory positive witness, not a complete internal
conjugacy classifier and not part of the publication snapshot.

After marked abelianization coincides, the next invariant is the multiset
of internal factor-conjugacy classes in the generated image group. This
is finer than its abelianized factor classes. Any obstruction must still
respect all allowed ambient conjugators; failure for one candidate is
not a complete Hurwitz obstruction.

The two B_0 occurrences are literally equal in each class-two mixed image.
At class three they remain equal for K_0 but differ by a nonzero top
origin for K_1. The latter equality failure is NOT a conjugacy obstruction.
The kernel-only solver for (I-Ad_B0)n=seed reported an integer-preimage
failure; no independent negative dual was produced or is claimed here.

A positive actual word using a source centralizer lift resolves the
question for this pair of factors. Let u=[J,B_0] with J=B_0 B_1 B_2 c,
and let T_j be the 44 actual top-kernel basis words for K_1 in the audited
integral cubic certificate. Then the probe checks

$$
k B_0 k^{-1}=(PR)B_0(PR)^{-1},\qquad
k=\left(\prod_j T_j^{n_j}\right)u^3,
$$

where

```text
n = [0,0,0,0,2,5,-5,-2,-8,-5,2,2,-2,0,-5,4,0,-2,1,2,
     0,-1,-3,2,1,3,0,3,0,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0].
```

The basis-word product is actual because all T_j have independently
replayed actual-origin expressions. The calculation retains the full
inverse arc. The dense and independent sparse Magnus implementations
both replay the displayed equality. This is a positive internal image
conjugacy witness, not a Hurwitz path or original geometric equality.

Reproduce after auditing the pinned input:

```bash
make matsumoto-integral-three
uv run python tmp/matsumoto_internal_b0_probe.py
```

The small probe is not yet integrated into the production malformed-
certificate tests. It pins the exact input artifact hash and stores the
positive recipe; the current full regression's scope remains the completed
marked-abelianization package. The next distinct task is the remaining
factor classes, or full Birman/peripheral data—not a repeated B_0 search.

In fact the marked abelianization already separates every other displayed
type: its exact partition is {0,4},{1},{2},{3},{5},{6},{7}. Distinct
abelianized classes cannot be internally conjugate. Together with the
positive B_0 probe this yields seven internal conjugacy classes among
the displayed sixteen entries in EACH cubic image, with multiplicities
(4,2,2,2,2,2,2). This is a consequence of the positive probe, not a
classification of all conjugacy classes in either group. Packaging this
deduction into the production independent replay is still a next gate.
The remaining substantive question is whether an allowed ambient
conjugator matches the nonabelian factor classes across the two groups,
not whether the already abelian-distinct displayed types can merge.

General caution: the full set of internal conjugators can project to the
entire lower centralizer. Testing only the extension kernel omits the
lift-defect terms of those lower centralizer elements. A failed restricted
linear solve cannot replace that centralizer analysis.
