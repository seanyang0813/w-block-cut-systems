# One fixed three-Matsumoto fibration with infinitely many ambient prime cuts

Date: 2026-10-21. Status: ordinary source-dependent proof
(`exact_external`); specialist review outstanding. No novelty claim.
This argument does NOT use the difficult $W_n$ classification, the
drilled-torus complement theorem, or the full-monodromy two-block absorber.
Its inputs are the standard central-factor Hurwitz lemma, the abelian
Matsumoto fiber quotient, and Matsumoto fiber-sum indecomposability.

The [source-native follow-up](BAYKUR_KORKMAZ_PUBLISHED_TRIPLE_CUTS.md)
applies the same principle directly to ALL FOUR published
Baykur--Korkmaz triple sums, using their printed homology relations.
That application does not require identifying the custom $Y$ below
with any of those published fibrations.

The [all-signed refinement](MATSUMOTO_ALL_SIGNED_CYCLIC_CUTS.md) uses
the same absorber with a DIFFERENT gluing word $3^4q$. Its complement
order $|4k-3|$ recovers every signed twist exponent in a fixed $Y_4$.
The subsequent [middle-$B_4$ theorem](MATSUMOTO_MIDDLE_B4_ABSORBER.md)
now IDENTIFIES $Y_4$ and every custom $Y_p$ with this same $Y$, in
the actual two-labelled-section lift, and gives a two-parameter family
of distinct complete cut systems there. No published-model identification
is thereby asserted.

## 1. Main theorem

There is ONE sectioned genus-two Lefschetz fibration

$$\boxed{(Y,f,S_+,S_-)}$$

of type $(18,6)$, with simply connected minimal symplectic total space
and two sections of square $-3$, containing infinitely many pairwise
ambient-diffeomorphism-inequivalent complete prime fiber-sum cut systems.
Every displayed system has exactly THREE summands, all isomorphic to
Matsumoto's fibration. The ambient diffeomorphism is arbitrary: it need
not preserve the fibration, either section, gluing coordinates, or
orientation. The obstruction already applies to the unlabelled union
of the two neck hypersurfaces.

Here prime means indecomposable as a nontrivial genus-two Lefschetz
fiber sum, not prime as a smooth connected sum. This is a lower bound
on displayed decompositions, not a classification of all decompositions
of $Y$. It strengthens the earlier ambient cut-system conclusion in a
different way from the W-block summand profiles: even the number and
isomorphism types of these THREE summands remain fixed.

In particular $d_{\mathrm{emb}}(Y,f,S_+,S_-)=\infty$ when this denotes
the number of arbitrary-ambient orbits of complete prime fiber-sum
neck systems: one fixed fibration suffices, rather than just an
unbounded sequence of finite lower bounds.

## 2. Source words and one tailored stabilizer

Use right twists, left-to-right displayed products, and
$F^h=hFh^{-1}$ factorwise. The source-locked tuple is

$$F=(B_0,B_1,B_2,c)^2,\quad
B_0=(1234)5(1234)^{-1},\quad
B_1=(1123)4(1123)^{-1},$$
$$B_2=(2112)3(2112)^{-1},\qquad c=(21)^6.$$

Put

$$q=(12345)^2,\quad \alpha=1123,\quad
R_k=F^{4^k3q},\quad R_*=F^{\alpha^{-1}},\qquad k\in\mathbb Z.$$

The product of EVERY block is the raw braid center
$z=(12345)^6$. The literal second factor of $R_*$ is

$$\alpha^{-1}B_1\alpha=4.$$

Thus ONE Matsumoto block already absorbs the particular $4^k$
variation; full monodromy or the uniform two-block absorber is unnecessary.

For central-product tuples $A,R$ with $t$ a factor of $R$, the standard
central-factor lemma gives the pure-Hurwitz chain

$$\boxed{A^{t^k}R\sim_H A^{t^k}R^{t^k}
=(AR)^{t^k}\sim_H AR.}\tag{1}$$

Both arrows use elementary Hurwitz moves: first within $R$, then
within the whole central-product tuple $AR$. No global conjugation
is added as a permitted move. Negative $k$ use the inverse moves.
Applying (1) to $A=R_0$, $t=4$, $R=R_*$ proves

$$R_kR_*\sim_H R_0R_*,\qquad
\boxed{F R_kR_*\sim_H F R_0R_*=:Y_{\mathrm{word}}.}\tag{2}$$

These equivalences occur in actual $B_6$, hence in its specified
two-boundary lift. Their product is
$z^3=(t_{\delta_+}t_{\delta_-})^3$. The usual sectioned
monodromy correspondence therefore identifies ONE fibration with two
labelled sections of square $-3$ for all $k$.

## 3. Actual disk-piece groups, not a capping invariant

For any displayed consecutive block subword, its fibration over a
base disk has fundamental group equal to the fiber group modulo the
normal closure of its vanishing cycles. These are groups of the ACTUAL
cut-open four-manifolds. We will not need to preserve a fiber slope
in order to cap their boundaries.

The Matsumoto quotient is abelian $\mathbb Z^2$. Consequently any
subword containing a full conjugate of $F$ has abelian fundamental
group, and its integral vanishing lattice computes that group. This
is the separate nonabelian gate; it is not a general homological
completeness assertion.

In the locked basis $(a_1,b_1,a_2,b_2)$ the three block lattices are

$$\begin{aligned}
L(F)&=\langle (1,0,1,0),(0,1,0,1)\rangle,\\
L(R_k)&=\langle (-2,0,1,-k),(-1,-1,1,-k)\rangle,\\
L(R_*)&=\langle (0,1,2,0),(0,-1,-2,1)\rangle.
\end{aligned}\tag{3}$$

The first two were derived in the
[cyclic-tail report](MATSUMOTO_CYCLIC_NECK_STABILIZATION.md#3-exact-integral-calculation-of-the-fundamental-group).
The third is the literal $\rho(\alpha^{-1})$ action on $L(F)$.
The all-integer $k$ formula follows from
$\rho(4)=I+N$, $N^2=0$, not interpolation at sampled integers.

For $FR_k$, unit elimination gives
$a_2=-a_1$, $b_2=-b_1$, $b_1=a_1$, $(k-3)a_1=0$. Hence

$$\boxed{\pi_1(FR_k)=\mathbb Z/(3-k).}\tag{4}$$

For $R_0R_*$, the two $R_*$ relations give $b_2=0$ and
$b_1=-2a_2$; the first $R_0$ relation gives $a_2=2a_1$;
the remaining one gives $5a_1=0$. These are unit eliminations, so

$$\boxed{\pi_1(R_0R_*)=\mathbb Z/5.}\tag{5}$$

By the FIRST equivalence in (2), the same group occurs for $R_kR_*$
for every $k$. Independently, the $R_*$ relations set $b_2=0$, which
eliminates all $k$ terms in (3), giving the same unit elimination.
Adding $F$ to $R_0R_*$ adds, in particular,
$a_1+a_2=3a_1=0$; together with $5a_1=0$ this kills the group.
Thus $\pi_1(Y)=1$. Each one-block disk piece has group $\mathbb Z^2$.

## 4. Native complete prime systems

For each integer $r\ge2$, set $k=3-r$. The factorization
$FR_kR_*$ has a native complete cut system

$$\boxed{F}\ \big|\ \boxed{R_{3-r}}\ \big|\ \boxed{R_*}.$$

Its two necks are preimages of disjoint regular base circles, each
diffeomorphic to $\Sigma_2\times S^1$. Cap the pieces by regular
fiber neighborhoods to recover THREE copies of Matsumoto's fibration.
Each is indecomposable by Baykur--Korkmaz Proposition 9, so this is
a complete prime fiber-sum system. Transport the entire system by
one of the section-preserving isomorphisms (2) to obtain
$\mathcal N_r\subset Y$.

There is no need to control the chosen transport uniquely: any such
choice preserves the groups of the two sides of each transported
neck. Those groups are sufficient for the obstruction below.

## 5. Ambient obstruction, including neck interchange

For an unlabelled separating neck system $\mathcal N$, define

$$\mathfrak P(\mathcal N)=
\left\{\!\left\{
\{[\pi_1(C_N^-)],[\pi_1(C_N^+)]\}:
N\text{ a connected neck component of }\mathcal N
\right\}\!\right\}.$$

The outer braces denote a MULTISET, and the inner pair is unordered.
For each $N$ we cut along ONLY that one hypersurface; the other necks
are left in place inside its two complementary four-manifolds
$C_N^\pm$. Brackets mean group isomorphism class.

Any ambient diffeomorphism carrying the union $\mathcal N$ to another
such union permutes its connected neck components. For each individual
neck it carries the two actual complementary manifolds to the two
complementary manifolds of the image neck, possibly interchanging sides.
Therefore $\mathfrak P$ is invariant without any fibration, section,
orientation, or boundary-parametrization hypothesis.

For the displayed systems (4)--(5) give exactly

$$\boxed{\mathfrak P(\mathcal N_r)=
\left\{\!\left\{
\{[\mathbb Z^2],[\mathbb Z/5]\},
\{[\mathbb Z/r],[\mathbb Z^2]\}
\right\}\!\right\}.}\tag{6}$$

Thus the multiset of finite side-group orders is $\{5,r\}$,
INCLUDING multiplicity when $r=5$. Equality of these multisets forces
$r=s$. This explicitly allows interchange of the two necks and of
either pair of sides. Hence the $\mathcal N_r$, $r\ge2$, are
pairwise ambient-diffeomorphism-inequivalent. The neck corresponding
to $FR_{3-r}\mid R_*$ alone also gives infinitely many individual
ambient neck orbits. This proves the theorem.

As small examples, $r=2,3,5$ give finite side-order multisets
$\{2,5\}$, $\{3,5\}$, $\{5,5\}$ INSIDE THE SAME fibration.
All have the same three prime summands and the same Euler-characteristic
profiles. First homology of the actual cut pieces is already enough
for this obstruction; no deep fibration-only invariant is required.

The underlying principle is not specific to these words. Let $F,A,R$
be prime Lefschetz blocks of genus at least two with central boundary
products, and let $t$ be a factor of $R$. Then $FA^{t^k}R$ all
represent one fibration. If the groups of the actual disk pieces
$FA^{t^k}$ take infinitely many isomorphism types, the native three-piece
systems give infinitely many arbitrary-ambient orbits. Indeed the
other neck has the FIXED group pair
$\{\pi_1(F),\pi_1(AR)\}$; cancel it from the unlabelled multiset,
then cancel the fixed $\pi_1(R)$ from the remaining unordered pair.
This recovers the varying side group even when a neck interchange
would otherwise be possible. The Matsumoto calculation supplies all
the hypotheses explicitly, including prime summands and varying groups.

## 6. Dependencies and scope

- The [central-factor mechanism](MATSUMOTO_FULL_MONODROMY_STABILIZATION.md#2-uniform-absorption-theorem)
  is standard, as in Auroux Lemma 6. The present proof uses only the
  tailored single factor $4$, not that report's full-generation theorem.
- Baykur--Korkmaz [Section 3.3](https://arxiv.org/html/1510.00089v2#S3.SS3)
  supplies the abelian Matsumoto quotient; [Proposition 9](https://arxiv.org/html/1510.00089v2#S3.SS4)
  supplies type-$(6,2)$ indecomposability. Their Proposition 6 gives
  minimal symplectic total space for this nontrivial fiber sum.
- The actual two-boundary lift and the standard sectioned
  monodromy/fibration correspondence are the same source-dependent
  geometric inputs retained in the mathematical specification.
- Neither the all-$W_n$ classification nor the new drilled-interface
  lemma is an input. No claim of unstabilized $W_n$ smooth constancy
  has been restored. This $Y$ is not asserted isomorphic to either
  simply connected $X_2$ or $X_4$ from the cyclic-tail report.
- This theorem counts displayed embedded systems in one fibration;
  it does not classify all systems, all three-block gluings, or the
  smooth structures of their capped multi-block sides. No novelty
  conclusion is inferred from this calculation.
- No production code, registered certificate, test or Lean theorem was
  changed. Exact source matrices and unit eliminations support the
  algebra. The ambient argument is an ordinary topological proof,
  not a consequence of a test count or the existing Lean build.

## 7. Fresh finite controls, secondary to the proof

An independent standard-library Artin replay of the full 24-factor
tuples checks (2) at $k=1$ and $k=-1$: EACH uses 328 elementary
Hurwitz moves, checks every local and whole ordered product, and
reaches the exact raw $FR_0R_*$ endpoint. The $R_*$ factor at zero-based
position one is literally $4$. The diagnostic uses the existing
independent replayer, not a homological quotient, and was observed
terminal success. It is not a saved standalone move certificate.

Separate exact integer controls checked all single-, two- and
three-block group matrices at 21 values $r=2,\ldots,20,100,1000$,
including $r=5$. All eight combinations of neck interchange and
independent side interchanges preserve the stated multiset. These
are falsification controls; the all-integer proof is the unit
elimination and central-factor argument above.

No source code or tests changed. The previous terminal checkpoint of
2,145 Python tests, all 57 selected non-search targets and the
3,017-job Lean build is therefore an UNCHANGED-CODE checkpoint,
not a new formal verification of this geometric theorem. The 79-file
publication package passed its manifest check and was left unchanged.
