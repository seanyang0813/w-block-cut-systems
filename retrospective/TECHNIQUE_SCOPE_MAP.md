# Scope map: what genuinely generalizes

The projects combined broad research principles with highly specialized
surface-topology mechanisms.  The classifications below prevent a future
agent from cargo-culting Dehn twists or fiber sums into unrelated problems.

## Classification definitions

- **Highly general:** useful across theoretical mathematics, including work
  without explicit group words.
- **General for computational/algebraic mathematics:** assumes finite
  encodings, explicit actions, or locally generated equivalence.
- **Low-dimensional-topology specific:** depends on mapping class groups,
  monodromy, surfaces, or four-manifold gluing.
- **Project specific:** the literal formula or invariant should be reused only
  in this repository unless independently generalized.

## Technique table

| technique | scope | reusable abstraction | project-specific residue |
|---|---|---|---|
| Literature-derived problem selection | highly general | choose questions by expert significance and known structural gaps | the Baykur/Park decomposition questions |
| Source locking and convention ledger | highly general | distinguish sourced inputs, assumptions, and derived claims | the five-chain numbering and right-twist convention |
| Common-block decomposition | general for computational/algebraic mathematics | quotient large syntax by repeated semantic subobjects | \(P,Q,R,x,E\) and the four \(W_i\) formulas |
| Equal-product Hurwitz shuttle | low-dimensional-topology specific | local equivalence arising from block products | the 77-move specialization |
| Additive invariant matrix | highly general | encode finitely generated constructions by a monoid map | the \((k,n,s)\) matrix |
| Primitive integer-kernel computation | highly general | find all invisible additive directions and saturation defects | generator \((1,-1,-1,1)\) |
| Deterministic normalization | highly general | replace pairwise equivalence by canonical representatives | the rule eliminating \(W_2W_3\) pairs |
| Expansion of macro moves into certificates | general for computational/algebraic mathematics | compile conceptual rewrites into locally checkable steps | zero-based Hurwitz move logs |
| Quotient/forgetful ladder | highly general | track information loss and residual kernels | \(B_6\to\Gamma_{2,1}\to\Gamma_2\to\operatorname{Sp}(4,\mathbb Z)\) |
| Kernel ledger with calibration witnesses | general for computational/algebraic mathematics | state what each exact representation fails to detect | hyperelliptic involution and point-push commutator tests |
| Stabilizer/orbit/double-coset formulation | highly general | classify objects modulo symmetry before enumeration | \(\mathcal A_F\backslash\Gamma_{2,1}/\mathcal A_F\) |
| Move-local invariant | highly general | prove invariance under generators instead of searching the global graph | factorwise membership in \(C(J)\) |
| Generated-subgroup conjugacy invariant | general for computational/algebraic mathematics | generator moves preserve a subgroup while global relabeling conjugates it; compare intrinsic subgroup invariants | the order-four/order-two Matsumoto centralizers |
| Exact surface-group action | low-dimensional-topology specific | use Dehn--Nielsen-type actions to identify mapping classes | the `Out(F4)` cover model |
| Recognizing point pushes as inner automorphisms | low-dimensional-topology specific | translate Birman-kernel words into loops | \(k=\operatorname{Push}(x_2x_1^{-1})\) |
| Separating-curve partition orbits | project specific | finite quotient as a candidate reducer | the two size-4/size-6 Matsumoto orbits |
| Complement invariants | highly general | distinguish embeddings through topology of complements | \(e(P)-2b_0(\partial P)\) for genus-two caps |
| Cut-and-cap Euler/signature calculation | low-dimensional-topology specific | reconstruct closed sides from a hypersurface complement | the displayed neck orbit formulas |
| Relative sidewise move support | general for locally generated geometric equivalence | preserve a chosen separator by confining moves to components | critical-value disks and fiber-sum necks |
| Independent exact models | general for computational/algebraic mathematics | use different kernels/implementations to expose errors | flipper, Artin, homology, and pointed outer models |
| Bounded search as falsification | highly general | find counterexamples and candidate relations without claiming global absence | Xiao depth-four paths and Torelli word balls |
| Frontier-closure certificates | general for computational/algebraic mathematics | certify a finite graph search completely | the Xiao depth-three artifact |
| Finite/nilpotent quotient obstruction | general for computational/algebraic mathematics | prove one-way nonmembership in a named subgroup | 216-state class-two outer quotient modulo three |
| Claim-shaped artifacts and independent replay | highly general | preserve witnesses independently of discovery software | deterministic JSON certificate schemas |
| Malformed-input and tamper tests | general for computational/algebraic mathematics | test rejection behavior, not just happy paths | altered Hurwitz states and registry relations |
| Hostile proof audit | highly general | search for broken converses, missing coordinates, and category changes | the missing boundary exponent \(k\) |
| Evidence-level ledger | highly general | keep proof, exact computation, bounded experiment, assumption, and conjecture distinct | repository labels `formal`, `exact_external`, and so on |
| Expert-facing proof compression | highly general | expose the shortest proof and the exact judgment requested | the two topology notes |
| Geometric interpretation of a forgetful kernel | highly general in form; topology-specific in execution | ask whether residual ambiguity survives restoration/forgetting of structure | section point pushes versus unsectioned necks |
| Structural stopping criterion | highly general | stop when remaining branches cannot affect the original target | the final \(d\)/\(k\) dichotomy |

## Do not generalize these literal conclusions

The following are facts of the present source-locked constructions, not a
general AI-mathematics recipe:

- every pair of equal-product factorization blocks can be exchanged by the
  particular Hurwitz shuttle used here;
- \((k,n,s)\) classifies only literal products of the four named \(W_i\);
- the integer vector \((1,-1,-1,1)\) has no meaning outside that block system;
- the centralizer of the Matsumoto half monodromy is not a universal Hurwitz
  invariant for other factorizations;
- point pushes are the relevant first kernel only because a section point is
  marked; and
- the formula \(e(P)-2b_0(\partial P)\) uses genus-two fiber caps.

The transferable habit is to search for the analogous block algebra, kernel,
move-local predicate, or complement invariant—not to reuse these formulas.
