# The degree-four source kernel is an endpoint-contraction kernel

**Subsequent geometric use:** the
[full two-boundary stabilizer/centralizer proof](MATSUMOTO_FULL_TWO_BOUNDARY_STABILIZER.md)
uses UV^-1 below to distinguish the untwisted self-sum from every
nonzero displayed push power, despite identical ordered cubic tuples.
That consequence uses an additional ordinary marked-centralizer proof;
it does not follow from this finite representation alone.

Date: 2026-10-21. Claim level `exact_external`: an ordinary integral
free-Lie argument, with independent exact identification of the actual
groupoid action on a complete multilinear tensor basis. No full
mapping-class relation, Hurwitz equivalence or novelty claim follows.

## 1. Statement

Keep the specified four actual pushes P=<Q_1,...,Q_4>, their cubic
based-and-inverse-arc image P_3, and the SAME connecting arc. The
[complete-image proof](MATSUMOTO_COMPLETE_PUSH_IMAGE.md) establishes
P=F_4, P_3/gamma_4(P_3)=N_(4,3), and gamma_5(P_3)=1. Put
H=P_ab=Z^4, identified with the capped handle homology by Q_i -> h_i.
The pairing is J=Omega^-1, with Omega fixed in the
[central symmetric-square theorem](MATSUMOTO_CENTRAL_SYMMETRIC_SQUARE.md).
In these coordinates J_ij=1 for i<j and J_ij=-1 for i>j.

Write L_4(H)=gamma_4(P)/gamma_5(P) for the degree-four integral free
Lie lattice. There is a canonical symplectic-equivariant surjection

$$\Theta:L_4(H)\longrightarrow\operatorname{Sym}^2 H,\qquad
\Theta([a,[b,[c,d]]])=\langle a,d\rangle bc-\langle a,c\rangle bd. \tag{1}$$

**Theorem.** The actual source map to the cubic image is

$$\rho_3|_{\gamma_4(P)/\gamma_5(P)}=\Phi\circ\Theta,$$

where Phi is the previously certified full based-and-arc identification
Sym^2 H -> gamma_4(P_3). In particular

$$\ker(\rho_3|_P)/\gamma_5(P)=\ker\Theta,\qquad
0\longrightarrow\ker\Theta\longrightarrow L_4(H)
\xrightarrow{\Theta}\operatorname{Sym}^2H\longrightarrow0. \tag{2}$$

The kernel is primitive and free of rank 50. More precisely the entire
cubic push image is the central quotient

$$P_3\cong N_{(4,4)}/\ker\Theta,$$

with ker Theta embedded in the degree-four center of N_(4,4). This
identifies the defining central relation lattice intrinsically, rather
than just counting its rank. It is not a presentation of untruncated P.

## 2. The short integral proof

Define endpoint contraction on degree-four associative tensors by

$$C_{14}(a\otimes b\otimes c\otimes d)
=\langle a,d\rangle b\otimes c.$$

Let nu:Sym^2 H -> H tensor H be the integral symmetrization
nu(bc)=b tensor c+c tensor b. It is injective, and nu(b^2)=2b tensor b.
Expanding the eight terms of the right-nested bracket gives

$$C_{14}([a,[b,[c,d]]])=
\langle a,d\rangle(b\otimes c+c\otimes b)
-\langle a,c\rangle(b\otimes d+d\otimes b). \tag{3}$$

The terms involving <a,b> cancel. Right-nested brackets span L_4(H)
integrally, by antisymmetry and Jacobi. Consequently C_14 maps that
entire lattice into the image of nu. Define Theta=nu^-1 C_14 on L_4(H).
This proves well-definedness, integrality and (1), without dividing
arbitrary symmetric integer matrices by two. Since the pairing and nu
are symplectic-natural, so is Theta. No rational representation-theory
decomposition or inferred integral saturation is used.

For each basis element c choose an integral d with <c,d>=1. Then

$$\Theta([c,[b,[c,d]]])=bc.$$

These ten choices give integral preimages of all ten standard monomials.
Thus Theta is surjective, and its kernel is primitive. The standard
free-Lie rank formula gives rank L_4(Z^4)=(4^4-4^2)/4=60, so the kernel
has rank 50. The preimage choices depend on the basis; no canonical or
equivariant splitting of (2) is asserted.

## 3. Identification with the actual action

The earlier normal-form proof already shows that the source map factors
through N_(4,4), is faithful modulo its fourth central term, and maps
that term to the additive full top kernel. Hence its degree-four map
is a homomorphism of integral Lie lattices. Precomposing with

$$H^{\otimes4}\longrightarrow L_4(H),\qquad
a\otimes b\otimes c\otimes d\longmapsto[a,[b,[c,d]]],$$

gives a multilinear map. It therefore suffices to identify the map on
the COMPLETE 4^4=256 elementary tensors, not on arbitrary group-word
samples. The independent checker evaluates the actual fourfold
commutators of Q_1,...,Q_4 and verifies equality with Phi Theta on all
750 based-and-inverse-arc coordinates. It also checks (3) independently
by the eight associative terms, and verifies ten primitive preimages.

This is a finite exact computer-assisted identification, not a bounded
Hurwitz search or an extrapolation from selected words. Together with
the preceding ordinary arguments it proves (2). Since the already
proved full source kernel lies inside gamma_4(P) and contains gamma_5(P),
the central-quotient description follows as well.

**Exact source-word zero test.** For a word w in Q_1,...,Q_4, write
its SOURCE Magnus expansion as 1+T_1+T_2+T_3+T_4 modulo degree five.
Then

$$\rho_3(w)=1\quad\Longleftrightarrow\quad
T_1=T_2=T_3=0\ \text{ and }\ C_{14}(T_4)=0. \tag{4}$$

Indeed identity in the free class-three quotient is equivalent to
vanishing of the first three free-group Magnus terms. In that case
T_4 belongs to the integral free-Lie lattice; (2) and injectivity of
nu and Phi give the last test. This is a deterministic word-problem
criterion for the specified represented push group, not yet a new
optimized software implementation or a speed claim. Source degree four
here is distinct from increasing the surface-action truncation degree.

## 4. The rank-ten term is the entire center

**Corollary.** Z(P_3)=gamma_4(P_3)=Phi(Sym^2 H). Moreover the upper
central series is exactly the reversed lower series:

$$Z_1=\gamma_4P_3,\quad Z_2=\gamma_3P_3,\quad
Z_3=\gamma_2P_3,\quad Z_4=P_3.$$

For the only new point, define

$$\eta:L_3(H)\longrightarrow\operatorname{Sym}^2H\otimes H,\qquad
\eta([b,[c,d]])=bc\otimes d-bd\otimes c.$$

It is the restriction of symmetrizing the first two factors of the
associative tensor, so it is well-defined integrally. Under the
unimodular pairing, eta(t) is the linear map a -> Theta([a,t]). The
map D(bc tensor d)=[b,[c,d]]+[c,[b,d]] is also well-defined. Jacobi
gives D eta(t)=3t. Since L_3(H) is torsion-free, eta is injective.
No integral inverse or primitive embedding for eta is asserted.

A central element maps into the center gamma_3 of the free quotient
P_3/gamma_4(P_3)=N_(4,3). It therefore lies in gamma_3(P_3). Its class
t modulo gamma_4 must satisfy Theta([a,t])=0 for every a; injectivity
of eta forces t=0. Thus it lies in gamma_4, proving the first assertion.
The remaining assertions follow from the centers of the successive free
nilpotent quotients N_(4,3) and N_(4,2).

This is a statement about the represented nilpotent group only. The
untruncated source P is a nonabelian free group and has trivial center.

## 5. What this explains, and a concrete lost relation

Equation (3) explains the integral distinction in the preceding report.
The source contraction lands in the norm image nu(Sym^2 H): all four
diagonal coordinates are even. The larger invariant-tensor lattice
(H tensor H)^(swap), equivalently Gamma^2 H, allows odd diagonal
coordinates. Thus index 16 is forced by the integral Lie-bracket
structure, not a numerical coordinate artifact. The formal larger
lattice is still not asserted to be geometrically realizable.

For an explicit kernel direction, put

$$U=[Q_1,[Q_2,[Q_1,Q_3]]],\qquad
V=[Q_2,[Q_1,[Q_2,Q_4]]].$$

Both have Theta-image h_1 h_2, so rho_3(U)=rho_3(V). But their nonzero
leading free-Lie tensors have different multidegrees, (2,1,1,0) and
(1,2,0,1). Therefore UV^-1 is a nontrivial actual source word in
gamma_4(P) outside gamma_5(P), killed by rho_3. Source freeness comes
from the full based-loop left inverse, not from this truncated equality.
This is a concrete reason not to pull positive image identities back
to mapping classes, sections or Hurwitz paths.

The abstract construction of Theta works for any unimodular symplectic
free module. The identification with the specified groupoid image has
only been proved here in the present rank-four/two-boundary setup.
No theorem about geometric images in other genera is inferred.

## 6. Reproduction and evidence boundary

```bash
make matsumoto-push-contraction
uv run pytest tests/test_matsumoto_push_contraction.py
```

The [artifact](../search/matsumoto_push_contraction.json) uses registry
`integral-source-endpoint-contraction/v1`. Its 256
`full-source-fourfold-contraction` operations and ten
`primitive-symmetric-square-preimage` operations record exact positions,
inputs, endpoint tensors, integer coordinates, all 750 output coordinates,
checker flags and upstream hashes. These are representation replays,
not elementary Hurwitz logs.

The producer propagates certified actual-origin lattice coordinates and
push-action matrices. The independent stdlib checker instead composes
the actual sparse groupoid actions. It imports neither the producer,
the dense model nor SymPy. The conceptual Lie argument and geometric
source identifications remain ordinary mathematics; no full Lean proof
is claimed. All 37 new targeted tests passed (23.96s), including malformed
states, bracket orders, diagonal factors, integral preimages and scope
upgrades. The final full regression passed all 1,364 tests (980.31s).
Every explicit non-search deterministic artifact target passed, followed
by the Huang/HuangTest Lean build (3,017 jobs). Lean does not formalize
the ordinary source/kernel, center or geometric arguments here. Historical
extension regeneration does not restore the withdrawn total-space claim.

The 2,864,223-byte contraction artifact has SHA-256
`77c4aa3f57913b646fd389da1c892304f917e591a918b775dfb7bdcaeaf6a0d0`.
The center corollary was also cross-checked read-only on the entire
64-input degree-three tensor basis (D eta=3I) and by rank 20 modulo
65537 of the actual joint push action on the twenty-dimensional quotient.
The proof above uses torsion-freeness, not an asserted integral inverse.
The standalone GitHub manifest, archive and older nested Git worktree
are unchanged.

## 7. Connection with the standard Morita contraction

This elementary contraction has a standard trace interpretation. Write
sigma:H tensor H -> Sym^2 H for the quotient map, and contract the
first two factors by C_12. With the same pairing, direct four-term
expansion gives

$$\sigma C_{12}(a\otimes[b,[c,d]])
=\langle a,d\rangle bc-\langle a,c\rangle bd.
\qquad \Theta\circ[\ ,\ ]=\sigma C_{12}. $$

Kawazumi--Kuno, Section 5.4, describe Tr_k as (-1)^k times this
contraction followed by symmetric projection. Thus their convention
gives Tr_3=-Theta composed with the bracket H tensor L_3 -> L_4.
In particular it vanishes on the kernel of that bracket. This is a
comparison with a standard algebraic trace, not an assertion that our
two-boundary groupoid map is a Johnson homomorphism. No new trace
invariant is being introduced. See the
[primary preprint, arXiv:1112.3841v3, Section 5.4](https://arxiv.org/pdf/1112.3841v3).
