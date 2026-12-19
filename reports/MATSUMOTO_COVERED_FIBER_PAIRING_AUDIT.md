# Actual cover pairings and a rank-three partial-twist reduction

Date: 2026-10-21. Status: ordinary source-dependent topological proof
(`exact_external`) with independent exact integer controls; geometric
specialist review outstanding. This identifies the two actual forms
individually, not their integral isometry. The
[subsequent native-boundary comparison](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md)
does prove their reductions modulo three isometric, retaining the full
boundary inclusion. Neither report distinguishes their individual
necks or establishes a new diffeomorphism type or novelty.

## 1. What is now established

Use the actual two-Matsumoto disk pieces from the
[source/Fox reconstruction](MATSUMOTO_THREE_ADIC_UNPAIRED_MODULE.md):

$$Z_s=E\bigl(F^{g^s\theta q}F^{\alpha^{-1}}\bigr),\qquad s=0,-3.$$

Here $g=B_0$, $\theta=3\,4\,2^{-1}3^{-4}$, $q=(12345)^2$,
$\alpha=1123$, and $F=(B_0B_1B_2c)^2$. A COMMON $\alpha$ fiber
relabeling puts these words into the frame $F^{\alpha g^s\theta q}F$.
The actual group is $G=C_3^2$, with one fixed marked quotient in
this frame. The reference fibers of both universal covers are thus
the SAME nine-sheeted surface cover $\widehat\Sigma\to\Sigma_2$,
of genus ten. No section tubes have been removed.

Let $D_{2,s}:\mathbb Z^{153}\to\mathbb Z^{36}$ be the source cover's
actual cellular boundary, with 144 lifted Lefschetz two-cells followed
by nine lifted surface two-cells. Let $I_s$ be the integral intersection
matrix of the 144 lifted vanishing cycles in $\widehat\Sigma$. Define
an ORDERED BILINEAR EXTENSION $Q_s$ on these cellular coordinates by

$$ (Q_s)_{ij}=\begin{cases}-1&i=j<144,\\
(I_s)_{ij}&i<j<144,\\0&\text{otherwise.}\end{cases}$$

**Theorem.** For each $s=0,-3$,

$$\boxed{\bigl(\ker D_{2,s},\ Q_s|_{\ker D_{2,s}}\bigr)
\cong \bigl(H_2(\widetilde Z_s;\mathbb Z),\ \cdot\bigr)}\tag{1}$$

as integral $G$-modules with invariant bilinear forms, using the
ACTUAL deck permutations of the cells. The registered Fox-pairing
model computes EXACTLY this same restriction. Its prior geometric
interpretation gate is therefore discharged for these two pieces,
by the proof and full-entry comparison below, not by matching ranks.

An invariant ordinary form together with the actual deck action
recovers the group-ring pairing: in the convention linear on the
left and conjugate-linear on the right,
$\lambda(x,y)=\sum_{h\in G}(x\cdot h y)h$.
Thus this is not merely the augmentation-level form or a signature.

Crucially $Q_s$ is a convenient extension OFF the cycle submodule,
not a canonical geometric intersection pairing on individual open
handle cores. Its zero surface-cell entries are justified by a
quotient argument, not by an assertion that those cores are disjoint.

## 2. Independent intersections from the covered fiber

The [new standalone auditor](diagnostics/matsumoto_covered_fiber_pairing.py)
starts from the actual nine copies of the surface polygon with word

$$R=(1,-2,3,-4,-1,2,-3,4).$$

These signed integers are free-cover generators, NOT braid letters.
There are nine vertices, 36 edges and nine faces. Write their
boundary matrices as $E,F$, with $EF=0$, both of rank eight.
Integral Smith changes give a SATURATED basis of
$H^1(\widehat\Sigma;\mathbb Z)$, represented by a matrix
$H\in\mathbb Z^{36\times20}$. Neither a rational nullspace nor
dimension counting supplies this basis.

For each face, let $e_i$ be the signed edge column at its $i$th side,
and $p_i=\sum_{j<i}e_j$. Form

$$\mathcal S=\sum_{\mathrm{faces},i}
(p_i e_i^t-e_i p_i^t),\qquad
\mathcal A=\sum_{\mathrm{faces},i}(-2e_i p_i^t-e_i e_i^t).$$

The first is the antisymmetrized polygon formula; the second is twice
the simplicial cup product from an ordered barycentric subdivision.
Indeed, subdivide each side at its midpoint and cone to a face center.
For a cocycle with edge values $a_i$, assign half-edge values
$a_i/2$ and local face potential zero at the center. The two triangles,
ordered vertex < midpoint < center, contribute
$-a_i\sum_{j<i}b_j-a_i b_i/2$ to the cup product. Summing gives
$\mathcal A/2$. Also, directly,

$$\mathcal S-\mathcal A=FF^t.$$

The two expressions agree on cocycles, since $F^tH=0$.
This is an explicit Alexander--Whitney calculation; see
[Hatcher, Section 3.2](https://pi.math.cornell.edu/~hatcher/AT/ATch3.pdf)
for the defining ordered-simplex cup formula. Half-values can be
used over $\mathbb Q$; they represent the original integral classes
because their periods on the old edges are unchanged. Over the
3-adic integers division by two is directly allowed.

Orientation is fixed BEFORE either parameter is examined. $R$ is
the remaining boundary word, so the closing disk has opposite
orientation. In the declared RAW convention the positive surface
class is represented by MINUS the sum of these face coordinates.
The cup matrix is consequently

$$\Omega=-\tfrac12 H^t\mathcal S H=-\tfrac12 H^t\mathcal A H.$$

All entries are integral, $\Omega$ is alternating, and
$\det\Omega=1$. The one-polygon calibration gives
$-\Omega_{\mathrm{base}}^{-1}=C^tJ_{\mathrm{RAW}}C$ for the already
checked basis bridge $C$; the opposite orientation fails. This is
one source-orientation normalization, not a sign chosen per example.

Let $V_s\in\mathbb Z^{36\times144}$ consist of the actual lifted
vanishing-loop chains from the Fox model, and set $A_s=H^tV_s$.
Evaluation against the integral cohomology basis and surface duality give

$$\boxed{I_s=-A_s^t\Omega^{-1}A_s.}\tag{2}$$

This computes ALL integer entries without the registered homotopy-
pairing table. Only afterward does the auditor import that table
for comparison. Every one of the $144^2=20,736$ entries agrees
for EACH piece, with zero discrepancy. There is no floating-point
step, finite-modulus inference, or figure comparison. The nine lifts
within each original vanishing-cycle block have zero mutual intersection,
and deck covariance holds on the whole intersection matrix.

## 3. Why this gives the actual four-dimensional pairing

The cover is a genus-ten Lefschetz fibration over a disk. Each of
the sixteen original vanishing cycles lifts to nine disjoint cycles;
each critical point has nine lifts. Their handles have framing $-1$
relative to the fiber, as in
[Kas, Section 1, p. 96](https://msp.org/pjm/1980/89-1/pjm-v89-n1-p10-s.pdf).
The nine same-value attachments are disjoint, so an auxiliary order
within such a block changes no entry. The original sixteen blocks
retain their declared order.

For $W=\widetilde Z_s$, the pair $(W,\widehat\Sigma)$ is obtained by
attaching those 144 two-handles. Its homology sequence gives the
ACTUAL $G$-equivariant exact sequence

$$0\longrightarrow\mathbb Z[\widehat\Sigma]
\longrightarrow H_2(W;\mathbb Z)
\xrightarrow{p}\ker\bigl(\mathbb Z^{144}\xrightarrow{A_s}
H_1(\widehat\Sigma;\mathbb Z)\bigr)\longrightarrow0.\tag{3}$$

In the original cellular model $p$ drops the nine surface-face
coordinates. Surjectivity means exactly that a vanishing-loop combination
with homologically zero boundary can be filled by a surface two-chain.
The kernel consists of the closed surface chains, generated by the fiber.
The fiber comes from the horizontal boundary and lies in the radical
of the intersection form. Hence two fillings of the same thimble
combination yield the SAME intersections with every homology class.

The ordinary ordered-thimble construction now applies ON THIS ACTUAL
COVERED FIBER. Complete a thimble combination by its filling two-chain,
push in ordered base directions, and compute intersections. The
relative framing contributes $-1$ to each diagonal; an earlier and
a later thimble contribute their fiber-cycle intersection in the
upper-triangular term. This is the standard ordered-thimble rule of
[Auroux, Section 5, p. 11](https://people.math.harvard.edu/~auroux/papers/stabslf.pdf).
Its published piecewise display repeats an inequality; here the upper
convention is fixed by the declared order and $Q-Q^t=I_s$.
The proof just described is about the whole bilinear form, not only
its signature. Changing a filling adds only the radical fiber in (3).

As a sign check, for two cycles with intersection $k$ the forward
Hurwitz mutation has thimble change $P=\left(\begin{smallmatrix}k&1\\1&0\end{smallmatrix}\right)$.
It carries $\left(\begin{smallmatrix}-1&k\\0&-1\end{smallmatrix}\right)$
to $\left(\begin{smallmatrix}-1&-k\\0&-1\end{smallmatrix}\right)$,
as required by $(a,b)\mapsto(aba^{-1},a)$ and right-handed twists.

Pulling this bilinear form back through (3) proves (1), with zero
face-coordinate rows as a VALID CHAIN-LEVEL EXTENSION. No averaging,
section-handle completion, closed-base three-handle cancellation,
or prescribed-disk extension enters the proof. In particular the
old withdrawn barbell argument is not an input.

## 4. Separating twists are visible in this cover

This is NOT a computation discarding separating twists through the
base fiber's homological representation. For every separating cycle
in both words, its nine lifts span rank EIGHT in
$H_1(\widehat\Sigma;\mathbb Z)$, and every one of these lifts is
nonseparating. Their sole homology relation is the sum of the nine curves.

Geometrically the original separating curve bounds a once-punctured
torus on either side. In the fixed $F$ quotient, both side images
surject onto $G$. For the conjugated block the two determinant checks
are $-2$ and $4$; for the fixed block they are $1,1$, all units
modulo three. Each side therefore lifts to one connected degree-nine
cover with nine boundary components. Its Euler characteristic is $-9$,
so it is a genus-one surface with nine boundary circles. Gluing the
two such surfaces along their nine circles gives genus ten.
The dual graph has two vertices and nine parallel edges, so those
circles are nonseparating and have exactly eight independent classes.
This also independently explains the computed rank-eight spans.

## 5. A useful structural reduction: three lifted twists

The original two words differ by $g^{-3}$ on the first block. In
the fixed $F$ frame put $\gamma=\alpha(B_0)$, whose based free word
is $(1,-2,1,-2,1)$. Its group image is $(1,0)$, of order three.
The difference is the partial twist $t_\gamma^{-3}$.

The inverse image of a supporting annulus consists of THREE annuli,
each a three-fold cover. In annular coordinates, lifting three base
twists divides the angular displacement by three. Thus the canonical
lift, fixed outside those annuli, is the product of ONE negative
twist about each of three disjoint curves $\gamma_1,\gamma_2,\gamma_3$.
It commutes with the actual deck action.

Let $J=-\Omega^{-1}$ in evaluation coordinates and let $L$ contain
the three lifted curve classes. They span a primitive rank-three
isotropic lattice. Therefore

$$T=I+N,\qquad N=-LL^tJ,\qquad N^2=0,\qquad\operatorname{rank}N=3.$$

The exact source calculation verifies

$$A_{-3}^{\mathrm{first}}=T A_0^{\mathrm{first}},\qquad
A_{-3}^{\mathrm{second}}=A_0^{\mathrm{second}}.$$

The first/second blocks each contain 72 lifted cycles. Their internal
intersection matrices are unchanged; only the cross block changes.
Consequently the ordered chain extensions satisfy

$$\boxed{\operatorname{rank}(Q_{-3}-Q_0)=3,}\tag{4}$$

while the full skew intersection matrices differ by rank six.
The rank-three homological change remains rank three modulo three,
although the BASE third-power transvection is trivial modulo three.

This reduces the next comparison to a concrete three-curve partial
twist, not a blind search through large matrix groups. It is NOT a
paired-isometry proof: $\ker D_{2,0}$ and $\ker D_{2,-3}$ are different
submodules of the labelled chain group, and a rank-three change of
extensions does not identify their restricted forms or boundary data.

## 6. Explicit primitive radical; boundary sweep modulo the fiber

Write $A=A_s$, $J=-\Omega^{-1}$ and let $Q$ be the
$144\times144$ thimble block of $Q_s$. The actual integral
classes SURJECT onto $H_1(\widehat\Sigma;\mathbb Z)$: the auditor
exhibits a $20\times20$ minor of determinant $-1$ at $s=0$ and
$+1$ at $s=-3$, and checks its embedded integral right inverse.
Modulo two only proposes the columns; the unit determinant and right
inverse are verified over the INTEGERS. Define

$$\mathcal V_s=-Q^{-1}A^tJ:\mathbb Z^{20}\longrightarrow\mathbb Z^{144}.$$

Back substitution gives this rank-twenty map and checks

$$Q\mathcal V_s=-A^tJ,\qquad
\mathcal V_s^tQ=JA,\qquad A\mathcal V_s=0.$$

The ordered Picard--Lefschetz identity is

$$t_{\delta_1}\cdots t_{\delta_{144}}
=I-AQ^{-1}A^tJ=I+A\mathcal V_s.$$

Multiply the transvections, or use the recurrence
$(\mathcal V_s x)_i=\delta_i\cdot x+
\sum_{j>i}(\delta_i\cdot\delta_j)(\mathcal V_s x)_j$.
Sweeping a boundary loop around the disk gives these thimble
coefficients, up to the common sweep-orientation sign. Thus this
computes the boundary-torus inclusion AFTER quotienting the fiber
line in (3). Each 72-cycle block separately has identity homological
monodromy and a rank-eighteen sweep.

Here there is the stronger exact chain identity
$D_{2,s}^{\mathrm{thimble}}\mathcal V_s=0$.
Consequently $(\mathcal V_s,0)$ lifts integrally into the full cycle
module without surface-face coefficients. With the fiber vector
$(0,-\mathbf1_9)$ it gives the ENTIRE primitive rank-21 radical,
equivariantly for the actual deck action:

$$\boxed{\operatorname{rad}H_2(\widetilde Z_s;\mathbb Z)
=\mathbb Z[\widehat\Sigma]\ \oplus
\{(\mathcal V_s x,0):x\in H_1(\widehat\Sigma;\mathbb Z)\}.}\tag{5}$$

**Integral proof.** On $K=\ker A$, the form is symmetric since
$Q-Q^t=A^tJA$. A vector $x\in K$ is radical exactly when $Qx$
annihilates $K$, equivalently when $Qx\in\operatorname{im}A^t$.
Surjectivity of $A$, unimodularity of $J,Q$ and $A\mathcal V_s=0$
give $\operatorname{rad}(Q|_K)=\operatorname{im}\mathcal V_s$,
which is primitive. Pull back through (3) to prove (5); the checked
zero-face lift supplies its displayed splitting. Deck covariance is
checked on the whole integral embedding, not inferred from dimensions.

This directly proves that the nondegenerate quotient is unimodular
of rank $144-2\cdot20=104$. Choose an integral section of $A$ and
bases of $\operatorname{im}\mathcal V_s$ and $K/\operatorname{im}\mathcal V_s$.
The two rank-twenty outer blocks of $Q$ pair perfectly by $\pm J$;
expanding its unit determinant leaves a unit determinant on the middle
quotient form. No full 125-dimensional Gram Smith reduction is needed.

For $T=I-LL^tJ$ from Section 5, the first-block ordered form is
unchanged, whence

$$\mathcal V_{-3}^{\mathrm{first}}=
\mathcal V_0^{\mathrm{first}}T^{-1},\qquad
\mathcal V_{-3}^{\mathrm{second}}=
\mathcal V_0^{\mathrm{second}},\qquad
\operatorname{rank}(\mathcal V_{-3}-\mathcal V_0)=3.$$

These are checked integer identities, specifying a concrete
radical-matching problem, NOT an isometry of the paired modules.
The zero-face splitting alone does not identify the FULL native
boundary-torus marking: a fiber correction needs geometric normalization.
The subsequent native-boundary report supplies it by evaluating against
the source proper-section disks, not by these linear identities alone.
No assertion
about all boundary-compatible maps or embedded-neck equivalence follows.

## 7. Stronger finite quadratic tests still collide

The [quadratic-flag checker](diagnostics/matsumoto_mod3_quadratic_flags.py)
tests more than ranks. Over $\mathbb F_3$, put $M=H_2$,
$\mathfrak j=(X-1,Y-1)$ and $z=\ell-1$ for each of the four
order-three subgroups. For each restricted symmetric form record
the subspace dimension, restricted rank, and determinant square
class of its nondegenerate quotient. The nonzero square classes
are $1,2$; the zero-rank determinant is defined to be $1$.

The subspaces are the six $\mathfrak j^iM$, and, for each line and
$a=1,2$, $\ker z^a$, $\operatorname{im}z^a$, and the six
$\mathfrak j^iM\cap\ker z^a$: exactly SEVENTY labelled restrictions
per piece, with repetitions counted by their labels (for example
$i=0$ repeats the kernel). The checker separately counts distinct
subspaces using canonical exact reduced row spaces within each piece.
There are THIRTY distinct subspaces in each piece; seventy is the
labelled test count, not a claim of seventy different subspaces.
They are canonical for the stated group action. Replacing a line's
generator by its inverse does not change its spaces; an automorphism
of $G$ permutes the lines. Here all four labelled line profiles agree.

| Subspace | Dimension | Restricted rank | Determinant class |
|---|---:|---:|---:|
| $M$ | 125 | 104 | 1 |
| $\mathfrak jM$ | 109 | 76 | 1 |
| $\mathfrak j^2M$ | 79 | 24 | 1 |
| $\ker z$ | 42 | 0 | 1 |
| $\operatorname{im}z$ | 83 | 32 | 1 |
| $\ker z^2$ | 84 | 34 | 2 |
| $\operatorname{im}z^2$ | 41 | 0 | 1 |
| $\mathfrak jM\cap\ker z^2$ | 83 | 32 | 1 |
| $\mathfrak j^2M\cap\ker z^2$ | 67 | 8 | 1 |

ALL seventy labelled profiles agree at $s=0,-3$. This includes a nonsquare
determinant, not a checker returning $1$ identically. The elimination
routine has 1,296 exhaustive controls: all 27 symmetric $2\times2$
forms under all 48 elements of $\operatorname{GL}_2(\mathbb F_3)$,
with an independent two-dimensional determinant reference.
Nonsymmetric/nonsquare inputs are rejected, and the one-dimensional
square/nonsquare forms give different outputs.

This is a FINITE detector collision, not equivariant paired isometry,
equality of full boundary markings, or exhaustion of all module flags,
submodules or mod-three invariants.

## 8. Verification and remaining question

```bash
.venv/bin/python reports/diagnostics/matsumoto_covered_fiber_pairing.py
.venv/bin/python reports/diagnostics/matsumoto_mod3_pairing.py
.venv/bin/python reports/diagnostics/matsumoto_mod3_quadratic_flags.py
```

The first uses pinned NumPy 2.4.6 and SymPy 1.14.0. It checks integral
Smith basis transformations, both cup formulas, the source orientation,
duality, all lifted intersection entries, a cohomology basis change,
deck covariance, the rank-eight separating spans, the primitive
rank-three partial-twist identity, and the explicit integral radical.
The second computes the actual mod-three paired profiles using the
now-audited model; the third adds seventy quadratic-flag tests per
piece. Their collisions remain collisions, not an isometry classification.

An OPTIONAL large integer Smith reduction of the full 125-dimensional
Gram matrix was stopped after coefficient/memory growth; it is not
reported as completed. The proof above and the full integer surface-
entry comparison do not require that reduction. The initial integer
kernel at $s=0$ had rank 125 and a symmetric restricted form; no
completed full-Gram Smith certificate is claimed for either piece.

Fresh component validation: all four standalone diagnostics (including
the source/Fox reconstruction) reproduced byte-for-byte on two runs each,
with sorted stable JSON. The ten existing pointed/closed genus-two tests
passed in 1.24 seconds, and the frozen 79-file publication manifest
passed unchanged. This is not a rerun of the full Python suite or Lean.

The next gates identified here were full native-boundary normalization,
linear extension, and then paired isometry. The subsequent
[native-boundary report](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md)
resolves all three over MODULO-THREE coefficients. The
[coefficient-nine follow-up](MATSUMOTO_MOD9_EXTENSION_COMPATIBILITY.md)
now gives a compatible paired map modulo nine as well, with a changed
mod-three reduction. 3-adic/integral paired isometry and geometric
realization remain open.
No arbitrary ambient equivalence or
inequivalence of the individual necks follows from this model audit.
The complete-system signed theorem remains unchanged. Production
modules/tests/Lean, saved Hurwitz certificates and the frozen publication
were not changed; report diagnostics are not a fresh full-suite claim.
