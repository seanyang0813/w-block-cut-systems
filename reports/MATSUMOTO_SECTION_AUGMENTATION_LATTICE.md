# The section marking is a primitive augmentation-lattice embedding

Date: 2026-10-21 (local). Status: `exact_external`: an ordinary algebraic
reduction, a geometric explanation under the existing source conventions,
and separate integer replay. Source geometry and ordinary arguments await
specialist review. No section-preserving comparison has been proved.

## 1. Strongest result

Keep the ACTUAL canonical section exteriors from the
[drilling report](MATSUMOTO_SECTION_EXTERIOR_GATE.md). Set
$G=C_3^2$, $\Lambda=\mathbb Z[G]$, $N=\sum_{g\in G}g$, and

\[
M_s=\pi_2(Z_s),\quad R=j_sH_2(\widehat Y;\mathbb Z),\quad
K_s=M_s/R,\qquad s=0,-3.
\]

We identify the two native boundary modules through their previously fixed
labels. The integer form on $K_s$ is unimodular by the earlier
[actual covered-fiber argument](MATSUMOTO_COVERED_FIBER_PAIRING_AUDIT.md).
The section projection $\mu_s:M_s\to\Lambda$ satisfies

\[
\mu_s(f_s)=-N,\qquad \mu_s(j_s r_i)=0\quad(1\leq i\leq20),
\]

where $f_s=j_s r_0$ is the native positive fiber. Thus $\mu_s$ induces
a surjection $\bar\mu_s:K_s\to\Lambda/\mathbb ZN$.

**Section-marking theorem.** Its adjoint is a primitive $G$-equivariant
embedding

\[
\boxed{\iota_s:(I,-2\langle\ ,\ \rangle)\hookrightarrow K_s,
\qquad I=\ker(\epsilon:\Lambda\to\mathbb Z).}
\]

Here $\langle\ ,\ \rangle$ is the coefficient dot product. As an integer
lattice the domain is $-2A_8$: in the basis $g-1$, $g\ne1$, its Gram
matrix is $-2(I_8+\mathbf1\mathbf1^T)$, with diagonal $-4$ and off-diagonal
$-2$. The labels and augmentation action are part of the embedding data.

For any EXISTING $G$-linear paired isometry $L:M_0\to M_{-3}$ fixing the
native boundary, the following are equivalent:

\[
\bar L\iota_0=\iota_{-3}
\quad\Longleftrightarrow\quad
\text{$L$ can be corrected by a fiber-valued radical shear to satisfy}
\quad\mu_{-3}L'=\mu_0.
\]

The correction retains the native boundary, the form and the ENTIRE
quotient action $\bar L$. This is a theorem about the paired integer
lattices, not about the relative first $k$-class or realization by maps.

**Not established:** existence of an $L$ matching the two embeddings.
The previous unmarked global theorem does not supply this extra condition.
In particular there is no disk-equivalence or disk-inequivalence theorem.

## 2. The adjoint construction and an integral primitivity proof

Order the nine native deck labels with identity first. Define

\[
D:\Lambda\longrightarrow\mathbb Z^8,\qquad
D(a)_g=a_g-a_1\quad(g\ne1).
\]

Its kernel is $\mathbb ZN$, and it is onto. Because $D\mu_s$ annihilates
$R$, unimodularity of $K_s$ gives unique quotient classes $w_{s,g}$ with

\[
B_s(w_{s,g},v)=\mu_s(v)_g-\mu_s(v)_1.
\tag{1}
\]

Choose lifts of these classes to $M_s$. In actual coordinates this is the
integer identity $B_sW_s=(D\mu_s)^T$. The new certificate exhibits eight
lifts with maximum coefficient six in EACH actual model. The checker
verifies this identity directly, not by repeating the adjoint solve.

Primitivity is integral, not just a rank calculation. The section projection
has the right inverse already checked in the drilling report. Hence there
are classes $y_h\in M_s$ with $D\mu_s(y_h)=e_h$, giving
$B_s(w_{s,g},y_h)=\delta_{gh}$. These pairing covectors vanish on $R$ and
give an integer left inverse for the embedding into $K_s$. The quotient by
its image is therefore torsion-free. In the chosen native basis the eight
$y_h$ are simply columns $117,\ldots,124$.

Deck equivariance is equally explicit:

\[
a\,w_{s,g}=w_{s,ag}-w_{s,a}\quad\text{in }K_s,
\qquad w_{s,1}=0.
\]

The replay checks every one of the nine native actions, modulo the ACTUAL
marked radical, not merely equality of abstract Gram matrices.

## 3. Why the Gram matrix is geometrically forced

Cap $Z_s$ by its native trivial regular-fiber piece, obtaining $X_s$. Its
canonical section has square $-2$. In the nine-sheeted universal cover of
$X_s$ it lifts to nine disjoint section spheres $S_g$, each of square $-2$.
The closed fiber $F$ is primitive, since $F\cdot S_g=1$.

The closed unimodular lattice identifies
$F^\perp/\mathbb ZF$ with $K_s$: cutting off the regular-fiber piece kills
the boundary sweeps, and quotienting by the fiber removes the last radical
direction. The differences $S_g-S_1$ belong to $F^\perp$ and pair with
cycles in $Z_s$ by the corresponding differences of section intersections.
Thus, up to the common normal-orientation sign in $\mu_s$, they give the
classes in (1). In either common sign convention,

\[
(S_g-S_1)\cdot(S_h-S_1)=-2(\delta_{gh}+1).
\]

This is a conventional geometric explanation, not an inference from equal
computer matrices. The source/handle identification is the one audited in
the drilling report. The new exact matrices independently check the formula
for both actual encodings; they do not construct the section spheres.

## 4. Exact reduction of the extra comparison condition

Suppose $L$ is a native-boundary-fixed paired isometry. By (1) and
nondegeneracy of $K_{-3}$,

\[
\bar L\iota_0=\iota_{-3}
\quad\Longleftrightarrow\quad
D\mu_{-3}L=D\mu_0.
\tag{2}
\]

When (2) holds, $\Delta=\mu_{-3}L-\mu_0$ has image in $\mathbb ZN$.
Write it uniquely as $\Delta(v)=N\eta(v)$. Its coefficient $\eta$ is an
INTEGRAL invariant covector, and $\eta j_0=0$ because the two maps agree
on the native boundary. Put

\[
\boxed{L'(v)=L(v)+f_{-3}\eta(v).}
\]

Since $\mu_{-3}(f_{-3})=-N$, this gives $\mu_{-3}L'=\mu_0$. The added
term is radical-valued, so the form is unchanged. It vanishes on $j_0R$
and is $G$-linear. Moreover
$L'=L(1+f_0\eta)$, and $(f_0\eta)^2=0$ since $\eta(f_0)=0$.
Thus $1-f_0\eta$ is the exact inverse of the shear. This proves both
invertibility and retention of the quotient action. The converse follows
immediately from (1), since a radical shear changes no quotient class.

Matching the embeddings does NOT mean that every map matching them already
preserves $\mu$. The replay constructs a nonzero invariant covector
$\eta(v)=B_s(\sum_a a e_0,v)$ in each actual model. The automorphism
$1+f_s\eta$ fixes the native boundary and the whole quotient, but changes
$\mu_s$ by $-N\eta$. This concrete countercontrol shows why the fiber
correction is a real step, not an omitted equality.

No claim that this shear preserves the previously chosen relative first
$k$-class, boundary homotopy, or geometric disk data is made. Those would
be further hypotheses to check in a realization argument.

## 5. Independent explanation of the exterior discriminant

Let $V_s=\iota_s(I)\subset K_s$. Since $V_s$ is primitive and $K_s$ is
unimodular, its orthogonal complement $C_s=V_s^\perp$ has the same finite
abelian discriminant group as $V_s$. This is the usual integral gluing
argument: the finite quotient of $K_s/(V_s\oplus C_s)$ projects injectively
to both dual quotients, and unimodularity makes both projections onto.
No uniqueness of embeddings or of complements follows from this fact.

Also, integrally,

\[
\ker\mu_s/(R\cap\ker\mu_s)\cong C_s.
\]

Indeed a quotient class lies in $C_s$ exactly when its lift has $\mu_s$
in $\mathbb ZN$; an integer multiple of the fiber corrects that lift into
$\ker\mu_s$. The kernel of this lift map is precisely the intersection
with $R$, which consists of the twenty native boundary sweeps.

Consequently the exterior's reduced lattice has rank $96$ and discriminant

\[
\boxed{A_{C_s}\cong(\mathbb Z/2)^7\oplus\mathbb Z/18,
\qquad |\det C_s|=2^8\cdot9=2304.}
\]

The eight-dimensional Gram diagonalization is separately replayed. This
recovers the torsion in the preceding OPEN-BOOK boundary computation
without trying to take a dense Smith form of the $116$-dimensional
degenerate exterior matrix. The ordinary discriminant/duality argument
bridges these checked lattice identities to boundary homology; Python is
not proving that geometric bridge.

## 6. What the reduction does and does not settle

The missing paired comparison is now a labeled EMBEDDING ORBIT problem,
not comparison of two abstract copies of $-2A_8$. In particular, a
Gram-preserving permutation of the eight generators need not preserve
the actual section adjoints; the independent checker rejects that case.

Rationally the augmentation module has no fixed part and is one
$\mathbb Q(\zeta_3)$-line in each of the four nontrivial character
components. The previous normalized quotient spaces have Hermitian rank
$12$ and signature $(2,10)$. Removing the marked negative line leaves
rank $11$ and signature $(2,9)$ in each component, with the fixed part
unchanged. This is a rational calculation, NOT an integral orbit theorem.

**Next gate:** compare the LOCAL marked embeddings, especially at two and
at the conductor prime three, and determine the conductor-level image of
their stabilizers. The previous full-unitary approximation proof did not
fix these lines. It cannot be copied without checking the new integral
stabilizer and its determinant/congruence-kernel hypotheses. Even a positive
paired-lattice result would still leave relative-$k$ and geometric
realization checks, with the drilled boundary torsion kept explicit.

## 7. Reproduction and scope

```bash
uv run python reports/diagnostics/matsumoto_section_lattice.py
uv run python reports/diagnostics/matsumoto_section_lattice_replay.py
```

The producer emits the deterministic
[witness](diagnostics/matsumoto_section_lattice_witness.json). The
[independent replayer](diagnostics/matsumoto_section_lattice_replay.py)
does not import that producer or use a new adjoint/inverse/Smith solver.
It does share the earlier exact source constructor, whose disclosed
28-unit-minor construction uses its earlier audited inverse routine.
The [log](diagnostics/matsumoto_section_lattice_replay_log.json) records
eight rejection controls, including a wrong-label witness with the SAME
abstract Gram matrix, and accepts a genuinely different radical-shifted
lift. It verifies the actual adjoint, primitivity, all nine native actions,
the small Gram diagonalization and the nontrivial fiber-shear control.

These certificates establish the algebraic inputs, not an isometry between
the two embeddings, a relative first-$k$ calculation, a diffeomorphism or
an ambient disk equivalence. No new Hurwitz search, frozen publication,
remote repository or Lean geometric claim is involved.

**Subsequent arithmetic result:** the
[normalized section comparison](MATSUMOTO_NORMALIZED_SECTION_COMPARISON.md)
now matches the labeled embeddings AND full section projection globally
over the maximal order, retaining a newly checked fixed $C_3$ residue.
It gives actual prime-local marked comparison away from three. Descent
to the original $\mathbb Z_3[G]$ lattice remains an open finite conductor
orbit problem. Thus the original integral and geometric limitations here
remain in force, while the normalized embedding orbit is now settled.
