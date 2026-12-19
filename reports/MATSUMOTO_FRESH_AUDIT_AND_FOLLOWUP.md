# Matsumoto classification audit and Laurent polynomial profiles

Date: 2026-10-20. Claim level: `exact_external` throughout the mathematical
arguments below, conditional on the primary-source inputs of the existing
[source ledger](../matsumoto-genus2-classification/docs/SOURCE_LEDGER.md).
These are ordinary proofs, not Lean theorems. The geometric correspondence
between Hurwitz classes and oriented Lefschetz fibrations is an `assumption`
in the repository's terminology. Novelty is unconfirmed (`conjecture`).

The useful next object is the Laurent polynomial profile of the **entire
generated Torelli image**. It classifies the constructed family in (9d) by
three parameters while keeping type \((12,4)\) and fundamental group
\(\mathbb Z^2\) fixed. Augmentation depth and integer content are two
specializations of that profile. A separate elementary absorption argument
gives a precise failure of fiber-sum cancellation.

Same-day follow-up: [equal nonzero profiles do not suffice](MATSUMOTO_EQUAL_NONZERO_PROFILE.md).
This does not change the exact constructed-family classification below;
it resolves the question of whether its polynomial test could classify
arbitrary words without additional data. The
[graph-product subgroup description](MATSUMOTO_GRAPH_PRODUCT_STRUCTURE.md)
supplies an exact group-level framework for the next analysis.

## 1. What survives the audit

Use the literal words

\[
B_0=(1234)5(1234)^{-1},\quad B_1=(1123)4(1123)^{-1},\quad
B_2=(2112)3(2112)^{-1},\quad c=(21)^6,
\]
\[
F=(B_0,B_1,B_2,c)^2,\qquad d=(43)^6,
\qquad H=\langle B_0,B_1,B_2,c\rangle.
\]

Products and right twists follow the mathematical specification. The
following inputs are retained after rechecking the proof's implications:

\[
H\cong F_3\times C_2,\qquad
H\cap\mathcal I_2=\langle\!\langle c\rangle\!\rangle_H,
\qquad \mu(H\cap\mathcal I_2)=\mathbb Z[O_c]. \tag{1}
\]

Here \(\mu:\mathcal I_2\to\mathbb Z[\mathscr S]\) is Mess's
abelianization indexed by unordered integral unimodular symplectic
splittings. Its positive basis consists of separating twists. The
homology image \(R=\rho(H)\) acts as
\(\Gamma(2)=F(U^2,T^2)\times\{\pm I\}\) on
\(L=\langle a_1+a_2,b_1+b_2\rangle\), and trivially on \(L^\perp\).
In particular \(\rho(B_0)=U^2\), \(\rho(B_2)=T^2\) on \(L\).

The exact-intersection proof in the paper is valid: its proposed subgroup
is normalized by every generator of \(K_n\), not merely by \(H\).
The normalizer argument also uses the correct implication: conjugacy of
the full generated subgroups implies normalization of \(R\), hence
preservation of the mod-two splitting profiles. It does not assume an
arbitrary normalizer preserves one chosen orbit in advance.

The source presentation, the liftable index **four**, and Mess's theorem
remain imported mathematical inputs. Finite faithful-representation checks
do not prove those results. Some parent-project tests still intentionally
reproduce the historical favorable extension artifact; their passing is
not evidence for the withdrawn geometric extension. The corrected
publication folder excludes that conclusion. No total-space constancy
claim is used here.

## 2. A general projected-content criterion

For any \(u\in\mathcal I_2\), put

\[
K_n(u)=\langle H,u^nHu^{-n}\rangle,\qquad v=\mu(u),\qquad
D_R(v)=\langle v-rv:r\in R\rangle_{\mathbb Z}.
\]

The same group argument used in the original paper proves the exact formula

\[
\mu(K_n(u)\cap\mathcal I_2)=\mathbb Z[O_c]+nD_R(v). \tag{2}
\]

Indeed, generate a subgroup \(N\) by \(H\cap\mathcal I_2\) and the
\(H\)-conjugates of \(u^nhu^{-n}h^{-1}\), \(h\in H\).
It is normalized by \(H\) and by
\(u^nhu^{-n}=(u^nhu^{-n}h^{-1})h\), so \(N\triangleleft K_n(u)\).
Every element of \(K_n(u)\) is \(\ell h\), with \(\ell\in N,h\in H\);
if it is Torelli, \(h\in H\cap\mathcal I_2\). Thus it is exactly \(N\).
Its generator images are \(n(v-\rho(h)v)\). The span \(D_R(v)\) is
already \(R\)-invariant, since
\(r(v-hv)=(v-rhv)-(v-rv)\). This proves (2), including negative and zero
exponents.

Let \(\mathscr S_1\) be the splittings with profile \(\{1,1\}\), and
let \(\pi_1\) project onto \(\mathbb Z[\mathscr S_1]\). A symplectic
normalizer of \(R\) preserves \(L\): its orthogonal is the common rational
fixed space of \(R\). Thus it preserves \(\mathscr S_1\), while
\(\pi_1\mathbb Z[O_c]=0\). Equation (2) gives

\[
\pi_1\mu(K_n(u)\cap\mathcal I_2)=nD_R(\pi_1v). \tag{3}
\]

If this last unscaled lattice is nonzero, the positive generator of the
ideal of all its integer coordinates is an integer \(\delta>0\).
Permuting the splitting basis preserves that ideal. Consequently conjugacy
of \(K_m(u),K_n(u)\) implies \(|m|\delta=|n|\delta\); zero is
distinguished by the zero projected lattice. The usual sign-symmetry block
exchange gives the converse. Therefore:

> **Projected-content theorem.** If
> \(D_R(\pi_1\mu(u))\ne0\), then
> \[
> FF^{u^m}\sim_{H,\mathrm{conj}}FF^{u^n}
> \quad\Longleftrightarrow\quad |m|=|n|.
> \]

This does not require computing a full normalizer, finding a primitive
vector, or assuming preservation of a chosen orbit. Failure of the
criterion does not imply equivalence.

## 3. A two-parameter classification

Write \(b=B_2\), \(\beta=\rho(b)\). Define

\[
u_0=d,\qquad u_{r+1}=u_r b u_r^{-1}b^{-1},\qquad
V_{r,n}=FF^{u_r^n}\quad(r\ge0,\ n\in\mathbb Z).
\]

Every \(u_r\) is Torelli. Naturality and additivity give

\[
\mu(u_r)=(1-\beta)^r e_{s_d}. \tag{4}
\]

These are commutators relative to \(H\), not terms of the lower central
series of \(\mathcal I_2\): \(b\) is not Torelli.

> **Theorem.** For \(r,s\ge0\) and \(m,n\in\mathbb Z\),
> \[
> V_{r,m}\sim_{H,\mathrm{conj}}V_{s,n}
> \Longleftrightarrow
> \bigl(m=n=0\bigr)\ \text{or}\
> \bigl(r=s\ \text{and}\ |m|=|n|\bigr). \tag{5}
> \]
> Thus the nonzero members are classified by \((r,|n|)\), and every word
> still has type \((12,4)\).

### Stabilizer of the splitting

Set \(a_\pm=a_1\pm a_2\), \(b_\pm=b_1\pm b_2\),
\(U=L_{\mathbb Q}\), \(V=L^\perp_{\mathbb Q}\). The two planes of
\(s_d\), over \(\mathbb Q\), are

\[
P=\langle-a_-,(b_+-b_-)/2\rangle,\qquad
P^\perp=\langle(a_++a_-)/2,b_+\rangle.
\]

Their intersections with \(V\) have dimensions one and zero. Since \(R\)
fixes \(V\) pointwise, an element preserving this unordered splitting
cannot exchange the two planes. Preserving \(P\) forces it to fix
\(b_+\): compare the \(b_-\)-coefficient in the image of
\((b_+-b_-)/2\), and use \(P\cap U=0\). Conversely fixing \(b_+\)
fixes the plane. In \(\Gamma(2)\), these matrices are precisely
\(\left(\begin{smallmatrix}1&0\\2k&1\end{smallmatrix}\right)\).
Consequently

\[
\operatorname{Stab}_R(s_d)=\langle\rho(B_0)\rangle
=\langle U^2\rangle. \tag{6}
\]

The free-product description of \(\Gamma(2)\) supplies a character
\(\chi:R\to\mathbb Z\), with
\(\chi(\beta)=1\), \(\chi(U^2)=\chi(-I)=0\). It vanishes on (6).
For \(O=R s_d\) there is therefore a well-defined surjective map

\[
\Phi:\mathbb Z[O]\longrightarrow\mathbb Z[t,t^{-1}],\qquad
\Phi(e_{h s_d})=t^{\chi(h)},\qquad
\Phi(hz)=t^{\chi(h)}\Phi(z). \tag{7}
\]

### Augmentation order is intrinsic under a possible conjugator

Let \(J_R\) be the augmentation ideal of \(\mathbb Z[R]\),
\(M=\mathbb Z[O]\), and
\(D_r=J_R(1-\beta)^r e_{s_d}\). Formula (2) becomes

\[
\mu(K_n(u_r)\cap\mathcal I_2)=\mathbb Z[O_c]\oplus nD_r. \tag{8}
\]

We have \(D_r\subseteq J_R^{r+1}M\). On the other hand
\((1-\beta)^{r+1}e_{s_d}\in D_r\), and (7) sends it to
\((1-t)^{r+1}\). Since
\(\Phi(J_R^{r+2}M)\subseteq(t-1)^{r+2}\mathbb Z[t,t^{-1}]\), for
every nonzero \(n\),

\[
nD_r\subseteq J_R^{r+1}M,\qquad nD_r\not\subseteq J_R^{r+2}M. \tag{9}
\]

Nonzero integer multiplication does not increase the order of vanishing at
\(t=1\). Thus the exact augmentation order of the lattice is \(r+1\).

The support of \(D_r\) is all of \(O\): it is a nonzero \(R\)-submodule
of a transitive permutation module, so its support is a nonempty invariant
subset. A possible global conjugator normalizes \(R\) and preserves the
two mod-two profiles. Equality of the images in (8) forces it to preserve
\(O\). On \(M\) it induces a semilinear permutation with respect to an
automorphism of \(R\). Every such map preserves \(J_R^kM\). Equation
(9) consequently forces \(r=s\), without requiring \(\chi\) itself to
be invariant under the conjugator.

Finally, the coefficient gcd of \(D_r\) is one: the basis vectors
\(e_{\beta^j s_d}\), \(0\le j\le r+1\), are distinct by (7), and
the binomial vector \((1-\beta)^{r+1}e_{s_d}\) has endpoint
coefficients \(1,(-1)^{r+1}\). Thus the coefficient content of
\(nD_r\) is \(|n|\). This proves necessity in (5). Zero has no second
support, and all zero words are literally \(FF\). For equal \(r\),
conjugating by \(u_r^{-n}\) and exchanging the two identity-product
blocks realizes \(n\leftrightarrow -n\), proving sufficiency.

The character in (7) is a witness for the exact filtration order, not an
extra marking required in the final invariant. The invariant uses the full
\(R\)-augmentation filtration, which is why arbitrary global conjugation
is allowed in (5).

### A Laurent polynomial retains information beyond depth and content

The previous proof has a useful stronger form. For a nonzero Laurent
polynomial \(p\in\mathbb Z[t,t^{-1}]\), suppose
\(\mu(u)=p(\beta)e_{s_d}\). These vectors are all realizable: take the
ordered product of \(b^j d^{p_j}b^{-j}\) for the finitely many exponents
of \(p(t)=\sum_j p_jt^j\). Negative exponents in this conjugating word do
not change the positivity of the factors of \(FF^u\).

Its projected generated Torelli image is \(J_R p(\beta)e_{s_d}\), whose
image under (7) is the principal ideal

\[
\Phi\bigl(J_R p(\beta)e_{s_d}\bigr)
=(t-1)p(t)\,\mathbb Z[t,t^{-1}]. \tag{9a}
\]

This ideal has a controlled transformation law under a possible global
conjugator. If \(S\in N(R)\) preserves \(O\), write
\(S s_d=h_0s_d\), and let \(\varphi(h)=ShS^{-1}\). Then
\(\varphi(\operatorname{Stab}_R(s_d))=h_0\operatorname{Stab}_R(s_d)h_0^{-1}\).
The quotient of \(R_{\mathrm{ab}}/\mathrm{torsion}\cong\mathbb Z^2\) by
the primitive image of \(\langle U^2\rangle\) is \(\mathbb Z\).
Therefore \(\chi\circ\varphi=\epsilon\chi\) for
\(\epsilon\in\{1,-1\}\). It follows on basis vectors that

\[
\Phi(Sz)=t^{\chi(h_0)}\,\sigma_\epsilon(\Phi(z)),
\qquad \sigma_\epsilon(t)=t^\epsilon. \tag{9b}
\]

Thus if \(FF^u\) and \(FF^v\) are equivalent, and their respective Mess
profiles are nonzero polynomials \(p(\beta)e_{s_d}\) and
\(q(\beta)e_{s_d}\), then

\[
q(t)=\eta t^k p(t^\epsilon),\qquad
\eta,\epsilon\in\{1,-1\},\ k\in\mathbb Z. \tag{9c}
\]

Indeed, support recognition first gives \(SO=O\); (9a--b) then compare
the principal ideals. The only units of the Laurent polynomial ring are
\(\pm t^k\), and the nonzero common factor \(t-1\) cancels. This is
a necessary polynomial obstruction, not a complete classification for
arbitrary words \(u,v\) with the same abelianization.

For example, \(1-2t\) and \(1-3t\) both have primitive coefficient
content and order zero at \(t=1\). Their generated lattices both have
augmentation order one. Nevertheless their roots cannot be matched by
reciprocity, so (9c) distinguishes the corresponding fibrations.

There is a clean completely classified subfamily. For
\(a\in\{0,2,3,\ldots\}\), set

\[
u_{0,a}=d\,b\,d^{-a}b^{-1},\qquad
u_{r+1,a}=u_{r,a}b u_{r,a}^{-1}b^{-1},\qquad
V_{r,a,n}=FF^{u_{r,a}^n}.
\]

Its Mess profile is \(n(1-t)^r(1-at)\). The value \(a=1\) is excluded
because it duplicates the next depth of the \(a=0\) family. Equation
(9c) proves, for nonzero exponents,

\[
\boxed{
V_{r,a,m}\sim_{H,\mathrm{conj}}V_{s,a',n}
\iff (r,a,|m|)=(s,a',|n|).
} \tag{9d}
\]

The order at one recovers \(r\). For \(a\ge2\) the additional root
\(1/a\in(0,1/2]\) recovers \(a\); reciprocity sends it to a number at
least two and cannot identify it with another allowed root. The \(a=0\)
case has no additional root. Since the polynomial with \(n=1\) has
constant coefficient one, its integer content recovers \(|n|\).
Sufficiency is literal equality or the same sign-symmetry block exchange.
All zero exponents again give \(FF\). Every member still has type
\((12,4)\). This provides the same kind of exact classification as (5),
with one more parameter that depth and content alone cannot see.

All of these total spaces also have \(\pi_1\cong\mathbb Z^2\).
For the Matsumoto block, the quotient of the fiber group by the normal
closure \(N_F\) of its vanishing cycles is \(\mathbb Z^2\), since its
total space is \((S^2\times T^2)\#4\overline{\mathbb{CP}}^2\).
Write this quotient as \(q_F\). Because its target is abelian, it factors
through integral homology. A Torelli automorphism \(u\) therefore satisfies
\(q_F\circ u=q_F\), up to the immaterial inner choice of basepoint, and
preserves \(N_F\). The quotient for \(FF^u\) kills precisely the same
normal subgroup. Thus fundamental group as well as homological monodromy
is constant in the family. This uses the standard fiber-group quotient
description for a Lefschetz fibration over the sphere with a section;
the sections are supplied by the boundary lift below. It does not establish
a mutual diffeomorphism classification of the total spaces.

## 4. One prescribed Matsumoto summand erases the original exponent

Follow-up: the [cyclic-tail refinement](MATSUMOTO_CYCLIC_NECK_STABILIZATION.md)
keeps the factor d in this stabilizing summand while changing the common
total fundamental group to Z/(3-k), including a simply connected case.
The [full-monodromy block](MATSUMOTO_FULL_MONODROMY_STABILIZATION.md)
provides a separate two-summand absorber for ARBITRARY braid gluings.
Neither follow-up treats the absorption or infinite-cut mechanism below
as a new result, nor upgrades the equivalence category to arbitrary ambient maps.

There is an elementary absorption identity. If a factor block \(A\) has
central product, then

\[
A^{x^k}\,x\sim_H x\,A^{x^{k-1}}
\sim_H A^{x^{k-1}}\,x. \tag{10}
\]

The first step moves \(x\) left across the block by inverse Hurwitz
moves. The second moves the block left across \(x\), again by inverse
moves; its central product leaves the last factor \(x\) unchanged.
Each step uses \(|A|\) elementary moves. Reverse them for negative powers.

If a central-product block \(P\) contains \(x\), cyclically rotate it
to begin with \(x\), apply (10), and undo the rotation. Therefore
\(A^{x^n}P\sim_H AP\) for every integer \(n\). More generally this holds
with \(x^n\) replaced by any word in the factors of \(P\), by stripping
its leftmost conjugating letter at each step. These are standard
central-product Hurwitz operations; compare
[Auroux, Lemma 6](https://msp.org/gt/2005/9-1/gt-v9-n1-p06-p.pdf).

Now put \(q=(12345)^2\), \(P=F^q\). In raw \(B_6\),
\(q t_1 q^{-1}=t_3\), \(q t_2 q^{-1}=t_4\), hence
\(q c q^{-1}=d\). Thus \(P\) contains \(d\), and

\[
\boxed{W_n P=FF^{d^n}P\sim_H FFP\quad(n\in\mathbb Z).} \tag{11}
\]

This is an explicit failure of cancellation by one prescribed Matsumoto
block: all the stabilized words agree, whereas the original words are
classified by \(|n|\). It is not a minimality claim among all possible
stabilizing factorizations.

For the whole two-parameter family, a common support block \(C=FP\)
contains both \(b\) and \(d\). Every \(u_r^n\) is a word in those two
factors. The general version of (10) gives

\[
V_{r,n}C\sim_H FFC=F^3P \quad\text{for all }r,n. \tag{12}
\]

These identities already hold in \(B_6\), with central block product
\(\Delta^2\). Lifting the six-branched disk to \(\Sigma_2^2\) sends
\(\Delta^2=(12345)^6\) to \(t_{\delta_1}t_{\delta_2}\).
Consequently (11) and (12) also hold with two labelled sections, of square
\(-3\) and \(-4\), respectively. The odd-chain boundary relation is the
standard one, also printed as equation (6) in
[Baykur--Korkmaz](https://arxiv.org/abs/1510.00089v2).
The sectioned monodromy correspondence is the hyperbolic-fiber case in
[Baykur--Hayano, Section 3](https://arxiv.org/abs/1504.03051).
The classifications (5) and (9d) also hold for these two-labelled-section
lifts: forgetting the sections proves necessity, and the lifted global
conjugation/sign exchange proves sufficiency. Each unstabilized lift has
two sections of square \(-2\).

## 5. What this implies for necks inside one fixed fibration

Equation (11) realizes every displayed decomposition \(W_n\# P\) in one
fixed genus-two fibration of type \((18,6)\). Carry its native separating
neck into that fixed representative by a fibration isomorphism. It encloses
the sixteen critical points belonging to \(W_n\); the other capped side
has eight. A fiber-preserving ambient diffeomorphism carrying the neck for
\(n\) to that for \(m\) cannot exchange these sides, because the numbers
of critical points differ. Capping the sixteen-point sides gives an
isomorphism between the closed fibrations \(W_n,W_m\). The existing
classification forces \(|n|=|m|\). Thus there are infinitely many neck
orbits under orientation-preserving **fiber-preserving** diffeomorphisms,
even if preservation of the sections is not required.

Equation (12) similarly puts the two-parameter collection in one fixed
type-\((24,8)\) fibration. Here **both** sides have sixteen critical points.
They are distinguished by their homological monodromy: the common rational
fixed space for \(V_{r,n}\) has dimension two, whereas the one for
\(C=FF^q\) has dimension zero. Explicitly, \(L+\rho(q)L\) has basis columns

\[
(1,0,1,0),\ (0,1,0,1),\ (-2,0,1,0),\ (0,-1,0,0),
\]

of rank four. Its orthogonal is the common fixed space of the combined
monodromy. Thus an isomorphism of the capped sides cannot exchange \(C\)
and \(V_{r,n}\). After excluding the common zero member, (5) distinguishes
the selected necks by \((r,|n|)\). All these cuts have the same side
singularity types \((12,4)\) and \((12,4)\).

The capped fibration is well-defined up to isomorphism: the boundary
monodromy is trivial and \(\operatorname{Diff}_0^+(\Sigma_2)\) is
contractible, so two fiberwise cap trivializations differ, up to a constant
fiber map, by a loop that extends across the disk. This is the same standard
cap input used in the monodromy/fibration correspondence. A proof of the
contractibility input appears in
[Earle--McMullen, applications after Theorem 1.1, item (3)](https://people.math.harvard.edu/~ctm/papers/home/text/papers/iso/iso.pdf).

These selected necks can also be retained inside complete **prime** systems.
Matsumoto's eight-critical-point fibration is indecomposable: a nontrivial
relatively minimal genus-two fibration over the sphere has at least seven
critical points, so eight cannot split into two nontrivial summands. The
bound, and indecomposability of type \((6,2)\), are stated in
[Baykur--Korkmaz, Section 3](https://arxiv.org/abs/1510.00089v2).

For (11), retain both native necks in \(F|F^{d^n}|P\). Their
sixteen-point capped sides are respectively \(F^{d^n}P\) and \(W_n\).
The first is equivalent to \(C=FP\), with zero homological fixed space;
the second has two-dimensional fixed space. A fiber-preserving map of the
whole two-neck system therefore has to carry the \(W_n\) neck to the
corresponding neck. For (12), retain all three necks in
\(F|F^{u_r^n}|F|P\). The central neck is uniquely distinguished by the
\(16+16\) critical-point split; the other two have split \(8+24\).
Its sides are then distinguished by the fixed-space calculation above.
Thus the fixed type-\((18,6)\) fibration has infinitely many inequivalent
complete prime systems with three mutually isomorphic Matsumoto summands;
the fixed type-\((24,8)\) fibration has displayed systems distinguished by
\((r,|n|)\), with four such summands. Here equivalence is under
fiber-preserving ambient diffeomorphisms, with no requirement to preserve
the sections. These are lower bounds on displayed systems, not exhaustive
classifications of all cut systems in either fixed fibration.
The same four-block construction includes the three-parameter family
(9d), since every \(u_{r,a}\) is still a word in \(b,d\).
For these orbit lower bounds choose \(n\ge1\) and one transport into the
fixed representative for each parameter tuple. Only the necessary
capped-side obstruction is used here; no claim that matching labels
classify all embedded systems is needed.

An arbitrary ambient diffeomorphism need not preserve the capped
fibrations. Neither this argument nor the certificates prove infinitely
many orbits under that larger group. The original total-space question
remains open. This distinction is essential: the result above addresses
fiber-sum cancellation and fiber-preserving decomposition, not the stronger
ambient cut-system problem.
The common stabilized examples have \(c_1^2=4\) in (11) and
\(c_1^2=8\) in (12), from the genus-two signature and Euler-characteristic
formulas. Stabilization therefore leaves the Chern-number-zero line that
motivated the Kodaira-dimension-one decomposition question.

## 6. Verification and stopping decisions

`src/huang_hurwitz/matsumoto_followup.py` checks exact words, homology,
splitting planes and binomial coefficients. The all-parameter arguments
(2), (5), (9) are proved above, not by the finite rows. Four full elementary
absorption logs, for \(n=-2,-1,1,2\), are generated by:

```bash
uv run python scripts/generate_matsumoto_followup.py
make matsumoto-followup
uv run pytest tests/test_matsumoto_followup.py
```

The separate stdlib replayer imports no project code or generator. It
reconstructs the source endpoints and checks every before/after state,
local pair product, ordered total product, position, operation and flag.
Its fresh Artin evaluator gives equality in the actual braid group.
These logs contain only pure Hurwitz moves. They are finite checks of
(11), not geometric isotopies or a formal proof of (5).

There is no reason to spend more time on the old normalizer word balls,
the invalid barbell extension, or a broad W-block unboundedness claim:
the first already has a structural answer, the second has a proper-disk
obstruction, and the third has an Auroux precedent. Also, for an arbitrary
list \(F^{d^{n_1}}\cdots F^{d^{n_k}}\), the first Mess-image calculation
sees only \(\gcd(n_i-n_1)\). That is a necessary invariant, not a proved
classification of such lists.

The direction that merits scrutiny is the polynomial obstruction (9c)
and its exact family (9d). The new information is the profile of the
generated Torelli module under its quotient action, not the manufacture
of another integer parameter. Its next mathematical test is specialist
review of (6), (9b), and the geometric neck category. Arbitrary Laurent
profiles with the same polynomial can still encode different Torelli
words, so a polynomial collision must not be promoted to equivalence.
Producing more iterated words or certificates would add little before
that review. The neck consequence gives a precise geometric reason to
care about cancellation, while leaving the arbitrary-ambient question
visible.

The general subgroup-intersection method has precedent in
[Lee--Serván, Section 4](https://arxiv.org/html/2602.10051v1), and the
Torelli input is
[Bestvina--Bux--Margalit, Theorem 1.5 and Section 8](https://arxiv.org/abs/0709.0287).
No priority claim is made for the application or its augmentation refinement.

### Validation recorded for this pass

The closing validation passed all 18 focused follow-up tests within the
complete Python suite (251 tests, 118.73 seconds). All explicit non-search
artifact checks passed, and `lake build Huang HuangTest` completed
(3,017 jobs). No Lean source changed during the later polynomial refinement.
The new infinite classification and its geometry are not Lean-formalized.
The four independent
absorption replays checked 58, 74, 58 and 74 elementary moves, respectively.
Every file regenerated deterministically. The prepublication PDF bytes were
left unchanged. No external publication, message or release was made.

A separate finite falsification check found 214 distinct exact homology
matrices in the ball of word length at most four in
\(\rho(B_0)^{\pm1},\rho(B_2)^{\pm1},\rho(J)\). In all 214 cases,
preserving the unordered splitting was equivalent to fixing \(b_+\);
there were nine stabilizer hits. There was no state cap or heuristic
pruning; equality of the integer matrices was the canonical state and
duplicate matrices were the only identifications. This is a matrix-group
ball check, not an enumeration of mapping classes or a proof of (6).

### Completion and stopping decision

The requested mathematical audit is complete for the current theorem
package: the subgroup intersection, normalizer/profile logic, zero and
sign cases were rechecked; the withdrawn extension was excluded; and the
strongest new direction was pursued through a conventional proof,
concrete algebra, falsification checks and independent certificate replay.
The source assumptions and geometric equivalence category are explicit.

This is a positive research verdict: the permutation-module polynomial
contains more information than the original divisibility observation.
Further automatic production of words, polynomials or move logs would
mostly repackage (9c). I would stop this pass here. The worthwhile next
work is scrutiny of the orbit-stabilizer/normalizer argument and a new
geometric consequence or a detector for **equal-polynomial** Torelli words.
The present method supplies no equivalence theorem for that latter class.
The audit does not assert that the subfield is exhausted or that the
geometric total-space problem has been settled.
