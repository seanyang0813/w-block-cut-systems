# The intrinsic centralizer obstruction for the Matsumoto self-sum

## Result

Let

\[
F=(B_0B_1B_2c)^2
\]

be the source-locked closed Matsumoto factorization, and put

\[
H=\langle B_0,B_1,B_2,c\rangle<\Gamma_2,
\qquad J=B_0B_1B_2c.
\]

Let

\[
D=t_1t_2t_3t_4t_5^2t_4t_3t_2t_1
\]

be the central hyperelliptic involution and let

\[
d=(t_4t_3)^6
\]

be the separating Torelli twist used in the gluing test. Define

\[
H_\phi=\langle H,\phi H\phi^{-1}\rangle
\quad(\phi\in\Gamma_2),
\qquad
H_d=\langle H,dHd^{-1}\rangle.
\]

Then the full centralizer of the Matsumoto subgroup is

\[
\boxed{
C_{\Gamma_2}(H)=\langle J,D\rangle\cong C_2\times C_2.
}
\tag{1}
\]

More generally, for every closed Torelli conjugator \(\phi\in\mathcal I_2\),

\[
\boxed{
C_{\Gamma_2}(H_\phi)=
\begin{cases}
\langle J,D\rangle,&\phi\in H,\\
\langle D\rangle,&\phi\notin H,
\end{cases}
\qquad
FF^\phi\sim_{H,\mathrm{conj}}FF
\iff \phi\in H\cap\mathcal I_2.
}
\tag{2}
\]

Here \(\sim_{H,\mathrm{conj}}\) allows elementary Hurwitz moves and one
arbitrary simultaneous global conjugation.  This is an exact classification
of the Torelli conjugators that return the *untwisted fibration orbit*; it is
not a pairwise classification of all twisted orbits.

Since \(d\in\mathcal I_2\setminus H\), (2) gives

\[
\boxed{
C_{\Gamma_2}(H_d)=\langle D\rangle,
\qquad
FF^d\not\sim_{H,\mathrm{conj}}FF.
}
\tag{3}
\]

Thus the twisted and untwisted
Matsumoto self-sums are not isomorphic as oriented genus-two Lefschetz
fibrations.

This strengthens the earlier pure-Hurwitz obstruction. It does not prove that
the underlying four-manifolds are nondiffeomorphic, and it does not produce two
different necks in one fixed fibration.

## 1. The generated subgroup is intrinsic

For an ordered factorization \(V=(g_1,\ldots,g_n)\), write

\[
\mathsf G(V)=\langle g_1,\ldots,g_n\rangle.
\]

A forward Hurwitz move replaces \((a,b)\) by
\((aba^{-1},a)\). The two pairs generate the same subgroup, since

\[
b=a^{-1}(aba^{-1})a.
\]

The same holds for an inverse move. Simultaneous conjugation by \(\phi\)
replaces \(\mathsf G(V)\) by
\(\phi\mathsf G(V)\phi^{-1}\). Therefore generalized Hurwitz equivalence
forces the generated subgroups to be conjugate, and hence forces their
centralizers to be conjugate.

For every conjugator \(\phi\),

\[
\mathsf G(FF)=H,
\qquad
\mathsf G(FF^\phi)=H_\phi.                              \tag{4}
\]

It is therefore enough to prove (1) and compute its intersection with a
conjugate.

## 2. Centralizer of the Matsumoto subgroup

The previous normalizer calculation gives

\[
H=\ker\lambda,
\qquad
N_{\Gamma_2}(H)=C_{\Gamma_2}(J),                         \tag{5}
\]

where \(J\) is the elliptic involution with quotient
\(p_2:\Sigma_2\to T^2\), and \(\lambda\) is the action obtained by
forgetting the two branch points on the quotient torus.

Birman--Hilden gives

\[
1\longrightarrow\langle J\rangle
\longrightarrow C_{\Gamma_2}(J)
\longrightarrow L
\longrightarrow1,                                      \tag{6}
\]

where \(L=\operatorname{LMod}_{p_2}(T^2,B)\). Put

\[
M=\operatorname{Mod}(T^2,B),
\qquad
P=\ker(M\to\operatorname{Mod}(T^2)),
\qquad
K=P\cap L=H/\langle J\rangle.
\]

The source calculations give

\[
P\cong C_2*C_2*C_2,
\qquad [P:K]=4.                                         \tag{7}
\]

We claim

\[
C_L(K)=\langle\bar D\rangle,                            \tag{8}
\]

where \(\bar D\) is the quotient-torus image of the hyperelliptic
involution.

Let \(x\in C_L(K)\). Conjugation by \(x\) induces an automorphism
\(\alpha\) of the normal subgroup \(P\lhd M\). Let

\[
K_0=\bigcap_{p\in P}pKp^{-1}
\]

be the core of \(K\) in \(P\). It is a finite-index normal subgroup of
\(P\) contained in \(K\), so \(x\) fixes \(K_0\) pointwise. For
\(p\in P\) and \(h\in K_0\), normality of \(K_0\) gives

\[
\alpha(p)h\alpha(p)^{-1}=php^{-1}.
\]

Hence \(p^{-1}\alpha(p)\in C_P(K_0)\). In the free product
\(C_2*C_2*C_2\), the centralizer of every nonidentity element is virtually
cyclic. Since \(K_0\) is finite index and is not virtually cyclic,

\[
C_P(K_0)=1.
\]

Thus \(\alpha(p)=p\) for every \(p\in P\), and

\[
x\in C_M(P).                                             \tag{9}
\]

It remains to compute the latter centralizer. Ghaswala's presentation gives

\[
M=M_0\times\langle\bar D\rangle,
\qquad
M_0=\operatorname{PMod}(T^2,B)\cong B_4/Z(B_4).          \tag{10}
\]

The subgroup \(Q=P\cap M_0\) is normal in \(M_0\) and has index at most two
in \(P\), so it is not virtually cyclic. It is irreducible in the
\(B_4/Z(B_4)\) mapping-class realization. Indeed, if its canonical reduction
system were nonempty, normality would make that finite multicurve invariant
under all of \(M_0\). Given any one of its components, however, there is an
essential curve meeting it; powers of the corresponding Dehn twist, which
lies in \(M_0\), produce infinitely many distinct images. Thus no such finite
invariant multicurve exists. The standard subgroup theorem for mapping class
groups therefore supplies a pseudo-Anosov element of \(Q\).
McCarthy's centralizer theorem then implies that \(C_{M_0}(Q)\) is virtually
cyclic. It is also normal in \(M_0\).

It cannot be infinite: an infinite virtually cyclic group has a
characteristic finite-index cyclic subgroup. Here its generator is
pseudo-Anosov because the group lies in the centralizer of a pseudo-Anosov.
Normality would therefore make all of \(M_0\) lie in the virtual normalizer of
that pseudo-Anosov cyclic group, which is itself virtually cyclic. It cannot
be a nontrivial finite normal subgroup either. Indeed, the inverse image of
such a subgroup in the torsion-free group \(B_4\) would be a torsion-free
virtually cyclic normal subgroup containing \(Z(B_4)\), hence infinite
cyclic. Conjugation cannot invert its generator because the exponent-sum
homomorphism is conjugacy invariant and is nonzero on the full twist. The
generator is therefore central, so the inverse image is exactly \(Z(B_4)\).

Consequently

\[
C_{M_0}(Q)=1,
\qquad
C_M(P)=\langle\bar D\rangle.                             \tag{11}
\]

Equations (9)--(11), together with the evident reverse inclusion, prove (8).
Lifting (8) through (6) gives

\[
C_{\Gamma_2}(H)=\langle J,D\rangle.                     \tag{12}
\]

The four elements in (12) are distinct and form a Klein four group.

## 3. All closed Torelli conjugators

For any \(\phi\in\Gamma_2\), centralizers commute with conjugation, so

\[
C_{\Gamma_2}(H_\phi)
=\langle J,D\rangle\cap
  \phi\langle J,D\rangle\phi^{-1}.                       \tag{13}
\]

The central involution \(D\) lies in this intersection. Now suppose
\(\phi\in\mathcal I_2\). If \(\phi\in H\), then \(H_\phi=H\), and the
closed factorization-stabilizer theorem gives \(F^\phi\sim_HF\). Hence
\(FF^\phi\sim_HFF\).

Suppose instead that \(\phi\notin H\). The previously proved identity

\[
C_{\Gamma_2}(J)\cap\mathcal I_2=H\cap\mathcal I_2
\]

shows that \(\phi\) does not centralize \(J\). Thus
\(\phi J\phi^{-1}\ne J\). Since \(\phi\) is Torelli,
\(\phi J\phi^{-1}\) has the same integral-homology action as \(J\). Within
the Klein four group \(\{1,J,D,JD\}\), that homology action occurs only for
\(J\). Consequently

\[
\phi J\phi^{-1}\notin\langle J,D\rangle.
\]

Multiplication by the common central element \(D\) now shows that the
intersection in (13) is exactly \(\langle D\rangle\). Its order is two,
whereas (12) has order four. The generated-subgroup invariant therefore
excludes generalized Hurwitz equivalence. This proves both directions of
(2).

## 4. The separating-twist specialization

Centralizers commute with conjugation, so

\[
\begin{aligned}
C_{\Gamma_2}(H_d)
 &=C_{\Gamma_2}(H)\cap C_{\Gamma_2}(dHd^{-1})\\
 &=\langle J,D\rangle\cap d\langle J,D\rangle d^{-1}.
                                                               \tag{14}
\end{aligned}
\]

The involution \(D\) is central in \(\Gamma_2\), hence belongs to both
groups in (14). Exact evaluation in the faithful closed genus-two model gives

\[
[d,J]\ne1.                                                \tag{15}
\]

Moreover \(d\) is Torelli, so \(dJd^{-1}\) has the same homology action as
\(J\). This excludes equality with \(1\), \(D\), or \(JD\); equation (15)
excludes equality with \(J\). Therefore

\[
dJd^{-1}\notin\langle J,D\rangle,
\]

and the exact intersection in (14) is

\[
C_{\Gamma_2}(H_d)=\{1,D\}=\langle D\rangle.             \tag{16}
\]

The two centralizers in (12) and (16) have orders four and two. They cannot
be conjugate. Equation (4) and the generated-subgroup invariant give the
specialization (3).

## 5. Geometric meaning and evidence boundary

Hurwitz moves plus simultaneous global conjugation are the standard
equivalence operations for changing the critical-value paths and the marking
of the reference fiber. Thus (3) excludes a fiber-preserving,
orientation-preserving diffeomorphism covering an orientation-preserving
diffeomorphism of the base; it distinguishes the two oriented genus-two
Lefschetz fibrations, not merely two chosen factorization words. Any pointed
or one-boundary generalized equivalence would descend to the excluded closed
equivalence.

The conclusion stops there. The calculation does not distinguish the smooth
four-manifolds after forgetting the fibrations. It also does not place two
native necks inside one common fibration.

The machine-readable record checks:

- the source words for \(J,D,d\);
- \(J^2=D^2=1\) and centrality of \(D\);
- the Torelli homology action of \(d\);
- the four homology actions in \(\{1,J,D,JD\}\), including that only \(J\)
  has the homology action of \(J\);
- \([d,J]\ne1\);
- \(dJd^{-1}\notin\langle J,D\rangle\); and
- the exact intersection
  \(\langle J,D\rangle\cap d\langle J,D\rangle d^{-1}=\langle D\rangle\).

The assertion that the displayed groups are the *full* centralizers, and the
quantification over every \(\phi\in\mathcal I_2\), are the ordinary proof in
Sections 2--4, using the cited exact sequences and mapping class group
theorems. Under the repository's evidence vocabulary the combined result is
`exact_external`: it is neither a bounded-search conclusion nor a Lean
theorem.

## Sources

- T. Ghaswala, [*The Liftable Mapping Class Group*](https://uwspace.uwaterloo.ca/items/074c2187-8a60-4680-b5ea-079d861b1396), Proposition 5.1.1, Section 5.1.3, and Corollary 5.1.6.
- P. Bellingeri and E. Godelle, [*Questions on surface braid groups*](https://arxiv.org/abs/math/0503658), Proposition 4.4.
- N. V. Ivanov, [*Subgroups of Teichmüller Modular Groups*](https://bookstore.ams.org/mmono-115/), AMS Translations of Mathematical Monographs 115 (1992), especially Chapters 5--7.
- J. McCarthy, [*Normalizers and centralizers of pseudo-Anosov mapping classes*](https://users.math.msu.edu/users/mccarthy/publications/normcent.abstract.html), Theorem 1.
