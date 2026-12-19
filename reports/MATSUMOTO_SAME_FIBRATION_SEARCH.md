# Same-total test for the first Matsumoto Torelli gluing classes

## Current conclusion

The separating twist

\[
d=(t_4t_3)^6
\]

gives a rigorously nontrivial relative gluing class, but it fails the
same-fibration gate even after a change of fiber marking:

\[
\boxed{FF^d\not\sim_{H,\mathrm{conj}}FF}.
\]

Here the relation on the right allows arbitrary Hurwitz moves and arbitrary
simultaneous global conjugation in the closed genus-two mapping class group.
In particular, the two words describe nonisomorphic genus-two Lefschetz
fibrations.  The earlier pure-Hurwitz obstruction is a strictly weaker
corollary.

In fact the proof classifies the entire closed Torelli slice relative to the
untwisted orbit. For every \(\phi\in\mathcal I_2\),

\[
\boxed{
FF^\phi\sim_{H,\mathrm{conj}}FF
\iff \phi\in H\cap\mathcal I_2,
\qquad H=\langle B_0,B_1,B_2,c\rangle.
}
\]

This is not a pairwise classification of the twisted fibrations outside the
untwisted orbit.

This is an exact obstruction, not a failed bounded search. It rules out
\(d\) as the desired positive-beam candidate under the full standard
factorization-equivalence criterion.

The ordinary fundamental group does not distinguish the two self-sums:
both have the same \(\mathbb Z^2\) quotient arising from the Matsumoto
vanishing cycles. This weaker coincidence does not override the
factorization obstruction.

For the point-push candidate \(k=[r,t_1]\), pointed pure-Hurwitz equivalence
remains unresolved. Its relevance to the ambient-neck target is not
unresolved: after forgetting the section point it is isotopic to the identity
gluing, so it changes section-splicing data rather than the native unsectioned
neck.

## 1. Why the doubled factorizations are not pure-Hurwitz equivalent

After forgetting the marked point, put

\[
J=B_0B_1B_2c.
\]

Every one of the sixteen factors of \(FF\) commutes with \(J\). The property

\[
\text{every factor belongs to }C_{\Gamma_2}(J)
\]

is preserved by forward and inverse Hurwitz moves.

For \(FF^d\), the first eight factors still commute with \(J\), while the
second eight have pattern

\[
(\mathrm{true},\mathrm{false},\mathrm{false},\mathrm{false})^2.
\]

Thus the complete patterns are

\[
\begin{aligned}
FF &: (\mathrm{true})^{16},\\
FF^d &: (\mathrm{true})^8
(\mathrm{true},\mathrm{false},\mathrm{false},\mathrm{false})^2.
\end{aligned}
\]

They cannot be in the same closed pure-Hurwitz orbit. A pointed
pure-Hurwitz equivalence would descend to such a closed equivalence, proving
the displayed non-equivalence.

This argument allows moves across the original \(F\mid F^d\) boundary. It
is therefore a global obstruction, not merely a sidewise or
neck-preserving obstruction.

## 2. Exact fundamental-group screen

The independent free-cover model gives a basis \(x_1,x_2,x_3,x_4\) for the
punctured reference fiber and the following source-locked vanishing-curve
words:

\[
\begin{aligned}
B_0 &: x_1,\\
B_1 &: x_1x_2^{-1}x_1x_4^{-1}x_3x_2^{-1}x_1,\\
B_2 &: x_1x_2^{-1}x_3x_2^{-1}x_1x_4^{-1},\\
c &: x_1x_2^{-1}x_3x_1^{-1}x_2x_3^{-1}.
\end{aligned}                                             \tag{1}
\]

The words are obtained algebraically from the six order-two branch
meridians and are checked to be fixed by their corresponding Dehn-twist
automorphisms. No figure-to-curve inference is used.

Quotienting by their normal closure has the following elementary Tietze
reduction:

\[
x_1=1,\qquad [x_2,x_3]=1,\qquad x_4=x_3x_2^{-2}.
\]

Hence

\[
\pi_1(\Sigma_2)/\langle\!\langle B_0,B_1,B_2,c\rangle\!\rangle
\cong\mathbb Z^2,                                         \tag{2}
\]

with quotient map

\[
x_1\mapsto(0,0),\quad
x_2\mapsto(1,0),\quad
x_3\mapsto(0,1),\quad
x_4\mapsto(-2,1).
\]

The exact \(F_4\)-automorphisms induced by both \(d\) and \(k\) preserve the
normal closure in (1) and induce the identity on (2). Consequently, under
the standard sectioned Lefschetz-fibration fundamental-group
presentation,

\[
\pi_1(X_{FF})\cong
\pi_1(X_{FF^d})\cong
\pi_1(X_{FF^k})\cong\mathbb Z^2.                           \tag{3}
\]

Equation (3) is only a necessary screen for sameness of total spaces. It is
not a diffeomorphism or fibration-isomorphism theorem.

## 3. What has and has not been excluded

For \(d\), the following statements are now separated:

| statement | status |
|---|---|
| \(d\in\mathcal I_{2,1}\) | proved |
| \(d\notin\mathcal A_F\) | proved |
| the relative gluing double coset of \(d\) is nontrivial | proved |
| \(FF^d\not\sim_HFF\) by pure Hurwitz moves | proved |
| the ordinary fundamental groups agree | proved |
| equivalence after an arbitrary simultaneous global conjugation | excluded |
| diffeomorphism of the underlying four-manifolds | unresolved |
| two necks in one fixed fibration | not obtained |
| ambient inequivalence of necks | not applicable yet |

The required intrinsic version is now proved.  One has

\[
C_{\Gamma_2}\!\left(\langle B_0,B_1,B_2,c\rangle\right)
=\langle D,J\rangle\cong C_2\times C_2,
\]

and, for every \(\phi\in\mathcal I_2\setminus H\), the combined subgroup has

\[
C_{\Gamma_2}\!\left(\langle H,\phi H\phi^{-1}\rangle\right)
=\langle D\rangle\cong C_2.
\]

Hurwitz moves preserve the subgroup generated by all factors, while global
conjugation conjugates it.  The two centralizer orders are therefore an
intrinsic obstruction to generalized Hurwitz equivalence.  See
[`MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md`](MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md).

## 4. Point-push candidate

The point push

\[
k=[1234554321,t_1]
\]

dies after forgetting the marked point. Therefore

\[
FF^k=FF
\quad\text{after applying }\Gamma_{2,1}\to\Gamma_2,
\]

and the closed centralizer invariant is silent.

The exact surface-group checker identifies its pushing loop as

\[
\gamma_k=x_2x_1^{-1}.
\]

By comparison, the four certified Birman-kernel elements
([J,B_0],[J,B_1],[J,B_2],[J,c]) push exactly the inverse Matsumoto
vanishing loops. The loop \(\gamma_k\) maps to \((1,0)\) in the
vanishing-cycle quotient \(\mathbb Z^2\), while those four loops map to zero.
A complete degree-two Magnus outer quotient modulo (3) further proves

\[
k\notin M=\langle B_0,B_1,B_2,c\rangle.
\]

Thus Auroux's factor-subgroup lemma does not by itself give
(F^k\sim_HF). The calculation deliberately stops short of
(k\notin\mathcal A_F): the full Hurwitz stabilizer is larger than (M),
and the same finite quotient does not obstruct (k) from normalizing (M).

The pointed cocycle calculation and the fundamental-group quotient neither
separate \(FF^k\) from \(FF\) nor construct a pointed equivalence. No
conclusion is inferred from the absence of a short certificate.

There is, however, a decisive unpointed statement. A Birman-kernel element
is represented by a diffeomorphism fixing (p) which is isotopic to the
identity after (p) is forgotten. If two fiber-neighborhood boundaries are
glued using maps that differ by such an isotopy, isotopy extension across a
collar gives a fiber-preserving diffeomorphism of the glued manifolds carrying
the seam to the seam. Hence

\[
\boxed{
\text{every point-push gluing gives the same unsectioned native neck.}
}                                                            \tag{4}
\]

What may change is the trace of (p) through the collar, hence the joined
section. This is precisely the phenomenon in Lee--Serván's point-push
factorizations of different sections of one untwisted self-sum. Equation (4)
rules out (k), and in fact the entire Birman kernel, as a source of
ambiently inequivalent unsectioned necks.

## 5. Decision for the next phase

The separating-twist branch is a rigorous negative beam: it produces a
nontrivial relative Torelli class, but the resulting fibration is provably
not isomorphic to the untwisted self-sum.

The final structural test of (k) proves (k\notin M) but does not decide
(k\in\mathcal A_F). More importantly, the collar-isotopy lemma shows that
no answer to that pointed stabilizer question can turn (k) into a distinct
unsectioned native neck.

The separating-twist branch changes the unmarked gluing and fails the full
Hurwitz-plus-global-conjugation gate; the point-push branch reaches the same
unmarked total but does not change the neck. No tested natural Torelli
generator reaches the positive beam. The disciplined verdict is therefore
**structural Torelli reduction only**, not ambient nonuniqueness and not a
full rigidity theorem.
