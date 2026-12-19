# A finite endpoint for the paired native-boundary lattice problem

Date: 2026-10-21. Status: `exact_external`: ordinary algebraic proof,
source-dependent geometric hypotheses, and independently replayed finite
dual witnesses. Specialist review remains outstanding. This is not a Lean
theorem, an actual modulo-81 isometry, or an ambient-neck equivalence.

**Cohomological refinement:** the
[projectively invisible polar lift](MATSUMOTO_PAIRED_CELLULAR_EQUIVALENCE.md)
now shows that the quotient correction can be lifted through a FREE
group-ring module. It can therefore retain the first averaged map's
action on EVERY positive group-cohomology group even while losing matrix
digits. The actual paired81 point preserves the canonical cellular class;
with the separate global patch this yields an integer class-preserving
comparison and an ABSOLUTE homotopy equivalence. Boundary-pair homotopy
and smooth/ambient equivalence remain unproved.

**Current follow-up:** the [actual paired81 witness and adic theorem](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md)
now meet the finite gate proved here. A native-boundary paired Z3[G]
isometry therefore EXISTS. The construction does not lift a prescribed
finite representative and does not yield an integer or ambient map.

## 1. The result and the remaining gate

For the actual disk pieces $Z_0,Z_{-3}$, keep the SAME native deck group
$G=C_3\times C_3$ and boundary identification as in the
[mod-nine report](MATSUMOTO_MOD9_EXTENSION_COMPATIBILITY.md). Set

$$M_s=H_2(\widetilde Z_s;\mathbb Z_3),\qquad
R=H_2(\widehat\Sigma\times S^1;\mathbb Z_3).$$

Here the boundary inclusions identify $R$ with the full primitive radical
of $M_s$. The source hypotheses are audited below. The theorem proved
in Section 2 gives

$$\boxed{\begin{aligned}
&\text{a paired }\mathbb Z_3[G]\text{-isometry }M_0\longrightarrow M_{-3}
\text{ fixing the native boundary exists}\\
&\quad\Longleftrightarrow\quad
\text{such an isometry exists modulo }81.
\end{aligned}}\tag{1}$$

This is an existence criterion for the OBJECTS, not a lifting claim for a
prescribed finite matrix. At this beam's initial checkpoint we had only
a witness modulo NINE. The subsequent actual81 witness now settles the
existence question positively by (1). No optimality
of 81 is claimed. This positive answer does not imply an integral,
relative-chain, homotopy, smooth, or ambient-neck equivalence.

## 2. General theorem with the boundary retained

Let $p$ be odd, $O=\mathbb Z_p$, $G$ finite and $e=v_p(|G|)$. Suppose
$M_0,M_1$ are finite free $O$-modules with exact $G$-actions and invariant
symmetric $O$-bilinear forms $b_i$. Suppose a common $O[G]$-lattice $R$
is embedded by $j_i:R\hookrightarrow M_i$ such that

1. $j_i(R)$ is primitive and is exactly the radical of $b_i$;
2. the induced form $h_i$ on $K_i=M_i/j_i(R)$ is unimodular.

An isometry is MARKED if $Tj_0=j_1$ pointwise, with the given group
identification fixed. A different prescribed exact boundary isomorphism
can be absorbed into $j_1$; independently varying finite markings are
not part of the statement.

**Theorem.** For every integer $N\ge\max(1,2e)$, a marked equivariant
paired isometry $M_0\to M_1$ exists if and only if one exists over
$(O/p^N)[G]$.

**Proof.** Write $m=|G|$ and $q=N-e$. Then $q\ge1$ and $q\ge e$.
All averages below are first taken over $\mathbb Q_p$; integrality is
proved, not assumed.

**First average.** Since the two radical embeddings are primitive, choose
ordinary $O$-linear splittings $M_i=R\oplus K_i$. Lift a finite isometry
to an $O$-linear isomorphism $T_0$ fixing $R$ EXACTLY, using the identity
radical block, zero lower-left block, and arbitrary lifts of the other
blocks. Its equivariance and pairing defects are divisible by $p^N$.
Put

$$T=\frac1m\sum_{g\in G}\rho_1(g)^{-1}T_0\rho_0(g).\tag{2}$$

Each summand differs from $T_0$ by $p^N\operatorname{Hom}_O(M_0,M_1)$.
Consequently $T-T_0$ is divisible by $p^{N-e}=p^q$, so $T$ is integral
and invertible. Reindexing the sum proves exact equivariance. Every
summand agrees with the prescribed marking on $R$, so $T$ fixes that
marking exactly. Its pairing defect is divisible by $p^q$.

**Quotient correction.** Let $\bar T:K_0\to K_1$ be the induced map and
use $h_0$ to define the adjoint operator

$$C=h_0^{-1}\bar T^{\,t}h_1\bar T=I+Z,
\qquad Z\in p^q\operatorname{End}_O(K_0).$$

It is $G$-equivariant and $h_0$-self-adjoint. Since $p$ is odd, the series

$$U=C^{-1/2}=\sum_{a\ge0}
\frac{(-1)^a\binom{2a}{a}}{4^a}Z^a\tag{3}$$

has $p$-integral coefficients and converges. Thus $U$ is equivariant,
self-adjoint, $U\equiv I\pmod{p^q}$, and $U^2C=I$.
Therefore $\bar T U$ is a quotient isometry.

**Second average.** In the ordinary splitting $M_0=R\oplus K_0$ set
$V_0=\operatorname{diag}(I_R,U)$. It is integral, fixes $R$ exactly,
and $V_0-I\in p^q\operatorname{End}_O(M_0)$. Put

$$V=\frac1m\sum_{g\in G}\rho_0(g)^{-1}V_0\rho_0(g).\tag{4}$$

Since $q\ge e$, averaging $V_0-I$ loses at most $e$ digits and remains
integral. The result is equivariant and fixes $R$ exactly. Since $U$
commutes with the quotient action, EVERY summand induces $U$ on $K_0$;
so does $V$. Its radical and quotient maps are respectively $I_R,U$,
both invertible, hence $V$ is invertible. This last argument is essential:
at $q=e$ it is not legitimate to assert $V\equiv I\pmod p$.

The composite $TV$ is equivariant, marked, and paired, because its
quotient map is $\bar T U$ and the forms pull back from the quotients.
The reverse implication is reduction modulo $p^N$. $\square$

The construction guarantees congruence to the input finite map only
through $N-2e$ digits, when $N>2e$. At $N=2e$ it need not retain even
the first digit. This is consistent with the certified nonliftable
mod-three representative in the mod-nine report.

## 3. Extension exponent and a possible refinement

Let $\epsilon=[0\to R\to M_0\to K_0\to0]$ in
$\operatorname{Ext}^1_{O[G]}(K_0,R)$. Its order divides $p^e$.
Indeed, an ordinary $O$-section $\sigma:K_0\to M_0$ exists. The integral
norm sum $\sum_g\rho_0(g)\sigma\bar\rho_0(g)^{-1}$ is $G$-linear
and induces $mI$ on the quotient. Thus $m\epsilon=0$; the unit factor
of $m$ can be removed. This is the usual extension/pullback formalism;
see [Stacks, Section 12.6](https://stacks.math.columbia.edu/tag/010I).

If $p^t\epsilon=0$ is known, a refined sufficient bound is

$$N\ge e+\max(1,t).\tag{5}$$

To prove this, retain (2)--(3), with $q=N-e\ge\max(1,t)$. There is an
integral $G$-map $s_t:K_0\to M_0$ inducing $p^tI$, because
$p^t\epsilon=0$. Write $U=I+p^qD$, with $D$ integral and equivariant,
and let $\pi:M_0\to K_0$. Instead of (4), use

$$V=I+p^{q-t}s_tD\pi.$$

It fixes $R$, induces $U$, and is invertible by the same exact-sequence
argument. This proves (5). It is not a claim that the bound is sharp.

For comparison, the same elementary proof gives these SUFFICIENT bounds:

| Structure retained | Sufficient $N$ | For $G=C_3^2$ |
|---|---:|---:|
| Module and primitive radical marking, no form | $e+1$ | modulo 27 |
| Nondegenerate unimodular equivariant form, no radical | $e+1$ | modulo 27 |
| Degenerate paired lattice and the full primitive radical marking | $\max(1,2e)$ | modulo 81 |

The first row uses only (2); the second corrects by $U$ directly, without
lifting it through a radical. Ordinary unpaired Maranda theory is not a
substitute for the third row: see the statement recalled in
[Segal's abstract](https://www.cambridge.org/core/journals/bulletin-of-the-london-mathematical-society/article/abs/some-remarks-on-padic-analytic-groups/BBCA852B54F86E5022A29C7FF9B0E02B).
For ordinary unimodular forms without a group or marking, see
[Schulze-Pillot, Corollary 5.17](https://arxiv.org/pdf/2008.12847).
Our explicit marked bound above is proved here; it is not attributed to
either of those sources, and no novelty claim is made for it.

## 4. Checking the actual hypotheses

The application of the theorem uses the following existing ordinary proofs,
not merely the ranks of a matrix modulo three:

- The [peripheral-diagram report, Section 3](MATSUMOTO_INDIVIDUAL_NECK_PERIPHERAL_BLINDNESS.md)
  identifies the two boundary-to-$C_3^2$ quotient maps literally in native
  coordinates. Hence the boundary covers, deck action and marked $R$ agree
  over the integers, not just modulo nine.
- The [covered-fiber audit, Section 6](MATSUMOTO_COVERED_FIBER_PAIRING_AUDIT.md)
  gives an integral right inverse, the entire primitive radical of rank 21,
  and a unimodular quotient of rank 104. The
  [native-boundary normalization](MATSUMOTO_NATIVE_BOUNDARY_MOD3_ISOMETRY.md)
  identifies the full boundary marking, including the fiber corrections.
- The actual universal-cover cellular cycle module is free of rank 125.
  Its forms and deck actions are integral. Tensoring with $\mathbb Z_3$
  retains the primitive embedding and unimodular quotient.

Thus $e=2$ and (1) follows. These source-to-geometry statements remain
ordinary mathematical arguments requiring review, not formal Lean results.

## 5. The actual radical extension has order nine

For BOTH pieces the exact extension $\epsilon_s$ over $\mathbb Z_3[G]$
has order NINE, not merely a known upper bound nine:

$$\boxed{9\epsilon_s=0,\qquad3\epsilon_s\ne0\quad(s=0,-3).}\tag{6}$$

The norm argument proves the first assertion. For the second, reduce the
actual free marked extension modulo nine and choose an ordinary section.
In the basis $[\iota_s(R),\text{section}]$ its action is

$$\rho_s(g)=\begin{pmatrix}r_s(g)&c_s(g)\\0&q_s(g)\end{pmatrix}.$$

The saved witness supplies an invariant row $\lambda:R/9\to\mathbb Z/9$
with $\lambda r_s(g)=\lambda$ for all nine elements. If $3\epsilon_s$
vanished, its reduction and pushout by $\lambda$ would split. For the two
group generators this would require a row $t$ satisfying

$$t(q_s(g)-I)=3\lambda c_s(g).\tag{7}$$

Let $A$ be the resulting $208\times104$ coefficient matrix and $b$ the
right side. The saved coefficient-nine row $w$ satisfies

$$wA=0\pmod9,\qquad wb=3\pmod9.$$

This rules out (7) independently of the elimination used to find $w$.
Changing the sign of $t$ or the cocycle convention does not change the
nonvanishing conclusion. A global splitting would reduce to a finite one,
so the finite dual proves $3\epsilon_s\ne0$ over $\mathbb Z_3[G]$.

This SAME order on both sides is NOT a distinguishing invariant. It only
rules out using $t=1$ in refinement (5) for these actual extensions.
It does not prove 81 is minimal or that modulo 27 could never suffice
by a different argument.

## 6. Reproducible evidence and next decision

The small [dual witness](diagnostics/matsumoto_radical_extension_order_witness.json)
is regenerated by the [producer](diagnostics/matsumoto_radical_extension_order.py).
The [independent checker](diagnostics/matsumoto_radical_extension_replay.py)
imports neither that producer nor its lifting/repair elimination solvers.
It rebuilds the native source using the disclosed earlier independent
replayer, checks both dual products directly, and rejects four malformed
or false controls. Shared source/surface primitives are not claimed to be
independent implementations of everything.

```bash
.venv/bin/python reports/diagnostics/matsumoto_radical_extension_order.py
.venv/bin/python reports/diagnostics/matsumoto_radical_extension_replay.py
.venv/bin/python reports/diagnostics/paired_precision_synthetic_controls.py
```

The last program checks 48 small synthetic constructions for $C_3$ and
$C_3^2$, with nontrivial radical extensions, both trivial and nontrivial
radical actions, two working precisions and
exact integer/rational arithmetic. Both averages are integral, equivariance
and the radical mark are exact, and the predicted paired congruences and
precision compatibility hold. Four invalid hypothesis controls are rejected.
These examples check implementation details of the proof; they do not prove
the theorem or supply an actual Matsumoto modulo-81 witness.

Fresh component gates: the three new programs and both prior mod-nine
independent replayers each ran twice with byte-identical sorted JSON. The
extension witness regenerates byte-for-byte, SHA-256
`7e3a5318591f24098db89a2f24ff33e7c8576669c94dfe2c8acb36271de5ecb3`.
Its two duals each have support 16. All finite negative controls pass.
The ten existing pointed/closed genus-two tests passed in 1.09 seconds;
the frozen 79-file publication manifest passed unchanged. Three new AST
checks, 91 local links and specification-section checks also pass.
These are component gates, not a fresh full Python-suite or Lean build.

The target established at this checkpoint was finite and precise: produce an actual
source-locked modulo-81 paired native-boundary isometry, OR an independently
certified obstruction to ALL such maps. A failure to lift one chosen
mod-nine representative is still insufficient. A modulo-27 stage may be
useful as part of that construction, not as a substitute for the endpoint.
The subsequent adic report now supplies the actual81 map and closes that
algebraic existence gate; global integral and geometric realization remain open.
Production Python, pinned dependencies, Lean, saved Hurwitz certificates
and frozen publication files are unchanged by this diagnostic beam.
