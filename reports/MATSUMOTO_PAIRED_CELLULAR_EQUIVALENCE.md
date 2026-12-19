# The paired cellular 2-types agree; the boundary homotopy map is still missing

Date: 2026-10-21. Status: `exact_external`: ordinary proof with source-locked
finite inputs and fresh independent replay of the paired81 class filling.
Specialist review remains outstanding.
This is not a Lean proof, a constructed integer comparison matrix, a
relative-boundary homotopy equivalence, or a diffeomorphism theorem.

**Stronger follow-up:** the
[relative two-type theorem](MATSUMOTO_RELATIVE_TWO_TYPE_EQUIVALENCE.md)
now matches the actual projected boundary maps under a global paired
comparison, using exact relative cocycles and separate coefficient-27
replay. The target of the matched boundary maps is the Postnikov
TWO-TYPE, not the actual disk piece. Full boundary-pair homotopy and
smooth/ambient realization remain unproved.

## 1. Strongest statement

For the actual two-Matsumoto disk pieces $Z_0,Z_{-3}$, with the SAME
native $G=C_3^2$, there exists a GLOBAL $\mathbb Z[G]$-isomorphism
$L:M_0\to M_{-3}$ such that

$$\boxed{Lj_0=j_{-3},\qquad L^tB_{-3}L=B_0,
\qquad L_*\kappa_0=\kappa_{-3}.}$$

Any prescribed integral isometry of the fixed quotients may be imposed.
The common boundary mark is pointwise on all twenty-one native classes;
there is no deck-group permutation. The canonical cellular classes are
the GENERATORS fixed by the actual augmented cellular complexes, not
arbitrarily renamed generators of abstract groups.

**Absolute homotopy corollary.** There is a homotopy equivalence
$Z_0\simeq Z_{-3}$ inducing the native identity on $G$ and such a map
$L$ on $\pi_2$. In particular the induced $\pi_2$ map preserves the
equivariant pairing and the native boundary $H_2$ inclusion.

This is NOT a homotopy equivalence of boundary-marked PAIRS. We have
not made the actual boundary maps commute up to homotopy, tracked the
proper section disks, or constructed a smooth map. Individual ambient
neck equivalence remains open. Nothing here revives the withdrawn
unstabilized diffeomorphism claim for the closed $W_n$ family.

## 2. Why the finite-precision correction can retain cohomology

Let $p$ be odd, $O=\mathbb Z_p$, $A=O[G]$, $m=|G|=p^eu$ with
$u\in O^\times$. Suppose $0\to R\to M\xrightarrow{\pi}K\to0$
is exact with $K$ free over $O$.

**Projectively invisible lift lemma.** If $U\in\operatorname{Aut}_A(K)$
satisfies $U=I+p^qD$, $q\ge e$, it has a lift $V\in\operatorname{Aut}_A(M)$
fixing $R$ pointwise such that $H^r(G;V)=I$ for EVERY $r>0$.

**Proof.** Choose an ordinary $O$-section $\sigma:K\to M$. Put
$F=A\otimes_OK$, with $G$ acting only on the first factor, and define

$$i(k)=\sum_{g\in G}g\otimes g^{-1}k,\qquad
b(g\otimes k)=g\sigma(k).$$

Both maps are $A$-linear, and $\pi bi=mI_K$. Set

$$V=I_M+p^{q-e}u^{-1}biD\pi.$$

It fixes $R$, induces $U$ on $K$, and is invertible because its radical
and quotient maps are invertible. The difference $V-I$ factors through
the FREE $A$-module $F$. Positive group cohomology of $F$ vanishes, so
$H^r(G;V-I)=0$ for $r>0$. $\square$

This is a norm/projective-factorization argument. It does NOT claim
$V\equiv I\pmod p$ at $q=e$, nor that a selected finite matrix lifts.

Apply the original
[paired finite-precision proof](MATSUMOTO_PAIRED_FINITE_PRECISION.md)
to a paired marked point modulo $p^N$, $N\ge\max(1,2e)$. Its first
average gives an EXACT marked $A$-isomorphism $T$, congruent to the
input through $N-e$ digits. The quotient polar correction is
$U=I+p^{N-e}D$. Lift it by the lemma instead of treating its second
average as a completely uncontrolled correction. Then $TV$ is paired,
marked, and has EXACTLY the same positive group-cohomology action as
$T$. The whole matrix may change even its first digit, while its
cohomology action does not change at all.

For the actual $G=C_3^2$, input modulus 81 gives $N-e=2$, so $T$
agrees with the input modulo nine. Since $H^3(G;M_s)=\mathbb Z/9$,
a mod-nine comparison of the integral cellular cocycles determines
whether $T$ preserves their classes: reduction is injective in this
degree. No higher-precision search is necessary.

## 3. The already saved paired81 point has the right class

The existing full $125\times125$ paired native-boundary witness has
matrix SHA-256

```text
668584a947bcb918f78d710d92281ddea084bcc4c6abfa013a7b3ca06ab2c77c
```

The [new small class witness](diagnostics/matsumoto_mod81_cellular_class_witness.json)
binds to that exact matrix. It gives a primal filling

$$L_{81}\kappa_0-\kappa_{-3}=\delta^2\beta\pmod9.$$

The [separate replayer](diagnostics/matsumoto_mod81_cellular_replay.py)
reconstructs the actual integer models, replays ALL paired81 equations,
and checks this filling and the canonical cohomology dual. The transport
unit is ONE, not merely one of $1,4,7$.

Thus the preceding lemma produces an actual paired native-boundary
$\mathbb Z_3[G]$-isomorphism preserving $\kappa$. The
[cellular local/global reduction](MATSUMOTO_CELLULAR_LOCAL_GLOBAL_REDUCTION.md)
then gives the claimed GLOBAL integer map, preserving the class and
the chosen integral fixed action. This proves the theorem in Section 1.

The image of the entire paired automorphism group on $H^3$ need not be
classified to prove this particular equivalence. Finding one correctly
class-preserving comparison is enough. We do NOT claim that image is
trivial or all of $\{1,4,7\}$.

## 4. Realize the map on the absolute two-dimensional spines

Here is a conventional proof of the absolute homotopy corollary, keeping
the missing relative statement explicit. Let $X_s$ be the actual finite
two-dimensional handle spine of $Z_s$. In THIS section the coefficient
ring is $\Lambda=\mathbb Z[G]$, not the completed ring in Section 2.

Choose a cellular map $f_0:X_0\to X_{-3}$ inducing the native identity
on $G$. Such a map exists: choose representative target loops for the
source one-cells; all source relators are trivial in the target group,
so extend over the two-cells. Let $h$ be its induced map on $\pi_2$.
Naturality of the cellular extension gives $h_*\kappa_0=\kappa_{-3}$.

For the source sequence $0\to M_0\to C_2\to B_1\to0$, the obstruction
to extending a $\Lambda$-map $a:M_0\to M_{-3}$ to $C_2$ is its image in

$$\operatorname{Ext}^1_\Lambda(B_1,M_{-3})
\cong\operatorname{Ext}^3_\Lambda(\mathbb Z,M_{-3})=H^3(G;M_{-3}).$$

The isomorphism uses the free $C_1,C_0$ terms; the obstruction is
$a_*\kappa_0$. Apply it to $a=L-h$, whose obstruction is zero.
Therefore $L-h$ extends to a $\Lambda$-map $C_2\to M_{-3}$.
Alter the chosen filling of each two-cell by the corresponding sphere
representative in $\pi_2(X_{-3})$. This does not change the one-skeleton
map and realizes $L$ exactly on $\pi_2$.

The resulting map $f$ is an isomorphism on $\pi_1$ and $\pi_2$.
Its lift between simply connected TWO-dimensional universal covers is
an isomorphism on all homology: degree two is Hurewicz, degree one
vanishes, and higher cellular homology vanishes. The simply connected
homology/Whitehead theorem, then the ordinary CW Whitehead theorem,
make $f$ a homotopy equivalence.

No part of that construction controls the map on the three-dimensional
boundary. Altering two-cell fillings is not a relative-boundary argument.
Equality of boundary $H_2$ and of the native $\pi_1$ quotient is not
being promoted to a homotopy between the full boundary maps.

## 5. What this changes about the next research step

The abstract complement's module, pairing, canonical cellular generator
and absolute homotopy type now agree, with the boundary $H_2$ mark.
The useful frontier is the ACTUAL boundary homotopy map and proper
section/cap data. More ordinary paired-homology profiles or another
local generator orbit search cannot distinguish this particular pair.
An explicit global integer matrix would provide additional independent
verification, not a new distinguishing invariant.

```bash
uv run python reports/diagnostics/matsumoto_mod81_cellular_producer.py --compact
uv run python reports/diagnostics/matsumoto_mod81_cellular_replay.py
```

The norm/projective lemma, procyclic-family bridge and absolute homotopy
realization are ordinary mathematical proofs, not Lean or machine-
constructed geometric maps. Primary geometric inputs and these arguments
still require specialist review. No novelty claim is made.

Fresh verification: the three new discovery witnesses regenerate with
byte-identical canonical output. Separate replayers pass seven cellular,
five principal-correction and four paired81/class rejection controls.
The [paired81/class replay log](diagnostics/matsumoto_mod81_cellular_replay_log.json)
has SHA-256
`bd3602fdb4cf3d66eba9a3b6929f59a9376bbcc7bc2aa06b66ed89ed216e374a`;
the small class witness has SHA-256
`41b3e611881733d20e7e550ff32608c1be31451c9e7c2161df8140771fd636c1`.
The unchanged production suite passes **2,229 tests**; all selected
deterministic artifact checks and the **3,017-job Lean build** pass.
Those production checks do not formalize these new ordinary proofs.
The frozen 79-file publication manifest remains unchanged.
