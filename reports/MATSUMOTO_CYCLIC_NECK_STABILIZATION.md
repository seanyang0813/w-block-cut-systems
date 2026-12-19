# Cyclic fundamental groups and infinite fiber-preserving prime cut systems

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`); specialist review outstanding. Exact source-word
and symbolic matrix controls are separate from the geometry, which
is NOT formalized in Lean. This improves the earlier tailored
stabilization examples, not the abstract Hurwitz absorption lemma.
No novelty or arbitrary ambient-diffeomorphism claim is made.

## 1. Statement and exact words

Keep the source-locked Matsumoto tuple $F=(B_0,B_1,B_2,c)^2$,
$c=(21)^6$, $d=(43)^6$, $z=(12345)^6$, and put

$$q=(12345)^2,\quad \tau_k=4^k3q,\quad R_k=F^{\tau_k},
\quad W_n=F F^{d^n},\qquad k,n\in\mathbb Z.$$

Negative powers are inverse right twists. Conjugation is always
$F^h=hFh^{-1}$. Define the fixed sectioned fibration $\mathcal X_k$
by $F^2R_k$, with the two sections supplied by the actual
$B_6\hookrightarrow\Gamma_2^2$ boundary lift.

**Theorem, using the retained $W_n$ classification.**

1. For every $k,n\in\mathbb Z$, there is a pure-Hurwitz equivalence
   $$\boxed{W_n R_k\sim_H F^2R_k}\tag{1}$$
   in raw $B_6$. It preserves the two distinguished sections.
2. $\mathcal X_k$ has type $(18,6)$, two sections of square $-3$,
   and
   $$\boxed{\pi_1(\mathcal X_k)\cong\mathbb Z/(3-k)\mathbb Z.}\tag{2}$$
   Here $\mathbb Z/0\mathbb Z=\mathbb Z$; sign does not change a
   nonzero finite cyclic group. Every cyclic group is obtained by
   taking $k=3-r$, $r\ge0$.
3. For EACH fixed $k$, this ONE fibration has infinitely many
   pairwise inequivalent individual fiber-sum necks, and infinitely
   many pairwise inequivalent complete prime cut systems with THREE
   Matsumoto summands. Equivalence here means an ambient diffeomorphism
   that is fiber-preserving and preserves base and fiber orientations.
   It need not preserve the sections.

Here fiber-preserving means $f_k\circ\Phi=\psi\circ f_k$ for
an orientation-preserving base diffeomorphism $\psi$, with $\Phi$
also preserving regular-fiber orientations. All the displayed systems
have the SAME multiset of three mutually isomorphic prime summands;
their inequivalence is in the embedded cut data, not summand-type profiles.

In particular $k=2$, with

$$\tau_2=443(12345)^2,$$

gives a SIMPLY CONNECTED fixed type-$(18,6)$ example. This does not
assert inequivalence under arbitrary ambient diffeomorphisms or
classify all decompositions of $\mathcal X_k$.

The [marked-complement follow-up](MATSUMOTO_CYCLIC_SURGERY_COMPLEMENT.md)
explains the variation as surgery in one fixed torus complement, proves
that complement's full fundamental group is infinite cyclic, and identifies
the framed peripheral images and the integral class of each surgery core.
It does not strengthen the equivalence category of the cut-system theorem.

A DIFFERENT fixed three-block fibration, formed by replacing the duplicate
$F$ with a block containing $4$, supports the stronger
[ambient prime-cut theorem](MATSUMOTO_INFINITE_AMBIENT_PRIME_CUTS.md).
That proof varies $k$ before stabilization and uses actual cut-piece
fundamental groups; it does not classify arbitrary ambient cuts of the
individual $\mathcal X_k$ considered here.

## 2. Why the stabilizing factor still contains exactly $d$

The consecutive-chain shift in actual $B_6$ gives
$q1q^{-1}=3$, $q2q^{-1}=4$, so $qcq^{-1}=d$.
The braid $d=(43)^6$ is central in the three-strand subgroup on
$3,4$. Thus BOTH $3$ and $4$ commute with $d$, and

$$\tau_k c\tau_k^{-1}=d\qquad\text{for ALL integers }k.\tag{3}$$

The two $c$ occurrences in $F$ become actual $d$ occurrences in
$R_k$. Its product is still $z$, since $z$ is central.
There is no curve identification inferred from a figure.

The [previous tailored-absorption proof](MATSUMOTO_FRESH_AUDIT_AND_FOLLOWUP.md#4-one-prescribed-matsumoto-summand-erases-the-original-exponent)
applies unchanged. For a central-product block $A$, crossing a factor
$d$ to the left and back strips one conjugating $d$ from $A^{d^n}$.
Each crossing expands into $|A|$ elementary Hurwitz moves. Rotate
$R_k$ cyclically to expose its $d$, strip all signed powers and
undo the rotation. Applying this to the second $F$ in $W_n$ proves
(1), including negative and zero $n$. This is an ordinary all-integer
argument, not interpolation from finitely many power certificates.

## 3. Exact integral calculation of the fundamental group

The known Matsumoto fiber quotient is ABELIAN $\mathbb Z^2$;
its vanishing lattice in the locked basis $(a_1,b_1,a_2,b_2)$ has
columns

$$L_1=(1,0,1,0),\qquad L_2=(0,1,0,1).$$

Therefore any sum starting with $F$ already has abelian fundamental
group. Further vanishing-cycle relations are determined by their
integral homology classes in that quotient. This is the reason
homology suffices HERE, not a general assertion that homology sees
separating curves or determines Lefschetz-fibration groups.

The exact source action of $q$ on these two columns gives
$(-2,0,1,0)$ and $(0,-1,0,0)$. Applying $3$ and then $4^k$ gives

$$\rho(\tau_k)L_1=(-2,0,1,-k)=:V_1,
\qquad\rho(\tau_k)L_2=(-1,-1,1,-k)=:V_2.\tag{4}$$

This formula holds for negative as well as positive $k$: the
transvection $\rho(4)=I+N$ has $N^2=0$, so
$\rho(4^k)=I+kN$ for every integer $k$.
The second copy of $F$ contributes no additional lattice. Thus

$$\pi_1(\mathcal X_k)=
\mathbb Z^4/\langle L_1,L_2,V_1,V_2\rangle.$$

This cokernel can be computed without a numerical Smith guess.
The first two relations give $a_2=-a_1$, $b_2=-b_1$.
The relation $V_1-V_2=(-1,1,0,0)$ gives $b_1=a_1$.
The remaining relation $V_2$ is $(k-3)a_1=0$.
All eliminations have unit coefficients. This proves (2) integrally.
Equivalently the four-column determinant is $3-k$ and, after the
column operation $V_1\leftarrow V_1-V_2$, a fixed three-by-three
minor is $1$. The rank is four except at $k=3$, when it is three.

| $k$ | $\pi_1(\mathcal X_k)$ | rank of the vanishing lattice |
|---:|---|---:|
|0|$\mathbb Z/3$|4|
|1|$\mathbb Z/2$|4|
|2|Trivial|4|
|3|$\mathbb Z$|3|

The type and section squares follow from three Matsumoto blocks:
their counts add to $(18,6)$ and their product is
$z^3=(t_{\delta_+}t_{\delta_-})^3$.

## 4. Infinitely many individual neck orbits

For a fixed $k$, transport the native neck between $W_n$ and $R_k$
into the fixed representative $\mathcal X_k$ by (1). Denote it
$Y_{k,n}$. The two capped fibration sides have sixteen and eight
critical points. A fiber-preserving ambient equivalence of two such
necks cannot exchange these sides, since it preserves critical
points and their base locations. Restricting and capping the
sixteen-point sides would give an oriented fibration isomorphism
$W_n\cong W_m$.

The retained [closed classification](../matsumoto-proof/docs/MONODROMY_CLASSIFICATION.md)
is $W_n\cong W_m$ iff $|n|=|m|$. Hence the necks indexed by
$n=0,1,2,\ldots$ are pairwise inequivalent in the stated category.
The capping step concerns CLOSED side fibrations, not specified
framing coordinates: a fiber-preserving map of the pieces induces
Hurwitz/global-conjugation equivalence of their capped monodromies.
No inference about arbitrary non-fiber-preserving caps is used.

The existence of infinite fiber-preserving neck orbits was already
proved in the earlier report. The new feature here is the controlled
cyclic fundamental group, notably the simply connected $k=2$ example.

## 5. Complete prime cut systems: why the distinguished edge survives

Retain both native necks in

$$F\ \big|\ F^{d^n}\ \big|\ R_k.$$

The dual graph is a path with three vertices. Capping after both
cuts gives three copies of Matsumoto's type-$(6,2)$ fibration.
These are indecomposable by
[Baykur--Korkmaz, Proposition 9](https://arxiv.org/html/1510.00089v2#S3.SS4),
so this is a complete prime system, where nontrivial summands have
critical points; trivial bundle units are not counted.

A path reversal could exchange its two edges, so critical-point
counts alone do NOT distinguish them. Instead examine each edge's
capped TWO-summand side. The $W_n$ side has rational homological
monodromy fixed-space dimension two. This is independent of $n$,
since $d$ is Torelli and both nonseparating lattices are $L$.
For the other edge the two-summand side is $F^{d^n}R_k$.
Its vanishing span is $L+\rho(\tau_k)L$, of rank four when
$k\ne3$ and rank three when $k=3$, by (4). Its common fixed-space
dimension is therefore zero or one, never two.

Thus the edge enclosing $W_n$ is intrinsically distinguished inside
each complete system by a necessary fibration invariant. An
orientation-preserving fiber-preserving map carrying the WHOLE
system must carry that edge to the corresponding edge. Section 4
then forces $|n|=|m|$. The systems for nonnegative $n$ give
infinitely many inequivalent complete prime systems in $\mathcal X_k$.

The argument does not count every prime system or classify all
individual necks. It also does not require an equivalence to preserve
either distinguished section, strengthening the section-preserving
version within the fiber-preserving category.

## 6. Inputs, checks and exact limits

The underlying Hurwitz absorption and cut argument were already
present in the [earlier stabilization report](MATSUMOTO_FRESH_AUDIT_AND_FOLLOWUP.md).
The new adjustment $4^k3$ is in the RAW centralizer of $d$ and
changes the primitive integral vanishing lattice. The original
unadjusted $q$ had index three; (4) supplies index one at $k=2$.
This is not the two-block UNIFORM absorber of the
[full-monodromy report](MATSUMOTO_FULL_MONODROMY_STABILIZATION.md):
here one tailored summand need only absorb powers of its factor $d$.

The known abelian Matsumoto fiber quotient is recorded in
[Baykur--Korkmaz, Section 3.3, relations (17)--(19)](https://arxiv.org/html/1510.00089v2#S3.SS3).
The two-section boundary-monodromy correspondence is the standard
one retained in the mathematical specification. The already audited
all-integer $W_n$ classification remains an input, not re-proved
by these small matrix calculations.

Fresh exact controls verify $qcq^{-1}=d$, $[3,d]=[4,d]=1$ in
actual $B_6$, and the SYMBOLIC all-integer matrix formula (4),
$N^2=0$, determinant $3-k$ and a constant unit three-minor.
The cokernel elimination above is a separate human-checkable proof.
These are algebraic checks, not a machine verification of the
infinite cut-system argument. No production code or registered
artifact was changed for this follow-up. The frozen algebraic components
have since passed the full-monodromy regression: 2,145 tests,
all 57 selected non-search targets and the 3,017-job Lean build.
The cyclic and geometric arguments above remain ordinary proofs,
not new formal theorems certified by that build.

Arbitrary ambient diffeomorphisms may forget the capped side
fibrations, and maps reversing both base and fiber orientations
are outside the retained classification. Neither category is
classified here. The withdrawn claim of mutual diffeomorphism of
the ORIGINAL unstabilized $W_n$ total spaces remains open and is
not restored by any of these common stabilizations. No smooth
diffeomorphism type of the new simply connected total is asserted.
