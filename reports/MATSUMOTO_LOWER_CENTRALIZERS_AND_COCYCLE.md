# Complete lower centralizers and the remaining cyclic lift-defect problem

Date: 2026-10-20. Ordinary `exact_external` reduction from the verified
source presentation and actual image kernels. The application of the
final criterion to the four cases is now settled by the independently
replayed [parity obstruction](MATSUMOTO_CYCLIC_PARITY_OBSTRUCTION.md).
This report is about the fixed cubic representation and the
known ambient conjugator, not all ambient mapping classes.

## 1. Centralizers in the faithful source linear group

Write a=B_0, b=B_2, j=B_0 B_1 B_2 c, and z=j^2. At class two,
c=1 and B_1=a^-1 j b^-1. The [complete source presentation](MATSUMOTO_INTEGRAL_SOURCE_PRESENTATION.md)
has u=[j,a], v=[j,b] and exact source-to-linear kernel <z>.
In the faithful active three-dimensional linear action the matrices are
block (M,r)=((M,0),(r,1)), with

$$
A=\begin{pmatrix}1&-2\\0&1\end{pmatrix},\quad
B=\begin{pmatrix}1&0\\2&1\end{pmatrix},\quad
j=(-I,(-2,-2)).
$$

The translation kernel is exactly 4Z^2. The quotient is F(a,b) times
C2. Its nonseparating source generators have the following data:

| h | Free word and j parity | M_h | r_h | Translation row of [j,h] |
|---|---|---|---|---|
| a | a,0 | ((1,-2),(0,1)) | (0,0) | (0,-4) |
| B_1 | a^-1 b^-1,1 | ((3,-2),(2,-1)) | (2,-2) | (4,-4) |
| b | b,0 | ((1,0),(2,1)) | (0,0) | (4,0) |

**Lemma.** For each of these three h, its centralizer in the actual
linear group L is <h,[j,h]>, freely abelian of rank two.

**Proof.** A nontrivial element of a free group has cyclic centralizer
(use its translation axis in the free Cayley tree). The three displayed
free words are not proper powers. After multiplying a centralizer element
by a suitable power of h, its image in F(a,b) times C2 therefore has free
word empty. Its top block is epsilon*I, epsilon=+1 or -1.

For epsilon=+1 its row lies in 4Z^2. For epsilon=-1 both row coordinates
are 2 modulo 4, by the source normal form u^m v^n j. Commuting with h
requires

$$r(M_h-I)=(\epsilon-1)r_h.$$

For a or b the negative sign forces one row coordinate to vanish, which
contradicts 2 modulo 4. For B_1 it forces r_1+r_2=-2, whereas those two
coordinates sum to 0 modulo 4. Thus epsilon=-1 is impossible. With the
positive sign the fixed row lattices are exactly the multiples of the
primitive rows in the last table column. This proves the assertion.

The corresponding SOURCE lifts commute already at full framed class
two, not just linearly. For a,b these are the defining a-u and b-v
relations. For B_1 the complete collector gives [j,B_1]=z^4 u v;
the given source conjugation relations make B_1 commute with uv.
No such commutation at cubic or full geometric level is assumed.

## 2. The complete centralizers in the mixed class-two images

Let G be either mixed framed class-two image and M its whole actual
rank-four kernel over L. For an unprimed nonseparating h, the previous
lemma and the commuting source lifts give

$$\boxed{C_G(h)=M^h\rtimes\langle h,[j,h]\rangle,\qquad
M^h=\ker_{\mathbb Z}(I-\operatorname{Ad}_h|_M).}$$

Indeed project a centralizer element to L, remove its unique powers of
the two displayed source lifts, and the remainder belongs to M and must
be fixed by h. Conversely all the displayed elements commute with h.
The lift subgroup maps injectively to L, so its intersection with M is
trivial. This is a complete all-word centralizer statement inside G,
not a statement about a centralizer in the full mapping class group.

The same argument applies to the primed factor and its primed source
copy. The active linear matrix of P is translation (0,-2), while R has
identity linear action. Directly P conjugates A to A, B to V^-1 B and
j to U j, and preserves U,V. Hence P and PR normalize L, in both
directions; the primed source still maps onto L. Its two commuting
centralizer lifts are the corresponding conjugates of h,[j,h].

Finally the known actual g induces an isomorphism of the complete mixed
class-two images. It transports this ENTIRE centralizer to the target
centralizer of g h g^-1. One must transport [j,h] along with the factor;
substituting the fixed target j can miss the primitive generator. The
target kernel part can be computed directly as the integer kernel of
I-Ad_(g h g^-1) on its rank-four M.

## 3. Complete reduction at cubic level

Let the cubic target image be an extension of G by its actual
T=Z^44 kernel. Choose an already verified lower transporter k_0 of a
target factor x, and put x_0=k_0 x k_0^-1, y=g(source factor)g^-1.
They have the same class-two image, so e=y x_0^-1 lies in T. Let
A=Ad_(x_0)|_T and Delta=(I-A)T.

Every lift of the old kernel M acts trivially on T. Indeed its based
linear action is I and inverse-arc homology is m*s, where s is the
primitive peripheral vector. Actual cubic perturbations C fix the first
boundary and therefore C*s=0. The full conjugation formula is consequently
C'=C, arc'=arc-C*(m*s)=arc. This uses actual prolongable states, not
arbitrary abstract boundary-compatible truncated maps.

Take an integer basis m_l of M^(x_0), choose actual lifts, and define
d_l=[m_l,x_0] in T. Put

$$Q=T/(\Delta+\langle d_l\rangle_{\mathbb Z}).$$

Let tau be the primitive second source centralizer generator transported
through g as in Section 2, with a chosen actual cubic lift. Its action B
and defect d=[tau,x_0] descend to Q. The defect formula

$$\delta(st)=\delta(s)+\operatorname{Ad}_s\delta(t)$$

shows that the old fixed-kernel defects form a homomorphism modulo
Delta and that their image is invariant under tau. The other quotient
centralizer generator can be lifted by y itself: its action is A, hence
identity on Q, and its defect is (I-A)e, zero in Q.

It follows that the COMPLETE internal-conjugacy condition is

$$\boxed{y\text{ is internally conjugate to }x
\iff \bar e=\Phi(q)\text{ in }Q\text{ for some }q\in\mathbb Z,}$$

where Phi(0)=0 and Phi(q+1)-Phi(q)=B^q*d, for all integer q. Necessity
uses the full centralizer of Section 2, not a selected word ball.
For sufficiency, a solution supplies powers of the old fixed-kernel
lifts for the d_l part and a top-kernel correction for Delta; multiplying
these by tau^q k_0 constructs the actual internal transporter.

If (B-I)^N*d=0 in Q, this becomes the exact binomial formula

$$\Phi(q)=\sum_{k=0}^{N-1}\binom{q}{k+1}(B-I)^k d,$$

including negative q. The generalized binomial coefficients are integral.
Thus the remaining question is cyclic polynomial/congruence arithmetic
in an explicit finitely generated abelian group, not unbounded word
search or an automatic move to a higher surface-group degree.

If both e_bar and d_bar are torsion, there is a further exact finite
reduction. The affine map v -> B*v+d permutes the finite torsion subgroup
of Q. Its orbit from zero therefore closes, and a full return-to-zero
cycle covers every integer q, including negative q. Such a closed cycle
is an all-power certificate, not a bounded-depth nonexistence claim.

## 4. Current verification boundary

**Update:** all four cases have a complete mod-two obstruction, with
independent full based-and-arc replay. The character proof in
[the follow-up](MATSUMOTO_CYCLIC_PARITY_OBSTRUCTION.md) avoids needing a
certified HNF, polynomial-root calculation or full torsion-orbit table.
The discovery history below describes the gate before that follow-up;
it is not the current unresolved status of these four cases.

The lower source presentation, exact mixed kernels, whole-image
conjugator and positive cubic transporters are independently replayed
elsewhere. The new centralizer and cocycle reductions are ordinary proofs.
The exploratory IA script computes free-part polynomial constraints;
its gcd/root output is NOT yet an independently replayed negative
certificate. Its integer centralizer-kernel basis and all polynomial
identities must be certified before promoting a four-case conclusion.

Current discovery output has identically zero free-part polynomial
constraints in all four cases. This suggests e_bar,d_bar are torsion;
the next gate is independent rational-containment witnesses, an exact
integer relation-lattice basis, and a complete finite affine cycle.
No such cycle has yet been independently certified here.

Even a completed negative conclusion would concern this specified
ambient g. It would not exclude every other ambient conjugator, prove
original Hurwitz inequivalence, or classify sectioned fibrations. No
novelty assertion, full Lean formalization or publication change is made.
