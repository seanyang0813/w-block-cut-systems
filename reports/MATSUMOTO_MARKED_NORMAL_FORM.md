# A constructive presentation and normal form for the marked factor group

Date: 2026-10-21. Ordinary source-dependent theorem (`exact_external`);
specialist review outstanding. The proof below is an all-word argument,
not an extrapolation from the finite census. It uses the project's
source-locked covering, closed H, and positive capping-kernel/stabilizer
theorems. It is not a complete Lean formalization or a Hurwitz classifier.
The focused GitHub publication snapshot is unchanged.

Follow-up: the [homology and finiteness proof](MATSUMOTO_MARKED_FINITENESS.md)
now settles the finite-presentability question left open here: neither
the marked factor group nor its raw lift has ANY finite presentation.
Their complete recursive normal forms remain valid.

A further [whole-preimage reconstruction](MATSUMOTO_INTRINSIC_FACTOR_RECOVERY.md)
distinguishes this factor group from U=q^-1(H) in the same braid model.
U=E semidirect F3 IS finitely presentable. Its torsion-core quotient
is F4 x F3, whose characteristic rank3 factor recovers Hhat. Thus
Hhat is characteristic in this larger U, and similarly before
quotienting the raw center. This does not contradict the factor
group's non-finite-presentability or solve arbitrary join recognition.

## 1. The result and the remaining boundary

Use a=B_0, b=B_2, c=(21)^6, j=aB_1bc=Delta_6 and z=j^2 in B_6.
Let H_tilde=<a,b,c,j> and H_hat=H_tilde/<z>, retaining BOTH labelled
cap centers. All products and conjugations follow the specification.
Every inverse image in this note is taken INSIDE B_6/<z>, not inside
the larger full two-pointed mapping class group.

There is an explicitly indexed family of actual source braids
j_{w,epsilon}, w in F_4 and epsilon in {0,1}, such that

$$\widehat H\cong
\left(\mathop{\ast}_{(w,\epsilon)\in F_4\times\{0,1\}}
\langle j_{w,\epsilon}\mid j_{w,\epsilon}^2=1\rangle\right)
\rtimes_\alpha F(a,b,c).\tag{1}$$

The action alpha is specified by six finite automorphism tables of
C_2*C_2*F_4 and a deterministic rewriting rule. In particular it is
NOT replaced by its permutation action on conjugacy classes. Every
source word has a unique normal form consisting of a reduced indexed
involution word followed by a reduced F(a,b,c) word. Two source words
represent the same marked factor-group element iff these forms agree.

The raw group has the corresponding explicit central-square core,
with j_{w,epsilon}^2=z, and a computable central correction to alpha.
Its normal form has one additional integer power of z. This supplies
a complete recursive presentation and a word-problem algorithm for
these groups. A finite presentation in the original four generators
is NOT claimed; neither is conjugacy, arbitrary-braid membership, or
general two-block Hurwitz classification.

## 2. A finite ambient free-product model

Let P=pi_1(S^2 minus six points, infinity)=F(x_1,...,x_5), with
x_6=(x_1...x_5)^-1, realized by the based sphere point-pushing kernel
in B_6/<z>. Denote its actual Ad(j) action by theta. Put

$$y=x_1x_2x_1^{-1},\qquad d_P=x_1x_2x_3.$$

Here d_P is a sphere loop, NOT the old separating gluing twist (43)^6.
The based Artin action gives the canonical free basis

$$\mathcal B=(x_1,x_6,y,x_5,d_P),\qquad
\theta:\ x_1\leftrightarrow x_6,\ y\leftrightarrow x_5,
\ d_P\mapsto d_P^{-1}.\tag{2}$$

It is an actual free basis: the inverse expressions for x_1,...,x_5
are (u_1, u_1^-1 u_3 u_1, u_1^-1 u_3^-1 u_5,
u_5^-1 u_2^-1 u_4^-1, u_4). Both literal compositions reduce to
the identity basis. No rank-only or homological argument is used.

The actual subgroup W=<P,j_hat> is P semidirect C_2: P is the
kernel of forgetting the seventh sphere point, while j_hat has
nontrivial order-two image in the six-point sphere group. Define

$$X=x_1,\quad Y=y,\quad s=d_P^{-1}\widehat j.$$

Eliminating the swapped basis letters in (2) proves the EXACT
presentation

$$W=\langle\widehat j,s,X,Y\mid\widehat j^2=s^2=1\rangle
\cong C_2*C_2*F_2.\tag{3}$$

The inverse embedding of the sphere generators is explicit:

$$\begin{aligned}
x_1&=X,&x_2&=X^{-1}YX,&x_3&=X^{-1}Y^{-1}\widehat j s,\\
x_4&=sX^{-1}Y^{-1}\widehat j,&x_5&=\widehat j Y\widehat j,
&x_6&=\widehat j X\widehat j.
\end{aligned}\tag{4}$$

Let q forget both cap centers and let D_cl be the closed hyperelliptic
class. The classes q(P)=<D_cl> and q(j_hat)=J are independent
commuting involutions. Thus W=q^-1(<D_cl,J>). The coefficient of
D_cl defines a character lambda with values

$$\lambda(\widehat j)=0,\quad\lambda(s)=\lambda(X)=\lambda(Y)=1.$$

Its kernel is the ENTIRE elliptic preimage E=q^-1(<J>). Schreier
rewriting with transversal {1,s} gives

$$j_0=\widehat j,\quad j_1=s\widehat j s,\quad
L_1=Xs,\ L_2=sX,\ L_3=Ys,\ L_4=sY,$$

and proves, not just surjects onto,

$$E=\langle j_0,j_1,L_1,...,L_4\mid j_0^2=j_1^2=1\rangle
\cong C_2*C_2*F_4.\tag{5}$$

## 3. The exact core kernel and a genuine factor basis

Use the already proved [full stabilizer/preimage theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md),
including A_hat/H_hat=F(f_1,...,f_4) semidirect SL(2,Z). Since
q(E)=<J> is in H, E maps into the free F_4 kernel of this quotient.
The restriction Phi kills j_0,j_1; in fact j_1=c^-1 j_hat c.
Its values on L_1,...,L_4 are respectively

$$f_4^{-1},\quad f_4f_1,\quad f_2f_1^{-1}f_4^{-1},\quad f_4f_1f_3.$$

These form a free basis with literal inverse

$$f_1=L_1L_2,\quad f_2=L_3L_2,\quad
f_3=L_2^{-1}L_4,\quad f_4=L_1^{-1}.\tag{6}$$

Consequently ker(Phi|E) is exactly the normal closure of j_0,j_1,
not merely a subgroup of that kernel: killing them leaves the free
group on L_i, and (6) makes its induced map an isomorphism.
By definition of the stabilizer quotient this kernel is E intersect
H_hat, equivalently ker(H_hat->H->F(a,b,c)). It is precisely the
torsion-generated core T_inv from the [preceding structural theorem](MATSUMOTO_INTRINSIC_INVOLUTION_ORBIT.md).

The free complement F(L_1,...,L_4) now supplies ACTUAL factor generators

$$j_{w,\epsilon}=w j_\epsilon w^{-1}.$$

To prove they freely generate as involutions, take a reduced word in
these factors. Between consecutive j letters there is either a
nonempty reduced L-word, or two distinct j letters. Thus its E
free-product normal form is nonempty. Conversely every E word of
zero free projection rewrites into these factors by tracking its
successive L-prefixes. This proves (1)'s core decomposition directly.
Arbitrary representatives of the same conjugacy classes would NOT
justify that conclusion; the proved free complement is essential.

This route also proves the earlier abstract core description without
importing the braid-root or arbitrary-rank canonical-basis theorems.
It still uses the source-dependent full stabilizer/kernel theorem;
its Section 5 predates the present centralizer/core results, so this
dependency is not circular.

## 4. Literal source braids

Let R=1234554321 and

$$R_i=(\sigma_{i-1}^{-1}\cdots\sigma_1^{-1})
R(\sigma_1\cdots\sigma_{i-1}),\quad i=1,2,3.$$

Their based inner loops are exactly x_i. Although R caps to D_cl,
it fixes the cap centers; it is NOT the actual deck map swapping them.
Set S=(R_1R_2R_3)^-1 j and Y_tilde=R_1R_2R_1^-1. Chosen raw lifts
of (j_0,j_1,L_1,...,L_4) are

$$j,\quad S jS^{-1}=c^{-1}jc,\quad
R_1S,\ SR_1,\ \widetilde Y S,\ S\widetilde Y.\tag{7}$$

Their braid exponent sums are (15,15,-5,-5,-5,-5).
In the raw group use S jS^-1, NOT S jS: the equality s^-1=s holds
only in the marked quotient. For a reduced L-index w, substitute
the four raw L-lifts into w and conjugate the corresponding raw
j_epsilon. These are explicit braids in H_tilde, with square z
and exponent 15. Membership follows from the exact core-kernel
theorem; no figure identification or bounded membership search is used.

## 5. The finite source-action tables

For each g in {a,b,c,a^-1,b^-1,c^-1}, let phi_g be its actual based
sphere Artin action. Let beta_g be the unique even P-loop whose inner
action is that of g jg^-1 j^-1. For the positive generators,

$$\beta_a=x_1^2x_2x_3x_4x_5,\quad
\beta_b=x_1x_2x_3x_2^{-1}x_1^{-1}x_4^{-1},\quad
\beta_c=d_P^2.$$

Conjugation by g on W is completely specified by

$$\begin{aligned}
A_g(\widehat j)&=\beta_g\widehat j,&
A_g(X)&=\phi_g(x_1),\\
A_g(Y)&=\phi_g(y),&
A_g(s)&=\phi_g(d_P)^{-1}\beta_g\widehat j.
\end{aligned}\tag{8}$$

Rewrite P expressions using (4), then each E generator using (5)
and the transversal {1,s}. This is a finite, explicit algorithm for
all six images of each A_g|E. Their full literal words appear in
the [fixed audit](../search/matsumoto_marked_normal_form.json), rows
3--8 (zero-based). No free-group automorphism has been inferred from
its abelianization. Both inverse compositions, the involution relations
and identity action on the free quotient are checked exactly.

As a small readable example,

$$A_c(j_0)=j_0j_1j_0,\qquad A_c(j_1)=j_0.\tag{9}$$

This is a Hurwitz-type automorphism of the two involution generators,
not an elementary move certificate for the original eight Dehn twists.
The inverse sends (j_0,j_1) to (j_1,j_1j_0j_1). In particular the
source action is not simply a permutation of a chosen core basis.

All these automorphisms preserve E because the closed source factors
centralize J. They fix Phi(E) pointwise because a,b,c belong to H_hat.
For an arbitrary core generator the action is consequently the explicit
word

$$\alpha_g(j_{w,\epsilon})=
\operatorname{CoreRewrite}\big(A_g(wj_\epsilon w^{-1})\big).\tag{10}$$

CoreRewrite scans an E word, maintains its reduced L-prefix v, and
records (v,epsilon) whenever j_epsilon appears, cancelling consecutive
identical indices. The final L-prefix is zero for (10). This computes
the full action, including all inner corrections, for every finite index.

## 6. All-word normal forms and their raw framing

The closed projection H_hat->F(a,b,c) splits by the actual source
a,b,c: they are free because their closed images are free. Killing
j_hat leaves a group generated by those three elements mapping to
the same preferred free basis, so its quotient is exactly F_3.
Its kernel is T_inv=E intersect H_hat, already identified above.
This proves the semidirect product (1) for the actual group.

Normalize a finite source word by moving every a,b,c letter to the
right using (8), reducing its free F_3 suffix, and applying CoreRewrite
to its E part. Each step is a finite substitution or free-product
reduction. A reduced core word followed by a reduced F_3 word is
unique by the semidirect decomposition. Thus equality of the resulting
two coordinates is necessary AND sufficient for marked group equality;
there is no search depth or completeness-by-sampling argument.

For the raw group choose the positive-square roots in (7). If a
marked normal form has core length ell and suffix f, its canonical
raw representative has braid charge 15 ell+exp(f), with source
charges exp(a)=exp(b)=1 and exp(c)=12. For an input word u put

$$k=\frac{\operatorname{exp}(u)-15\ell-\operatorname{exp}(f)}{30}.
\tag{11}$$

Its raw normal form is z^k times that representative. The numerator
is divisible by 30: the marked kernel is exactly <z>, whose generator
has charge 30. The same fact proves uniqueness, including negative
j letters. For example j^2 is marked-trivial but has k=1, while
j^-1 has the marked form j and k=-1.

For completeness the raw semidirect action is explicit too. If (10)
is the reduced indexed word j_{i_1}...j_{i_ell}, then

$$\widetilde\alpha_g(\widetilde j_i)=
z^{(1-\ell)/2}\widetilde j_{i_1}\cdots\widetilde j_{i_\ell},
\qquad\widetilde\alpha_g(z)=z.\tag{12}$$

Its length is odd since the input caps to J. Formula (12) follows
from equality in the marked quotient and equality of braid charges,
not a guessed lift. Together with the relations j_i^2=z, centrality
of z and the free a,b,c suffix, it gives the complete recursive raw
presentation. For instance (9) lifts to

$$cjc^{-1}=z^{-1}j_0j_1j_0,$$

using the positive-square raw roots, not the uncorrected marked word.

## 7. A faithful nonhomological representation

The finite automorphism tables also give a faithful representation
H_hat->Aut(E). More generally the whole preimage q^-1(H) is E
semidirect F_3, with the same finite action tables, and acts faithfully
on E by conjugation. Its presentation has the two E involution
relations and the eighteen conjugation relations (8), with a,b,c free.

Indeed a kernel element centralizes the contained even point-pushing
group P_even=F_9. In the faithful based sphere action this forces
phi(x_i^2)=x_i^2 for each i: conjugation of Inn(x_i^2) is
Inn(phi(x_i^2)), and P is centerless. Unique roots in a free group
then give phi(x_i)=x_i, so the original marked braid is identity.
Pairing this conjugation representation with the integer braid charge
is faithful on H_tilde as well. These are actual mapping-class/braid
representations obtained through the exact kernel proof, not merely
actions of a universal proposed quotient or homological matrices.

## 8. Implementation and verification boundary

The [implementation](../src/huang_hurwitz/matsumoto_marked_normal_form.py)
provides `normal_form`, `raw_normal_form`, `core_action`,
`core_generator_braid` and `representative`. For example:

```python
from huang_hurwitz.matsumoto_marked_normal_form import normal_form, raw_normal_form
assert normal_form((4, 4)) == normal_form(())
assert raw_normal_form((4, 4)) != raw_normal_form(())
assert normal_form((1, 4, -1, -4)).core  # closed-trivial, marked-nontrivial
```

Here signed letters 1,2,3,4 mean a,b,c,j. This API accepts words
already given in the factor generators; it is not an arbitrary-B_6
membership algorithm. No polynomial complexity bound is claimed.

Run `make matsumoto-marked-normal-form` and
`uv run pytest tests/test_matsumoto_marked_normal_form.py`.
Registry marked-factor-normal-form-controls/v1 has 18 fixed operations.
The [independent stdlib checker](../scripts/verify_matsumoto_marked_normal_form.py)
uses direct raw conjugation for EACH E generator, a syllable-based
free-product implementation, an independently generated Schreier table
and a RIGHT-to-left normal-form sweep. The production implementation
uses the four W-generator action formulas, signed-letter reductions
and a LEFT-to-right source sweep. No producer/project model is imported
by the independent checker; older independent based-Artin primitives
are shared. The artifact is a recomputed identity/action audit, NOT
an elementary-Hurwitz certificate.

The complete finite census contains all reduced source inputs through
length four in {a^+/-1,b^+/-1,c^+/-1,j}, with adjacent inverses and
j^2 removed. It has layer sizes 1,7,42,252,1512: 1814 INPUTS and
1810 distinct marked states. There is no beam, pruning, state cap,
or claim that this enumerates Hurwitz paths. Canonicalization is safe
by the all-word proof above; the independent checker also reconstructs
each actual based sphere action and checks collision consistency in
both directions. Its ordered-row SHA-256 is
`f83140b337b4226f6838fa782220324d389324e5fa2eb5f03e160a608e4225e7`.

All 124 dedicated tests passed in 3.50s, including type-sensitive audit
corruption, source actions, finite-census comparison, the former
24-letter missing relation, indexed roots and raw representative
replay in faithful Aut(F_6). The full Python regression passed:
1863 tests in 1219.99s. All selected non-search deterministic artifact
checks terminated successfully, followed by the complete 3017-job
Lean build. The independent checker and unchanged 79-file publication
manifest also passed under `python -I -S`. Additional transported
relations of source lengths 24, 40 and 56 normalize to the identity
with raw central power zero; these are controls, not the completeness
proof. The imported covering and stabilizer/kernel theorems, and the
all-word presentation proof here, remain ordinary mathematics. Lean
does not formally prove them.

## 9. What this resolves, and the next useful question

The explicit core-basis/action gap in the preceding structural report
is resolved. This is a full all-word model of the actual marked factor
group, with a complete countable presentation, not the earlier rejected
minimal four-generator presentation. Finite presentability was open
at this checkpoint and is now ruled out by the linked follow-up.
The normal-form theorem does NOT settle conjugacy of arbitrary generated subgroups, additional
section classes, or Hurwitz equivalence of arbitrary two-block tuples.

The next worthwhile structural target is the common stabilizer of
two distinct core involutions under the explicit source action: the
arbitrary conjugate-centralizer intersection, beyond the source-power
cases already solved. The action on factors includes inner corrections,
so the Bass--Serre tree of E is not automatically an invariant tree
for the whole H_hat action. A global incidence tree or cyclicity of
all proper intersections must still be proved or falsified.
