# The proper-cocore obstruction to the submitted Matsumoto barbell

Date: 2026-09-06 (Pacific). Claim level: `exact_external` for the ordinary
argument using the stated Budney--Gabai input; not a Lean proof.

## Exact relative category

Let $B=(S^2\times D^2)\natural(S^2\times D^2)$, with oriented cuff
spheres $P_1,P_2$ and proper normal cocore disks $T_1,T_2$. Choose
$P_i\cdot T_j=\delta_{ij}$. All diffeomorphisms and isotopies in this
statement fix a collar of $\partial B$ pointwise. This is the category
needed to implant the map by the identity outside $B$.

The source's cocores $E_i$ are denoted $T_i$ here to avoid confusing them
with the exceptional sections in the Matsumoto construction.
[Budney--Gabai, Definition 5.1, Construction 5.3, and Lemmas 5.2/5.5](https://arxiv.org/html/1912.09029)
give

$$H_2(B)=\mathbb Z[P_1]\oplus\mathbb Z[P_2],\qquad
H_2(B,\partial B)=\mathbb Z[T_1]\oplus\mathbb Z[T_2],$$
$$[\beta(T_1)-T_1]=[P_2],\qquad
[\beta(T_2)-T_2]=-[P_1].\tag{1}$$

The source computes (1) in $H_2(B,\partial T_1\cup\partial T_2)$.
Since the union of these boundary circles has zero second homology,
$H_2(B)$ injects into that group. Thus (1) specifies nonzero absolute
difference classes, not just formal relative expressions.

## Lemma: no preserved proper disk of nonzero class

For any nonzero integer $q$, no representative of $[\beta^q]$ relative
to $\partial B$ preserves a proper disk $K\subset B$ with
$[K]\ne0\in H_2(B,\partial B)$, even setwise.

**Proof.** For $f\in\operatorname{Diff}(B\operatorname{ rel}\partial B)$,
define

$$V_f:H_2(B,\partial B)\longrightarrow H_2(B),\quad
V_f[Z]=[f(Z)-Z].$$

This is well-defined: the difference is an absolute cycle, and replacing
$Z$ by $Z+\partial U+V$ with $V$ supported in the boundary changes that
cycle by $\partial(f(U)-U)$. Boundary-relative isotopy leaves it unchanged.
Equation (1) gives

$$V_\beta=J_0=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.$$

The source barbell acts trivially on $H_2(B)$. The chain identity
$fg(Z)-Z=f(g(Z)-Z)+(f(Z)-Z)$ therefore implies
$V_{\beta^q}=qJ_0$, also for negative $q$. This map is injective for
$q\ne0$. A disk preserved setwise has its orientation preserved, because
its boundary is fixed pointwise; its difference class is consequently
zero. This contradicts injectivity. $\square$

In particular, a disk meeting only $P_i$ in one transverse point of sign
$\epsilon$ has class $\epsilon[T_i]$ and nonzero variation. Its position,
the sign of the intersection, or replacing the barbell by its inverse
does not remove the obstruction.

## The four disks in the failed proof

Section 5, equation (12), of the withdrawn
[extension proof](MATSUMOTO_EXTENSION_HARDENED.md) requires

$$\Sigma\cap B=P\sqcup K_+^N\sqcup K_+^S\sqcup K_-^N\sqcup K_-^S.$$

Here $P$ is the active pair of pants. Each $K_\pm^{N,S}$ is an entire
proper disk component, with its own boundary circle on $\partial B$.
The two $+$ disks cross the first cuff once each and miss the second;
the two $-$ disks cross the second cuff once each and miss the first.
The individual signs may differ; each individual relative class is
nonzero. Cancellation of their *sum* would not make any disk invariant.

A boundary-fixed map preserving $\Sigma\cap B$ must preserve each of
these disks individually: their boundary circles are fixed and distinct,
and no disk can be exchanged with the pair-of-pants component. The lemma
therefore also rules out setwise preservation of this whole surface by a
nonzero barbell power.

## Why cuff straightening does not help

A proper disk goes from its transverse cuff intersection all the way to
$\partial B$. A small tubular neighborhood of the cuff contains only
the local disk germ, not this full proper component. Straightening the
normal derivative can fix that germ while the remaining annular part
still moves. An isotopy relative to $\partial B$ cannot change $V_f$.
Thus it cannot enlarge this fixed germ to a fixed whole disk.

The false step is precisely the assertion that the four proper disks
lie in inactive fixed neighborhoods after polar/cuff straightening.
The subsequent assertion that the implanted barbell is a map of
$(Y,\Sigma)$, and hence the composition with the $B_0^2$ correction,
does not follow. This obstruction concerns a specified local map and
relative category, not every diffeomorphism of $(Y,\Sigma)$.

The lemma has been established before considering repairs. Its hypotheses
will remain explicit when passing to larger neighborhoods, different
surface intersection patterns, or corrections that cross $\partial B$.
