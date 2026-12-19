# The actual integral boundary-marked paired lattices agree

Date: 2026-10-21. Status: `exact_external`: ordinary arithmetic proof
with independently checked actual lattice inputs. Specialist review of
the mathematical argument and source-to-geometry input remains outstanding.
This is NOT a Lean proof or an explicit integer-isometry certificate.

**Subsequent refinement:** the
[native-fiber calculation](MATSUMOTO_BOUNDARY_CELLULAR_CLASS.md)
forces the remaining generator unit to lie in $\{1,4,7\}$. The
[local/global cellular reduction](MATSUMOTO_CELLULAR_LOCAL_GLOBAL_REDUCTION.md)
shows every locally realizable cellular action can be globalized. The
local $\kappa$-preserving orbit is still open; no geometry is inferred.

**Further update:** the [paired cellular theorem](MATSUMOTO_PAIRED_CELLULAR_EQUIVALENCE.md)
now closes this PARTICULAR class comparison with unit ONE. It gives an
absolute homotopy equivalence by a two-complex realization argument,
but not a boundary-pair homotopy equivalence or a smooth/ambient map.
The restrictions below describe what the lattice theorem ALONE implies.

## 1. Strongest conclusion and its exact boundary

For the actual two-Matsumoto disk pieces $Z_0,Z_{-3}$, retain the SAME
native deck group $G=C_3^2$, the integer modules

$$M_s=H_2(\widetilde Z_s;\mathbb Z),\qquad
R=H_2(\widehat\Sigma\times S^1;\mathbb Z),\qquad j_s:R\to M_s,$$

and their actual intersection pairings $B_s$. Let $K_s=M_s/j_s(R)$
and $J_s=K_s^G$.

**Theorem.** For ANY chosen integral isometry $T:J_0\to J_{-3}$,
there exists a $\mathbb Z[G]$-linear isomorphism $L:M_0\to M_{-3}$ with

$$\boxed{Lj_0=j_{-3},\qquad B_{-3}(Lu,Lv)=B_0(u,v),
\qquad L|_{J_0}=T.}$$

The last restriction denotes the induced quotient map. Native boundary
classes and deck labels are fixed pointwise; there is no automorphism of
$G$ or unlabelled-boundary quotient hidden in the statement.

Thus even the ENTIRE integral boundary-marked equivariant intersection
diagram cannot distinguish this pair. This upgrades the earlier local/
profinite blindness theorem. It does NOT prove relative-chain equivalence,
an isometry preserving additional proper-section-disk classes, equality
of Postnikov data, homotopy equivalence, diffeomorphism, or equivalence of
the individual embedded necks. Those conclusions remain unproved.

The proof below is existential through strong approximation. No specific
global $125\times125$ comparison matrix has been constructed; it need
not reduce to the previously saved modulo-81 witness.

## 2. Inputs, kept separate from the new argument

1. [Prime-local comparison](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md): the
   complete native-boundary paired diagrams agree at every prime.
2. [Fixed-factor patching](MATSUMOTO_FIXED_FACTOR_PATCHING.md):
   $J_s\cong-9I_8$, and the local comparison at three can be chosen to
   induce ANY prescribed $T\otimes\mathbb Z_3$ on $J_s$.
3. [Actual conductor normalization](MATSUMOTO_CONDUCTOR_GLUING.md):
   $\Gamma=\mathbb Z\oplus O^4$, $O=\mathbb Z[\zeta]$,
   $\lambda=1-\zeta$, and
   $$\mathfrak f=9\mathbb Z\oplus(\lambda^3O)^4.$$
   The normalized boundary loses primitivity, but its SATURATED
   overlattices match under the pointwise native mark. The original
   $M_s$ is exactly the preimage of $T_s=M_s/\mathfrak f\Gamma M_s$.
4. [Global normalized matching](MATSUMOTO_GLOBAL_EISENSTEIN_COMPARISON.md):
   there is a boundary-fixed paired $\Gamma$-isomorphism
   $\Phi:\Gamma M_0\to\Gamma M_{-3}$ inducing the chosen $T$.
   Its four nontrivial quotient factors have rank twelve and signature
   $(2,10)$.
5. [Exact form replay](diagnostics/matsumoto_eisenstein_forms_replay.py):
   each actual Hermitian quotient form $h$ has $9h$ integral over $O$
   and has a basis vector of $9h$-norm prime to three. The first such
   basis indices and norms in the recorded bases are:

   | Character | $s=0$: index, norm | $s=-3$: index, norm |
   |---|---|---|
   | $(1,0)$ | $0,-11$ | $0,-11$ |
   | $(0,1)$ | $4,-38$ | $2,-38$ |
   | $(1,1)$ | $1,-74$ | $1,-74$ |
   | $(1,2)$ | $4,-11$ | $4,-11$ |

   These are GLOBAL integer $O$-bases, not rational or merely local
   coordinates. The computational inputs and ordinary global arguments
   are different layers of evidence.

## 3. The essential congruence lemma

**Lemma.** Let $L$ be an $O$-lattice of rank at least three in an
indefinite Hermitian space over $E=\mathbb Q(\zeta)$. Suppose a rational
scaling of its form is integral on $L_3$ and represents a $3$-adic unit.
Every automorphism of $L_3$ has the same action modulo $\lambda^3$ as
some GLOBAL automorphism of $L$.

**Local determinant correction.** Work with the scaled form $h$. Choose
$v\in L_3$ with $h(v,v)$ a unit. The projection

$$P_v(x)=\frac{h(x,v)}{h(v,v)}v$$

is integral, self-adjoint and rank one. For any norm-one unit $\eta$,

$$q_\eta=1+(\eta-1)P_v$$

is an integral unitary automorphism with determinant $\eta$. If
$\eta\equiv1\pmod{\lambda^3}$, then $q_\eta$ is the identity modulo
$\lambda^3$. This proves an EXACT congruence-kernel determinant assertion,
not only surjectivity of the unrestricted determinant group.

The norm-one unit residues in $O_3/\lambda^3$ are precisely the six
distinct reductions of $\mu_6=\{\pm1,\pm\zeta,\pm\zeta^2\}$; see the
independently replayed [order computation](diagnostics/c3x3_conductor_replay.py).
For $u\in U(L_3)$ choose $\delta\in\mu_6$ with
$\det u\equiv\delta\pmod{\lambda^3}$. Replacing $u$ by
$q_{\delta/(\det u)}u$ changes no conductor-level action and makes its
determinant EXACTLY the global unit $\delta$.

**Global approximation, without losing integrality elsewhere.** Choose
a rational unitary $d$ of determinant $\delta$, using a rational
quasi-reflection. At every finite prime $p$ there is an integral local
unitary automorphism $w_p$ of determinant $\delta$. At three use the
corrected $u$; at every other prime the extension is unramified or split
and the local determinant group is full
([Kirschmer, Theorem 3.7](https://arxiv.org/pdf/1904.04518)). Outside
finitely many primes take $w_p=d$, which is already integral there.

Now $w_pd^{-1}\in SU(V_p)$ at every finite place. The indefinite real
space is isotropic, so strong approximation for $SU(V)$ supplies a
rational $a$ close enough to these finitely specified maps and integral
at all remaining primes. Choose the finite precisions so that
$ad(L_p)=L_p$ everywhere and $ad$ agrees with the corrected $u$ modulo
$\lambda^3$ at three. This is an open adelic condition; closeness at
the denominator primes of $d$ is included, not discarded. Then
$ad\in U(L)$ has the required reduction. A precise approximation
statement is [Kirschmer, Theorem 5.1.3, page 74](https://www.math.uni-bielefeld.de/~mkirschm/papers/herm.pdf).
Only the SPECIAL unitary group is approximated; no strong-approximation
claim for the full unitary group is used. $\square$

**The level is essential.** This is NOT surjectivity at arbitrary higher
precision. For example with $\tau=1+2\zeta$, the norm-one unit

$$\eta=\frac{1+3\tau}{1-3\tau}=\frac{-5+3\zeta}{7}$$

satisfies $v_\lambda(\eta-1)=3$, and is not congruent to any global
norm-one unit modulo $\lambda^5$. The same norm-line projection gives
a local automorphism of determinant $\eta$. But every global lattice
automorphism has determinant in $\mu_6$. Thus global unitary reduction
is NOT onto the local image modulo $\lambda^5$. This explicit negative
control is checked on all eight forms. The conductor is exactly shallow
enough; matching it does not lift a prescribed local map to all depths.

Source warning: the printed codomain $\{\pm1\}$ in the habilitation's
Definition 5.1.2 is a typographical error for the unitary determinant
codomain. We use its stated kernel $\det=1$, the special unitary group;
the argument does not treat all unitary determinants as signs.

## 4. Match the complete conductor data

Choose $\Phi$ from input 4. Choose an actual local marked paired map
$\ell_3:M_0\otimes\mathbb Z_3\to M_{-3}\otimes\mathbb Z_3$ inducing
the SAME $T_3$, using input 2. Extend it to normalized spans and set

$$h=\widetilde\ell_3\Phi_3^{-1}
\in\operatorname{Aut}_{\Gamma_3}(\Gamma_3M_{-3};B,j).$$

Use a fixed global splitting at the SATURATED radical. Since $h$ fixes
the native boundary pointwise, it fixes that saturated radical pointwise.
Since its action on $J_{-3}\otimes\mathbb Z_3$ is identity, it also acts
identically on the trivial nondegenerate quotient
$J_{-3}^\#\otimes\mathbb Z_3$. Its remaining diagonal actions are four
elements of $U(L_{-3,i}\otimes\mathbb Z_3)$.

Apply the lemma independently to those four actions. The off-diagonal
radical shears belong to
$\operatorname{Hom}_{\Gamma_3}(\Gamma_3K_{-3},R^{\mathrm{sat}}_3)$.
The corresponding GLOBAL Hom module surjects onto its conductor-level
reduction: its components are finite matrices over $\mathbb Z$ or $O$,
whose maps to $\mathbb Z_3/9$ or $O_3/\lambda^3$ are onto. Thus a
GLOBAL boundary-fixed paired $\Gamma$-automorphism $A$ has precisely
the same reduction as $h$ modulo $\mathfrak f$ on the full normalized
middle lattice. No saturated boundary direction or shear is omitted.

Consequently $A\Phi$ has the same conductor-level reduction as
$\widetilde\ell_3$. The latter carries $T_0$ onto $T_{-3}$ because
$\ell_3$ is an isomorphism of the ORIGINAL local lattices. The finite
conductor quotients are all $3$-primary, so completion loses no data
in this assertion. Therefore $A\Phi(T_0)=T_{-3}$ globally.

Taking inverse images in $\Gamma M_s$ gives $L:M_0\to M_{-3}$.
It preserves the form, fixes native $R$ pointwise and induces $T$,
proving the theorem. $\square$

## 5. Hostile-audit gates

| Potential invalid shortcut | What the proof actually uses |
|---|---|
| Local isometry implies global isometry | A separate global genus theorem and a conductor-level approximation proof |
| $O$ is a PID, hence all forms match | Determinant/special-genus calculation and indefiniteness |
| A full determinant group suffices | Explicit determinant surjectivity of the LEVEL-$\lambda^3$ kernel |
| Arbitrary $3$-adic determinants globalize | Match a global root modulo the conductor; correct the remaining local determinant by a level-kernel reflection |
| Ignore the compact definite factor | Synchronize the actual fixed action using its prior local lifting theorem |
| Split the nonprimitive boundary | Split only at its certified primitive SATURATION |
| Approximate only at three | Include all denominator primes of the rational determinant representative |
| Normalize away the original extension | Carry the full conductor submodule and use its exact inverse image |
| An existential isometry is an ambient map | No relative-chain, section-disk or geometric realization is inferred |

The existing explicit modulo-81 certificate does not mechanically prove
this new global theorem. Its role is the previously proved local existence
input. The new form certificates establish the actual norm-line and
integral-basis hypotheses. Published arithmetic and the ordinary argument
above bridge these inputs. Expert review is still required.

## 6. Research consequence

Stop looking for a distinguishing invariant that is a function only of
this entire integral paired native-boundary homology diagram. It agrees,
not merely in the tested coefficient ranges. Constructing an explicit
integer map remains a possible verification task, but is NOT a new
distinguishing-invariant direction.

The meaningful remaining targets retain information this theorem does
not impose: relative cellular/Postnikov data, normal or quadratic
enhancements, actual proper-section-disk classes, or relative cap geometry.
This is not an invitation to retry characteristic classes already
determined by the same integral pairing.
The individual-neck ambient-equivalence question and the withdrawn
unstabilized total-space-constancy claim remain OPEN. No current source
definition, curve encoding, Hurwitz classification, complete common-neck
theorem, frozen publication or remote repository is changed by this result.

### A concrete next algebraic question

The actual two-dimensional handle spines have the exact augmented
cellular sequences

$$0\longrightarrow M_s\longrightarrow\Lambda^{17}
\longrightarrow\Lambda^4\longrightarrow\Lambda
\longrightarrow\mathbb Z\longrightarrow0.$$

Their cellular Yoneda classes $\kappa_s\in H^3(G;M_s)$ have order
EXACTLY nine, and $H^3(G;M_s)\cong\mathbb Z/9$. Indeed free
$\mathbb Z[G]$-modules have vanishing positive group cohomology, and
the invariant augmentation $\Lambda^G\to\mathbb Z$ has image
$9\mathbb Z$. Three connecting maps identify the cellular extension
with the image of $1\pmod9$. This ordinary dimension-shifting proof
uses the actual cellular complex, not a guess from finite ranks.

The next target is NOT just equality of these cyclic groups or orders.
Let $\mathcal A=\operatorname{Aut}_{\Lambda}(M_{-3},B_{-3};j_{-3})$
and let $H$ be its image in
$\operatorname{Aut}(H^3(G;M_{-3}))=(\mathbb Z/9)^\times$.
Any paired marked isometry $L$ carries $\kappa_0$ to
$u\kappa_{-3}$ for a unit $u$ (subsequently restricted to $1,4,7$
by the native-fiber calculation). A $\kappa$-preserving
paired marked isometry exists if and only if $u\in H$. Neither $u$
nor this image $H$ is yet computed. Failure for ONE chosen isometry
would not settle the orbit question. Retaining the full boundary
homotopy data would be an additional step even after this match.

For context, the role of the Postnikov class alongside the module and
pairing is explicit in
[Hambleton--Nicholson, Section 1a](https://arxiv.org/pdf/2412.15089).
Their closed-doubling and minimality hypotheses are not silently applied
to our marked pieces with boundary. No homotopy or ambient conclusion
is obtained from that citation.

## 7. Reproducibility scope

```bash
uv run python reports/diagnostics/matsumoto_eisenstein_forms.py --compact
uv run python reports/diagnostics/matsumoto_eisenstein_forms_replay.py
```

The saved form witness regenerates exactly. Its SHA-256 is
`1bac31e83594794904cf3e11f8dca84ce891a0dda937251cc05a0ea9a7e7ca0b`.
The separate replay checks all eight actual whole lattices, their forms,
72 exact quasi-reflection controls, the standard-model profile, the
higher-level determinant negative, and six rejection controls. Its
[deterministic log](diagnostics/matsumoto_eisenstein_forms_replay_log.json)
is secondary to the ordinary proof, not a certificate of a constructed
global integer map. The original 79-file publication manifest is unchanged.
