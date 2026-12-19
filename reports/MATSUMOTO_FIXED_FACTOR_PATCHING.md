# The definite fixed factor can be normalized locally

Date: 2026-10-21. Status: `exact_external`: ordinary algebraic proof,
source-dependent lattice input and exact finite construction controls.
Specialist review remains outstanding. No global integer paired isometry,
geometric automorphism, or ambient-neck equivalence is claimed.

**Subsequent update:** the
[global paired-blindness theorem](MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md)
now globalizes the prescribed fixed action through normalized Hermitian
comparison and conductor approximation. The local proof and its warnings
below remain valid; this report alone did not provide that global patch.

## 1. What the global audit now establishes

Keep the actual $G=C_3^2$-lattices $M_s$, native marked radical $R$,
and unimodular quotient $K_s=M_s/R$ for $s=0,-3$ from the
[adic comparison](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md). Put

$$J_s=K_s^G.$$

**Theorem.**

1. The GLOBAL integral fixed lattices satisfy
   $$(J_s,B_s|_{J_s})\cong(\mathbb Z^8,-9I_8).\tag{1}$$
2. Restriction of algebraic automorphisms gives a surjection
   $$\boxed{\operatorname{Aut}_{\mathbb Z_3[G]}(M_s,B_s;j_s)
      \longrightarrow O(J_s\otimes\mathbb Z_3).}\tag{2}$$
   The automorphisms on the left fix the native radical pointwise.
3. For ANY chosen integral fixed-lattice isometry $T:J_0\to J_{-3}$,
   the existing prime-local native-boundary paired isometries can be
   chosen to restrict to $T\otimes\mathbb Z_p$ at EVERY prime $p$.

Thus the definite fixed factor is not an independent local obstacle.
Its global form already agrees, and local comparisons can match any
chosen integral identification of it. What remains is whether a complete
marked integer isometry realizes such an identification together with
the nontrivial components and their integral gluing. Statement (2) does
NOT say every $T$ extends over the integers.

## 2. Augmentation lifting lemma

Let $O=\mathbb Z_p$, $p$ odd, let $G$ be a finite $p$-group, and let
$A=O[G]$ with involution $g\mapsto g^{-1}$. Write $I=\ker(\epsilon:A\to O)$.
For an invertible Hermitian matrix $H\in M_r(A)$ put $h=\epsilon(H)$.

**Lemma.** Augmentation induces a surjection

$$U(A^r,H)\longrightarrow O(O^r,h).\tag{3}$$

**Proof.** The augmentation ideal of $\mathbb F_p[G]$ is nilpotent;
therefore $I^d\subset pA$ for some $d$ and $I^{da}\subset p^aA$.
In particular powers of $I$ tend to zero in the complete $p$-adic ring.
For the actual $C_3^2$ case one may take $d=5$, since
$\mathbb F_3[G]=\mathbb F_3[u,v]/(u^3,v^3)$.

Take any $P\in O(O^r,h)$ and regard its coefficients as constants in $A$.
Put

$$C=H^{-1}P^*HP=1+Z,\qquad Z\in M_r(I).$$

The operator $C$ is $H$-self-adjoint. The binomial series

$$U=C^{-1/2}=\sum_{a\ge0}
  \frac{(-1)^a\binom{2a}{a}}{4^a}Z^a$$

converges, has integral coefficients because $p$ is odd, and is
$H$-self-adjoint with $U^2C=1$. Hence $PU$ is an $H$-isometry.
Every positive-degree summand has zero augmentation, so
$\epsilon(U)=1$ and $\epsilon(PU)=P$. $\square$

This is a conventional complete-ring polar lifting argument, not a
claimed new unitary-group theorem. It does not apply over $\mathbb Z[G]$
by replacing convergence with a finite sum.

## 3. Why this controls the actual entire fixed quotient

The source norm-twisted form has a nondegenerate free $A^8$ block modulo
three. Lift its eight generators to the actual $\mathbb Z_3$ cycle module.
Their 72 orbit vectors have Gram determinant a unit. They therefore
span an actual $A$-free nondegenerate summand $P_s$ and split

$$M_s\otimes O=P_s\perp P_s^\perp,\qquad R\otimes O\subset P_s^\perp.
\tag{4}$$

This uses the unit determinant, not a conjectured cancellation or a
finite-precision rank extrapolation. The associated $A$-Hermitian matrix
$H_s$ is invertible; the coefficient-of-identity pairing on $A$ is perfect,
so ordinary unimodularity gives Hermitian unimodularity. Put
$h_s=\epsilon(H_s)$. In these left-module conventions one may take
$(H_s)_{ij}=\sum_g B_s(gv_i,v_j)g$, with matrix adjoint given by
transpose and $g\mapsto g^{-1}$.

The rational transfer computation gives $\dim(K_s\otimes\mathbb Q_3)^G=8$.
The summand $P_s^G$ already has rank eight. Consequently
$(P_s^\perp/R)^G=0$, and

$$J_s\otimes O=P_s^G=\bigoplus_{i=1}^8O(N_Gv_i),\qquad
B_s(N_Gv_i,N_Gv_j)=9(h_s)_{ij}.\tag{5}$$

Here completion commutes with taking the INTEGRAL fixed lattice: fixed
points are the kernel of finitely many integral linear maps, and $\mathbb Z_p$
is flat. This is NOT a claim that taking fixed points commutes with
reduction modulo $p^a$.

Since $O$ is a domain, $O(9h_s)=O(h_s)$. Lemma (3) lifts any action on
this fixed lattice to $P_s$. Extending by the identity on $P_s^\perp$
fixes the full native $R$, proving (2). No section-preserving diffeomorphism
is constructed; these are algebraic automorphisms of the paired diagram.

## 4. The global fixed lattice and simultaneous normalization

At $p=3$, (5) shows that $B_s|_{J_s}$ is divisible by nine and
$(B_s/9)|_{J_s\otimes\mathbb Z_3}$ is unimodular. At every other prime,
the earlier transfer computation identifies the invariant quotient lattice
with the base $-I_8$ after dividing transfer by three, a local unit.
Thus dividing the fixed form by nine gives an integral lattice unimodular
at EVERY prime, hence an integral unimodular lattice. Its rational signature
is $(0,8)$ and its parity at two is odd. The rank-eight odd definite
classification gives $-I_8$, proving (1); see
[Griess, Theorem 3.4](https://sites.lsa.umich.edu/rlg/wp-content/uploads/sites/1335/2024/09/uniqe8.pdf).
This is a standard classification input, not a new uniqueness theorem.

Fix an integral isometry $T:J_0\to J_{-3}$. At three, take an existing
paired marked comparison $L_3$. Its induced fixed action differs from $T_3$
by an orthogonal automorphism of the target fixed lattice. By (2), lift
that difference to a boundary-fixed paired automorphism of $M_{-3}\otimes O$
and compose with $L_3$.

At $p\ne3$, the integral idempotent $N_G/9$ splits the invariant and
nontrivial parts of $K_s\otimes\mathbb Z_p$ orthogonally. Replace the
invariant part of the local comparison by $T_p$ and retain its nontrivial
part. Averaging a section of the radical extension is allowed because
nine is a unit; combine this quotient map with identity on $R$. This
proves statement 3, including at two. The same replacement is available
over $\mathbb Q$.

The fixed-lattice automorphism group in (1) is the signed permutation
group. There is no reason to enumerate its $2^8\cdot8!$ elements as a
first step: every chosen fixed-lattice identification is locally allowed.
However, failure to extend ONE chosen $T$ over the integers would not
exclude extensions of other $T$; global surjectivity has not been proved.

## 5. Exact construction controls

```bash
.venv/bin/python reports/diagnostics/matsumoto_fixed_action_lift.py
```

The [control program](diagnostics/matsumoto_fixed_action_lift.py) uses the
actual modulo-81 block for each piece and tests twelve orthogonal targets
with nonidentity reduction modulo three. The correction is taken through
degree 19: $I^5\subset3A$ implies $I^{20}=0$ modulo 81. It verifies the
specified augmentation action, full inverse, all nine deck actions, all
21 native boundary columns, and the complete paired congruence. The final
125-dimensional maps are checked against the separately reconstructed
integer-source model, not only against their reduced block.

These are finite controls for the proof, not a classification of every
finite automorphism, an independent proof of (3), or a new distinguishing
profile. Preserving only the SCALED form $9h$ modulo 81 would lose two
digits; the program checks the desired $h$-isometry at full precision.
Finite fixed points may contain additional torsion directions and are
not identified with reductions of the rank-eight integral fixed lattice.

There is also an INTEGER control, not a mod-three rank guess. The invariant
cover-chain complex identifies its 17 constant orbit columns with the base
complex; the base boundary has Smith factors $1,1,3,3$. Its integral kernel
has rank 13. The fixed Gram matrix is divisible by nine; after division its
Smith factors are eight units and five zeros. An explicit integral complement
has odd, negative definite, unimodular Gram matrix of rank eight. All Smith
changes are checked by exact identities and unit determinants.
In contrast, the actual mod-three $H_2$ fixed space has dimension FIFTEEN:
the two Smith factors three disappear modulo three. This explicitly checks
why reduction and fixed points must not be interchanged in this proof.

Fresh controls: this program and the independent81/27 replayers each ran
twice with byte-identical sorted JSON. The new program rejects four invalid
targets (shape, out-of-range entry, nonisometry and noninteger data). Its
complete output SHA-256 is
`9cc6b375ddbd6ddec6357471b79167763cecbcdbdbe2a04d723b843894dace56`.
The frozen 79-file publication manifest, new AST, 86 local links and
specification/lesson-index checks pass. These are component checks, not a
formalization of the theorem. The full production Python suite is inherited
as a live run at the writing checkpoint; no new full-suite pass is asserted.
That run subsequently completed: **2,229 passed in 1955.25 seconds**
(2026-10-21 21:25 UTC). It checks unchanged production; the new research
controls above were run separately, and the geometric arguments are not Lean proofs.

## 6. The remaining global question

The definite-factor warning in the adic report can now be sharpened:
one may normalize a prescribed integral fixed-lattice isometry in every
local comparison without changing the native boundary. This removes a
possible local restriction; it does NOT provide a global patch.
Nor does it assert preservation of additional relative classes representing
individual proper section disks; those are extra markings not imposed here.

The outstanding arithmetic data are the nontrivial Hermitian components,
their determinant/special-genus information, their integral coupling to
the fixed part, and the marked radical-extension compatibility. A theorem
for an ordinary indefinite Hermitian lattice does not automatically handle
that full object. Neither global integer paired equivalence nor an
obstruction to it is proved here. No relative chain, homotopy or ambient
conclusion follows. The next useful computation must address integral
gluing/determinant data rather than increasing local precision.
