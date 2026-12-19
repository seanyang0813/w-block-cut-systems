# The first exact Torelli obstruction for the Matsumoto factorization

**Full one-point resolution (2026-10-20):** the
[new theorem](MATSUMOTO_ELLIPTIC_QUOTIENT_AND_POINTED_STABILIZER.md)
computes the full pointed stabilizer as the preimage of the closed one;
it contains every surface point push. Thus the rank-two lower bound
below remains correct but is not an upper bound for the full stabilizer.
The old proposal to prove such an upper bound is superseded, not an open
target. Only the smaller factor subgroup intersects the Birman kernel
in the kernel of the elliptic-quotient map to Z^2. The obstruction for d
and the old factor-subgroup nonmembership calculations remain unchanged.

**Update 2026-10-20:** the [capping-kernel stabilizer theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md)
settles the older open question below positively: $k=[1234554321,t_1]$
is a pure-Hurwitz stabilizer, while still outside the monodromy factor
subgroup. The nonmembership result for $d$ is unaffected.

## Result

Let

\[
F=(B_0B_1B_2c)^2
\]

be the source-locked pointed Matsumoto factorization, let

\[
\mathcal A_F=\{\phi\in\Gamma_{2,1}:F^\phi\sim_HF\},
\qquad
H=\mathcal A_F\cap\mathcal I_{2,1},
\]

and put

\[
d=(t_4t_3)^6.
\]

Then

\[
\boxed{d\in\mathcal I_{2,1}\setminus\mathcal A_F.}
\]

Consequently \(H\ne\mathcal I_{2,1}\), and the class of \(d\) is a
nonidentity class in the Matsumoto relative-gluing double quotient.

There is also a positive calculation inside \(H\). Four explicit
commutators induced by the Matsumoto half monodromy are nontrivial
point-pushing elements of \(H\), and their pushing-loop homology contains
the full rank-two anti-invariant lattice for that involution.

This does not determine all of \(H\) or decide whether the point-push
candidate \(k=[r,t_1]\) lies in \(\mathcal A_F\). It does, however, locate
the certified pushes exactly and prove that \(k\) is not contained in the
smaller monodromy subgroup \(M=\langle B_0,B_1,B_2,c\rangle\).

## 1. Source words and the closed involution

Use the repository conventions and the textual Korkmaz words

\[
\begin{aligned}
B_0&=(1234)5(1234)^{-1},\\
B_1&=(1123)4(1123)^{-1},\\
B_2&=(2112)3(2112)^{-1},\\
c&=(21)^6.
\end{aligned}
\]

After forgetting the marked section point, define

\[
J=B_0B_1B_2c\in\Gamma_2.
\]

The source relation gives \(J^2=1\). Its integral-homology action has
two-dimensional \(+1\)- and \(-1\)-eigenspaces, so it is the
nonhyperelliptic genus-two involution occurring in the Matsumoto
construction, not the central hyperelliptic involution.

Exact closed mapping-class calculations give

\[
[J,B_0]=[J,B_1]=[J,B_2]=[J,c]=1
\quad\text{in }\Gamma_2.                                  \tag{1}
\]

Thus every factor of \(F\) lies in \(C_{\Gamma_2}(J)\).

## 2. The factorwise centralizer lemma

Let \(K\) be any group and fix \(J\in K\). If \(a,b\in C_K(J)\), then

\[
aba^{-1}\in C_K(J),\qquad a\in C_K(J).
\]

Likewise \(b,b^{-1}ab\in C_K(J)\). Therefore both forward and inverse
Hurwitz moves preserve the condition

\[
\text{every factor lies in }C_K(J).                       \tag{2}
\]

This is a factorwise invariant of the pure-Hurwitz orbit. It uses neither
the ordering of the factors nor a bounded search.

## 3. Separating-twist nonmembership

The two-chain relation identifies

\[
d=(43)^6
\]

as a separating Dehn twist. In particular,

\[
\rho(d)=I,
\]

and the exact pointed model verifies \(d\ne1\).

Now conjugate the eight factors of \(F\) by \(d\). In their displayed order,
the exact closed centralizer pattern is

\[
\bigl(
[J,d f_i d^{-1}]=1
\bigr)_{i=0}^{7}
=
(\mathrm{true},\mathrm{false},\mathrm{false},\mathrm{false})^2. \tag{3}
\]

For example, for the conjugate of the zero-based factor \(2\), the
commutator with \(J\) moves the standard \(SB_6\) test lamination from

\[
(0,1,1,1,1,1,1,1,1,0,0,0)
\]

to

\[
(64,55,39,17,73,73,17,17,9,16,56,0).
\]

These are exact integral train-track coordinates, not floating-point
approximations.

If \(F^d\sim_HF\) in \(\Gamma_{2,1}\), forgetting the marked point would
give the same pure-Hurwitz equivalence in \(\Gamma_2\). Equations (1)--(3)
and the centralizer lemma rule this out. Hence

\[
F^d\not\sim_HF,\qquad d\notin\mathcal A_F.                 \tag{4}
\]

Because the identity double coset is just \(\mathcal A_F\), (4) also proves

\[
\mathcal A_Fd\mathcal A_F\ne\mathcal A_F.
\]

Thus nontrivial Torelli gluing classes really survive the homology
reduction.

## 4. Explicit elements inside the pointed Torelli stabilizer

Each of \(B_0,B_1,B_2,c\) lies in \(\mathcal A_F\): the repository now
contains elementary pure-Hurwitz certificates of lengths

\[
14,\quad28,\quad42,\quad56
\]

for their four factor-conjugation actions. Hence their product \(J\), viewed
in the pointed group, also lies in \(\mathcal A_F\). It follows that

\[
p_i=[J,f_i]\in H,
\qquad(f_0,f_1,f_2,f_3)=(B_0,B_1,B_2,c).                  \tag{5}
\]

The elements in (5) die after forgetting the marked point but are
nonidentity pointedly. They are therefore genuine Birman-kernel point
pushes. In the exact free-cover basis, their pushing-loop homology vectors
are

\[
\begin{aligned}
[p_0]&=(-1,0,0,0),\\
[p_1]&=(-3,2,-1,1),\\
[p_2]&=(-2,2,-1,1),\\
[p_3]&=(0,0,0,0).
\end{aligned}                                             \tag{6}
\]

The final element is a nontrivial null-homologous point push.

Let \(J_*\) denote the action of \(J\) on \(H_1(\Sigma_2;\mathbb Z)\) in
this basis. Direct integer linear algebra gives

\[
V_-=\ker(J_*+I)
=\left\langle
(1,0,0,0),(0,-2,1,-1)
\right\rangle_{\mathbb Z}.                                \tag{7}
\]

The first two vectors in (6) recover the basis in (7):

\[
- [p_0]=(1,0,0,0),\qquad
-([p_1]-3[p_0])=(0,-2,1,-1).
\]

Therefore

\[
\boxed{
\operatorname{im}\!\left(
H\cap\operatorname{Push}\pi_1(\Sigma_2)
\longrightarrow H_1(\Sigma_2;\mathbb Z)
\right)\supseteq V_-.
}                                                           \tag{8}
\]

Equation (8) is a lower bound on the point-pushing part of \(H\), not an
equality claim.

## 5. Exact pushing loops and the restricted monodromy subgroup

Let (v_0,v_1,v_2,v_3) be the four vanishing loops in the exact free-cover
basis:

\[
\begin{aligned}
v_0&=x_1,\\
v_1&=x_1x_2^{-1}x_1x_4^{-1}x_3x_2^{-1}x_1,\\
v_2&=x_1x_2^{-1}x_3x_2^{-1}x_1x_4^{-1},\\
v_3&=x_1x_2^{-1}x_3x_1^{-1}x_2x_3^{-1}.
\end{aligned}
\]

The degree-two calculation in (6) can be upgraded from homology to an exact
surface-group statement:

\[
\boxed{[J,f_i]=\operatorname{Push}(v_i^{-1})\quad(0\leq i\leq3).} \tag{9}
\]

Here (9) means that, after imposing the closed genus-two polygon relator,
the induced automorphism sends every generator (x_j) to
(v_i^{-1}x_jv_i). The checker verifies all sixteen generator images using
the symmetrized Dehn algorithm for

\[
\pi_1(\Sigma_2)=
\langle x_1,x_2,x_3,x_4\mid
x_1x_2^{-1}x_3x_4^{-1}x_1^{-1}x_2x_3^{-1}x_4\rangle.
\]

For comparison, the candidate (k=[r,t_1]) induces conjugation by

\[
\gamma_k=x_2x_1^{-1}.                                    \tag{10}
\]

The normal closure of the four (v_i) has quotient \(\mathbb Z^2\), with
(x_1\mapsto0) and (x_2\mapsto(1,0)). Thus every loop in the normal
closure of the certified pushes dies, whereas

\[
\gamma_k\longmapsto(1,0)\ne0.                            \tag{11}
\]

Consequently (k) is not generated by those certified pushes and their
normal closure.

There is a second, independent finite obstruction. Take the degree-two
Magnus action on (F_4) modulo (3), quotient by all (3^4) inner states,
and exhaust the subgroup generated by the four factor images and their
inverses. Its order is exactly (216), and the image of (k) is not in it.
Therefore

\[
\boxed{k\notin M=\langle B_0,B_1,B_2,c\rangle.}           \tag{12}
\]

This does not prove (k\notin\mathcal A_F): the full factorization
stabilizer is larger than (M). Indeed, the same finite quotient verifies
that (k) normalizes the projected image of (M), so it supplies no
normalizer obstruction.

## 6. The unresolved point-push direction

Let

\[
r=1234554321,\qquad k=[r,t_1].
\]

The two independent pointed models prove that \(k\) is a nontrivial point
push and that its pushing loop has homology

\[
(-1,1,0,0).
\]

Because \(k\) becomes the identity after forgetting the point, the closed
centralizer obstruction used for \(d\) is necessarily silent: every factor
of \(F^k\) still commutes with \(J\) in \(\Gamma_2\).

The vector \((-1,1,0,0)\) is not in the displayed lattice \(V_-\). This
does not prove \(k\notin\mathcal A_F\), because (8) is only a lower bound;
additional point pushes in \(H\) may have homology outside \(V_-\).

The remaining algebraic target is therefore one of:

1. prove that the pushing-loop homology image of
   \(H\cap\operatorname{Push}\pi_1(\Sigma_2)\) is contained in \(V_-\);
2. construct a Hurwitz certificate proving \(k\in\mathcal A_F\); or
3. find a finer characteristic-quotient obstruction detecting the
   null-homologous remainder after the known pushes are removed.

The geometric target is nevertheless already decided for this candidate.
Because (k) lies in the Birman kernel, its underlying unmarked gluing map is
isotopic to the identity. It may change how the chosen sections are spliced,
but it cannot create a new native unsectioned neck. This distinction is
spelled out in `MATSUMOTO_AMBIENT_NECK_TEST.md`.

## 7. Evidence boundary

The theorem \(d\notin\mathcal A_F\) is not based on failure of a search.
Its dependencies are:

1. the source-locked words above;
2. the elementary centralizer lemma;
3. exact equality and inequality checks in the faithful closed genus-two
   mapping-class representation; and
4. the forgetful homomorphism
   \(\Gamma_{2,1}\to\Gamma_2\).

The machine-readable record is the `torelli_stabilizer` section of
search/matsumoto_gluing_audit.json. The certificate
certificates/matsumoto_stabilizer_c.json supplies the previously missing
explicit replay for \(c\).

No conclusion about global equality of the self-sums or ambient equivalence
of necks follows merely from (4).
