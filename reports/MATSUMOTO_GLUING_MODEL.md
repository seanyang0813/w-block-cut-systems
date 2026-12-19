# Matsumoto self-sums: the gluing quotient and the first exact reduction

## Result

Let

\[
F=W_2=(B_0B_1B_2c)^2=t_\delta
\]

be the source-locked one-boundary Matsumoto factorization in
\(\Gamma_2^1\), and let

\[
\mathcal A_F=\{\phi:F^\phi\sim_HF\}
\]

be its pure-Hurwitz factorization stabilizer.  Write
\(\rho:\Gamma_{2,1}\to\operatorname{Sp}(4,\mathbb Z)\) for the homology
representation after capping the boundary and retaining the cap center as a
marked point.  The vanishing-cycle lattice is

\[
L=\langle a_1+a_2,b_1+b_2\rangle
  =\{(x,y,x,y):x,y\in\mathbb Z\}.
\]

The exact calculation gives

\[
\boxed{\rho(\mathcal A_F)=
\operatorname{Stab}_{\operatorname{Sp}(4,\mathbb Z)}(L).}
\]

Thus homology does not leave a nontrivial gluing parameter inside the
Matsumoto stabilizer quotient.  More precisely:

> **Torelli reduction.** If the twisted self-sum represented by
> \(FF^\phi\) has first Betti number two, as does the untwisted self-sum,
> then its gluing double coset has a representative in the genus-two Torelli
> group.

This is a reduction of the next problem, not a construction of two necks in
one fibration.  No ambient inequivalence is inferred from it.

## 1. The exact word

Use positive Artin generators \(1,\ldots,5\) in \(B_6\), with the repository's
left-to-right product convention, and put

\[
\begin{aligned}
B_0&=(1234)5(1234)^{-1},\\
B_1&=(1123)4(1123)^{-1},\\
B_2&=(2112)3(2112)^{-1},\\
c&=(21)^6.
\end{aligned}
\]

Then

\[
F=(B_0,B_1,B_2,c,B_0,B_1,B_2,c).
\]

These are the \(g=2\) specializations of Korkmaz's textual definitions of
\(\beta_k\) and \(\beta\).  Faithful Artin equality verifies

\[
H:=B_0B_1B_2c=\Delta,
\qquad F=H^2=\Delta^2,
\]

where \(\Delta\) and \(\Delta^2\) are the Garside half twist and full twist in
\(B_6\).  After capping to the closed genus-two mapping class group, \(F=1\).
Baykur--Korkmaz give the stronger one-boundary relation

\[
(t_{B_0}t_{B_1}t_{B_2}t_c)^2=t_\delta
\quad\text{in }\Gamma_2^1,
\]

which supplies a distinguished \((-1)\)-section.

One correction matters here: the half product \(H\) is **not** the
hyperelliptic involution.  In the basis introduced below it acts by

\[
\rho(H)=(-I_2)\oplus I_2.
\]

Its square is trivial on closed homology, as required, but \(H\) itself is not
\(-I_4\).

## 2. Which gluing group is relevant

Capping the boundary of \(\Sigma_2^1\) while retaining the cap center gives

\[
\Gamma_2^1/\langle t_\delta\rangle\cong\Gamma_{2,1},
\]

the mapping class group of a closed genus-two surface with one marked point.
The central boundary twist acts trivially by conjugation on every factor, so
the conjugation parameter of a section-preserving fiber sum naturally lies
in

\[
G:=\Gamma_{2,1}.
\]

For \(\phi\in G\), choose any lift to \(\Gamma_2^1\) and define

\[
F_\phi=F\,F^\phi.
\]

This is independent of the lift because two lifts differ by a power of the
central boundary twist.

### Exact chain realization of the pointed group

The raw six-strand model and the pointed gluing group are connected by the
concrete homomorphism

\[
q_p:B_6\longrightarrow\Gamma_{2,1},\qquad
\sigma_i\longmapsto t_i.
\]

Topologically, lift the braid to the double branched cover
\(\Sigma_2^2\), cap both boundary components, retain one cap center as the
marked point \(p\), and forget the other.  The repository now evaluates this
map directly in flipper's exact \(S_{2,1}\) model.  Its named curves
\((f,a,b,c,d)\) have the standard five-chain intersection matrix, and a
positive project letter is checked to be a right Dehn twist.

The intermediate nature of this map is visible without assuming a complete
presentation for its kernel.  Put

\[
z=(12345)^6,\qquad r=1234554321.
\]

Exact pointed equality gives

\[
q_p(z)=1,\qquad q_p(r)\ne1,\qquad q_p(r^2)=1,
\qquad q_p([r,\sigma_1])\ne1.
\]

After forgetting \(p\), the last commutator becomes trivial.  The closed
three-chain relator \((123)^4 5^{-2}\) likewise survives in
\(\Gamma_{2,1}\) and dies in \(\Gamma_2\).  This resolves a potentially
misleading shortcut: the pointed model is neither raw \(B_6\) nor the closed
Birman--Hilden quotient.  No full formula for \(\ker q_p\) is needed or
claimed here.

The Matsumoto total \(z\) is the identity under \(q_p\), exactly as required
after capping the one-boundary relation \(F=t_\delta\).  All six raw-
\(B_6\) stabilizer certificates below also have the asserted endpoints in
this pointed model.  They therefore certify section-preserving, not merely
closed, self-equivalences.

The set \(\mathcal A_F\) is a subgroup of \(G\).  Closure follows from
\((F^\beta)^\alpha=F^{\alpha\beta}\), and inverses follow by conjugating a
Hurwitz path by the inverse mapping class.

### Labeled native-neck classification

Fix the two copies of the Matsumoto fibration, their sections, and the native
fiber-sum circle separating the two critical-value disks.  Then the
section-preserving, fibration-preserving isomorphism class of the labeled
gluing is determined by

\[
\boxed{\mathcal A_F\backslash G/\mathcal A_F.}
\]

Indeed, right multiplication \(\phi\mapsto\phi\beta\) with
\(\beta\in\mathcal A_F\) changes the right block from \(F^\phi\) to
\((F^\beta)^\phi\), which is removed by moves supported on that block.  Left
multiplication \(\phi\mapsto\alpha\phi\) is removed by globally conjugating by
\(\alpha^{-1}\), followed by the Hurwitz self-equivalence of
\(F^{\alpha^{-1}}\).  Conversely, a fibration isomorphism preserving the
labeled native neck restricts to automorphisms of the two summands, and their
fiber restrictions give precisely the two stabilizer factors.

If the two identical sides are allowed to be exchanged, one further quotients
by the involution represented, after fixing the symmetric gluing convention,
by \([\phi]\mapsto[\phi^{-1}]\).

This double quotient classifies **native, fibration-preserving** gluings.  It
does not classify the orbit of the resulting three-manifold neck under the
full ambient diffeomorphism group of the four-manifold.

### Pointed classes versus unsectioned necks

Let

\[
q:\Gamma_{2,1}\longrightarrow\Gamma_2
\]

forget the section point. The pointed double quotient deliberately retains
more information than the unsectioned gluing problem. If

\[
\tau\in\ker q=\operatorname{Push}\pi_1(\Sigma_2,p),
\]

then \(\phi\) and \(\phi\tau\) have isotopic unmarked fiber maps. Isotopy
extension across a collar of \(\Sigma_2\times S^1\) produces a
fiber-preserving diffeomorphism of the two sums carrying the native seam to
the native seam. Consequently a point-push can change the joined section but
cannot change the ambient class of the **unsectioned** native neck.

Thus the forgetful projection from pointed gluing data to closed gluing data
collapses the entire Birman-kernel direction. This is the geometric
distinction exhibited by Lee--Serván's factorizations
\(F F^{P_\gamma^k}\): they encode different sections in one untwisted
self-sum, not different unsectioned seams.

## 3. Exact permutation image

Under the strand-permutation map \(B_6\to S_6\), the first four factors map to

\[
B_0\mapsto(05),\qquad
B_1\mapsto(14),\qquad
B_2\mapsto(23),\qquad
c\mapsto1.
\]

The projected factors commute.  Consequently, their entire projected Hurwitz
orbit consists of the \(2520\) reorderings of

\[
\{1^2,(05)^2,(14)^2,(23)^2\}.
\]

If \(F^\phi\sim_HF\), the permutation of \(\phi\) must therefore preserve the
perfect matching

\[
\mathcal M=\{\{0,5\},\{1,4\},\{2,3\}\}.
\]

This gives the upper bound

\[
\pi(\mathcal A_F)\subseteq N_{S_6}(\mathcal M)
  \cong C_2\wr S_3,
\qquad |N_{S_6}(\mathcal M)|=48.
\]

The reverse inclusion is realized by exact self-equivalences.  Conjugation by
the three factors \(B_0,B_1,B_2\) supplies the three within-pair flips, while

\[
\begin{array}{c|c}
\text{conjugator}&\text{inverse Hurwitz positions}\
\hline
t_1t_5&(4,0)\\
t_2t_4&(1,5)\\
t_3&(6,2,2,6)
\end{array}
\]

gives two pair exchanges and an additional within-pair symmetry.  All paths
hold in faithful raw \(B_6\).  Their permutation images generate all \(48\)
elements, so

\[
\boxed{\pi(\mathcal A_F)=C_2\wr S_3.}
\]

## 4. Exact integral-homology image

The three nonseparating vanishing cycles have classes

\[
[B_0]=(0,1,0,1),\quad
[B_1]=(1,1,1,1),\quad
[B_2]=(1,0,1,0)
\]

in the ordered symplectic basis \((a_1,b_1,a_2,b_2)\).  The separating factor
\(c\) acts trivially on homology.  Hence their primitive integral span is

\[
L=\langle u_1,u_2\rangle,
\quad u_1=a_1+a_2,\quad u_2=b_1+b_2.
\]

Put

\[
v_1=a_1-a_2,\qquad v_2=b_1-b_2.
\]

Then \(L^\perp=\langle v_1,v_2\rangle\).  Both restrictions of the
intersection form are twice the standard symplectic form.  Any integral
symplectic matrix preserving \(L\) is therefore block diagonal over
\(\mathbb Q\), say \((A,D)\), in the basis
\((u_1,u_2,v_1,v_2)\), with \(A,D\in\operatorname{SL}(2,\mathbb Z)\).
Writing

\[
a_1=(u_1+v_1)/2,\quad a_2=(u_1-v_1)/2
\]

and similarly for \(b_1,b_2\) shows that it preserves the original integral
lattice exactly when \(A\equiv D\pmod2\).  Thus

\[
P_L:=\operatorname{Stab}_{\operatorname{Sp}(4,\mathbb Z)}(L)
=\{(A,D)\in\operatorname{SL}(2,\mathbb Z)^2:A\equiv D\pmod2\}.
\]

Hurwitz moves preserve the integral span of the vanishing-cycle classes: the
new class is obtained from an old one by an integral transvection using the
other adjacent class.  Therefore

\[
\rho(\mathcal A_F)\subseteq P_L.
\]

For the converse, let

\[
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},
\qquad
U=\begin{pmatrix}1&0\\-1&1\end{pmatrix}.
\]

The exact matrices of known Hurwitz stabilizers are

\[
\begin{array}{c|c}
B_2&(T^2,I)\\
B_0&(U^2,I)\\
B_0B_1B_2&(-I,I)\\
t_1t_5&(T,T)\\
t_2t_4&(U,U).
\end{array}
\]

Auroux's central-factor lemma places \(B_0,B_1,B_2\) in
\(\mathcal A_F\); the repository also expands this into \(14\), \(28\), and
\(42\) elementary moves.  The two short certificates above place
\(t_1t_5,t_2t_4\) in \(\mathcal A_F\).

Now

\[
\Gamma(2)=\langle T^2,U^2,-I\rangle,
\qquad
\operatorname{SL}(2,\mathbb Z)=\langle T,U\rangle.
\]

The displayed stabilizers therefore generate \((K,I)\) for every
\(K\in\Gamma(2)\), and \((D,D)\) for every
\(D\in\operatorname{SL}(2,\mathbb Z)\).  Finally, if
\((A,D)\in P_L\), then \(AD^{-1}\in\Gamma(2)\) and

\[
(A,D)=(AD^{-1},I)(D,D).
\]

This proves the claimed equality \(\rho(\mathcal A_F)=P_L\).  Independent
finite reductions saturate the corresponding images modulo \(2,3,5\); these
are checks of the calculation, not substitutes for the integral proof.

## 5. Consequence for twisted self-sums

For the total space \(X_\phi\) of the self-sum represented by \(FF^\phi\),
the standard vanishing-cycle presentation gives

\[
H_1(X_\phi;\mathbb Z)
\cong\mathbb Z^4/(L+\rho(\phi)L).
\]

The untwisted sum has \(H_1\cong\mathbb Z^2\).  For the five standard chain
twists, the exact Smith calculations are

\[
\begin{array}{c|c|c}
\phi& H_1(X_\phi)&\text{interpretation}\
\hline
1&\mathbb Z^2&\text{untwisted}\\
t_1,t_2,t_4,t_5&\mathbb Z&\text{different total-space }b_1\\
t_3&\mathbb Z^2&t_3\in\mathcal A_F\text{ by four moves}.
\end{array}
\]

Thus every single standard-twist test is resolved: four do not even give the
same homology, while the one that does is already a sidewise stabilizer and
does not change the native gluing class.

In general, \(b_1(X_\phi)=2\) forces \(L+\rho(\phi)L\) to have rank two.
Both \(L\) and \(\rho(\phi)L\) are primitive rank-two lattices, so they must
be equal.  Hence \(\rho(\phi)\in P_L=\rho(\mathcal A_F)\).  Choose
\(\alpha\in\mathcal A_F\) with \(\rho(\alpha)=\rho(\phi)\).  Then

\[
\rho(\alpha^{-1}\phi)=I,
\]

and left multiplication by \(\alpha^{-1}\) does not change the gluing double
coset.  This proves the Torelli reduction.

## 6. Torelli outcome

The full pointed group \(\mathcal A_F<\Gamma_{2,1}\) is still unknown, but
its closed image is now controlled exactly.  If

\[
H=\langle B_0,B_1,B_2,c\rangle<\Gamma_2,
\]

then the quotient-torus calculation proves

\[
H=\ker\lambda,\qquad
N_{\Gamma_2}(H)=C_{\Gamma_2}(J)=\mathcal A_F^{\mathrm{cl}},
\qquad
N_{\Gamma_2}(H)\cap\mathcal I_2=H\cap\mathcal I_2.
\]

Thus the closed normalizer contains no useful Torelli candidate outside the
monodromy subgroup.  Within the pointed group, the two natural Torelli
directions are sharply separated.

For the nontransversal separating twist \(d=(43)^6\), every source factor
commutes after forgetting the section point with the closed involution
\(J=B_0B_1B_2c\), whereas six of the eight factors of \(F^d\) do not. Since
factorwise membership in \(C_{\Gamma_2}(J)\) is preserved by forward and
inverse Hurwitz moves,

\[
\boxed{d\notin\mathcal A_F,\qquad FF^d\not\sim_HFF.}
\]

The generated subgroup gives an intrinsic strengthening for the entire closed
Torelli layer. With \(D\) the central hyperelliptic involution and
\(H_\phi=\langle H,\phi H\phi^{-1}\rangle\),

\[
C_{\Gamma_2}(H)=\langle J,D\rangle\cong C_2^2,
\qquad
C_{\Gamma_2}(H_\phi)=\langle D\rangle\cong C_2
\quad(\phi\in\mathcal I_2\setminus H).
\]

Hurwitz moves preserve the subgroup generated by all factors, and a global
conjugation merely conjugates it. Together with the positive stabilizer
direction this proves

\[
FF^\phi\sim_{H,\mathrm{conj}}FF
\iff \phi\in H\cap\mathcal I_2
\qquad(\phi\in\mathcal I_2).
\]

In particular, \(FF^d\) and \(FF\) describe nonisomorphic genus-two
Lefschetz fibrations. The underlying four-manifolds may still be diffeomorphic
after the fibrations are forgotten.

For the Birman-kernel direction, the commutators \([J,f_i]\) are exactly
point pushes along the inverse vanishing loops. The candidate
\(k=[1234554321,t_1]\) pushes \(x_2x_1^{-1}\); an exact finite outer quotient
proves that it is not in the monodromy subgroup
\(M=\langle B_0,B_1,B_2,c\rangle\), though membership in the larger
\(\mathcal A_F\) remains unresolved. Irrespective of that pointed question,
the point-push neck lemma shows that \(k\) cannot change the unsectioned
native seam.

Accordingly the normalizer branch stops with a structural no-candidate
theorem, not a same-profile ambient nonuniqueness theorem or a complete
rigidity theorem.  The proof of the closed statement is given in
[`MATSUMOTO_CLOSED_NORMALIZER.md`](MATSUMOTO_CLOSED_NORMALIZER.md), and the
intrinsic generalized-Hurwitz obstruction is proved in
[`MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md`](MATSUMOTO_GLOBAL_CONJUGATION_OBSTRUCTION.md).

The deterministic data are in
[`matsumoto_gluing_audit.json`](../search/matsumoto_gluing_audit.json); the
seven source-group replay logs include
[`matsumoto_stabilizer_b0.json`](../certificates/matsumoto_stabilizer_b0.json),
[`matsumoto_stabilizer_b1.json`](../certificates/matsumoto_stabilizer_b1.json),
[`matsumoto_stabilizer_b2.json`](../certificates/matsumoto_stabilizer_b2.json),
[`matsumoto_stabilizer_c.json`](../certificates/matsumoto_stabilizer_c.json),
[`matsumoto_stabilizer_t3.json`](../certificates/matsumoto_stabilizer_t3.json),
[`matsumoto_stabilizer_t1_t5.json`](../certificates/matsumoto_stabilizer_t1_t5.json),
and
[`matsumoto_stabilizer_t2_t4.json`](../certificates/matsumoto_stabilizer_t2_t4.json).
