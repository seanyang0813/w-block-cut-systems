# The braid capping kernel is absorbed by the Matsumoto stabilizer

Date: 2026-10-20. Ordinary source-dependent proofs with exact independent
generation certificates. Specialist review remains outstanding; no novelty
or complete Lean-formalization claim. All boundary statements below concern
the specified braid lifts, not arbitrary lifts in the full boundary group.
Fibration isomorphisms preserve both base and fiber orientations.

## 1. The main theorem

Use the textually source-locked Matsumoto tuple

$$F=(a,B_1,b,c)^2,\qquad j=aB_1bc=\Delta_6,\qquad z=j^2.$$

Let $q:B_6\to G=\Gamma_2$ cap the two boundaries of the branched disk
cover and forget their centers. Define

$$N=\ker q,\qquad \widetilde H=\langle a,b,c,j\rangle,
\qquad \widetilde A=\{g\in B_6:F^g\sim_HF\},$$

where $\sim_H$ is pure Hurwitz equivalence, without simultaneous
conjugation. Keep the proved closed groups
$H=q(\widetilde H)$ and $M=N_G(H)=\{g:F^{g}\sim_HF\}$.

> **Theorem (`exact_external`, with the source inputs below).**
> $$N\subset\widetilde A,\qquad
> \widetilde A=N_{B_6}(\widetilde H)=q^{-1}(M). \tag{1}$$

In particular the previous control

$$u=d[j,c]d^{-1},\qquad d=(43)^6,$$

is in $\widetilde A$, although it is not in $\widetilde H$.
Thus $F^{u^n}\sim_HF$ and $FF^{u^n}\sim_HFF$ for every integer $n$,
already in the two-boundary model. The infinitely many small factor-group
double cosets of the [preceding audit](MATSUMOTO_BOUNDARY_KERNEL_OBSTRUCTION.md)
are **not** infinitely many sectioned-fibration classes.

This conclusion does not declare the noncentral capping kernel to be the
identity as a group. It is absorbed by Hurwitz symmetries of this particular
factorization.

It also settles the earlier pointed candidate
$k_0=[1234554321,1]$: it lies in the raw pure-Hurwitz stabilizer and
hence in its pointed image, despite lying outside the factor subgroup.
The exact expression has 237 source-stabilizer letters and a central
correction $z^{-1}$. This does not assert that every mapping class of
the full two-boundary group is a braid.

## 2. The exact kernel that has to be generated

Boundary Birman--Hilden gives an injection
$\ell:B_6\hookrightarrow\Gamma_2^2$, with $\sigma_i\mapsto t_i$;
see [Ghaswala--McLeay, Theorems 1.1 and 2.2](https://arxiv.org/pdf/1804.10609).
In this model $z$ is $t_{\delta_+}t_{\delta_-}$, not identity.

The quotient $B_6/\langle z\rangle$ is the stabilizer of the seventh
puncture in $\operatorname{Mod}(S_{0,7})$; the puncture-fixing subgroup
description is also recorded in
[Bell--Margalit, Section 7](https://arxiv.org/pdf/math/0403145).
Forgetting that puncture has Birman kernel

$$P=\pi_1(S^2\setminus\{1,\ldots,6\},\infty)
 =F(x_1,\ldots,x_5),\qquad x_6=(x_1\cdots x_5)^{-1}.$$

Under the based Artin action a point-pushing class is represented by
$\operatorname{Inn}(\gamma)$ for a unique $\gamma\in P$.
Our loop convention is this inner-conjugator convention; it must not be
silently interchanged with an opposite geometric path-concatenation convention.
The kernel of this based representation of $B_6$ is exactly $\langle z\rangle$.

The genus-two Birman--Hilden central extension has kernel
$\langle\iota\rangle=C_2$ over $\operatorname{Mod}(S_{0,6})$.
A peripheral generator of $P$ lifts to $\iota$: its standard braid is
$1234554321$. These facts, including that explicit involution word, are
recorded in [Endo--Kamada, Theorem 3.3 and Section 3.1](https://arxiv.org/pdf/1508.07687).
Consequently, if $\epsilon:P\to C_2$ sends all $x_i$ to 1, then

$$1\longrightarrow\langle z\rangle\longrightarrow N
   \xrightarrow{\gamma}P^{\rm even}:=\ker\epsilon\longrightarrow1. \tag{2}$$

This is the **braid-model** kernel. It is not asserted to be the whole
kernel of $\Gamma_2^2\to\Gamma_2$.

Schreier rewriting with transversal $\{1,x_1\}$ gives a free basis of
$P^{\rm even}$ consisting of the nine length-two words

$$e_1=x_1^2,\quad e_i=x_ix_1^{-1}\ (2\le i\le5),\quad
e_{i+4}=x_1x_i\ (2\le i\le5). \tag{3}$$

The central exponent omitted by $\gamma$ is retained separately:
$\operatorname{exp}(z)=30$. Equal based actions and equal exponents
therefore imply equality in actual $B_6$.

## 3. A positive generation certificate, not another exhausted search

The known raw pure-Hurwitz stabilizers include every element of
$\widetilde H$, by the central-product factor lemma, and
$p=15,q_0=24,s=3$, with the already stored 2-, 2-, and 4-move witnesses.
Here $q_0$ is a braid, not the capping map $q$.

Start with $r_h=[j,h]$ for $h=a,b,c$. These lie in
$N\cap\widetilde H\subset\widetilde A$.
Add their conjugates by

$$a,a^{-1},b,b^{-1},c,c^{-1},j.$$

This gives 24 certified kernel elements, with explicit based loops.
Now put

$$k=p^2s^{-1}c^{-1}b^{-1},\quad
k_A=k,\quad k_B=q_0kq_0^{-1},\quad
k_C=pk_Bp^{-1},\quad k_D=q_0k_Bq_0^{-1}.$$

The retained closed identity $p^2s^{-1}=bc$ shows $k\in N$;
all four $k_*$ are known stabilizers. Add the four products

$$k_C^{-1}k_A^{-1}k_C^{-1}k_D,\quad k_A,\quad k_B^{-1}k_C,\quad k_C.$$

Thus all 28 chosen elements lie in $N\cap\widetilde A$.
Their exact point-pushing loops are recorded in the
[generation certificate](../certificates/matsumoto_capping_kernel_generation.json).
For each of the nine basis elements (3), the certificate gives a word in
these 28 loops and an ordered replay of every multiplication/free reduction.
The nine expression lengths are

$$10,9,8,13,10,23,79,6,150,$$

for 308 checked multiplications in total. Each endpoint is exactly the
corresponding length-two word (3). The independent checker constructs the
source actions anew and does not run or trust the generator's Nielsen
discovery. This proves that the chosen loops generate all $P^{\rm even}$.

Now take any $n\in N$. By (2)--(3), its point loop is a word in these
28 loops. The corresponding product of known stabilizers differs from
$n$ by a power of $z$. Since $z$ is central and hence a literal stabilizer,
$n\in\widetilde A$. This proves the first inclusion in (1), for the
entire infinite kernel, from a finite positive generation witness.

## 4. The full braid stabilizer and normalizer

If a braid preserves the pure-Hurwitz orbit of $F$, it normalizes its
factor-generated group; after capping it belongs to $M$. Likewise a braid
normalizing $\widetilde H$ caps to a normalizer of $H$. Hence

$$\widetilde A\subset N_{B_6}(\widetilde H)\subset q^{-1}(M).$$

Conversely $M$ is generated by the capped known stabilizers
$H,p,q_0,s$. The possible extra hyperelliptic generator satisfies the
retained closed identity $\iota=c^{-1}(pq_0)^3$, so it adds no missing
lift. These statements use the independently audited
[closed normalizer input](../matsumoto-proof/docs/NORMALIZER_INPUT.md).
For $g\in q^{-1}(M)$, choose a product $w$ of the known raw stabilizers
with $q(w)=q(g)$. Then $gw^{-1}\in N\subset\widetilde A$, so
$g\in\widetilde A$. This proves both equalities in (1).

## 5. The previously neutral residual is a factor word

The preceding audit proved that the universal based-sphere coinvariant of
$\widetilde H$ is $Q=F(X,Y)*C_2(t)$, with exact map $\psi:P\to Q$.
Let $\Gamma=\gamma(N\cap\widetilde H)$.

By (1), $N$ normalizes $\widetilde H$, so $\Gamma$ is normal in
$P^{\rm even}$. Every element of $\widetilde H$ acts trivially on $Q$.
Since $Q$ is centerless, $\Gamma\subset\ker\psi$.
The 24 initial generators above lie in $\Gamma$. The four remaining
generators map under $\psi$ to the Schreier basis

$$X^2,\quad XY,\quad YX^{-1},\quad tX^{-1}$$

of $Q^{\rm even}$. The positive generation theorem thus says
$P^{\rm even}/\Gamma$ is generated by these four lifts. The free group
on four letters maps onto that quotient, and composition with its map to
$Q^{\rm even}$ is an isomorphism taking the four letters to a free basis.
The first map must therefore already be an isomorphism. It follows that

$$\boxed{\Gamma=\ker\psi.} \tag{4}$$

For a braid in $N$, membership in the actual lifted factor subgroup is
therefore equivalent to $\psi(\gamma)=1$; a missing central power is
harmless because $z\in\widetilde H$.
In particular the recorded length-100 neutral residual lies in
$\widetilde H$. This is now a genuine iff theorem, not an inference
from quotient-zero alone. The essential new step was normality plus the
positive generation theorem.

### 5.1 The stabilizer quotient is an explicit split extension

Equation (4), together with $M/H\cong SL(2,\mathbb Z)$, gives

$$1\longrightarrow F_4\longrightarrow\widetilde A/\widetilde H
  \longrightarrow SL(2,\mathbb Z)\longrightarrow1.$$

This extension splits using the images of $p,q_0$. They satisfy the
braid relation already in $B_6$. Moreover the disjoint triples in the
five-chain give the exact raw identity

$$(pq_0)^6=c\,j c j^{-1}\in\widetilde H.$$

Indeed one can commute the generators of $\{1,2\}$ past those of
$\{4,5\}$, obtaining the product of the two three-strand full-twist
squares. Thus the presentation
$SL(2,\mathbb Z)=\langle p,q_0\mid pq_0p=q_0pq_0,(pq_0)^6=1\rangle$
defines a section; its composition with the displayed projection is
the identity. Therefore

$$\boxed{\widetilde A/\widetilde H\cong F_4\rtimes SL(2,\mathbb Z).}$$

In the basis $f_1=X^2,f_2=XY,f_3=YX^{-1},f_4=tX^{-1}$, the action is

$$\begin{array}{c|cccc}
 &f_1&f_2&f_3&f_4\\\hline
p&f_2f_3&f_2&f_1f_2^{-1}&f_4f_1f_2^{-1}\\
q_0&f_1&f_4f_3^{-1}&f_1^{-1}f_4^{-1}f_2^{-1}&f_4.
\end{array}$$

These are automorphisms of a genuine free rank-four group, not just
homology matrices. Both the raw section relation and the two
$SL(2,\mathbb Z)$ relations in this action are independently checked.
No additional geometric identification of this semidirect product is
assumed. Understanding that interpretation is a natural next research
step; it is not needed for the classification below.

## 6. Section-preserving upgrade of the full-S classification

Let $S=\langle H,d\rangle\le G$ be the previously proved closed subgroup.
For braids $u,v$ with $q(u),q(v)\in S$, the following are equivalent:

1. $FF^{q(u)}$ and $FF^{q(v)}$ are generalized-Hurwitz equivalent in $G$;
2. $FF^u$ and $FF^v$ are generalized-Hurwitz equivalent in $B_6$;
3. their specified two-boundary factorizations are generalized-Hurwitz
   equivalent even allowing arbitrary global conjugators in $\Gamma_2^2$;
4. their specified genus-two fibrations with the two labelled sections of
   square $-2$ are isomorphic, preserving those sections;
5. the closed fingerprints of $q(u),q(v)$ in the
   [full-S theorem](MATSUMOTO_FULL_CLOSED_CLASSIFICATION.md) agree.

For sufficiency, the closed theorem gives
$q(v)\in Mq(u)^{\pm1}M$. Equation (1) and normality of $N$ lift this to
$v\in\widetilde A u^{\pm1}\widetilde A$.
Left/right stabilizer moves and block exchange give the required
generalized-Hurwitz equivalence in $B_6$. All lifts fix both boundary
circles individually, so the sections remain labelled.
Conversely any equivalence in the full boundary group caps to the closed
equivalence, whose necessity was already proved. The sectioned
monodromy/isomorphism correspondence is the external input of
[Baykur--Hayano](https://arxiv.org/abs/1504.03051); pure sections require
no nontrivial individual framing-conjugation move.

Thus capping induces a bijection on the displayed two-block classes,
including arbitrary **braid** changes of their lifts. No claim that
capping is injective as a group homomorphism is involved.

More simply, any two braid lifts of one fixed closed conjugator give
pure-Hurwitz-equivalent conjugated $F$ blocks, since their difference is
in $N$. This lift independence also applies blockwise to arbitrary finite
ordered products of such blocks; it is not a new closed classification
of arbitrary many-block products.

## 7. Scope, verification and what remains

Run

```bash
make matsumoto-capping-stabilizer
```

The checker uses only the standard library and the independent tuple
Artin kernel, not the producer, its free-group classes, or flipper.
Besides the nine full free-group replay logs, it checks the old raw
2/2/4-move stabilizers and exact stabilizer expressions for $[j,c]$,
$d[j,c]d^{-1}$, its inverse, $k_0$, and $z$. The expression for $u$ has
2,668 letters in the seven certified stabilizers and central charge zero.
It is **not** an expanded elementary Hurwitz replay log. The central
control has empty point loop but central charge one.

The source kernel sequence, the all-kernel deduction, the normalizer
argument and the sectioned correspondence remain ordinary mathematical
proofs. Tests and exact certificates do not formally prove these geometric
inputs.

Final verification, 2026-10-20 at 13:36 UTC:

- all 502 Python tests passed in 235.93 seconds, including 39 new tests;
- all explicit non-search artifact/certificate targets passed, followed
  by a fresh capping-kernel and full-S artifact replay;
- the complete Lean build passed (3,017 jobs), without formalizing this
  kernel/geometric theorem;
- direct external-library SB7 endpoint checks passed for $u$ and $k_0$;
  the latter required the recorded central correction $-1$, which was
  checked separately by exponent sum;
- the affected reports' local links passed, and the focused publication
  manifest and ZIP hash were unchanged.

The source-word, exact-kernel, normalizer and sectioned deductions are
still ordinary mathematics requiring specialist review. No full expanded
Hurwitz path for the new controls or shortest-path assertion is made.

We have not identified the full stabilizer outside the braid image in
$\Gamma_2^2$, classified arbitrary factorwise lifts or arbitrary sections,
proved a new smooth-total-space theorem, or audited novelty. The boundary
Birman--Hilden source explicitly distinguishes the symmetric subgroup
from the full boundary mapping class group. The publication snapshot is
unchanged pending separate review and packaging.
