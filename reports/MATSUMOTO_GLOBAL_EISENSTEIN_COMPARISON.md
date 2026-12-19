# The normalized marked lattices are globally isometric

Date: 2026-10-21. Status: `exact_external`: ordinary arithmetic proof
using published unitary-genus theorems, with separate exact certificates
for the actual normalized forms. Source-to-geometry interpretation still
requires specialist review. No isometry of the ORIGINAL integral marked
lattices, relative-chain equivalence, or ambient-neck map is claimed.

**Companion result:** the following normalized comparison is an input to
the [integral paired-blindness proof](MATSUMOTO_GLOBAL_PAIRED_BLINDNESS.md),
which now settles the original lattice comparison as well. Its additional
conductor approximation is separate from the genus argument here.

## 1. Actual conclusion

Retain the common native $G=C_3^2$, $\Lambda=\mathbb Z[G]$, and
$\Gamma=\mathbb Z\oplus\mathbb Z[\zeta]^4$ from the
[conductor audit](MATSUMOTO_CONDUCTOR_GLUING.md). Put
$\widetilde M_s=\Gamma M_s\subset M_s\otimes\mathbb Q$ for
$s=0,-3$, with their actual degenerate pairings and native boundary maps.

**Theorem.** There exists a GLOBAL paired $\Gamma$-isomorphism

$$\Phi:\widetilde M_0\longrightarrow\widetilde M_{-3}
\quad\text{with}\quad \Phi j_0=j_{-3}.$$

It fixes the common marked saturated boundary pointwise. The map on the
integral fixed quotient $J_s\cong(\mathbb Z^8,-9I_8)$ may be prescribed
to be any chosen integral isometry. This is an EXISTENCE theorem, not
an explicit comparison matrix and not a theorem about conductor gluing.

Thus the four remaining normalized Hermitian forms do not distinguish
the pieces globally. The original lattice comparison therefore reduces
to whether a global normalized isometry carries the two concrete finite
gluing submodules onto one another, now proved in the companion note.

## 2. The arithmetic reason: a genus has one class here

Let $O=\mathbb Z[\zeta]$, $\zeta^2+\zeta+1=0$.

**Lemma.** In any fixed nondegenerate indefinite Hermitian space over
$\mathbb Q(\zeta)$ of rank at least two, two full fractional $O$-lattices
in the same genus are globally $O$-isometric.

**Proof.** Use Kirschmer's notation. The local determinant group contains
$E_1$ and is $E_0$ at every unramified prime; at a ramified prime its
only possible proper value is $E_1$, of index two. The number of special
genera is

$$[C:C_0]\,[\mathcal E(L):\mathcal R(L)].$$

These are [Kirschmer, Corollary 3.6, Theorem 3.7 and Lemma 4.6](https://arxiv.org/pdf/1904.04518).
Here $C=1$: the Eisenstein norm $a^2-ab+b^2$ is Euclidean.
Indeed rounding the two rational coordinates separately leaves norm
at most $3/4<1$. The only ramified rational prime is three. Consequently
$\mathcal E(L)$ is either trivial or $E_0(O_3)/E_1(O_3)\cong C_2$.
Every unit quotient $u/\bar u$ reduces to one in $O_3/(1-\zeta)=\mathbb F_3$,
whereas $-1$ does not. The GLOBAL norm-one unit $-1\in O$ therefore maps
onto the possible $C_2$. Hence $\mathcal E(L)=\mathcal R(L)$, and there
is just one special genus. Since the space is indefinite, strong
approximation makes it one isometry class; see Kirschmer, Remark 4.8(2),
and [Brandhorst--Hofmann, introduction](https://arxiv.org/pdf/2104.12529).
$\square$

Fractional forms cause no restriction: a common nonzero rational scaling
makes the Gram entries integral without changing any isometry group.
The conclusion does NOT follow merely from $O$ being a PID. The
determinant quotient and the indefinite strong-approximation step are
essential; definite forms are not covered.

## 3. Application with all markings retained

The [previous local comparison](MATSUMOTO_ADIC_PAIRED_BLINDNESS.md)
gives marked paired isometry over $\mathbb Z_p[G]$ for every prime.
Such a map extends over the literal $\Gamma_p$-spans and preserves the
saturated radicals, so it induces isometry on EACH labelled Hermitian
factor of $\Gamma K_s$. No deck-character permutation is used. The
rational spaces were already identified individually; each has signature
$(2,10)$ and rank twelve. The lemma therefore identifies each pair of
normalized fractional $O$-lattices globally.

The trivial quotient factor is $J_s^\#\cong-\tfrac19 I_8$. Any chosen
isometry of $J_0$ with $J_{-3}$ extends uniquely to their dual lattices.
The saturated boundary overlattices are already certified to agree
POINTWISE in the common $R\otimes\mathbb Q$. Split the exact sequences
at those SATURATED radicals: their torsion-free quotient modules are
projective over $\Gamma$, a product of Dedekind domains. Combine the
identity on this boundary with the five quotient isometries. Since the
radicals pair trivially, this gives the required $\Phi$. It fixes native
$R$ as well as $\Gamma R$. $\square$

This argument NEVER splits at the nonprimitive $\Gamma R$. The common
defect $C_3\oplus C_9^2$ remains in the original middle-module data.

### 3.1 A common standard form, not only pairwise matching

In fact EVERY one of the eight scaled forms is globally isometric to

$$\boxed{9h\cong -I_8\perp H_\lambda\perp H_\lambda,\qquad
H_\lambda=\begin{pmatrix}0&\lambda\\\bar\lambda&0\end{pmatrix}.}$$

Here is a local check that justifies applying the genus lemma to this
specific model. The regular integer matrix of $9h$ has determinant
$3^4$, so its Hermitian determinant has $\lambda$-valuation four.
Its rank modulo $\lambda$ is eight. Thus the four positive elementary
divisor valuations are ALL one. A local Jordan decomposition therefore
has a unimodular rank-eight part and a $\lambda$-modular rank-four part.
For the latter, norms lie in $\lambda^2$ because they are rational and
the scale has odd valuation; the trace/different containment forces
the norm ideal to be exactly $\lambda^2$. It is consequently
$H_\lambda\perp H_\lambda$ by Kirschmer, Proposition 3.3
([same primary source](https://arxiv.org/pdf/1904.04518)); the different
at three is $(\lambda)$.

The unimodular rank-eight part has square determinant modulo $\lambda$:
divide the actual determinant nine by the hyperbolic part's determinant
nine; norms of local basis units reduce to squares. Over $\mathbb F_3$
it is isometric to $-I_8$. To see uniqueness directly, diagonalize the
nondegenerate symmetric form; pairs of diagonal twos can be replaced
by pairs of ones using the matrix with rows $(1,1),(1,-1)$. An even
number of twos is forced by the square determinant. Lift this finite
isometry by the convergent Hermitian inverse-square-root correction
at the odd prime three. Thus the unimodular parts agree integrally.

At every other prime both actual and model forms are self-dual: they
are integral and have determinant nine, a unit there. The unramified/
split local uniqueness used in the earlier comparison applies, including
at two. At infinity both signatures are $(2,10)$. Rational local-global
uniqueness puts them in a common rational space, and the genus lemma
gives the asserted GLOBAL standard form.

In particular each $9h$ represents $-1$ GLOBALLY, although no coordinate
vector realizing that global standardization is supplied. The extracted
small norm vectors in the companion proof are enough for its local
determinant argument; their norms need only be units at three.

## 4. What is explicitly extracted

The [producer](diagnostics/matsumoto_eisenstein_forms.py) first takes
the quotient at the certified primitive saturated radical, then extracts
the four integral idempotent-image lattices. Eisenstein Euclidean column
operations find $O$-bases; an auxiliary positive-definite size reduction
controls coefficient growth without changing the original form.

The [witness](diagnostics/matsumoto_eisenstein_forms_witness.json) records
the twelve $O$-generators of each of the eight actual factors in GLOBAL
integral quotient coordinates, together with both Hermitian coefficient
matrices. If $h=A+B\zeta$, the convention is linear in the FIRST variable:

$$\operatorname{Tr}h=2A-B,\qquad
\operatorname{Tr}(\zeta h)=-A-B.$$

The [independent replay](diagnostics/matsumoto_eisenstein_forms_replay.py)
checks both equations against the actual source pairing. The eight fixed
generators and all pairs $(v_i,\zeta v_i)$ make a $104\times104$ integer
matrix of determinant $\pm1$. This certifies WHOLE global lattices, not
proper sublattices or rational bases. Exact symmetric elimination checks
trace signature $(4,20)$ for each factor.

For every factor, $9h$ is integral with determinant $9$, and its regular
$24\times24$ integer matrix has cokernel $(\mathbb Z/3)^4$. Equivalently
$\det h=3^{-22}$ and the regular determinant is $3^{-44}$. These small
profiles support later determinant/congruence calculations; equality of
profiles is NOT used in place of the genus theorem.

The replay layer uses no producer, Hermite/Smith solver, Eisenstein basis
search or reduction algorithm. Shared source/surface and normalization
primitives keep the dependencies disclosed in the preceding audit.
The ordinary global genus proof is not a Lean theorem or a finite replay.

## 5. The separate conductor step

Write $T_s=M_s/\mathfrak f\widetilde M_s$. Fix ANY one global normalized
marked isometry $\Phi$ supplied above. Then the original integral marked
paired lattices are isometric if and only if

$$\Phi(T_0)\quad\text{and}\quad T_{-3}$$

lie in the same orbit under the GLOBAL boundary-fixed paired automorphism
group of $\widetilde M_{-3}$ on
$\widetilde M_{-3}/\mathfrak f\widetilde M_{-3}$. This is the earlier
conductor pullback criterion, now with the normalized matching proved.

An explicit global isometry's finite reduction has NOT been computed.
The companion integral proof establishes orbit membership through GLOBAL
approximation, without constructing that matrix. Local group images alone
would not settle it. In particular the scalar
order quotient of size 144 is still NOT a count of gluing or lattice classes.
The required GLOBAL conductor image is now proved in that companion note,
retaining the fixed factor and all boundary columns. This does not classify
all possible gluing modules or provide an explicit integer-map certificate.
