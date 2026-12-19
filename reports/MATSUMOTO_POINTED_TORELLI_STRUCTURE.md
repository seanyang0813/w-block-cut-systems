# The pointed Torelli layer in the Matsumoto self-sum problem

**Full one-point resolution (2026-10-20):** the
[peripheral/pointed theorem](MATSUMOTO_ELLIPTIC_QUOTIENT_AND_POINTED_STABILIZER.md)
now proves the capped braid model surjective onto the entire one-pointed
group. Its full pure-Hurwitz stabilizer is the preimage of the closed
stabilizer, so it contains the whole surface point-pushing kernel.
The four pushing loops have an explicit two-sided free-basis inverse;
the older determinant-only limitation below is superseded by that proof.
The stabilizer/factor-group quotient is Z^2 semidirect SL(2,Z).
The earlier residual-gluing reduction is still valid, but point pushes
are no longer an unresolved source of one-section gluing classes.

**Update 2026-10-20:** the [positive capping-kernel theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md)
now proves that the earlier candidate $k=[1234554321,t_1]$ lies in the
raw pure-Hurwitz stabilizer and hence in the pointed stabilizer. It remains
outside the smaller factor subgroup. The previous open-status discussion
below is historical at this specific point; the reduction and the
closed nonmembership theorem for $d$ are not changed.

## Status and notation

This report fixes the group-theoretic target before any further certificate
search. In this repository

\[
G=\Gamma_{2,1}=\operatorname{Mod}(\Sigma _2,p)
\]

means a closed genus-two surface with **one marked point**, not a surface with
one boundary component. Put

\[
T=\mathcal I_{2,1}=\ker\bigl(G\longrightarrow
\operatorname{Sp}(4,\mathbb Z)\bigr),\qquad
H=\mathcal A_F\cap T,
\]

where

\[
F=(B_0B_1B_2c)^2,\qquad
\mathcal A_F=\{\phi\in G:F^\phi\sim_HF\}.
\]

The structural conclusion is

\[
\boxed{T\cong \pi_1(\Sigma _2,p)\rtimes\mathcal I_2}
\]

after choosing a hyperelliptic involution fixing \(p\). The residual
same-\(b_1\) gluing problem is not simply a quotient by the closed Torelli
group. It is

\[
\boxed{
  \bigl(H\backslash T/H\bigr)/P,
  \qquad
  P=\rho(\mathcal A_F)=\operatorname{Stab}_{\operatorname{Sp}(4,\mathbb Z)}(L),
}
\]

with \(P\) acting by conjugation through lifts in \(\mathcal A_F\). Side
exchange adds inversion when the two Matsumoto summands are unlabeled.

This is an exact reduction. The subsequent centralizer calculation now proves
that \(H\) is proper by exhibiting \(d=(43)^6\notin\mathcal A_F\), but it
does not calculate all of \(H\) or prove two ambiently inequivalent necks.

## 1. Relation between \(\mathcal I_{2,1}\) and \(\mathcal I_2\)

The Birman exact sequence for forgetting the marked point restricts to

\[
1\longrightarrow \pi_1(\Sigma _2,p)
 \xrightarrow{\operatorname{Push}}\mathcal I_{2,1}
 \xrightarrow{\operatorname{Forget}}\mathcal I_2
 \longrightarrow1.                                      \tag{1}
\]

Indeed, a point push becomes the identity after forgetting \(p\), hence acts
trivially on absolute homology. Conversely, a lift to \(G\) of any element
of \(\mathcal I_2\) still acts trivially on \(H_1(\Sigma _2;\mathbb Z)\).

For genus two, (1) splits. Choose a representative of the hyperelliptic
involution whose fixed set contains \(p\). Brendle--Margalit's
single-fixed-point theorem says that forgetting \(p\) maps the corresponding
pointed hyperelliptic Torelli group isomorphically to the closed
hyperelliptic Torelli group. In genus two the latter is all of
\(\mathcal I_2\). The inverse is therefore a homomorphic section of (1),
giving

\[
\mathcal I_{2,1}\cong
\operatorname{Push}\pi_1(\Sigma _2,p)\rtimes\mathcal I_2.       \tag{2}
\]

The chosen symmetric copy of \(\mathcal I_2\) is a splitting subgroup; it is
not the whole pointed Torelli group. Changing the fixed point or splitting
changes the coordinates in (2), not the extension (1).

Mess's theorem describes the other factor: \(\mathcal I_2\) is a free group
of countably infinite rank. There exists a free basis of separating twists
containing one suitably chosen twist for each integral symplectic splitting of
\(H_1(\Sigma _2;\mathbb Z)\) into two orthogonal unimodular rank-two
summands. An arbitrary choice of one curve for every splitting need not be a
basis. Thus a search over a few separating twists cannot silently stand in
for the full Torelli group.

## 2. Concrete generating families for the pointed kernel

There are two distinct families.

1. Choose a standard surface-group system
   \(a_1,b_1,a_2,b_2\) with
   \([a_1,b_1][a_2,b_2]=1\). The four elements
   \(\operatorname{Push}(a_1),\operatorname{Push}(b_1),
   \operatorname{Push}(a_2),\operatorname{Push}(b_2)\) generate the
   Birman kernel. For a simple pushing loop, the point push is represented
   by the bounding-pair map formed by the two boundary curves of a thin
   neighborhood of the loop together with \(p\).

2. Lift a Mess free basis of separating twists through the symmetric
   section in (2). Together with the four point pushes, these generate
   \(\mathcal I_{2,1}\).

Equivalently, the full mapping-class conjugacy orbit of a simple
nonseparating point push generates the Birman kernel, because mapping classes
carry its pushing loop through the nonseparating simple curves. This is a
normal-generation statement under the full mapping class group, not a claim
that one push normally generates the surface group internally.

## 3. Generators visible in the repository's exact curve model

The five-chain letters \(1,\ldots,5\) are checked independently in both
flipper's exact \(S_{2,1}\) model and an exact
\(\operatorname{Out}(F_4)\) model derived from the double branched cover.
Positive letters are right Dehn twists and conjugation is
\(\phi g\phi^{-1}\).

### Separating twists

The two-chain relation gives the explicit Torelli elements

\[
c=(21)^6,\qquad d=(43)^6.                                  \tag{3}
\]

Both are nontrivial in the pointed model and act trivially on absolute
homology. Downstairs, their separating curves are encoded by the unordered
\(3+3\) partitions represented respectively by

\[
\{0,1,2\}\mid\{3,4,5\},\qquad
\{2,3,4\}\mid\{0,1,5\}.
\]

### An explicit point push

Put

\[
r=1234554321,\qquad k=[r,1]=r\,1\,r^{-1}1^{-1}.              \tag{4}
\]

The exact pointed models agree that \(r^2=1\), that \(k\ne1\) pointedly, and
that \(k\) becomes the identity after forgetting \(p\). In the flipper
model, \(r(c_1)\) and \(c_1\) are distinct disjoint curves that become
isotopic after forgetting the point, and

\[
k=T_{r(c_1)}T_{c_1}^{-1}.
\]

Thus \(k\) is an explicit point-pushing bounding-pair map. The independent
outer-automorphism calculation identifies the homology class of its pushing
loop, in the cover basis, as

\[
(-1,1,0,0).
\]

Conjugating \(k\) by

\[
1,\quad 2^{-1},\quad3^{-1}2^{-1},\quad4^{-1}3^{-1}2^{-1}
\]

gives pushing-loop homology vectors

\[
(-1,1,0,0),\quad(-1,0,1,0),\quad(-1,0,0,1),\quad(-2,1,-1,1),
\]

whose determinant is \(+1\). They therefore see all of
\(H_1(\Sigma _2;\mathbb Z)\). This unimodular check is not, by itself, a
proof that these four particular loops form a surface-group generating
system.

## 4. Which explicit elements are known or plausible members of \(\mathcal A_F\)?

The current boundary between proof and candidate is sharp.

* **Proved:** \(c\in H\). It is a factor of the central factorization
  \(F=t_\delta\), so the standard factor-conjugation Hurwitz lemma gives
  \(F^c\sim_HF\). Every \(\mathcal A_F\)-conjugate of \(c\) is likewise in
  \(H\). More generally, the kernel of the homology action on the subgroup
  generated by the known stabilizers
  \(B_0,B_1,B_2,c,t_3,t_1t_5,t_2t_4\) is contained in \(H\).

* **Proved nonmember:** \(d=(43)^6\). The exact permutation
  image of \(\mathcal A_F\) is the order-\(48\) normalizer of
  \(\{\{0,5\},\{1,4\},\{2,3\}\}\). Its action on separating \(3+3\)
  partitions has a four-element transversal orbit containing \(c\) and a
  six-element nontransversal orbit containing \(d\). That orbit observation
  alone only proves that no element of \(\mathcal A_F\) conjugates \(c\) to
  \(d\). The stronger nonmembership theorem uses the factorwise centralizer
  of \(J=B_0B_1B_2c\): every source factor commutes with \(J\) after
  forgetting \(p\), while six factors of \(F^d\) do not. Since this property
  is closed under Hurwitz moves, \(F^d\not\sim_HF\) and
  \(d\notin\mathcal A_F\).

* **Structured pointed candidate, partially resolved:** the point push
  \(k=[r,1]\) has exact pushing loop \(x_2x_1^{-1}\). A complete
  degree-two Magnus outer quotient modulo (3) proves
  \(k\notin M=\langle B_0,B_1,B_2,c\rangle\), but does not decide
  \(k\in\mathcal A_F\). Geometrically, every Birman-kernel gluing is
  isotopic to the untwisted gluing after forgetting (p); this direction
  records section-splicing data and cannot produce a different unsectioned
  native neck.

Failure of a bounded Hurwitz search for \(k\) is not a non-membership proof.
The conclusion for \(d\) rests on the exact centralizer obstruction, not on
the earlier bounded search.

## 5. The Torelli quotient that remains after left/right stabilization

Let

\[
P=\rho(\mathcal A_F)
 =\operatorname{Stab}_{\operatorname{Sp}(4,\mathbb Z)}(L),
\qquad H=\mathcal A_F\cap T.
\]

The existing integral calculation proves that a Matsumoto self-sum with the
same free first-homology rank as the untwisted self-sum has a gluing
representative in \(T\). For \(t,u\in T\), their \(\mathcal A_F\)-double
cosets agree exactly when one can pass between them using

\[
t\longmapsto h_L\,(a t a^{-1})\,h_R,\qquad
h_L,h_R\in H,\ a\in\mathcal A_F.                            \tag{5}
\]

Consequently the residual relative-gluing parameter set is

\[
\boxed{(H\backslash T/H)/P}.                               \tag{6}
\]

The action of \(P\) in (6) is well defined: choose any
\(a\in\mathcal A_F\) lifting \(p\in P\) and conjugate \(t\) by \(a\);
different lifts differ by \(H\), which is already quotiented on both sides.
Conversely, if \(u=a_Lta_R\in T\) with
\(a_L,a_R\in\mathcal A_F\), then
\(\rho(a_R)=\rho(a_L)^{-1}\), and the expression reduces to (5).

This correction matters. The remaining object is not merely
\(H\backslash T/H\), because certified non-Torelli stabilizers still
conjugate Torelli representatives. Nor is it merely a quotient involving
\(\mathcal I_2\), because the point-pushing subgroup survives in the
section-preserving group.

For the stronger same-total problem one must further restrict (6) to classes
represented by \(t\) satisfying

\[
FF^t\sim_HFF
\]

in the pointed mapping-class group. Only after that global equivalence is
proved is there a second neck in one fixed fibration to compare. Ambient
inequivalence is a still separate geometric step.

## Sources used for the structure

* G. Mess, [*The Torelli groups for genus 2 and 3
  surfaces*](https://nsalter.science.nd.edu/teaching/torelli/mess.pdf): the
  countably generated free separating-twist description of
  \(\mathcal I_2\).
* T. Brendle and D. Margalit,
  [*Point pushing, homology, and the hyperelliptic
  involution*](https://arxiv.org/abs/1110.1397): the single-fixed-point
  hyperelliptic Torelli forgetful isomorphism used to split (1).
* B. Farb and D. Margalit, *A Primer on Mapping Class Groups*, Section 4.2:
  the ordinary Birman exact sequence and the formula expressing a simple
  point push as a bounding-pair map.
* A. Hatcher and D. Margalit,
  [*Generating the Torelli
  group*](https://ems.press/content/serial-article-files/44234?nt=1):
  the genus-two generating theorem and the important caveat that arbitrary
  representatives of Mess's symplectic splittings need not form a basis.
* D. Margalit and R. Winarski,
  [*The Birman--Hilden theory*](https://arxiv.org/abs/1703.03448): the
  branched-cover setting relating the six-strand and genus-two models.

The exact words, pointed equalities, pushing-loop homology, stabilizer
certificates, and separating-partition orbits are independently recorded in
search/matsumoto_gluing_audit.json. The literature supplies the structure;
the repository calculations identify where its two factors occur in the
source-locked Matsumoto model.
