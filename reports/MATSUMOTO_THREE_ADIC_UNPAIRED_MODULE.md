# Why unpaired three-adic cover modules cannot resolve this neck pair

Date: 2026-10-21. Status: ordinary local-algebra theorem
(`exact_external`) and independently reconstructed source/Fox controls.
The initially conditional paired model below has since been identified
with the actual form by the [covered-fiber audit](MATSUMOTO_COVERED_FIBER_PAIRING_AUDIT.md)
and its ordinary handle proof. The subsequent
[native-boundary report](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md)
proves paired isometry with the full boundary marking MODULO THREE.
3-adic/integral paired isometry and ambient individual-neck equivalence
remain open.
No new geometric Lean theorem or novelty claim.

## 1. Strongest proved statement

Let $G=C_3\times C_3$ and let $B$ be either the **3-adic integers**
$\mathbb Z_3$ or $\mathbb Z/3^a$ for any $a\ge1$. Set $A=B[G]$.
Let $\Omega_A^3B$ denote the third syzygy in the explicit minimal
resolution in Section 2, not an unspecified stable module.

**Theorem.** For ANY finite connected two-dimensional CW complex $T$
with $\pi_1T=G$ and Euler characteristic $\chi$, there is an ACTUAL
unpaired $A$-module isomorphism

$$\boxed{H_2(\widetilde T;B)\cong
\Omega_A^3B\ \oplus\ A^{\chi-2}.}\tag{1}$$

In particular the actual outer complements $Z_0,Z_{-3}$ of
[the individual-neck pair](MATSUMOTO_INDIVIDUAL_NECK_PERIPHERAL_BLINDNESS.md)
have $\chi=14$ and therefore

$$H_2(\widetilde Z_0;B)\cong H_2(\widetilde Z_{-3};B)
\cong\Omega_A^3B\oplus A^{12}.\tag{2}$$

By equivariant Hurewicz this also determines their unpaired
$\pi_2\otimes B$ modules. This is a theorem over $\mathbb Z_3$ and
at EVERY finite power $3^a$, not an extrapolation from a mod-three test.
It does not identify intersection pairings, the boundary-radical
inclusion, integral $\mathbb Z[G]$ modules, or embeddings in $Y$.

Thus enlarging the modulus for the UNPAIRED module is a dead end here.
The next test must retain additional structure, not only the module
on which a pairing is defined.

## 2. Short proof from the actual local ring

Write $G=\langle X,Y\mid X^3=Y^3=[X,Y]=1\rangle$, put
$u=X-1$, $v=Y-1$, and $N_X=1+X+X^2$, $N_Y=1+Y+Y^2$.
The ring $A$ is local, with maximal ideal $(3,u,v)$ (or $(u,v)$
when $B=\mathbb F_3$). Indeed its reduction modulo three is
$\mathbb F_3[u,v]/(u^3,v^3)$, a local ring. For the 3-adic ring,
units lift by completeness; for finite powers the kernel of reduction
is nilpotent. All modules considered below are finitely generated.

The tensor product of the two cyclic periodic resolutions gives

$$\cdots\longrightarrow A^4\xrightarrow{d_3}A^3
\xrightarrow{d_2}A^2\xrightarrow{d_1}A\longrightarrow B\longrightarrow0,$$

$$d_1=(u\ \ v),\qquad
d_2=\begin{pmatrix}N_X&-v&0\\0&u&N_Y\end{pmatrix},\qquad
d_3=\begin{pmatrix}u&v&0&0\\0&N_X&-N_Y&0\\0&0&u&v\end{pmatrix}.$$

The cyclic complex alternates $X-1$ and $N_X$. Comparing its three
coefficients proves its exactness directly; it is split exact as an
augmented complex over the coefficient ring $B$. Tensoring the two
cyclic complexes over $B$ consequently gives the displayed exact
resolution. Every positive differential has entries in the maximal
ideal, so it is minimal. In particular the first two covering ranks
are $2$ and $3$, and $\Omega_A^3B=\ker d_2=\operatorname{im}d_3$.
The cyclic-tensor construction is standard; compare the introduction
of [Benson--Carlson, *Complexity and Multiple Complexes*](https://homepages.abdn.ac.uk/d.j.benson/pages/papers/b/benson-carlson/complexity.pdf).
No new general resolution theorem is being claimed.

Here is the elementary cancellation fact needed to turn stable
information into an ACTUAL module statement. For a surjection
$A^r\to M$, choose a residue-field basis of $M/\mathfrak m M$
among linear combinations of its generators, and lift that basis
change to $\operatorname{GL}_r(A)$. Nakayama's lemma says the first
$t=\dim(M/\mathfrak m M)$ columns still generate $M$. Subtract their
combinations from the remaining columns. The map becomes $(f\ \ 0)$
with $f:A^t\to M$ minimal, so its kernel is
$\ker f\oplus A^{r-t}$. Any two such minimal maps differ by an
invertible source matrix: lift one through the other and reduce
modulo $\mathfrak m$. Thus their kernels are isomorphic. This is
local-ring cancellation, not an assumed global cancellation over
$\mathbb Z[G]$.

Collapse a maximal tree in $T$, leaving one vertex, $l$ edges and
$r$ two-cells. The augmented cover complex is exact through $C_1$,
since $\widetilde T$ is simply connected. It has the form

$$A^r\xrightarrow{\partial_2}A^l\xrightarrow{\partial_1}A\to B\to0.$$

The image of $\partial_1$ is the augmentation ideal. Applying the
cancellation fact to its minimal cover of rank two gives

$$\ker\partial_1\cong\Omega_A^2B\oplus A^{l-2}.$$

Its minimal covering rank is $3+(l-2)=l+1$, and that cover's kernel
is $\Omega_A^3B$. Apply the same fact to the surjection
$A^r\to\ker\partial_1$. Its kernel is
$\Omega_A^3B\oplus A^{r-l-1}$, proving (1) since
$r-l-1=\chi-2$. This also forces $\chi\ge2$.

The actual disk pieces have integral finite two-complex models and
simply connected universal covers. Universal coefficients therefore
identify their cover homology with integral $H_2$ tensored with $B$;
there is no $H_1$-torsion correction. This proves (2) without any
numerical lifting argument from $\mathbb F_3$ to $\mathbb Z_3$.

## 3. Independent source and cellular reconstruction

The new [standalone checker](diagnostics/matsumoto_mod3_cover.py) uses
the six-meridian orbifold cover, not the project producer. In its free
cover basis $y_i=x_ix_6$, the second boundary cap imposes
$y_5=y_1^{-1}y_2y_3^{-1}y_4$. The remaining surface two-cell has word

$$R=y_1y_2^{-1}y_3y_4^{-1}y_1^{-1}y_2y_3^{-1}y_4.$$

In the next tuple, signed integers denote FREE $y$-generator words,
not braid generators. The reconstructed vanishing curves are

```text
B0 = (1)
B1 = (1,-2,1,-4,3,-2,1)
B2 = (1,-2,3,-2,1,-4)
c  = (1,-2,3,-1,2,-3).
```

Their full single-block quotient is $\mathbb Z^2$: $B_0$ kills
$y_1$, $c$ makes $y_2,y_3$ commute, and $B_1,B_2$ give
$y_4=y_3y_2^{-2}$; $R$ adds no relation. Applying the actual
conjugator to this quotient proves the corresponding statement for
the fixed cap block, rather than inferring abelianity from homology.

The determinant-one bridge from these free-cover homology coordinates
to RAW $(a_1,b_1,a_2,b_2)$ is

$$C=\begin{pmatrix}0&-1&-1&0\\1&1&0&0\\0&0&0&-1\\1&1&1&1\end{pmatrix}.$$

It intertwines ALL five chain generators. The native quotient sends
$(y_1,y_2,y_3,y_4)$ to
$((0,1),(2,1),(2,0),(0,2))$ in $G=\mathbb F_3^2$.
In the cap's integral abelian coordinates, the additional first block
has relation columns

$$s=0:\ \begin{pmatrix}3&0&-3&0\\-9&-3&6&0\end{pmatrix},\qquad
s=-3:\ \begin{pmatrix}3&0&-3&0\\-9&3&12&0\end{pmatrix}.$$

All columns are divisible by three and the first two have determinant
$\pm9$. Thus BOTH full relation lattices are $3\mathbb Z^2$ and
the actual group is $C_3^2$, not merely a selected nine-sheeted quotient.
Consequently the finite covers reconstructed below really are universal.

Lifting the four edges and seventeen two-cells gives exact integer
boundary matrices of sizes $9\times36$ and $36\times153$.
Every attaching word closes in $G$. The checker verifies
$\partial_1\partial_2=0$ OVER THE INTEGERS, augmentation, all chain
Artin relations, inverse actions, preservation of $R$, deck equivariance,
and saturation-free finite-field kernel coordinates. Corrupted
boundaries and nonclosing attaching words are rejected.

Modulo three both pieces have boundary ranks $(8,28)$, so $H_1=0$
and $\dim H_2=125$. Their module controls agree with the explicit
model $\Omega^3\mathbb F_3\oplus\mathbb F_3[G]^{12}$:

| Control | Both actual cover modules and the resolution model |
|---|---|
| dimensions of $J^iH_2$, $i=0,\ldots,5$ | $125,109,79,38,12,0$ |
| $G$-fixed dimension | $15$ |
| Jordan counts of sizes $(1,2,3)$ on each of the four cyclic lines | $(0,1,41)$ |

Here $J=(X-1,Y-1)$ in $\mathbb F_3[G]$. Equal controls alone would
NOT prove module isomorphism; the separate local-resolution proof does.
The distinct integer $\partial_2$ fingerprints are

```text
s= 0  9b46bd4faafd5b9da8fceaeb0d3e18ea047564df624cff2f9987666f6bb14f81
s=-3  650f9c992b5aefaa2b1fc9252f593f07cc66b5f4e88d6b0a320e61c357e3032c
```

Those hashes identify the deterministic JSON serialization of the
integer matrix, not an equality certificate or topological invariant.

## 4. Audited paired model: finite profiles, no classification

The separate [paired-model diagnostic](diagnostics/matsumoto_mod3_pairing.py)
first applies the SAME global $\alpha$ relabeling to each piece,
putting its fixed cap block into the original $F$ frame. This is
an algebraic frame change for the complement, not an asserted extension
over the rest of $Y$. It then evaluates the existing generator
homotopy-pairing matrix in $\mathbb Z[C_3^2]$, with the ordered
thimble recipe and zero surface-handle row/column as explicit inputs.
The surface pairing is described in
[Massuyeau--Turaev, Sections 7.1--7.3](https://www.numdam.org/item/10.5802/aif.2834.pdf).
Its identification with the COMPLETE ACTUAL equivariant handle form,
including the surface cell and framing conventions, was initially a
separate gate. The subsequent covered-fiber audit discharges it using
independent integer surface intersections and the ordinary relative
handle argument. Passing the ranks alone did not discharge that gate.

One convention error was caught before making a claim: for a group-ring
pairing written $a\eta\overline b$, the ordinary Gram block is the
TRANSPOSE of the regular left-multiplication matrix of $\eta$.
Indeed the coefficient of the identity pairs $a_g,b_h$ with
$\eta_{h-g}$, not $\eta_{g-h}$. Omitting this transpose produced a
nonsymmetric restricted form with the wrong rank and was rejected.
With the correct convention the restricted mod-three forms are
symmetric, $G$-invariant, and have rank $104$, radical dimension $21$.
This matches the separate geometric rank calculation, but is not its
independent geometric proof.

The following profiles of the now-audited forms agree for $s=0,-3$:

| Module in the audited model | dimension | $G$-fixed dimension | $J^i$ image dimensions |
|---|---:|---:|---|
| radical | 21 | 5 | $21,16,12,6,2,0$ |
| nondegenerate quotient | 104 | 14 | $104,90,64,30,8,0$ |

Restriction of the model form to $J^iH_2$ has ranks
$104,76,24,0,0,0$; its radical intersects those spaces in dimensions
$21,19,15,8,4,0$. Each cyclic-line fixed space has dimension $42$
and zero restricted form. These are finitely many tested profiles,
NOT a proof of paired isometry, equality of radical embeddings or
an exhaustion of possible mod-three invariants.

## 5. Reproduction and precise next gate

```bash
.venv/bin/python reports/diagnostics/matsumoto_mod3_cover.py
.venv/bin/python reports/diagnostics/matsumoto_mod3_pairing.py
```

Both emit deterministic machine-readable JSON to stdout and use the
already pinned NumPy 2.4.6, with integer arithmetic only. The first
uses no project producer; the second transparently reuses its source
reconstruction. Neither output is an elementary-Hurwitz certificate.
The all-$3^a$ theorem is an ordinary proof, not a finite computation
with arbitrarily many sampled moduli.

The worthwhile next algebraic question is whether the **paired or
boundary-decorated** three-primary structures differ. The subsequent
covered-fiber audit establishes the model's geometric interpretation
and reduces the difference to a three-curve partial twist. Seek a
positive paired/decorated isometry witness or an intrinsic obstruction;
do not increase moduli for the unpaired module ruled out by (1).
If this route yields no useful distinction, relative cap geometry is
still a separate problem, not a consequence of a module collision.

No ambient equivalence of the individual necks, relative cap uniqueness,
global integral cancellation, all-cuts theorem or novelty is concluded.
The signed complete-system classification remains unchanged.
Production source/tests/Lean, saved Hurwitz certificates and the frozen
publication payload were not changed. The existing full-suite checkpoint
is inherited, not a new full build claim for these standalone diagnostics.

Fresh validation also compared fourteen exact free-group actions with the
existing pointed model (not merely their homology matrices),
checked that the three integral tensor boundaries have only unit nonzero
Smith factors of ranks $8,10,17$, and reran the ten focused pointed/closed
genus-two tests successfully. The frozen 79-file publication manifest
still passes unchanged. These checks support the stated components;
they do not formally prove the local-algebra theorem or the subsequent
ordinary geometric identification.
