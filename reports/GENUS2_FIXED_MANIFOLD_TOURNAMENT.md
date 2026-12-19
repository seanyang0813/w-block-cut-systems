# Fixed-manifold genus-two tournament: stopping report

Date: 2026-09-07 (Pacific). Scope: the extension-first tournament requested
in the active goal, not the separate Matsumoto publication task.

## 1. Verdict

**E. NO_GREEN_CANDIDATE.** None of the eight screened source-derived
candidates or proposed transfers clears G1--G5. Stop this beam; do not
start Phase II. This is a finite, targeted literature screen, **not** an
exhaustive classification of extendable maps or a nonexistence theorem.

The decisive distinction is between an extendable mapping class and an
extendable mapping class **outside the Hurwitz stabilizer of the chosen
factorization**. All the usable extensions below fall on the wrong side
of that distinction. No fixed-manifold infinite-family theorem is obtained.

## 2. Tournament table

Write digits for right chain twists, with rightmost-first action, and
factorwise conjugation $F^\phi=(\phi f_i\phi^{-1})_i$. Throughout this
screen the surface group is the **closed** $\Gamma_2$.

$$
B_0=(1234)5(1234)^{-1},\quad B_1=(1123)4(1123)^{-1},\quad
B_2=(2112)3(2112)^{-1},\quad c=(21)^6,
$$
$$F_M=(B_0,B_1,B_2,c)^2,\qquad H=\langle B_0,B_1,B_2,c\rangle.$$

Here $F_B$ is the capped Baykur--Korkmaz word
$e x_1x_2x_3d_B c_B x_4$, where
$c_B=(12)^6$, $d_B=(34)^6$, $e=(43)c_B(43)^{-1}$,
$x_1=(4334)2(4334)^{-1}$, $x_2=(113)x_1(113)^{-1}$,
$x_3=(113)x_2(113)^{-1}$, and $x_4=(2112)^{-1}3(2112)$.
These are textual definitions, not new figure encodings.
Put $F_R=(1234554321)^2$, expanded into twenty twists.
The original boundary products of $F_B,F_R$ are boundary twists; the
closed products used here are identity.

Set $Y_M=(S^2\times T^2)\#4\overline{\mathbb{CP}}^2$,
$Y_B=(S^2\times T^2)\#3\overline{\mathbb{CP}}^2$ and
$Y_R=\mathbb{CP}^2\#13\overline{\mathbb{CP}}^2$.

Scores E/I/N/X/U mean extension certainty, usable infinite invariant,
normalizer tractability, fixed-space certainty, and novelty/upside, each
out of ten. They are screening judgments, not probabilities or theorem
confidence. The total is $0.30E+0.30I+0.15N+0.15X+0.10U$.
No score overrides a failed gate.

| ID / candidate | $F$ | $Y$ | $\phi$ | E | I | N | X | U | Total | Geometry | Verdict |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---|---|
| C1: separating monodromy twist | $F_M$ | $Y_M$ | $c$ | 10 | 0 | 10 | 10 | 0 | 6.0 | LOW | RED: stabilizer |
| C2: extendable Torelli product | $F_M$ | $Y_M$ | $[c,B_2]$ | 10 | 0 | 10 | 10 | 0 | 6.0 | LOW | RED: stabilizer |
| C3: elliptic-cover symmetry | $F_M$ | $Y_M$ | $A=15$ | 10 | 0 | 10 | 10 | 0 | 6.0 | LOW | RED: stabilizer |
| C4: smallest BK factor | $F_B$ | $Y_B$ | $c_B$ | 10 | 0 | 10 | 10 | 0 | 6.0 | LOW | RED: stabilizer |
| C5: full-monodromy rational factor | $F_R$ | $Y_R$ | $c$ (indeed any $\phi$) | 10 | 0 | 10 | 10 | 0 | 6.0 | LOW | RED: stabilizer |
| C6: genus-two bounding-pair specialization | $F_M$ | $Y_M$ | $T_xT_y^{-1}T_{Jx}T_{Jy}^{-1}=1$ | 10 | 0 | 10 | 10 | 0 | 6.0 | LOW | RED: trivial specialization |
| C7: Hirose flexible surface | none supplied | $\mathbb{CP}^2$ | $c$ on $\partial H_2$ | 5 | 0 | 0 | 0 | 0 | 1.5 | HIGH | RED: wrong surface / no $F$ |
| C8: tube-trick transfer proposal | $F_M$ | $Y_M$ | $t_1^2$ | 0 | 8 | 8 | 0 | 0 | 3.6 | HIGH | RED: cannot extend this pair |

C6--C8 are explicitly **failed transfers**, not claims that the cited
sources construct those genus-two Lefschetz families. In C6 the source
uses a half-MCK block, not a self-sum of two full $F_M$ blocks.

## 3. Winner, if any

None. C1--C6 pass extension and fixed-space checks only because they give
Hurwitz-trivial families. C7 has no source-matched Lefschetz fiber and
no checked product germ. C8 fails even the necessary homology test for an
unframed ambient pair map. None merits the winner's proof phase.

## 4. Exact extension sources and relative hypotheses

For C1, C2, C4 and C5, [Baykur--Sunukjian, Proposition 10](https://arxiv.org/html/2607.27751v1#S3.SS1)
puts monodromy in the smooth extendable group of the actual regular
fiber. The proposition states pair extension; the product-germ refinement
we use is the following short construction, not an extra quoted assertion.

Move a parametrized small regular base disk around the monodromy loop,
returning its parametrization pointwise. Trivializing the pulled-back
bundle over $[0,1]\times D^2$ gives an isotopy of embeddings of the whole
fiber neighborhood. Isotopy extension gives an ambient diffeomorphism.
Its endpoint on the neighborhood has form $(x,z)\mapsto(h_z(x),z)$.
Contract the disk parameter in this smooth family, with a cutoff in a
slightly larger disk, to replace $h_z$ by $h_0$ near zero. The resulting
germ is $(h_0(x),z)$. Composing such extensions and taking powers preserves
that germ. This uses regular-disk transport; it does **not** assert that
every bare pair diffeomorphism can be straightened this way.

C3 has the already replayed two-inverse-Hurwitz path at positions $(4,0)$,
$F_M\sim_H F_M^A$. Realize its Hurwitz moves over the critical-value disk,
relative to the complementary regular disk. Compose that relative
isomorphism with the fiber relabeling by $A$. This gives a self-map of
$(Y_M,\Sigma)$ with product germ $A\times\mathrm{id}_{D^2}$ (reverse
the construction if the opposite identification convention is used).
Thus all powers extend. This is the usual relative Hurwitz construction,
not an assumption that a quotient equality controls a normal framing.
The word/centralizer inputs are Korkmaz, Section 2, Lemma 3.3 and
Theorem 3.4, and Kapari, Proposition 4.2 and Corollary 4.2.1; see the
[existing source-locked normalizer input](../matsumoto-proof/docs/NORMALIZER_INPUT.md).

C4's definition is [Baykur--Korkmaz, Theorem 7 and Section 3.2](https://arxiv.org/html/1510.00089v2#S3.SS2);
C5 is their Section 3.3. Proposition 9 identifies $Y_B,Y_M,Y_R$.
C6 comes from [Lee--Serván, Lemma 3.4, Corollary 3.5 and Section 3](https://arxiv.org/html/2602.10051),
using Hamada's Sections 3.4.1--3.4.2 four-boundary lifts. Their fiber
genus is $2g$ with $g\ge2$. A disjoint nonseparating bounding pair on
closed genus two cobounds an annulus: the genera of the two complementary
two-boundary pieces sum to one. Its two twists cancel. Hence the indicated
genus-two specialization is identity, whose extension is trivial.
No boundary/section-sensitive inequivalence is substituted for the
requested closed-fibration inequivalence.

C7 uses [Hirose, Theorem 3.1](https://arxiv.org/html/math/0507078): every
mapping class extends over $(\mathbb{CP}^2,\partial H_2)$. This is the
standard surface bounding a three-dimensional handlebody, not an
identified regular fiber in $Y_M,Y_B$ or $Y_R$. No factorization $F$ or
appropriate product-framed fiber extension is supplied. All powers extend
as bare pair maps on the cited pair; the required fiber-pair statement
remains unsupported.

C8 tests transferring [Lawande--Saha, Proposition 4.3](https://arxiv.org/html/2502.17640v2#S4)
(the square twist on their specified planar tube). Their Proposition 4.1
similarly requires an actual Hopf-annulus embedding. Neither statement
licenses implantation along an arbitrary fiber curve. In the Matsumoto
basis $(a_1,b_1,a_2,b_2)$,

$$L=\ker[H_1(\Sigma)\to H_1(Y_M)]
=\{(x,y,x,y):x,y\in\mathbb Z\}.$$

Any ambient pair map must preserve $L$, by naturality. But

$$\rho(t_1^{2n})(0,1,0,1)=(2n,1,0,1)\notin L\quad(n\ne0).$$

Thus no nonzero power in C8 extends over this pair, even before asking
about a normal framing. This rejects the proposed transfer, not the
source's local theorem. It is not a new search for an extension of the
old separating twist $d=(43)^6$.

The homology actions recorded in the JSON are $I_4$ for C1, C2, C4--C7;
for C3 they are $\mathrm{diag}(T,T)$ with
$T=\left(\begin{smallmatrix}1&1\\0&1\end{smallmatrix}\right)$; C8 has
$\mathrm{diag}(T^2,I_2)$. Only C3 and C8 are non-Torelli. In C7 the identity
matrix is intrinsic to a separating twist, not a transported fiber marking.

## 5. Inequivalence invariant

There is **no infinite detector paired with a valid extension**. For every C1--C6,

$$K_n=\langle H_F,\phi^nH_F\phi^{-n}\rangle=H_F,$$

where $H_F$ denotes that row's factor-generated group. For C1--C3 and C6,
the existing Matsumoto calculation gives the constant lattice
$\mu(K_n\cap\mathcal I_2)=\mathbb Z[O_c]$.

This is more informative than observing zero in a few samples. For C1,
$\mu([c^n,B_2])=n(e_{s_c}-e_{B_2s_c})$ has a primitive coefficient vector
and is nonzero for $n\ne0$, before inclusion of the baseline. For C2, putting
$v=e_{s_c}-e_{B_2s_c}$ gives
$\mu([\phi^n,B_2])=n(v-B_2v)$; the coefficient vector $v-B_2v$ is again
primitive, so the raw content is $|n|$, not one.
The three splittings $s_c,B_2s_c,B_2^2s_c$ are distinct: their selected
planes are $\langle a_1,b_1+j(a_1+a_2)\rangle$, $j=0,1,2$.
All these vectors already lie in $\mathbb Z[O_c]$. Thus the apparent
$n$-signal is absorbed, not a summand $nL$ complementary to the baseline.
Nonzero commutators alone do not distinguish generated subgroups.

C8 has a cheap detector precisely because its total spaces cannot stay
fixed. The sectioned self-sum homology formula gives
$H_1(X_n)=\mathbb Z^4/(L+\rho(t_1^{2n})L)$, hence
$H_1(X_0)=\mathbb Z^2$ and $H_1(X_n)=\mathbb Z\oplus\mathbb Z/(2n)$
for $n\ne0$. Indeed the added relation is $2n a_1=0$ after quotienting
by $L$. This explains its invariant score, but fails G1 and G5 outright;
it is not a family meeting the fixed-manifold objective.

## 6. All-integer rejection argument

[Auroux, Lemma 6(b)](https://msp.org/gt/2005/9-1/gt-v9-n1-p06-p.pdf)
implies $H_F\subseteq A_F:=\{h:F^h\sim_H F\}$ whenever the factor
product is central. Here is the convention check. If $F=(a,B)$ has
central product, a forward sweep moves $a$ to the right, giving
$(aBa^{-1},a)$. A reverse-position forward sweep brings the last $a$
back to the front unchanged, because $\operatorname{prod}(B)=a^{-1}z$
commutes with $a$. The result is $F^a$. Central-product cyclic moves
position any chosen factor first. Composition and inverses give every
element of $H_F$.

Consequently, if $\phi\in A_F$, then for **every integer** $n$,

$$F F^{\phi^n}\sim_H FF.$$

C1, C2 and C4 have $\phi\in H_F$. C3 is in $A_{F_M}$ by its explicit
two-move path even though $A\notin H$ ($\lambda(A)=T\ne I$). More
generally the retained audit gives $A_{F_M}=C_{\Gamma_2}(J)=N_{\Gamma_2}(H)$;
elliptic-cover centralizer symmetries do not escape this rejection.
C5 contains all five chain twists, which generate $\Gamma_2$, so every
conjugator is in its stabilizer. C6 has $\phi=1$.
This is an all-integer collapse proof, not bounded Hurwitz-search evidence.

## 7. Fixed-total-space gluing argument

For an actual product-framed extension $\Phi$ on $(Y,\Sigma)$ set
$C=Y\setminus\operatorname{int}\nu\Sigma$. Adopt boundary gluing

$$g_n(x,e^{i\theta})=(\phi^n(x),e^{-i\theta}),\qquad
X_n=C_1\cup_{g_n}C_2.$$

The map $\Phi^n$ on $C_1$ and identity on $C_2$ is compatible because
$g_0\circ(\Phi^n|_{\partial C_1})=g_n$; hence it gives
$X_n\cong^+X_0$. Using the opposite monodromy marking replaces $n$ by
$-n$ and has no effect on this conclusion. C1--C6 pass this calculation,
but their fibrations are also equivalent, so they do not yield the target.
It is **not** applied to C7, C8 or the old $d$ family.

## 8. Headline theorem

None. The requested infinite family on a fixed smooth four-manifold
has not been constructed. The retained $|n|$ classification is not a
substitute for that headline and was not reproved or repackaged here.

## 9. Hostile-audit result and verification

No candidate was promoted to GREEN, so no success-stage independent
hostile audit is claimed. The rejection audit checked: exact surface pair
versus local model; framed versus unframed extension; full versus half
factorization; raw commutator signal versus intrinsic subgroup lattice;
and closed versus boundary/marked equivalence. C3 is an explicit control
showing that being outside monodromy is still insufficient.

The [machine-readable screen](../search/genus2_fixed_manifold_tournament.json)
records sources, hashes, gates, all ten screening answers and scores.
Run `uv run python scripts/check_genus2_tournament.py` to check those
source bytes, arithmetic, matrix actions and the nilpotent all-power
homology obstruction. This is an **audit table**, not a Hurwitz
certificate or a proof checker for the geometry. Existing independent
certificate replay covers the C3 input.

Fresh completion checks: 233 Python tests passed in 93.91 seconds;
all deterministic non-search artifact/certificate targets passed;
`lake build Huang HuangTest` completed successfully (3,017 jobs);
and the new screen checker passed again after those checks. Its seven
focused tests include six malformed/overstated-data rejection cases.
The parent command was:

```bash
uv run pytest
make section5 certificates boundary marked matsumoto matsumoto-infinite \
  matsumoto-total matsumoto-extension matsumoto-kernel matsumoto-gpt6 \
  matsumoto-cocore blocks substitutions wblocks decompositions lean
uv run python scripts/check_genus2_tournament.py
```

No JSON flag or passing historical extension artifact is used as geometric
evidence. The Lean build does not formalize this source-screening decision
or its ordinary topological arguments.

## 10. Novelty and source-scope check

No novelty is claimed for this stopping result or for the stabilizer
observation. Lee--Serván's Question 1.13 explicitly includes the desired
genus-two fixed-total-space question. Their Proposition 5.2 proves a
ruled classification using $g\ge2$, hence fiber genus at least four and
$b_2^+=1$. It does not give a direct-diffeomorphism fallback for the old
Matsumoto self-sums ($b_2^+=3$).

Additional primary-source scope checks, not additional candidate beams:

- [Niu, arXiv:2605.31383v3, Theorems A--B](https://arxiv.org/html/2605.31383v3)
  concern rim-surgered surfaces in $S^4$ of genus at least three. Their
  relative framing results do not identify a genus-two Lefschetz fiber pair.
- [Lehman, arXiv:2602.14753v1, Theorem B](https://arxiv.org/html/2602.14753v1)
  concerns stabilized plane curves. The genus-two stabilized cubic has
  square nine. No specified genus-two fibration or product-framed extension
  on a blow-up fiber pair is supplied by that theorem.
- [Hamada, arXiv:1610.08458v2, Sections 3.4.1--3.4.2](https://arxiv.org/abs/1610.08458v2)
  supplies section lifts; this is not an outside-stabilizer closed extension.
- [Baykur--Hayano, arXiv:1309.2667v3, Remark 6.3](https://arxiv.org/abs/1309.2667v3)
  discusses the genus-two obstruction to their differing-reducible-fiber
  examples. It is not a general nonexistence theorem. This is not their
  different paper arXiv:1504.03051.

These checks explain why nearby results do not supply a winner. They do
not certify that no other paper or construction does.

## 11. Estimated subfield impact if correct

The requested positive theorem would address an explicit current question
and would plausibly meet the user's 8.5/10 target. This screen does **not**
earn that assessment: it gives no new fibration family. Its value is a
stopping decision that eliminates standard false-positive mechanisms.

## 12. Exact remaining gap and stopping decision

Missing is a source-matched pair $(F,\phi)$ for which a product-framed
extension is already established **and** $\phi\notin A_F$ with a cheap
surviving all-integer detector. No candidate here is one theorem-level
gap away from success. There is also no new direct-diffeomorphism source
matching the old $X_n$. The full ambient extension group remains unknown.

Stop. Reopen only upon an explicit new extension outside the relevant
stabilizer, or a new theorem directly identifying the old total spaces.
Do not reopen barbell repair, disk cancellation, old-$d$ word searches,
or lower-impact packaging under this goal.

## Completion audit

| Goal requirement | Evidence / disposition |
|---|---|
| 0--3: fixed headline, extension-first, bounded screen | Sections 1--3; no lowered positive-success claim; Phase I ends with permitted E |
| 4--6: five gates, 5--8 candidates, primary-source exact pair/germ data | Eight rows; Section 4; JSON contains all gates, mapping classes, powers and source locks |
| 7--8: Mess screen and ten questions scored 0--2 | Sections 5--6; all eight ten-answer records in JSON; absorbed signal explicitly retained |
| 9--10: weighted table and winner decision | Section 2 uses the prescribed weights; no GREEN, no winner |
| 11--13: winner proofs and free generalization only | Inapplicable after E; no conditional criterion substituted for an example |
| 14: direct-diffeomorphism fallback only on a new concrete source | Section 10 checks the available ruled theorem; its hypotheses do not match |
| 15--16: exclusions and asymmetric correctness | No prohibited repair/search; source and framing limitations explicit; no positive candidate needing a success audit |
| 17--18: one allowed verdict and twelve report items | E only; Sections 1--12 |
| 19: stop without low-impact work | Screening closed; only bounded recording/reproducibility checks follow |

Verification results above were recorded after successful execution; see
the local investment ledger for effort accounting and the interrupted-turn
classification. All winner-only requirements are explicitly inapplicable
under the objective's permitted E outcome, not silently counted as proved.
