# Repair-or-close assessment of the Matsumoto extension problem

Date: 2026-09-06 (Pacific).

## Verdict: C. BARBELL_CLASS_OBSTRUCTED

The extension is **not repaired**. The new results rule out several
precisely defined broad repair classes, beyond the original fixed-disk
claim. They do not determine the extension subgroup or the smooth types
of all the total spaces.

The preceding goal turn was progress: it produced the source-based fatal
audit and corrected the public-facing theorem boundary. This turn began
by reading the complete new objective, checking the current files, and
writing the standalone obstruction before pursuing repairs.

## 1. Exact target and distinctions

Let $Y=(S^2\times T^2)\#4\overline{\mathbb {CP}}^2$, and let $\Sigma$
be Matsumoto's regular genus-two fiber. The source chart fixes
$d=(t_4t_3)^6$. Write

$$E_{\mathrm{pf}}=\{n\in\mathbb Z:\text{some }\Phi\in
\operatorname{Diff}^+(Y,\Sigma)\text{ has germ }(x,z)\mapsto(d^n(x),z)\}.$$

This is the product-framed subgroup relevant to the specified fiber sum.
Older reports sometimes used $E$ for the subgroup $E_{\mathrm{pair}}$
without the normal-germ condition. No equality between these groups is
assumed:

$$\{0\}\subseteq E_{\mathrm{pf}}\subseteq E_{\mathrm{pair}}
\subseteq\mathbb Z.$$

Each is a subgroup, hence of the form $k\mathbb Z$ with $k\ge0$ and
$0\mathbb Z=\{0\}$. No nonzero element of either subgroup is established
here, and no arbitrary nonzero exponent is excluded. In the requested
product-framed sense, **$E$ remains open**.

The classification
$W_m\sim_{H,\mathrm{conj}}W_n\Longleftrightarrow |m|=|n|$
is logically separate and unchanged. It is a closed mapping-class-group
classification, not an ambient four-manifold classification.

## 2. Precise obstruction, completed first

[MATSUMOTO_COCORE_OBSTRUCTION.md](MATSUMOTO_COCORE_OBSTRUCTION.md)
identifies the four proper disks, their distinct boundary circles, and
their signed cocore classes. The boundary-relative barbell has variation

$$V_\beta:\mathbb Z^2\to\mathbb Z^2,\qquad
V_\beta=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

No nonzero power can preserve a proper disk of nonzero relative class.
The exact failed arrow was from fixed cuff/disk **germs** to fixed entire
proper disk components. No change of local collar can repair it.

## 3. Outside correction: the primary route closes immediately

There are two distinct impossibility statements.

1. If $C$ is supported outside $B$, it is identity on $B$ and cannot
   change $\beta(K)\subset B$ at all. It realizes zero, not inverse,
   local cocore variation.
2. If $C$ preserves $\Sigma$ (in particular $C|_\Sigma=\mathrm{id}$),
   then $C\beta$ preserves $\Sigma$ if and only if $\beta$ already does.
   This holds even when $C$ is not outside-supported.

These are support and subgroup facts, not four-dimensional conjectures.
The phrase “$\beta|_\Sigma=t_\delta t_{B_0}^{-2}$” is itself invalid
before the pair-map condition is restored; only the restriction to the
active $P$ is available.

Thus exceptional-sphere operations, section pushes, rim motions, or
relative barbells cannot repair the old map if they meet either of the
two proposed support/invisibility conditions. Such names do not evade
the hypotheses. A genuinely different correction must overlap the moving
region and move the *original* $\Sigma$, while taking
$\beta(\Sigma)$ back to $\Sigma$. Fixing only the active $P$ would be a
possible new condition, but no such correction is constructed.

## 4. Multi-barbells: structural cancellation law and its limit

On $V_r=\natural_r(S^2\times D^2)$ the boundary-relative variation
$A_f$ is an additive skew-symmetric integral matrix. Theorem 3 of
[MATSUMOTO_BARBELL_NO_GO.md](MATSUMOTO_BARBELL_NO_GO.md) proves this by
chain differences and the doubled zero-framed handlebody. A preserved
proper surface with component-class matrix $D$ must satisfy $A_fD=0$.
If the component classes span, then $A_f=0$.

For finite products of boundary-fixed conjugates of the standard
two-cuff barbell that preserve the same marked active $P$, the variation
is $qJ_0$ and the slice action is
$(t_\delta t_{B_0}^{-2})^q$, where $q$ is the exponent sum. Preserving
the old disk components forces $q=0$ and the entire surface restriction
to be trivial. Prefix/suffix monodromy corrections then restrict to $H$,
which contains no nonzero $d$-power. This is a no-go theorem for arbitrary
lengths, not a bounded search.

For overlapping barbells in a larger region, cancellation of $A_f$ is
only necessary. It does not prove that the disks are simultaneously
isotopic back, that the isotopy fixes $P$, or that the normal germ is
product-framed. A three-cuff symbolic example shows that cancellation of
the *total* surface class can even coexist with nonzero motion of each
disk component. This prevents promoting aggregate cancellation to a repair.

## 5. Alternative cuffs and a stronger ruled-surface obstruction

The new multisection theorem applies to every single nonzero barbell
power preserving an oriented surface in a blown-up irrational ruled
four-manifold with nonzero ruling degree:

> Both cuff spheres must be null-homologous in the ambient manifold.

The proof is short. Local injective variation forces the surface to
pair zero with both cuffs. A spherical class has zero projection to the
aspherical base, so it is $aF_r+\sum b_iE_i$. Square zero forces
all $b_i=0$, and the nonzero multisection degree forces $a=0$.
For Matsumoto the degree is two.

This rules out all essential ruling cuffs, regardless of the bar,
exceptional-section choices, matching sphere, or handle presentation.
In particular the fiber-cuff self-referential construction in Lin--Wu
does not provide a pair map of this bisection. Their source explicitly
moves a surface; its ambient homotopy triviality is not relative triviality.

Two null-homologous cuffs remain possible in principle. They must also
avoid the old componentwise proper-disk obstruction. Cancelling signed
intersections by a Whitney move requires actual framed embedded Whitney
disks disjoint from the protected surface data; algebraic cancellation
does not supply them. No new such configuration has been exhibited.

## 6. Different handlebody: what changes and what cannot

An internal cancelling $1/2$- or $2/3$-pair changes a presentation without
changing the ambient pair only if the entire surface and its normal
framing are tracked through the moves. It cannot change the intrinsic
variation of a transported neighborhood or turn an essential spherical
cuff into a null-homologous one. Thus it cannot repair the same local
model merely by redrawing it.

A genuinely different null-homologous cuff construction could evade the
old *fixed-handlebody* parity/Laurent obstruction; that obstruction is not
claimed to survive arbitrary stabilization of the presentation. Niu's
Chapter 3 explains how to record induced diffeomorphisms and higher-handle
attaching data. It does not supply the required Matsumoto pair sequence.
No such sequence is claimed, and no random slide search was performed.

## 7. Non-barbell routes

| Mechanism | Exact test or source hypothesis | Current outcome |
|---|---|---|
| Standard ruling-preserving pair map | It must commute with the elliptic deck involution $J$ on the bisection | Excluded for every nonzero $d^n$: its support differs from its $J$-image |
| Known monodromy extensions and their compositions | Restriction lies in $H$ | Excluded for nonzero $d^n$ by the audited Torelli image, not just homology |
| Hopf-annulus extension | An actual Hopf annulus in an embedded four-ball meeting the surface as prescribed | No required annulus is constructed; the old relative $-2$ chain is not this hypothesis |
| Tube trick for a square | An actual planar annulus in the prescribed local pair | No planar annulus established; even framing alone does not imply $2\in E$ |
| Deck involution or neighborhood swap | Need exact restricted map and normal germ, not just a permutation of pieces | No map inducing $d$ supplied; an involution alone cannot restrict to an infinite-order twist |
| Hyperelliptic branch braid or fibered Luttinger description | Need an ambient equivalence of the **branched pair**, with a controlled lift and normal framing | The surgery dictionary describes the modification but does not absorb it into one summand |
| Sphere/torus twists outside the refuted classes | Need a concrete embedded model with exact restriction and product germ | No such extension constructed |

The ruling argument only uses that the two support curves differ; a
downstairs intersection count is not silently reinterpreted upstairs.
Likewise preserving the homology class of a ruling is not preserving its
foliation. These exclusions therefore do not prove that every ambient
pair map is impossible.

## 8. Primary-source audit with the obstruction in view

| Source reread | Actual statement used | What it does not give |
|---|---|---|
| [Budney--Gabai, Section 5](https://arxiv.org/html/1912.09029), Lemmas 5.2/5.5, Theorem 5.7 | Local cocore action; two-cuff mapping-class quotient by ball maps is $\mathbb Z$ | An isotopy fixing an arbitrary extra $P$ or Matsumoto fiber |
| [Niu thesis](https://theses.gla.ac.uk/84779/), Section 2.1, printed pp. 6--17 | Boundary-fixed implantation, framed bars, central slice, orientation reversal/inverse | Fixed whole polar cocores |
| Niu Proposition 2.4 and pp. 11--13 | A kernel under filling $S^1\times D^3$ into $S^1\times S^3$ is supplied by an embedding-space exact sequence | Triviality in the relative Matsumoto pair category |
| Niu Theorem 2.11, pp. 22--26 | A barbell can be expressed as a Montesinos twin twist up to ambient isotopy | A different fixed-disk action; reversing the construction requires an appropriate Whitney disk |
| Niu Chapter 3, pp. 38--40 | Higher-handle attaching maps matter for a recorded diffeomorphism | A bare matching Kirby picture as a relative pair certificate |
| Niu Section 5.4, pp. 131--137 | Embedding-space/Dax framework; cancellation in the relevant higher invariant is **Conjecture 5.18** | A proved general cancellation or Matsumoto disk-straightening theorem |
| [Lin--Wu, Section 4](https://arxiv.org/abs/2507.14636v2) | Essential fiber cuff, null-homologous unknotted cuff, and a moved surface detected by relative Dax | Preservation of Matsumoto's genus-two bisection |
| [Gabai, light-bulb theorem](https://arxiv.org/abs/1705.09989) | Specified common transverse sphere; special standard-boundary disk results | A common geometric dual supplied by zero variation; a ruling bisection intersects twice, not once |
| [Lawande--Saha, Propositions 4.1/4.3](https://arxiv.org/abs/2502.17640v2) | Hopf/planar annulus hypotheses | Arbitrary even framing as a substitute; their left/right convention is inverted here |
| [Baykur--Sunukjian, regular-fiber proposition](https://arxiv.org/abs/2607.27751) | Monodromy image extends by parallel transport and isotopy extension | All mapping classes extend when the monodromy image is proper |
| [Auroux--Donaldson--Katzarkov, Proposition 3.1](https://arxiv.org/html/math/0206005) | Braiding the branch curve produces the stated Luttinger surgery on the cover | An isotopy of the original branched pair or absorption of the surgery |

The exact local chain formula proves the additive variation law directly;
no cancellation statement is borrowed from Niu's conjectural higher
invariant. No theorem of arbitrary relative disk isotopy is imported.

Local archive SHA-256 locks checked during this pass:

| Source | SHA-256 |
|---|---|
| Niu PDF | ffcc472b98dc3db36728131cfcc20f482afddbad73127c3d5e4fc8ae1f1fbf54 |
| Budney--Gabai 1912.09029 source | 79fe6de87d21d81b4e233bfe6413feca874b880cb9ed2cf05ac50d96efdb0434 |
| Lin--Wu source | aeb98875347c74dcac23ce734aed8380104c84bb475ce82b9c50b32cf0e7c2eb |
| Lawande--Saha source | 433963a89c1181daf4a74b38e7b07fa3e937c74b3e986ccab6ab7f9fddb11a61 |
| Baykur--Sunukjian source | 1371689a1e678e34ccfa228993bbbaee619dea8485c68f585f35fdf9e5e1a0e2 |

## 9. Computational evidence and two-model discipline

The new [symbolic certificate](../search/matsumoto_cocore_certificate.json)
is generated by
[a SymPy implementation](../scripts/generate_matsumoto_cocore_certificate.py)
and replayed by
[an independent standard-library sparse-polynomial verifier](../scripts/verify_matsumoto_cocore_certificate.py).
Every operation has a named registry relation, zero-based position,
input/output matrices, and checker result. The replayer rejects malformed
steps, changed powers, altered endpoints, and overclaimed evidence scope.
It checks ordered shear products and their doubled intersection form,
not ordered products of alleged geometric diffeomorphisms.

The variables remain indeterminates; no powers or coefficient balls are
sampled. The three tests address specific hypotheses: common-slice
additivity, inverse cancellation losing the slice twist, and aggregate
cancellation failing componentwise. The ruled lattice calculation checks
the sphere-square and bisection-pairing formulas.

There is **no positive repair claim** requiring two independent geometric
realizations. The negative theorem itself uses two descriptions:
zero-framed handles and their double, and the ruled-surface projection.
No three-dimensional picture is used as evidence for an embedded
four-dimensional configuration. Existing Python/certificate/Lean checks
remain algebraic regression gates, not proofs of the no-go theorems.

## 10. What is and is not closed

The old proof cannot be repaired within the classes proved impossible
above. There is no reason to continue changing collars, reversing bars,
adding common-slice barbell powers, or using an essential ruling cuff.

The exact remaining geometric task, if this problem is reopened, is:
construct a framed relative equivalence returning the moved surface
while retaining the desired action on $P$, or construct an alternative
null-homologous-cuff local pair with zero componentwise relative classes.
Even vanishing homological variation leaves the relative disk/Whitney
and normal-germ problem. A claimed correction must explicitly specify
what it fixes, and not itself preserve the original $\Sigma$ if it is
supposed to repair a map that moves $\Sigma$.

This pass stops with verdict C, rather than claiming F (exhaustion of
every genuinely different ambient mechanism). The problem of arbitrary
extensions remains open, but a broad family of unproductive variants has
been closed structurally.

## 11. Total spaces and the surviving publication package

For the stated product germ, the conditional identity
$g_0\widehat\Phi^n=g_n$, with
$g_n(x,e^{i\theta})=(d^n(x),e^{-i\theta})$, still proves absorption
into one summand for every integer, including negative integers.
Its missing input remains a valid $\Phi$. We do not conclude
$X_n\cong X_0$ for all $n$, nor infer nondiffeomorphism from this failure.
The independently audited identity member $X_0\cong E(1,1)$ is retained.

The closed classification is prepared separately. The local publication
folder is renamed **matsumoto-genus2-classification**, preserving its
Git history and the visibly withdrawn proof. No remote is created or
pushed, and the invalid-extension name must not be used for public
publication. The README distinguishes the classification theorem from
the unresolved total-space comparison.

## 12. Investment and completion record

Fresh-token forecast: 12k / 24k / 36k (low / likely / reassess-stop).
The reassessment trigger fired at the structural support/stabilizer
obstruction and the common-slice exponent law. Effort then went to the
broader multisection theorem, source checks, and explicit boundaries,
not another search. The goal counter at the first read was 33,227
(wall counter 9 seconds); at the structural pivot it was 115,419
(429 seconds). That counter delta is not a fresh-token count: the
fresh/cached breakdown is unavailable. These counters and wall time
are kept separate from the fresh-token forecast. No paid external
compute or GPU search was used.

The shared lesson README/INDEX and ledger template are absent from the
requested location, so no shared lesson or substitute store was created.
No Codex memory was edited. An initial patch submission was rejected
because a JavaScript newline escape entered a LaTeX command; it made
no file change and was resubmitted using a raw literal. A subsequent
combined call failed JavaScript parsing on Markdown backticks, also before
any action; the rename and file patches were then applied separately.

The folder rename exposed a nonportable virtualenv console-script
shebang: its old pytest launcher selected the wrong interpreter.
The locked environment itself contained the required packages. Changing
the Makefile to invoke pytest through the environment's Python fixed
the launcher problem; the full standalone run then passed. A separate
read-only check initially used the wrong audit-helper name; after checking
the module's actual interface, the exact deck-noncommutation check passed.

## 13. Final verification and completion audit

The parent Python suite passed (226 tests). Every invoked deterministic
non-search artifact/certificate target passed, including the new symbolic
certificate and its independent replay. The complete Lean build passed
(3,017 jobs). No new search bounds or sampled exponents were introduced;
the old finite replays appeared only in required regression checks.
The separate search/neighbor regeneration targets were intentionally not
used as research evidence or expanded.

After the publication-folder rename, the standalone locked installation
and full verification passed (31 tests, all artifact and certificate
comparisons/replays, exact normalizer checks, both independent checkers,
and links in 19 Markdown files). The new generator, verifier, and
certificate were compared between parent and export. The package's Git
history remains at the original local base commit with these working
changes preserved, and it still has no remote. No push or deployment
occurred. These are algebra/reproducibility gates, not a Lean proof of
the geometric no-go theorem.

| Objective requirement | Current evidence / disposition |
|---|---|
| Exact old obstruction before repairs | Standalone cocore report was written first; boundaries, individual classes, variation, and failed germ-to-disk implication are explicit |
| Outside correction A1--A6 | Propositions 1--2 exclude the stated support/invisibility conditions; the obstruction group and multi-map law are explicit |
| Multi-barbell strategy B | Theorems 3--5 give additive skew variation, componentwise necessity, and a complete common-slice no-go proof for arbitrary lengths |
| Alternative configurations C | Theorem 6 excludes every essential cuff in any ruled presentation; null-homologous cuffs and changed component data are not falsely excluded |
| Different handlebody D | Intrinsic invariance under pair-preserving changes is proved; Niu's higher-handle data were checked; no untracked handle sequence is claimed |
| Non-barbell routes E | Monodromy and ruling-preserving subgroups excluded; exact missing hypotheses recorded for the Hopf/tube, branch, twist, and swap routes |
| Broad negative success | Explicit classes and limits are stated in the no-go report; this justifies verdict C, not a claim that all ambient mechanisms are exhausted |
| Niu/Budney--Gabai/Dax source audit | Exact relevant source sections and source/hypothesis table, including the conjectural status of Niu 5.18 |
| Two representations for a positive repair | No positive repair asserted; the negative theorem is cross-explained using handles/doubling and ruled projection |
| No new brute-force research | Only symbolic, hypothesis-targeted new calculations; existing tests are regression evidence |
| Preserve and package classification | Independent classification documents, source bridge, certificates, and replayer retained in the renamed standalone package |
| Public artifact policy | Local name changed to matsumoto-genus2-classification; README marks proved classification versus open total-space comparison; withdrawn proof retained |
| Required reports and specification | The repair report, cocore report, and conditional no-go report exist; Mathematical Specification Section 17 records the new boundary |
| Conditional repaired-proof report | Not created: no repaired extension has been proved |
| Independent certificate | Versioned symbolic replay, independent stdlib checker, malformed-input rejection, and explicit non-geometric scope |
| Final 13 requested status items | Summarized in Sections 1--11 and the final handoff |

This completes the requested repair-or-close pass through its explicitly
allowed class-obstruction outcome. It does not close the mathematical
problem of arbitrary extensions.

At the completion-check snapshot the goal counter was 231,383 and its
wall counter was 1,829 seconds. Relative to the first-read snapshot,
the respective deltas are 198,156 counter units and 30 minutes 20 seconds.
The counter units are not identified as fresh tokens; the fresh/cached
split remains unavailable. External paid compute cost was zero.
