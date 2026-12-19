# The original section-marked paired diagrams agree modulo three

Date: 2026-10-21 (local). Status: `exact_external`: an actual finite-field
matrix certificate with independent replay, plus an elementary marked
polar lemma. The source/geometry conventions remain subject to specialist
review. This is NOT a $\mathbb Z_3$ comparison, integral descent, relative
first-$k$ calculation, or geometric disk-equivalence theorem.

## 1. Result for the original, unnormalized models

Keep the ACTUAL native $125$-dimensional cycle models of $Z_0,Z_{-3}$,
their $G=C_3^2$ action, intersection matrices $B_s$, boundary marks $j_s$
with twenty-one columns, and complete section projections $\mu_s$ with
nine rows. All data in this report is reduced modulo THREE, not normalized
over the maximal order.

**Finite-field theorem.** There is an invertible matrix $A$ over $\mathbb F_3$
such that

\[
\boxed{
Ag_0=g_{-3}A\ (g\in G),\qquad Aj_0=j_{-3},\qquad
A^TB_{-3}A=B_0,\qquad \mu_{-3}A=\mu_0.}
\]

All nine native deck labels, all twenty-one boundary classes and all nine
section coordinates are fixed in the asserted sense. No global conjugation,
character permutation or change of section labels is hidden in the theorem.
The [witness](diagnostics/matsumoto_mod3_section_paired_witness.json)
contains $A$, its inverse, and the two intermediate matrices below.

The actual exterior modules $\ker\mu_s$ have dimension $116$. Restriction
of $A$ gives an isometry of their actual mod-three intersection diagrams,
with the twenty inherited native boundary sweeps fixed. This is a finite
paired-module assertion, NOT a boundary-pair homotopy or disk theorem.

Consequently no invariant of THIS complete marked $\mathbb F_3[G]$ paired
diagram can distinguish the two examples. This does not concern additional
mod-three topological operations or relative Postnikov data that are not
part of that diagram.

## 2. The elementary marked polar lemma

Let $B_0,B_1$ be symmetric forms over $\mathbb F_3$, possibly degenerate.
Suppose $L$ is an invertible equivariant linear map retaining specified
boundary and section marks. Suppose an equivariant endomorphism $C$ of the
source satisfies

\[
B_0C=L^TB_1L,\qquad Cj_0=j_0,\qquad \mu_0C=\mu_0,
\qquad C^{3^a}=1.
\]

The first equality implies $C^TB_0=B_0C$. Put
$R=C^{(3^a-1)/2}$. Then $R$ is self-adjoint for $B_0$, fixes both marks,
and $R^2C=1$. Therefore

\[
(LR)^TB_1(LR)=R^TB_0CR=B_0R^2C=B_0.
\]

Thus $A=LR$ is a paired, equivariant, boundary- AND section-preserving
isomorphism. Nondegeneracy of $B_0$ is not required. If $C=1+N$ with
$N$ nilpotent, a sufficiently large power $3^a$ supplies the hypothesis.
One can equivalently use the finite inverse-square-root binomial polynomial.

**The mark constraint on $C$ is essential.** Solving only for a marked
linear $L$, followed by an unconstrained polar correction, need not retain
the section projection. The second linear system must retain it as well.
The lemma does not assert that either constrained linear system is always
solvable; here their actual solutions are exhibited and replayed.

## 3. The actual two linear systems and finite correction

The source module has sixteen generators over $\mathbb F_3[G]$, represented
by a surjective $125\times144$ orbit matrix with nineteen relation columns.
Images of those generators give $16\cdot125=2000$ scalar unknowns.

First solve the complete linear constraints for a map $L$ retaining the
native boundary and $\mu$, and carrying the eight section adjoints to their
target classes modulo the actual radical. Retain a known paired action
only on the nondegenerate FREE projective top, not the whole old core top.
The chosen deterministic solution has rank $125$. The producer's equation
matrix has rank $787$, leaving $1213$ free coefficients.

Next solve the complete linear constraints
$B_0C=L^TB_{-3}L$, equivariance, $Cj_0=j_0$, and $\mu_0C=\mu_0$.
The producer's coefficient rank is $1764$, with nullity $236$.
Its chosen solution has

\[
\boxed{(C-1)^{10}=0,\quad (C-1)^9\ne0,\quad C^{27}=1.}
\]

Hence $R=C^{13}$ and $A=LC^{13}$. The producer uses a binomial root;
the independent checker instead uses repeated-squaring exponentiation and
verifies $R^2C=1$ and the final product $A=LR$ directly. It also checks
that $C$ has exact order $27$.

The coefficient ranks describe discovery and are NOT independently
recomputed by the replayer. The exhibited matrices and all identities in
the theorem are independently checked. No random choice, neighboring-word
search or claim that reachability implies a stronger theorem is used.

## 4. Why the earlier failed attempt was not an obstruction

Forcing the ENTIRE previous paired comparison's top action made the
conditional marked linear system inconsistent. Removing that prescribed
top gave a consistent affine system, but its zero-free-coefficient solution
had rank $71$ and did not produce a unipotent adjoint. Neither observation
was inequivalence or nonexistence of other maps.

Retaining only the paired free-projective top allowed the actual core
action to change. It produced the invertible $L$ and marked unipotent $C$
above. This is a concrete reason not to freeze a convenient old quotient
representative when adding a new mark.

Before construction, intrinsic augmentation-height profiles also agreed:
the dimensions of $J^aK$ were $104,90,64,30,8,0$ and the marked-augmentation
intersections had dimensions $8,8,6,3,1,0$. The marked socle had height four.
Here $J$ is the augmentation ideal of $\mathbb F_3[G]$ and $K=M/jR$.
These were preliminary diagnostics, not a proof of equivalence. The full
matrix theorem now supersedes the need to search further within invariants
of this same finite marked diagram.

## 5. Independent replay and rejection controls

```bash
uv run python reports/diagnostics/matsumoto_mod3_section_polar.py
uv run python reports/diagnostics/matsumoto_mod3_section_paired_replay.py
```

The [independent replayer](diagnostics/matsumoto_mod3_section_paired_replay.py)
imports none of the new marked-linear, projective-decomposition, adjoint
or binomial-root producer. It reconstructs the actual cycle basis, native
form, boundary and section maps from earlier audited exact source/Fox data.
Those source primitives remain a disclosed dependency, not independently
reproved geometry.

The [replay log](diagnostics/matsumoto_mod3_section_paired_replay_log.json)
records nine invalid-witness rejections. In particular the OLD valid paired
map is rejected SPECIFICALLY because it changes the section projection,
not because of a different schema or missing construction stage. A genuinely
different valid map, obtained by a section-preserving zero-section-image
radical shear, is accepted. This checks semantics rather than byte identity.

Both inverse products, all nine deck actions, the full pairing, all marks,
both intermediate stages, exact nilpotence/order, the independent root,
and the $116$-dimensional exterior restriction are checked. These are matrix
replay logs, not elementary Hurwitz move logs or geometric certificates.

## 6. Remaining arithmetic and geometric gates

The [global normalized section theorem](MATSUMOTO_NORMALIZED_SECTION_COMPARISON.md)
already supplies an exact comparison away from three and over the maximal
order at three. The result here supplies the FIRST exact original-order
residue comparison at three. It does NOT show that this particular map
lifts modulo nine, that some lift exists, or that the finite conductor
submodules lie in the same full marked stabilizer orbit.

**Next named target:** lift with $\mu$ and the boundary retained to a higher
power of three. Using the sixteen generator images makes both module
relations and marks linear. At each next digit, pairing equations are also
linear in the correction:

\[
L_0^TB_1X+X^TB_1L_0
 =-\frac{L_0^TB_1L_0-B_0}{3^a}\pmod3.
\]

Source/target operators and relations must be lifted too; this is not a
formula using only their residue matrices. An inconsistent lift system
would obstruct THAT prescribed residue map, not every possible residue
map. Even successful finite lifts would need a justified precision bound
or a genuine lifting theorem before a $\mathbb Z_3$ claim. Relative first
$k$-classes and geometric disk equivalence remain later separate gates.
