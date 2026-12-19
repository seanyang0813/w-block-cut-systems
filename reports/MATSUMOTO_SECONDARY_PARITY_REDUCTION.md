# Secondary parity reduction

Date: 2026-10-21 (local). Status: `exact_external`: exact integer and
finite-field controls, elementary Hermitian-form algebra, and an ordinary
application of a published finite-group realization theorem. Source
geometry and the ordinary argument still require specialist review.
This is NOT vanishing of the secondary orbit or a full boundary-pair,
section-preserving, smooth or ambient equivalence.

**Subsequent result:** the
[cohomological even-transport argument](MATSUMOTO_RELATIVE_HOMOTOPY_EQUIVALENCE.md)
now removes the remaining EVEN orbit for this actual pair and obtains a
boundary-relative homotopy equivalence. The present report proves only
the parity stage; its failed shortcut audit remains correct. Its
previously stated even-stage frontier is superseded, not a current
claim that the even realization is still unknown.

## 1. Strongest statement

For the actual native pair $Z_0,Z_{-3}$, first choose primary-zero maps
as in the [relative-pairing argument](MATSUMOTO_PRIMARY_RELATIVE_PAIRING.md).
Further permitted primary-preserving adjustments can make their secondary
Hermitian form ALGEBRAICALLY EVEN:

\[
\boxed{b(c'_0,c_1)=q+q^*\quad\text{for some sesquilinear form }q.}
\]

The domain of this form is
$S=H^2(Y;\Lambda)\cong H_1(\widehat Y;\mathbb Z)=N$, via boundary
Poincare duality, with $\Lambda=\mathbb Z[C_3^2]$.
Do not confuse this cohomology module with $H_2(\widehat Y)$; their
module TYPES agree here, but the native duality markings are distinct.

We do NOT show that this algebraic half $q$ is realized by an allowed
boundary homotopy. Hence the remaining EVEN secondary form may or may
not represent zero in the geometric orbit. Its actual value and that
realization image are still uncomputed.

## 2. The complete parity target has dimension five

The global integer boundary split gives

\[
N\cong\Lambda^2\oplus\mathbb Z^3.
\]

For finite $G$, evaluation identifies $H^1(Y;\Lambda)$ with
$\operatorname{Hom}_\Lambda(N,\Lambda)$. The parity target of
[Conway--Kasprowski, Notation 11.1](https://arxiv.org/pdf/2510.18836)
is the image after augmentation modulo two. It is all of

\[
I^1(Y;\Lambda)=\operatorname{Hom}_\Lambda(N,\mathbb F_2)
\cong(\mathbb F_2)^5.
\]

Indeed, a free generator can map to $1\in\Lambda$, while a trivial
generator can map to the norm $N_G=\sum_g g$. Its augmentation is
$9\equiv1\pmod2$. Thus every one of the five parity characters lifts.

In the standard free-plus-trivial coordinates, integer characters
$\ell_1,\ldots,\ell_5:N\to\mathbb Z$ are the augmentations of the two
regular summands and the three trivial coordinate functions. Their
matrix has an INTEGER identity minor at columns $0,9,18,19,20$.
This proves independence over $\mathbb F_2$; rank over $\mathbb F_3$
would not be an adequate parity check.

## 3. An actual invariant odd vector realizes every parity change

In BOTH actual rank-125 source cycle lattices the vector

\[
w_s=N_G e_0
\]

is fixed by all nine native deck transformations and satisfies

\[
B_s(w_s,w_s)=-729,\qquad
\lambda_s(w_s,w_s)=-729\,N_G.
\]

These are exact INTEGER identities, not rational or sampled norms.
The scalar norm is odd. For any desired parity character $f$, choose
an integer lift $\ell:N\to\mathbb Z$ using the five characters above
and put

\[
\varphi(x)=\ell(x)w_0:N\longrightarrow M_0.
\]

This is $\Lambda$-linear because $w_0$ is invariant. The associated form
on $S$, via boundary duality, has diagonal identity-coefficient parity
$\ell(x)^2\equiv f(x)\pmod2$. Thus it produces EVERY possible parity
character, not merely a tested sample.

Now apply [Conway--Kasprowski, Theorem 11.2, finite-group clause](https://arxiv.org/pdf/2510.18836).
Its module hypothesis is exactly the newly verified free-plus-trivial
boundary type. The theorem preserves the primary-zero condition and
changes the secondary parity by the character of this pulled-back form.
Choose that character to equal the current secondary parity. The new
secondary form is therefore weakly even.

The adjustment may change the particular global paired $\pi_2$ map by
the radical shear in that theorem. It retains the native boundary mark;
its quotient action on $M/jR$, and hence the prescribed fixed quotient
action, is unchanged. We do not claim the earlier particular boundary
homotopy or the earlier particular $L$ already has zero parity.

## 4. Weakly even is algebraically even for this boundary module

Represent a Hermitian form on
$S\cong\Lambda^2\oplus\mathbb Z^3$ by a five-by-five generator matrix.
If either generator is trivial, its matrix entry lies in $\mathbb ZN_G$.
Choose every strictly upper-triangular entry of a sesquilinear half to
equal that of the given form and every lower entry to be zero.

For a free diagonal, its coefficients at $g$ and $g^{-1}$ agree. There
are no nonidentity elements of order two. Choose one term from each
inverse pair and half the identity coefficient, which is integral by
weak evenness. For a trivial diagonal, half its even coefficient of
$N_G$ is likewise allowed. These choices respect all module relations
and give the original form as $q+q^*$.

Consequently the algebraic quotient of Hermitian forms by such even
forms is exactly $(\mathbb F_2)^5$, and Section 3 removes all of it by
ACTUAL permitted primary-preserving changes. This algebraic statement
is not a realization theorem for the remaining sesquilinear half.

## 5. Why the convenient even-form shortcut is unavailable

There is an important notation correction. Visual inspection of the
original PDF, pages 36--37, confirms that the realization alternative in
[Theorem 9.4](https://arxiv.org/pdf/2510.18836) concerns HOMOLOGY

\[
H_2(B;\Lambda)=M,
\]

not its cohomological dual $H^2(B;\Lambda)\cong M^\vee$. Flattened PDF
text had obscured the subscript. The relevant test below uses $M$.

The theorem's two sufficient module alternatives are projectivity, or
for finite $G$, augmentation ideal plus free summands. Both fail here.
Three dimension shifts in the ACTUAL augmented cellular extension give

\[
H^1(G;M)\cong H_1(G;\mathbb Z)\cong(C_3)^2.
\]

It is nonzero, so $M$ is not projective. For the augmentation ideal
$I=\ker(\Lambda\to\mathbb Z)$,

\[
H^1(G;I\oplus\Lambda^{13})\cong\mathbb Z/9,
\]

from the invariant augmentation image $9\mathbb Z$.
Therefore $M\not\cong I\oplus\Lambda^{13}$; the rank 125 forces 13
if that module type were to hold.

There is also an exact finite check: $M/3M$ has fixed dimension 15,
whereas $(I\oplus\Lambda^{13})/3$ has fixed dimension 14. The dual
module has fixed dimension 16, but that is a SEPARATE diagnostic, not
the module in Theorem 9.4. No inference from failure of this sufficient
hypothesis to failure of realization itself is made.

The cohomological-dimension assumptions in the paper's convenient
odd/even vanishing corollaries also fail for this nontrivial finite
group. It remains possible that a direct argument realizes the needed
even half; it is not established by these corollaries.

## 6. Exact controls and next target

The [diagnostic](diagnostics/matsumoto_secondary_parity_gate.py) first
replays the global integral boundary frame, then checks the two actual
fixed vectors and ALL nine group-ring norm coefficients, the integer
identity minor for five parity characters, and the two DIFFERENT
homology/dual fixed-dimension calculations over $\mathbb F_3$.
It uses exact integer and finite-field arithmetic, with an ordinary
argument for the geometric realization. It is not an independent
certificate of a secondary orbit calculation.
The [deterministic diagnostic log](diagnostics/matsumoto_secondary_parity_gate_log.json)
records the corrected homology/dual distinction and both source parameters.

```bash
uv run python reports/diagnostics/matsumoto_secondary_parity_gate.py
```

The useful next target is the ACTUAL image of realizable even changes,
or a direct calculation of the even secondary class for a justified
primary-zero choice. Another parity calculation, or blindly applying
an augmentation-plus-free theorem, would not settle that question.
Full boundary-relative homotopy, proper-section-disk, smooth and ambient
equivalence remain open.
