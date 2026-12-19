# An exact obstruction to factor-word absorption before capping

Date: 2026-10-20. Ordinary proof plus independent exact word checks.
Claim level `exact_external` uses the retained source words and the
branched-cover conventions. Not a complete Lean formalization. This is
**not** a sectioned Hurwitz classification or a novelty assertion.

**Subsequent resolution (same day):** the
[positive capping-kernel theorem](MATSUMOTO_CAPPING_KERNEL_STABILIZER.md)
now proves that the entire braid capping kernel lies in the full
pure-Hurwitz stabilizer. The length-100 residual below belongs to the
factor subgroup, and all $FF^{u^n}$ are pure-Hurwitz equivalent to $FF$.
The small double-coset proposition remains correct. Statements below about
what this quotient audit alone did not establish retain that historical
scope; they are not current unresolved claims about this particular example.

## 1. The precise result

Keep the source-locked two-boundary Matsumoto lift

$$ F=(a,B_1,b,c)^2,\qquad j=aB_1bc=\Delta_6,\qquad
   c=(21)^6,\quad d=(43)^6. $$

Let $\widetilde H=\langle a,B_1,b,c\rangle
=\langle a,b,c,j\rangle$ in raw $B_6$, or equivalently its injective
branched-cover image in $\Gamma_2^2$. Define

$$ r=[j,c]=(45)^6(21)^{-6},\qquad u=drd^{-1}. $$

> **Proposition.** For every pair of integers $m,n$,
> $$\widetilde H u^m\widetilde H
>       =\widetilde H u^n\widetilde H\quad\Longleftrightarrow\quad m=n.$$
> All these gluing maps cap to the identity in $\Gamma_2$.

Thus infinitely many distinct **factor-subgroup double cosets** collapse
to the single identity double coset after capping. In particular $u^n$
is not a word in the original lifted factors for $n\ne0$.

The full factorization stabilizer
$\widetilde{\mathcal A}_F=\{g:F^g\sim_HF\}$ can be larger than
$\widetilde H$. Distinct $\widetilde H$ double cosets do not establish
distinct $\widetilde{\mathcal A}_F$ double cosets, and neither statement
alone classifies a complete two-block tuple without block recognition.

## 2. A small exact quotient

Take the based sphere Artin action, retaining the point at infinity as
basepoint, on

$$ P=\pi_1(S^2\setminus\{1,\ldots,6\},\infty)
  =F(x_1,\ldots,x_5),\qquad x_6=(x_1\cdots x_5)^{-1}. $$

This is a quotient of the usual disk Artin action; the disk full twist
acts trivially here. Only a representation obstruction is used: no
faithfulness assumption is needed for the double-coset implication.

The coinvariant quotient for $j$ is

$$ Q=P/\langle\!\langle x^{-1}j_*(x):x\in P\rangle\!\rangle
    \cong F(X,Y)*C_2(t). $$

The quotient map is explicitly

$$\begin{array}{c|ccccc}
x_i&x_1&x_2&x_3&x_4&x_5\\\hline
\psi(x_i)&X&Y&Y^{-1}X^{-1}t&tY^{-1}X^{-1}&XYX^{-1}.
\end{array}$$

Here is a direct presentation check, not a guessed quotient. The fifth
and fourth equations $x_i=j_*(x_i)$ eliminate $x_5,x_4$ as

$$x_5=x_1x_2x_1^{-1},\qquad
  x_4=x_1x_2x_3x_2^{-1}x_1^{-1}.$$

The first equation gives $(x_1x_2x_3)^2=1$. Set
$X=x_1,Y=x_2,t=x_1x_2x_3$. Substitution in all five equations verifies
that the second and third impose no further relation. This proves the
displayed presentation in both directions.

Crucially the literal source actions satisfy

$$\psi\circ a_* =\psi\circ b_* =\psi\circ c_*
       =\psi\circ j_* =\psi. \tag{1}$$

These are five-generator identities in a free product, checked by direct
Artin substitution and independently by the alternative implementation.
They are not claims that $j$ is central before capping. Equation (1)
also implies that $Q$ is the universal coinvariant quotient for the
entire $\widetilde H$ action, since that group contains $j$.

## 3. The nonabelian witness and the all-integer proof

The based action of $r$ is inner conjugation by
$\gamma_r=(x_1x_2x_3)^{-2}$. Naturality gives
$u_* =\operatorname{Inn}(d_*(\gamma_r))$.
Write $v=\psi(d_*(x_1x_2x_3))$. Direct substitution gives

$$v=X^{-1}Y^{-1}X^{-2}Y^{-1}X^{-1}\,t\,X^2YX^2Y,$$

and therefore $u$ induces $\operatorname{Inn}(g)$ on $Q$, where
$g=v^{-2}$. The displayed $v$ is nonempty and reduced in the alphabet
$X^{\pm1},Y^{\pm1},t$, with the additional cancellation $tt=1$.
Its first letter is $X^{-1}$ and its last is $Y$, so no cancellation
occurs between successive copies of either $v$ or $v^{-1}$.
Consequently $g^n$ has reduced letter length $26|n|$ for every integer $n$.

The center of the nontrivial free product $F(X,Y)*C_2$ is trivial.
Thus the inner automorphisms $\operatorname{Inn}(g^n)$ are all distinct.
Every element of $\widetilde H$ induces the identity on $Q$ by (1).
An equality $u^m=h_Lu^nh_R$ with $h_L,h_R\in\widetilde H$ would imply
$\operatorname{Inn}(g^m)=\operatorname{Inn}(g^n)$ and hence $m=n$.
The converse is immediate. This proves the proposition for all integers,
not just the seven powers stored in the finite artifact.

The element $g$ has zero image in $Q_{\rm ab}=\mathbb Z^2\oplus C_2$.
The witness is genuinely nonabelian; replacing the quotient by its
abelianization loses it. Similarly $d$ is pure on the six branch points,
so it acts trivially on $P_{\rm ab}$ and does not change the abelianized
point-pushing loop of $r$.

## 4. A useful limitation: the whole coinvariant does not separate the tuples

Let $K_n=\langle\widetilde H,u^n\widetilde H u^{-n}\rangle$.
All its generators induce the identity on $Q$: conjugating the identity
action of a factor by $\operatorname{Inn}(g^n)$ leaves it the identity.
Since $K_n$ contains $\widetilde H$, its universal based-sphere
coinvariant quotient is still exactly $Q$, for every $n$.

Thus even the **whole** quotient $Q$, not merely its abelianization,
does not separate the monodromy subgroups of the two-block tuples.
This does not prove those subgroups conjugate or equal. It explains why
the present quotient must not be advertised as a Hurwitz-inequivalence
invariant. Nor is $Q$ identified with the total-space fundamental group:
it uses extra branch-point/basepoint structure downstairs.

### 4.1 Even the detected action can be matched by known Hurwitz stabilizers

The known raw pure-Hurwitz stabilizers
$p=15,q=24,s=3$ have respectively
[two](../certificates/matsumoto_stabilizer_t1_t5.json),
[two](../certificates/matsumoto_stabilizer_t2_t4.json), and
[four](../certificates/matsumoto_stabilizer_t3.json) inverse-move witnesses.
They induce the following automorphisms of $Q$:

$$\begin{array}{c|ccc}
 &X&Y&t\\\hline
p&XYX^{-1}&X&t\\
q&X&X^{-1}tY^{-1}&t\\
s&X&Y&(XY)^{-1}t(XY).
\end{array}$$

Let $k=p^2s^{-1}c^{-1}b^{-1}$. It is a known pure-Hurwitz stabilizer
and caps to the identity, since the retained closed identity gives
$p^2s^{-1}=bc$. Its exact based point-pushing loop is
$\gamma_k=(x_1x_2x_3x_4)^{-1}$; its induced $Q$ action is
$\operatorname{Inn}(A)$, $A=XY$.

Conjugate $k$ by $q$, then by $p$, or again by $q$. The corresponding
inner elements in $Q$ are

$$ A=XY,\qquad B=tY^{-1},\qquad C=tX^{-1},\qquad D=tYtX. $$

All these are therefore realized by known stabilizers in the capping
kernel. Their products realize the four elements

$$ C^{-1}A^{-1}C^{-1}D=X^2,\quad A=XY,\quad
   B^{-1}C=YX^{-1},\quad C=tX^{-1}. $$

These generate the index-two even subgroup
$Q^{\rm even}=\ker(Q\to C_2)$, where $X,Y,t$ are all odd. This follows
directly from Schreier rewriting with transversal $\{1,X\}$.
Hence the known stabilizer image contains
$\operatorname{Inn}(Q^{\rm even})$, not just an isolated element.
The detected $g=v^{-2}$ is even, so its action is already realized by a
known capping-kernel stabilizer $w$.

The artifact gives an explicit eighteen-letter Schreier word for $g$ in
that four-element basis, and the corresponding lift has a point-pushing
loop of length 70. The residual $w^{-1}u$ has a length-100 based loop
whose image under $\psi$ is trivial. Its membership in the factor group
or the full stabilizer is **not** established. Finite subgroup closures
through four conjugation rounds did not contain that loop; they were not
exhaustions and are not used to assert nonmembership.

This is a reason to **stop using this quotient as a possible full
stabilizer obstruction**. It distinguishes the small factor double
cosets but its detected action is removed by already known symmetries.
The remaining problem is the actual $Q$-neutral kernel, not higher powers
of the same witness or larger finite orbit balls.

## 5. The geometric boundary and next proof gate

The [closed classification](MATSUMOTO_FULL_CLOSED_CLASSIFICATION.md#6-what-fails-before-capping-and-its-geometry)
explains why $r$ and $u$ vanish on capping: the complement of the two
separating curves becomes an annulus. Therefore all $FF^{u^n}$ cap
factorwise to $FF$. Before capping they have the same total boundary
product $t_{\delta_+}^2t_{\delta_-}^2$ and the same two displayed section
self-intersections $(-2,-2)$.

What is proved here is a genuine obstruction to the simplest sufficiency
argument: one cannot absorb $u^n$ by expressing it in the existing factor
subgroup. What is **not** decided is whether $F^{u^n}\sim_HF$ by other
stabilizers, whether $FF^{u^n}\sim FF$ in the full two-boundary group,
or whether the sectioned fibrations are isomorphic. In particular no
arbitrary ambient mapping class is presumed to preserve this downstairs
quotient. The next mathematical gate is the larger stabilizer or a
functorial invariant for the full two-boundary equivalence, not another
bounded failed move search.

### Source check for the next geometric step

[Baykur--Hamada, Sections, pseudosections, and multisections, Section 2.1--2.3](https://arxiv.org/pdf/2610.01776v1)
defines a point-pushing obstruction modulo the normal closure of vanishing
cycles and proves that a section forces it to vanish (Lemma 1 and
Proposition 2). It therefore vanishes for our already sectioned examples;
this is not a tool for distinguishing their specified section pairs.
Their Remark 3 explicitly separates that quotient obstruction from
ordered extension data.

[Hillman--Pedrotti, Theorem 3.19 and Remark 3.20](https://arxiv.org/pdf/2604.10943)
gives an ordered twisted-conjugacy criterion for extending a boundary
section over a disk fibration, with extra restrictions for smooth
extension. This is a concrete source to study next, not an input to the
proposition above. Applying a section-extension criterion to an
automorphism or an equivalence of two labelled sections requires a
separate argument; no such upgrade has been made here.

## 6. Verification

```bash
make matsumoto-boundary-kernel
```

The deterministic JSON records the exact source braids, based Artin
images, quotient images, pushing loops and seven power controls.
The standard-library independent checker does not import the producer,
its free-word implementation, or flipper. It eliminates $x_6$ before
evaluating the five-generator Artin action, verifies the inner action
on every generator, and uses free-product syllables for the quotient.
This avoids the very large intermediate six-generator words that arose
in a first direct evaluation of additional commutators.

These are exact finite word/decomposition witnesses, **not** Hurwitz
replay logs. The presentation, trivial-center argument, and all-integer
double-coset deduction remain conventional proofs. Malformed and
claim-promoting mutations are rejection tests. The publication export
remains unchanged.

Final checks, 2026-10-20 at 12:59 UTC: all 463 Python tests passed in
229.45 seconds. All explicit non-search artifact/certificate targets
passed; after the known-stabilizer controls were added, the new
boundary-kernel artifact and independent checker, the full-S artifact
checks, and the 3,017-job Lean build were rerun successfully. The Lean
build does not formalize this quotient/double-coset or geometric argument.
Both reports' local links passed, and the publication manifest and ZIP
hash are unchanged. No marked equivalence or inequivalence was promoted.
