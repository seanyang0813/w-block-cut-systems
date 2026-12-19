# No finite surface-nilpotent cutoff for the additional-section problem

Date: 2026-10-21. Claim level `exact_external`: conventional proofs with
explicit source and geometric inputs, supported by independent exact
finite controls. Specialist review of the marked-centralizer input remains
outstanding. Neither the all-level argument nor the geometry is a Lean theorem.

## 1. Statements and quantifiers

Work in the pointwise boundary-fixed group Gamma=Gamma_2^2. Let
kappa_-:Gamma -> Gamma_2^1 cap the second boundary and forget its center,
and let K=ker(kappa_-). The specified actual boundary pushes
P=<Q_1,Q_2,Q_3,Q_4> form a free group of rank four. Every element of K is
uniquely P_w T_-^j, where w is its based pushing loop and T_- is the
primitive tangent-framing/boundary-twist unit. These are the source-locked
pushes, not four abstract generators inferred from a homology calculation.

For reference, in the standard five-chain notation i=t_(c_i), the
literal Matsumoto words are B_0=(1234)5(1234)^-1,
B_1=(1123)4(1123)^-1, B_2=(2112)3(2112)^-1, c=(21)^6, and
F=(B_0,B_1,B_2,c)^2. Products act rightmost first, conjugation is
F^g=gFg^-1 factorwise, and forward Hurwitz is (a,b)->(aba^-1,a).
See the [source-locked combined setup](../matsumoto-proof/docs/ESSENTIAL_PROOFS.md).

Write N_r=F_5/gamma_(r+1)F_5, for r>=1. Let rho_r be the actual
**full two-object groupoid action** with surface free group replaced by N_r. Retain
the based action, its inverse, and the inverse connecting arc. Equivalently,
retain their integral Magnus expansions through ordinary degree r.

**Theorem A (uniform filtered bound).** For every r>=1,

$$\rho_r(K)\text{ is torsion-free nilpotent of class at most }2r,
\qquad \gamma_{2r+1}K\subseteq\ker\rho_r. \tag{1}$$

There is a stronger actual-boundary refinement for r>=2:

$$\operatorname{class}(\rho_r(K))\le 2r-2,\qquad
\gamma_{2r-1}K\subseteq\ker\rho_r. \tag{1'}$$

These are upper bounds, not an exact all-r class formula. Bound (1')
matches the known exact source-image classes two and four at r=2,3.

Set u_1=Q_2 and u_(k+1)=[Q_1,u_k], with [a,b]=aba^-1b^-1. For each r
and integer n put

$$Y_{r,n}=F\,F^{u_{2r+1}^{\,n}},\qquad
F=(B_0,B_1,B_2,c)^2. \tag{2}$$

**Theorem B (failure of every finite cutoff).** For every r>=1 and n!=0:

1. rho_r(Y_(r,n)) is literally the same ordered groupoid monodromy tuple
   as rho_r(FF), not merely a conjugate subgroup or matching profile.
2. Y_(r,n) and FF are not generalized-Hurwitz equivalent in the full
   two-boundary mapping class group, even allowing boundary-label exchange.
3. Capping delta_- gives literally F_1 F_1 in every case. Thus all these
   words describe the same fixed oriented sectioned genus-two fibration
   (X,f,S_+), of type (12,4) with S_+^2=-2, equipped with a disjoint second
   section S_- of square -2. The choices supplied by n=0 and n!=0 are
   inequivalent under sectioned fibration isomorphism.

The precise conclusion is **for every finite r there is an invisible
inequivalent pair**. It is not one fixed pair invisible at all levels, nor
a pairwise classification among nonzero n or across r. In particular no
uniform cutoff depending only on genus, singularity type and the two
section squares classifies this family by the displayed representation.
Any invariant factoring through rho_r, or through finitely many such
levels, has the same limitation. The largest selected level suffices for
the latter assertion.

## 2. Coordinates: the peripheral variable has weight two

Use the SAME two-object connecting arc and the source-locked free basis
(h_1,h_2,h_3,h_4,p). Here p is the first boundary and the transported second
boundary is b=p^-1 B, where

$$B=h_1h_2^{-1}h_3h_4^{-1}h_1^{-1}h_2h_3^{-1}h_4. \tag{3}$$

Second-boundary capping sets p=B. The ordinary degree-one term of B-1
vanishes. Every g in K therefore acts by a based automorphism A_g with

$$A_g(p)=p,\qquad A_g(h_i)\big|_{p=B}=h_i.$$

Write a_g=c_g^-1 for the inverse arc in the stored (A_g,c_g) convention.
On the completed integral tensor algebra use

$$h_i\mapsto1+X_i,\quad p\mapsto1+Z,
\qquad \operatorname{wt}(X_i)=1,\quad\operatorname{wt}(Z)=2.$$

The capping equations force the weight-one handle part of A_g(X_i) to
be X_i: substituting p=B cannot change that part. Consequently

$$A_g(X_i)-X_i\text{ has weight at least }2,\qquad A_g(Z)=Z. \tag{4}$$

No higher-degree computation is needed for (4). It follows from exact
capping, exact boundary preservation, and the absence of a linear term
in B-1. It holds for every actual g in K, not just sampled push words.

## 3. Keep the arc as a second filtered operator

Define two integral linear operators on the completed algebra:

$$A_g(f),\qquad S_g(f)=a_g A_g(f).$$

The actual inverse-arc composition law is

$$a_{gh}=a_g A_g(a_h),\qquad S_g S_h=S_{gh}. \tag{5}$$

Thus g acts on two copies of the algebra by diag(A_g,S_g). Since
a_g-1 has weight at least one, (4) implies that BOTH A_g-I and S_g-I
increase weight by at least one. The assertion includes constants:
S_g(1)-1=a_g-1. Omitting this second operator would lose genuine data.

Let E_i consist of operators increasing weight by at least i. Then
E_i E_j is contained in E_(i+j). For invertible filtration-preserving
operators U=I+u and V=I+v with u in E_i and v in E_j,

$$[U,V]-I=(UV-VU)U^{-1}V^{-1}
=(uv-vu)U^{-1}V^{-1}\in E_{i+j}. \tag{6}$$

Inverses preserve the filtration by the same formula for I+u, or by
using the actual inverse mapping class. Induction on lower-central depth
now puts gamma_k K in I+E_k for this paired representation.

To pass to rho_r, quotient by **ordinary monomial length**, not weight:

$$T_r=\mathbb Z\langle X_1,X_2,X_3,X_4,Z\rangle/I^{r+1},$$

where I is the augmentation ideal. Both operators and their inverses
preserve this ideal: the based maps are augmentation-preserving algebra
automorphisms and a_g is a unit. The weighted filtration descends, and
every surviving monomial has weight at most 2r. Hence E_(2r+1)=0 on T_r,
proving the kernel containment in (1).

This paired operator image is exactly the full rho_r image: A_g on the
five variables recovers the based generator images; S_g(1) recovers the
inverse arc; the inverse action is determined. The standard integral
Magnus criterion identifies equality here with equality in
F_5/gamma_(r+1)F_5; see
[Kawazumi, Section 3, equations (3.1)--(3.2)](https://arxiv.org/html/math/0505497v3).
Order a monomial basis by weight. The paired image is then integral
unitriangular, hence torsion-free, and (6) gives nilpotency class at most
2r. This proves Theorem A.

The exact change to the older stored free basis preserves the ordinary
augmentation filtration. Therefore triviality at ordinary level r is
basis-independent. No connecting-arc change or reframing was made in
this proof. Source lower-central depth, weighted fiber degree and
ordinary surface degree are three DIFFERENT filtrations.

### Actual boundary constraints improve the bound by two

Let r>=2 and g belong to gamma_(2r-1)K. For every handle generator the
Magnus expansion of A_g(h_i)h_i^-1-1 has weight at least 2r, by (6).
Ordinary terms of degree less than r are therefore zero. An ordinary
degree-r monomial can have weight 2r only if it is Z^r. But the first
possible degree-r term of a group word in gamma_r F_5 lies in the
integral FREE LIE lattice. That lattice has no nonzero element supported
only on Z^r for r>=2: setting all other letters to zero lands in the
one-generator free Lie algebra, whose higher degrees vanish. Hence this
last term also vanishes. Thus the based action of g is identity on N_r.

Now use the ACTUAL boundary equation one degree higher. If A is identity
on N_r, it fixes gamma_2 F_5 modulo gamma_(r+2)F_5. Since B is in
gamma_2 and p is fixed exactly, A(b)=cbc^-1 implies
[c,b] in gamma_(r+2). The primitive-generator centralizer lemma then
gives a_g=b^j modulo gamma_(r+1); equivalently the inverse arc is a boundary
unit there. This is precisely the
[actual arc-kernel theorem](MATSUMOTO_ALL_LEVEL_FRAMING_KERNEL.md),
whose proof uses realizability one degree beyond the truncation.

On the other hand a_g-1 has weight at least 2r-1>=3. Its ordinary linear
term is zero, whereas b^j has primitive linear term -j Z. Therefore j=0,
and the entire groupoid state is identity. This proves (1'). It is a
consequence of free-Lie primitivity PLUS the actual boundary equation,
not of arbitrary compatible truncated states or matrix rank. In (2) one
may therefore use u_(2r-1) instead of u_(2r+1) when r>=2. The finite
artifact deliberately retains the simpler conservative rule 2r+1;
it does not certify an exact class formula.

## 4. The witnesses survive as closed pushing loops

The recursive u_k lies in gamma_k P and has source leading Magnus tensor

$$L_k=\sum_{j=0}^{k-1}(-1)^j\binom{k-1}{j}
 X_1^{k-1-j}X_2X_1^j. \tag{7}$$

Indeed L_1=X_2 and L_(k+1)=[X_1,L_k]. The coefficient of X_1^(k-1)X_2
is one. Thus u_k^n has nonzero leading tensor n L_k whenever n!=0.
Here the variables refer to the FREE SOURCE group, not the fiber algebra
of Sections 2--3. The recursion is a compressed specification; expanding
very deep source words is unnecessary and grows exponentially.

It remains essential to check survival in the CLOSED surface group,
not merely in P. In the presentation <h_1,...,h_4 | B=1>, all sixteen
cyclic conjugates of B and B^-1 have different initial length-two words.
The maximal small-cancellation piece has length one, so this length-eight
symmetrized presentation satisfies C'(1/6). Every relator subword of
length five uses h_3 or h_4, with either sign. A nonempty freely reduced
word using only h_1,h_2 is therefore Dehn-reduced (as is its nonempty
cyclic reduction) and cannot represent
identity, by the Greendlinger/Dehn criterion. Equivalently, this is the
free-pair case of the Freiheitssatz. Hence <h_1,h_2> embeds freely in
the closed surface group. Every u_k^n with n!=0 survives there.

Theorem A kills u_(2r+1)^n at level r, proving the literal tuple equality
in Theorem B. Formula (7) and the closed free-pair argument are all-k
proofs; the eight finite source-depth checks are only corroboration.

## 5. The geometric distinction uses the full marked centralizer

Cap both boundary circles but retain their two centers. Use the larger
marked group G_hat=Mod^+(Sigma_2,{p_+,p_-}) allowing their exchange.
For the marked factor-generated group H_hat, the separately proved
[marked-centralizer theorem](MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md)
gives C_(G_hat)(H_hat)=<D> of order two, where D is the ACTUAL deck swap.
The raw point-fixing palindrome is not this marked lift.

For a source push v, forgetting p_- kills v. If v commuted with D,
forgetting p_+ would kill it as well. The latter forgetting image is
the ordinary point push along its closed source loop, and the Birman
map is injective. A nontrivial closed loop therefore forces D^v!=D.
Applied to Section 4, the generated marked monodromy groups satisfy

$$C_{\widehat G}(\langle\widehat H,v\widehat H v^{-1}\rangle)
=\langle D\rangle\cap\langle D^v\rangle
=\begin{cases}C_2,&v=1,\\1,&v=u_{2r+1}^{\,n},\ n\ne0.\end{cases} \tag{8}$$

Hurwitz moves preserve the generated group; allowed global conjugation
conjugates its full centralizer. Different orders in (8) obstruct every
such equivalence, including exchanges of section labels. This uses only
the marked-centralizer theorem, not the full boundary-normalizer theorem.

Each word still factors (T_+ T_-)^2, since both boundary twists are
central. All chosen pushes lie in ker(kappa_-), so the first-section
capping is literally F_1 F_1. The standard sectioned-monodromy
correspondence now gives the fixed (X,f,S_+) interpretation of Theorem B.
This is sectioned FIBRATION inequivalence, not inequivalence under
arbitrary ambient diffeomorphisms of the underlying four-manifold.
The marked geometry and that correspondence remain ordinary external
inputs; see the [bridge audit](MATSUMOTO_FULL_STABILIZER_BRIDGE_AUDIT.md).

### A complete untwisting test for every framed push

There is a positive counterpart to the obstruction. Let
A_2={g in Gamma : F^g ~_H F} be the full single-block pure-Hurwitz
stabilizer. The full-stabilizer theorem gives, for g in K,

$$g\in A_2\quad\Longleftrightarrow\quad\pi(g)D=D\pi(g).$$

The closed-image condition in that theorem is automatic on K. Therefore
**Theorem C.** For EVERY framed g in K one has the complete chain

$$\begin{aligned}
FF^g\sim_{H,\mathrm{conj},\mathrm{labels}}FF
&\Longleftrightarrow FF^g\sim_H FF\\
&\Longleftrightarrow F^g\sim_H F\\
&\Longleftrightarrow g\in A_2\\
&\Longleftrightarrow\pi(g)D=D\pi(g). \tag{9}
\end{aligned}$$

For necessity, an equivalence to FF forces the generated group's marked
centralizer to have order two. The intersection formula (8) then forces
D^g=D. For sufficiency, the full-stabilizer theorem supplies F^g ~_H F;
apply that path only to the second block. Thus global conjugation and
label exchange do not add any matches TO THE UNTWISTED MEMBER within
this family. This is not a classification of two arbitrary nontrivial
members and does not assume that their visible block partition survives
a Hurwitz path.

Write g=P_w T_-^j. The boundary power commutes with each factor, so it
does not change FF^g at all. The existing full-word `push_stabilizes(w)`
algorithm consequently decides (9), for every w and every framing j.
It checks exact outer commutation with the deck using full free-group
words and a complete finite innerness test, not a bounded search or a
nilpotent truncation. It does not emit an elementary move log.

For instance w=B is absorbed, but w=h_1 B h_1^-1 is not, although BOTH
closed pushing loops are trivial. Thus closed-loop triviality alone
cannot replace the exact symmetry test. These full-word controls are
already independently replayed in the full-stabilizer artifact. This
also explains why the parameter problem cannot simply be a group quotient
by all absorbed loops: the absorbed source subgroup is not normal.

## 6. A useful boundary: the full tower is faithful on pushes

Despite (1),

$$\bigcap_{r\ge1}\ker(\rho_r|_K)=\{1\}. \tag{10}$$

If g=P_w T_-^j lies in every kernel, all Magnus coefficients of its
inverse arc a_g-1 vanish. Injectivity of the full free-group Magnus
expansion gives a_g=1. Its capped loop is w, so w=1. The remaining
element is T_-^j, whose inverse arc is b^j. Since b is nontrivial in
the free group, j=0. This proves (10), not an inverse-limit classification
of monodromy tuples modulo Hurwitz moves or conjugation. Faithfulness
of an action and completeness of its induced orbit invariants are
different assertions. The finite-level witnesses vary with r.

## 7. Exact controls and the stopping consequence

The 19-operation registered artifact contains all eight signed ACTUAL
push generators, unchanged-arc conventions, full inverse states, the
paired composition law, the closed free-pair relators, and source leading
tensors at depths 1--8. Its independent checker uses standard-library
tuple groupoids and recursive group series, not the producer's project
models or its expanded-word Magnus calculation. Malformed states,
indices, signs, false flags, and strengthened quantifiers are rejected.

The important negative control is integral and already appears at r=1:

$$\rho_1^{\rm based}([Q_1,Q_2])=I_5,\qquad
\operatorname{ab}(a_{[Q_1,Q_2]})=(0,0,0,0,-2).$$

The full groupoid image is NONTRIVIAL. A based-only or mod-two calculation
would miss it. Together with (1), this also gives class exactly two for
rho_1(P); it does not make the bound sharp at other levels.

```bash
make matsumoto-weighted-push
uv run pytest tests/test_matsumoto_weighted_push.py
```

The 51 targeted tests passed (0.82s). The artifact is 88,894 bytes,
SHA-256 `f4b753cc6c4102591a7d394f7bf5aa1dc1c262ef434a3f4b8a488f32d52a0c05`.
Finite checks support hypotheses and conventions; (1)--(10) are ordinary
proofs, not consequences extrapolated from those finite rows.

Final broad verification: all 1,464 Python tests passed (974.28s),
including the 51 new malformed-input/control tests. Every explicit
non-search deterministic artifact target passed, including the weighted
audit and its full-stabilizer dependencies, followed by the Huang/HuangTest
Lean build (3,017 jobs). No production code or fixed JSON changed after
those broad checks started. These runs do not formalize (1') or the
geometric/untwisting arguments. Favorable historical extension-artifact
regeneration does not restore the withdrawn extension claim.

The curated publication manifest still passes at 79 files, its ZIP hash
is unchanged, and the older nested Git worktree is unchanged. No remote,
commit, push or online publication was performed.

The practical consequence is to stop seeking a UNIVERSALLY complete
fixed surface-nilpotent truncation for additional sections in this
family. Higher levels can still help with a specified pair. Nothing here
settles the earlier nonzero mixed pair, classifies every second section,
counts all nonzero witness classes, or addresses arbitrary non-nilpotent
quotients. Unstabilized smooth total-space constancy for the closed d^n
family stays withdrawn/open.
The curated GitHub publication snapshot is unchanged.
