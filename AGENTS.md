# Repository verification rules

All work in this repository must follow `docs/MATHEMATICAL_SPEC.md`.

## Fixed conventions

- Ordered products are written and evaluated left-to-right as
  `g_1 g_2 ... g_n`; mapping-class products act on curves rightmost first.
- Conjugation is `phi g phi^-1`.
- Forward Hurwitz is `(a,b) -> (a b a^-1,a)`.
- Inverse Hurwitz is `(a,b) -> (b,b^-1 a b)`.
- Dehn twists and half-twists are right-handed.
- Nonseparating genus-2 twists descend to half-twists on `S_{0,6}`;
  separating twists descend to squares of Dehn twists.

## Certificate rules

- A certificate is an ordered replay log, never merely a pair of equal words.
- Every step records its operation/relation, exact zero-based position, input,
  output, and checker result.
- Named braid, commutation, chain, and geometric relations must come from a
  versioned registry. No unnamed simplification is allowed.
- Invalid positions, mismatched expected states, unknown relations, and failed
  independent equality checks are hard errors.
- Cyclic permutation and global conjugation preserve an identity
  factorization; do not claim literal product preservation for arbitrary
  products.

## Geometry rules

- Never infer curve equality from visual similarity.
- Record every figure-to-combinatorics assumption listed in the mathematical
  specification.
- Keep algebraically specified curves separate from figure-only curves.
- Any manual curve encoding used for a theorem needs an independent exact
  checker wherever practical.

## Search and claims

- Hash only canonical exact states and document why canonicalization is safe.
- An exhausted-search statement must report the finite move set, depth/cost
  bound, state cap if any, canonicalization, pruning rules, and number of
  visited states.
- Beam or A* search cannot be called exhaustive when pruning by beam width or a
  non-admissible heuristic.
- README claims must be labeled `formal`, `exact_external`, `bounded_search`,
  `assumption`, or `conjecture`.
- No theorem claim may rest only on floating-point/numerical coincidence,
  images, or non-exhaustive search.

## Reproducibility

- Keep Python and Lean dependencies pinned.
- Generated JSON must use deterministic key ordering and stable formatting.
- Tests must include malformed-certificate rejection as well as successful
  replay.
- Run the Python test suite, certificate regeneration/checks, and Lean build
  before claiming completion.

