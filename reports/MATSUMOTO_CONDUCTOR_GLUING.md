# Explicit conductor gluing, with the nonprimitive boundary retained

Date: 2026-10-21. Status: `exact_external`: ordinary order/lattice
arguments and independently replayed integer certificates. The source-to-
geometry interpretation remains subject to specialist review. No global
paired integer isometry, inequivalence, or ambient-neck result is claimed.

**Subsequent update:** the [global comparison](MATSUMOTO_GLOBAL_EISENSTEIN_COMPARISON.md)
now matches the normalized forms, and the
[integral paired-blindness proof](MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md)
settles the actual two gluing orbits by an ordinary existence argument.
The NOT-YET-computed statements below record this preparatory checkpoint;
the concrete conductor and boundary certificates remain unchanged.

## 1. What is now concrete

Let $G=C_3^2$, $\Lambda=\mathbb Z[G]$, and keep the actual marked
paired lattices $M_s$, $R$, $K_s=M_s/R$ for $s=0,-3$. The
[profinite comparison](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md) and
[fixed-factor normalization](MATSUMOTO_FIXED_FACTOR_PATCHING.md) remain
in force. The remaining word "gluing" can now be replaced by explicit
order arithmetic and finite module presentations.

Put $E=\mathbb Q(\zeta)$, $\zeta^2+\zeta+1=0$, $O=\mathbb Z[\zeta]$,
and $\lambda=1-\zeta$. The normalization and conductor are

$$\boxed{\Gamma=\mathbb Z\oplus O^4,\qquad
\mathfrak f=(\Lambda:\Gamma)=9\mathbb Z\oplus(\lambda^3O)^4.}\tag{1}$$

The actual saturations $\widetilde M_s=\Gamma M_s\subset M_s\otimes\mathbb Q$
and $\widetilde R_s=\Gamma j_s(R)$ satisfy:

| Exact quantity | $s=0$ | $s=-3$ |
|---|---|---|
| $[\widetilde M_s:M_s]$ | $3^{91}$ | $3^{91}$ |
| $[\widetilde R_s:j_s(R)]$ | $3^{14}$ | $3^{14}$ |
| $\operatorname{Sat}_{\widetilde M_s}(\widetilde R_s)/\widetilde R_s$ | $C_3\oplus C_9^2$ | $C_3\oplus C_9^2$ |
| Support of that defect in $\Gamma$ | trivial $\mathbb Z$ factor | trivial $\mathbb Z$ factor |
| $[\Gamma K_s:K_s]$ | $3^{72}$ | $3^{72}$ |
| $|M_s/\mathfrak f\widetilde M_s|$ | $3^{103}$ | $3^{103}$ |

In particular, normalizing DESTROYS primitivity of the actual boundary
image, even though $j_s(R)$ is primitive in $M_s$. The quotient
$\widetilde M_s/\widetilde R_s$ has torsion $C_3\oplus C_9^2$.
Replacing it silently by $\Gamma K_s$ would lose this data. The same
defect on both sides does NOT distinguish the pieces; it rules out a
specific invalid shortcut in a proposed integral comparison.
Moreover the two saturated radicals agree as OVERLATTICES of the common
marked $\Gamma R$, not merely as abstract torsion groups. This is checked
in the shared boundary coordinates; it is not inferred from equal Smith factors.

## 2. The order and conductor, by direct calculation

Write the group elements as $x^iy^j$, $0\le i,j<3$. Use the four
character representatives

$$\chi_{10},\chi_{01},\chi_{11},\chi_{12},\qquad
\chi_{ab}(x^iy^j)=\zeta^{ai+bj}.$$

Together with augmentation, evaluation gives $\Lambda\hookrightarrow\Gamma$.
In the bases $(x^iy^j)$ and $(1;1,\zeta;\ldots;1,\zeta)$ its integer
matrix $F$ has determinant $-3^7$ and Smith factors
$1,1,1,3,3,3,3,3,9$. Its inverse has denominator nine. The field order
$O$ is maximal since its discriminant $-3$ is square-free, so the product
is the normalization. In particular $[\Gamma:\Lambda]=3^7$.

Fourier inversion says that a tuple $(n,z_1,\ldots,z_4)$ belongs to
$\Lambda$ precisely when, for every $g\in G$,

$$n+\sum_{a\in\{10,01,11,12\}}
\operatorname{Tr}_{E/\mathbb Q}(z_a\chi_a(g)^{-1})\equiv0\pmod9.\tag{2}$$

On an isolated trivial component this is $9\mid n$. On an isolated
Eisenstein component, write $z=a+b\zeta$; the conditions are

$$2a-b\equiv-a-b\equiv-a+2b\equiv0\pmod9.$$

They describe $a\in3\mathbb Z$, $b\equiv-a\pmod9$, the ideal
$\lambda^3O$. Its multiplication matrix is
$\left(\begin{smallmatrix}-3&6\\-6&3\end{smallmatrix}\right)$ with
determinant 27. These isolated intersections are ideals; every conductor
element must belong to them after multiplication by the product idempotents.
Their direct sum is contained in $\Lambda$, proving both containment and
MAXIMALITY in (1). Consequently

$$|\Gamma/\mathfrak f|=3^{14},\qquad |\Lambda/\mathfrak f|=3^7.$$

These are standard conductor arguments made explicit, not a claimed new
normalization theorem.

## 3. A marked gluing criterion that does not discard the extension

For ANY $\Lambda$-lattice $M$, form its literal $\Gamma$-span in
$M\otimes\mathbb Q$, not an assumed exact tensor product. Since
$\mathfrak f\Gamma\subset\Lambda$,

$$\mathfrak f\widetilde M\subset M\subset\widetilde M,
\qquad T_M=M/\mathfrak f\widetilde M
\subset\widetilde M/\mathfrak f\widetilde M.$$

The original lattice is exactly the inverse image of $T_M$. In other
words the following square is a pullback:

$$\begin{array}{ccc}
M&\lhook\joinrel\longrightarrow&\widetilde M\\
\downarrow&&\downarrow\\
T_M&\lhook\joinrel\longrightarrow&\widetilde M/\mathfrak f\widetilde M.
\end{array}$$

**Standard marked paired criterion.** A native-boundary paired
$\Lambda$-isomorphism $M_0\to M_{-3}$ exists if and only if there is
a paired $\Gamma$-isomorphism $\Phi:\widetilde M_0\to\widetilde M_{-3}$
which agrees with the prescribed identification on $\Gamma R$ and whose
finite reduction sends $T_{M_0}$ onto $T_{M_{-3}}$.

**Proof.** An integer $\Lambda$-map extends uniquely over $\mathbb Q[G]$,
and hence over the two $\Gamma$-spans. Conversely a $\Gamma$-map carrying
the finite submodules carries their inverse images onto one another.
Both directions retain the form and the pointwise mark. $\square$

The saturated form need not be integral or unimodular: its values here lie
in $\frac19\mathbb Z$, and nine times its Gram matrix is checked integral.
Nor is $\Gamma R$ automatically primitive. The FULL middle module and
marked embedding above retain the radical-extension compatibility that
would be lost by comparing quotient forms alone.

For the ACTUAL pair, the certificate also identifies the saturated radicals
pointwise inside the common $R\otimes\mathbb Q$. After making that check,
one may split the sequences with the SATURATED radicals: $\Gamma K_s$ is
torsion-free over the product of Dedekind domains, hence projective. Thus
the marked paired $\Gamma$-objects are isomorphic if and only if their
nondegenerate $\Gamma K_s$ forms are isomorphic. This does not erase the
original boundary extension: its gluing still resides in $T_{M_s}$.

The trivial part of $\Gamma K_s$ is already $-\frac19 I_8$. Indeed the
fixed lattice $J_s=K_s^G$ is primitive in the unimodular $K_s$; restriction
of integral functionals to $J_s$ is onto. The rational self-adjoint
projection $N_G/9$ therefore projects $K_s$ onto $J_s^\#$, the dual of
$(\mathbb Z^8,-9I_8)$. The remaining normalized forms are FOUR fractional
Eisenstein Hermitian lattices of rank twelve and signature $(2,10)$.
Their global isometry classes have NOT yet been compared.

After choosing a $\Gamma$-linear splitting, the normalized boundary-fixed
paired automorphism group has the ordinary block description

$$\operatorname{Hom}_{\Gamma}(\Gamma K_s,R^{\mathrm{sat}}_s)
\rtimes\left(O(-I_8;\mathbb Z)\times\prod_{i=1}^4U(L_{s,i})\right).$$

The additive part has integer rank $8\cdot5+4(12\cdot2\cdot2)=232$.
This describes the group whose finite image is needed; no generators or
complete finite image of the four GLOBAL unitary groups are asserted.

For these actual modules the rational component ranks are
$(13;14,14,14,14)$ for $M$, with the last four ranks over $E$.
Thus $|\widetilde M/\mathfrak f\widetilde M|=3^{194}$, not 144.
The concrete finite submodule is presented by $9H^{-1}\mathbb Z^{125}$
inside that quotient, where $H/9$ is the certified normalized basis.
The ideal is principal in $\Gamma$, generated by
$(9,\lambda^3,\ldots,\lambda^3)$, so its action gives the finite quotient
presentation directly. The GLOBAL isometry orbit of the two finite
submodules has NOT been computed.

## 4. A small scalar quotient, and its strict limitation

For a ring with involution write $U_1(A)=\{u: u\bar u=1\}$. Reduction
at the conductor gives

$$\boxed{U_1(\Gamma/\mathfrak f)/U_1(\Lambda/\mathfrak f)
\cong C_2^4\oplus C_3^2.}\tag{3}$$

Indeed $U_1(\mathbb Z/9)=\{\pm1\}$. In $O/\lambda^3$, use coordinates
$(a\bmod3,a+b\bmod9)$. The norm-one residues are exactly the six
distinct reductions $\pm1,\pm\zeta,\pm\zeta^2$. Thus the numerator
has $2\cdot6^4=2592$ elements. Each has a unique norm-one lift to
$\Gamma$ using these roots. Membership in $\Lambda/\mathfrak f$ is
therefore membership of that lift in $\Lambda$, since $\mathfrak f\subset\Lambda$.
For $u=\sum a_gg\in\Lambda$ with $u\bar u=1$, the identity coefficient
is $\sum a_g^2=1$; hence $u=\pm g$. The denominator has 18 elements.

Write an element as $(s_0;s_a\zeta^{k_a})$, $s_a\in\{\pm1\}$.
Four relative signs $s_a/s_0$ and the two residues

$$k_{11}-k_{10}-k_{01},\qquad
k_{12}-k_{10}-2k_{01}\pmod3$$

give a surjective homomorphism with kernel $\pm G$, proving (3).

This is RANK-ONE ORDER arithmetic. We have not identified it with
determinants of the relevant higher-rank paired lattice automorphisms,
especially with the boundary mark fixed. It is not an invariant of the
two monodromies, not an inequivalence witness, and not a count of their
global lattice classes. It gives explicit arithmetic coordinates to
investigate, not a replacement for the gluing-orbit calculation.

## 5. Actual integer and boundary certificates

The selected rank-28 cellular minors have integer determinants $-1,+1$.
The [integer-source program](diagnostics/matsumoto_integer_cycle_coordinates.py)
therefore constructs genuine global rank-125 cycle bases (maximum entries
four and five), not merely $3$-adic coordinates. All native boundary,
deck and Gram equations are checked over the integers, with array overflow
bounds enforced.

The [normalization certificate](diagnostics/matsumoto_global_normalization_witness.json)
records $H$ and modular span witnesses. Let $A$ be the integer matrix
generating $9\Gamma M$, including $9I$ explicitly. The
[separate checker](diagnostics/matsumoto_normalization_replay.py) verifies

$$H^{-1}A\text{ integral},\qquad AX\equiv H\pmod9.$$

The first proves one lattice inclusion; the second proves the reverse
because the missing multiple of nine is supplied by $9I$. No trust in
the Hermite algorithm is needed for this normalization-layer check.

For the normalized boundary the certificate factors its embedding as
$C=EA_R$, with an integral $E$ having a unit coordinate minor. Thus $E$
is a primitive frame of its saturation. Unimodular $21\times21$ matrices
check a Smith identity for $A_R$, with factors $1^{18},3,9,9$.
The original boundary has a separately checked integer left inverse,
so its primitivity BEFORE normalization is also certified. The paired
radical and conductor-image equations are checked directly.

The index identity

$$91=14+5+72$$

now follows from the exact sequence on the actual spans: the saturated
boundary has index $3^{14+5}$ over the original boundary, and the remaining
quotient index is $3^{72}$. No exactness of tensoring by $\Gamma$ was assumed.

## 6. Reproduction and remaining gate

```bash
.venv/bin/python reports/diagnostics/c3x3_conductor_producer.py
.venv/bin/python -I -S reports/diagnostics/c3x3_conductor_replay.py
.venv/bin/python reports/diagnostics/matsumoto_normalization_producer.py
.venv/bin/python reports/diagnostics/matsumoto_normalization_replay.py
```

The order checker is standard-library-only. It checks 324 trace residue
cases and ALL 2592 unitary residues, with four false-certificate controls.
The actual normalization checker uses direct span and unimodular identities,
not the producer's normalization Hermite/Smith or lifting solvers. Shared
integer source and surface primitives are disclosed; the latter still use
their earlier audited Smith routines. Independence of every primitive is
not claimed. Four false normalization certificates are rejected.

The next gate is to classify the marked paired $\Gamma$-objects and compute
the reductions of their GLOBAL isometry groups on the concrete finite
gluing modules. Using all local isometries there would only reproduce the
already known profinite match. No global integer or geometric comparison
has been obtained, and none of the equal indices above proves one.
The saturated-boundary check sharpens the first step to the four actual
rank-twelve Hermitian forms; no self-duality or genus-one shortcut has
been assumed for those fractional lattices.

Verification closeout: six selected diagnostic programs ran twice with
byte-identical sorted JSON, and both new artifacts regenerate byte-for-byte.
The conductor artifact SHA-256 is
`8ec9450966ff210c31e41d1c56d2224674211f546329e9ee2be62e9344f40d94`;
the actual normalization artifact SHA-256 is
`2b1221bb573bedf6e5c07681d3b8a534e7391060a147debd3b7de00e87fccbee`.
Five new AST checks, 92 local links, specification/lesson-index checks
and the unchanged frozen 79-file manifest pass. The inherited full
production suite completed with **2,229 passed in 1955.25 seconds**;
certificate/artifact checks and the **3,017-job Lean build** also passed.
These regressions do not formally prove the new ordinary mathematics or
its geometric interpretation. No production or Lean source was changed.
