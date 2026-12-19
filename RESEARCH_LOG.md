# Research log

## 2026-08-20 - repository initialization

- The requested workspace was empty and not a Git repository.
- Retrieved arXiv:2602.20451v1 from arXiv because the requested local PDF and
  source inputs were absent.
- Stored the paper as `papers/huang.pdf` (SHA-256
  `53db2e454f79aeb1b7d1653fa77212df07ce8cc8edd9a84a56d0bc3818173ab0`).
- Stored the matching source bundle under `papers/huang-source/` (downloaded
  archive SHA-256
  `471a91f23065a6893295e88da6f92850fb76d6d2f23201c6132cf4d00f5e93a5`).
- Rendered and visually inspected all 12 paper pages. Text extraction was used
  only as a reading aid, not as a substitute for figure review.
- Initial environment probe found Python 3.11 and Lean/Lake, but no `sage`
  executable. flipper and exact-representation feasibility remain under
  investigation.
- No curve identity has been accepted from visual similarity. The unresolved
  figure-to-combinatorics assumptions are enumerated in
  `docs/MATHEMATICAL_SPEC.md`.

## 2026-08-20 - initial parallel investigations

- Completed independent reports for the paper transcription, the flipper/Sage
  representation comparison, and the Lean certificate-kernel design before
  selecting a geometric representation.
- Corrected the Phase 0 draft: the red diamonds are three distinguished branch
  points, not non-branch points; and Figure 8's `z,z',z''` are downstairs
  quotient curves distinct from the upstairs curve `Z=phi(x_3)`.
- Selected flipper `SB_6` as the primary exact sphere engine, conditional on a
  handedness calibration. Selected a direct faithful Artin free-group action
  as the independent checker, with explicit `B_5` and `Out(F_5)` quotient
  layers rather than raw `B_6` equality.
- Recorded the unresolved hyperelliptic central ambiguity: a sphere check must
  be paired with integral genus-2 homology action (or equivalent central data)
  before it is a faithful `Mod(Sigma_2)` check.
- Implemented the representation-independent Python certificate kernel and
  property tests. `uv run pytest` passed 14 tests.

## 2026-08-21 - exact Section 5 and full conditional certificates

- Added a dependency-free faithful Artin action of `B_n` on reduced free-group
  words and distinct central quotients for the pointed sphere and the genus-2
  four-chain chart.
- Installed and pinned flipper 0.15.6. Its `SB_6` adapter passes exact
  composition, naturality, braid, commutation, sphere, and full-twist
  calibration gates. Positive project letters are the inverse of flipper's
  documented left half-twists, hence represent Huang's right half-twists.
- Added a faithful genus-2 word model pairing exact flipper sphere equality
  with the integral homology action. The `(1234)^5` lift is detected as `-I`,
  while `(1234)^10` is identity.
- Replayed all 24 Section 5 line transitions. Each certificate step records
  its previous/result word, named relation, zero-based token position, and an
  independent exact equality digest. Pure positive braid rewrites include
  explicit braid/commutation micro-witnesses.
- Encoded all three length-7 type `(4,3)` lists. Exact JSON certificates replay
  the Baykur-Korkmaz-to-Hamada and Xiao-to-Hamada move skeletons. The BK and
  Xiao starting words are reconstructed from Huang's stated Figure 8/9
  identities, so these are algebraically exact but geometrically conditional,
  not independent figure verifications.
- Added `data/geometric_assumptions.json` so none of those remaining geometric
  inputs is silently promoted to a proved curve identity.

## 2026-08-21 - bounded search attempts

- Implemented deterministic bidirectional breadth-first search over the full
  exact ordered factor key `(flipper identify, integral H_1 matrix)`. Immediate
  inverse edges are omitted; there is no beam or heuristic pruning.
- Rediscovered the three-move Xiao segment in the independently selected order
  `inverse(0), forward(3), inverse(1)`.
- Exhaustively failed to find a Xiao-to-Hamada path of depth at most 3 when all
  adjacent forward/inverse moves and all six nonzero cyclic rotations have
  unit cost. The two frontiers visited 195 and 19 states and generated 342
  edges; the 100000-state directional caps were not reached.
- Found a depth-4 full path in a different order from the entered proof:
  `inverse(0), forward(3), cyclic(6), inverse(2)`.
- Tested exactly six proposed Baykur--Korkmaz global conjugators followed by
  exhaustive depth-4 local searches. Identity, `phi^-1`, `t_1^-2 t_5^-1`, and
  `t_1^2 t_5` failed. Huang's `phi=t_1^-2 t_5` succeeded; `phi*iota` induced
  the same global action because `iota` is central. This finite sweep is not a
  negative statement about all conjugators.

## 2026-08-21 - Lean checker and reproducibility gate

- Pinned Lean `v4.34.0-rc1` and mathlib commit
  `de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11`.
- Proved the abstract group lemmas for forward/inverse product preservation,
  Hurwitz-sequence preservation, and identity preservation under global
  conjugation, cyclic rotation, and mixed certificate replay.
- The first generated free-group smoke build failed because `decide` did not
  unfold the named certificate propositions far enough to synthesize their
  deciders. Explicitly unfolding `Certificate.Valid`,
  `IsIdentityFactorization`, and the concrete definitions retained a fully
  computational proof and fixed the build.
- Added byte-stability and tamper tests for the JSON-to-Lean generator. Added a
  versioned Section 5 relation registry and registry-gated replay/rendering for
  generic named relations.
- A strict artifact check caught four stale factorization outputs after their
  geometric-assumption lists changed. They were regenerated and then passed a
  second byte-for-byte `--check`.
- Final in-worktree `make check`: 50 pytest tests passed; all 24 Section 5
  transitions, 8 factorization artifacts, 6 search artifacts, and the
  generated Lean certificate were current; Lean completed all 695 build jobs.
- Repeated the gate in a source-only copy with `.venv`, `.lake`, caches, and
  temporary files excluded. `uv sync --locked` created a fresh environment;
  all Python and artifact checks passed; `lake update` reproduced the exact
  recorded manifest SHA-256
  `c3b8a3262155681d2a28e8b80f4b076ce99d9556d9eaad44aabbf6b29a152e2c`;
  and the clean Lean build again completed 695 jobs. The temporary audit copy
  and PDF-rendering workspace were then removed.

## 2026-08-21 - all geodesics and frontier closure

- Changed the exact BFS from one-parent state deduplication to a shortest-path
  predecessor DAG. Every declared move is now generated from every expanded
  state; no immediate-inverse edge needs to be suppressed for correctness.
- Enumerated exactly 12 Xiao-to-Hamada geodesics of length 4 under the declared
  unit-cost metric. The depth-3 bidirectional frontiers contain 195 and 19
  states and 360 generated labeled edges, with no meeting and no truncation.
- Added a compact frontier-closure schema. It commits to every exact state key
  and labeled edge by layer; verification regenerates the complete frontiers
  from the encoded endpoints rather than trusting the hashes.
- Generalized pure-Hurwitz search to equal arbitrary total products. Cyclic
  search remains rejected unless the total is the identity.

## 2026-08-21 - neighboring-factorization discovery pilot

- Retrieved source for Sakalli--Van Horn-Morris, arXiv:2303.01554 (archive
  SHA-256
  `270ba28498c8bb5752dadb597bf6884b145d54b6ee74a014e67b4dc404d0e9a8`).
  The textual standard-chain words `phi_1=1234` and `phi_2=11234` require no
  figure transcription.
- In faithful `B_5`, certified rotation distances/state-geodesic counts
  `phi_1: (3,1),(5,5),(5,5),(3,1)` and
  `phi_2: (5,2),(6,8),(5,2)`. Counting forward and inverse labels separately
  gives `1,20,20,1` and `2,16,2`; the distinction occurs when commuting
  factors make two labels traverse the same graph edge.
- Closed the complete exact Hurwitz orbits: 125 states for `phi_1` (simple
  graph radius 6, diameter 7) and 1024 states for `phi_2` (radius 9, diameter
  12). Both project bijectively, edge by edge, to the corresponding finite
  transposition-factorization orbits. The cardinalities are classical Hurwitz
  numbers, so this pilot is a calibration and not a novelty claim.
- Retrieved Korkmaz's arXiv:math/0103135 source (archive SHA-256
  `2d8a6af46aa043ab51fc49cd0a3d4dd29c54917b902e71f170bd900033afcc42`)
  and specialized its textual `beta_k` formulas to encode Matsumoto's type
  `(6,2)` relation. Its eight factors multiply to the full twist in faithful
  `B_6` and to the identity in the independent closed genus-2 model.
- The simultaneous conjugate by the four-factor half monodromy is distinct in
  `B_6` but becomes the identical list after capping. A complete pure-Hurwitz
  frontier through depth 6 contains 987 states per direction, generates 3836
  labeled edges, and has no meeting. This proves only a boundary-sensitive
  distance lower bound of 7; it does not prove inequivalence.
- A manual exploratory depth-8 run also closed without a meeting (6153 states
  per side and 27636 edges), but the reproducible artifact deliberately records
  only depth 6 because depth-10 canonicalization was interrupted. The exposed
  bottleneck is exact normal-form computation for long `B_6` conjugates.
- Final `make check` after adding the discovery artifacts passed 56 pytest
  tests, 24 Section 5 steps, 8 Huang artifacts, 8 bounded-search artifacts,
  16 neighboring-factorization artifacts, the generated Lean check, and the
  695-job Lean build.

## 2026-08-21 - Baykur--Korkmaz `(6,2)` reconstruction

- Retrieved the primary arXiv:1510.00089v2 source archive (SHA-256
  `676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39`).
  Section 3.1 gives the exact five-chain word and two chain blocks but
  suppresses the six conjugates forming `P_1,P_2`.
- Extended the Python certificate kernel with registry-gated contiguous block
  relations. Replayers reject unknown relations, invalid ranges, malformed
  replacements, product-changing substitutions, and missing registries.
- Recovered all six suppressed factors by a deterministic stable partition of
  the 30-factor word `(12345)^6`. The certificate replays 42 forward and 66
  inverse Hurwitz moves, two versioned 2-chain regroupings, and the paper's
  stated global conjugation by `(454)^-1`; every recovered factor carries an
  explicit conjugator of its originating `3`.
- The reconstructed list and Korkmaz's symmetric Matsumoto list are distinct
  in faithful `B_6`, with both totals equal to the full twist, but are
  factorwise identical in the independent closed genus-2 model. This exactly
  verifies Baykur--Korkmaz's capped identification without using a figure.
- Complete pure-Hurwitz frontiers through depth 6 contain 987 states in each
  direction and 3836 generated labeled edges, with no meeting and no state-cap
  truncation. This certifies only a boundary-sensitive lower bound of 7 and is
  not an inequivalence or literature-novelty claim.
- Final `make check` passed 58 pytest tests, 24 Section 5 steps, 8 Huang
  artifacts, 8 bounded-search artifacts, 17 neighboring-factorization
  artifacts, the generated Lean certificate, and the 695-job Lean build.

## 2026-08-21 - exact `B_6` capping-kernel interpretation

- Identified the project map as the boundary Birman--Hilden lift
  `B_6 ~= SMod(Sigma_2^2)` followed by capping both boundary components and
  forgetting the cap centers. With `r=1234554321` and `z=(12345)^6`, the
  closed genus-2 presentation gives
  `ker(q)=normal_closure(r^2,z,[sigma_1,r])` and `q(r)=iota`.
- Verified in faithful `B_6` that both the reconstructed Baykur--Korkmaz and
  Matsumoto totals are the same full twist `z`. Thus their total-product
  difference is exactly the identity; the boundary-sensitive datum is the
  ordered relative tuple `kappa_i=R_i M_i^-1`.
- The first four components are raw identities. The last four are nontrivial,
  noncentral even point pushes in the capping kernel. Their reduced inner
  words in `F_5` are
  `x_5^-1 x_4^-1 x_3^-1 x_2^-1 x_1^-2`,
  `x_5 x_1 x_2^-1 x_1^-1`,
  `x_4 x_1 x_2 x_3^-1 x_2^-1 x_1^-1`, and
  `(x_1 x_2 x_3)^-2`.
- The last component has the direct separating-curve form
  `(sigma_5 sigma_4)^6(sigma_2 sigma_1)^-6=t_(c_R)t_(c_L)^-1`.
  The curves are distinct relative to the capped point and become isotopic
  when it is forgotten. This rules out a central element or boundary Dehn
  twist and identifies a standard marked-section point-pushing ambiguity.
- Both factorizations still have boundary total `t_delta+ t_delta-` and hence
  two `(-1)` section squares. No inequivalence of the marked section pairs is
  claimed, and the depth-6 search plays no role in the interpretation. The
  26-factor substitution-location pair was therefore deferred until an
  invariant stable under generalized Hurwitz equivalence is available.
- Added a deterministic audit with tamper rejection, a human report, and an
  SVG capping diagram. A targeted primary-literature search found the general
  lift/section ambiguity but not this explicit four-component cocycle; no
  literature-novelty claim is made.
- Final `make check` passed 60 pytest tests, 24 Section 5 steps, 8 Huang
  artifacts, 8 bounded-search artifacts, 17 neighboring-factorization
  artifacts, the boundary-lift audit check, the generated Lean certificate,
  and the 695-job Lean build.

## 2026-08-21 - block transport and the 26-factor substitution pair

- Verified in the primary source that the initially proposed comparisons
  `phi_1^10 ~ phi_2^8` and `phi_3^6 ~ phi_4^5` are already stated as Hurwitz
  equivalent, so they were retained only as benchmarks.
- Isolated the universal equal-product block shuttle: if
  `product(U)=product(V)`, then `U P V ~ V P U` by a deterministic four-phase
  pure-Hurwitz replay of length
  `n*m+k*m+m*(m-1)+k*n` for block lengths `k,n,m`.
- Applied it to Baykur--Korkmaz's textual words. With
  `E=(t_c1,t_c2)^6`, `product(E)=t_c`, the published word
  `hat(W)_6=W_4W_1=R E P t_c Q` is pure-Hurwitz equivalent to
  `W_2W_3=R t_c P E Q` in 77 moves. No figure encoding or global conjugation
  is used. A central block exchange gives a 210-move replay for the survey's
  ordering `W_1W_4 ~ W_2W_3`. Neither path is claimed shortest.
- Checked the 77-move path in the universal one-relator group that becomes
  free after eliminating the last expansion factor. The JSON records every
  zero-based elementary state, and generated Lean code computes the complete
  replay in `FreeGroup String` and proves product preservation.
- Expanded Baykur--Hamada Appendix A.1's first three algebraic arrows into six
  inverse moves and all three A.2 arrows into 22 inverse moves, with universal
  free-group certificates. Their later disjointness, curve relabeling, and
  boundary-slide identifications remain explicitly geometric inputs.
- Auroux's Lemma 6 supplies the standard central-factorization context. No
  novelty is claimed for either abstract braid identity. Exact-expression and
  type searches found no earlier statement of `W_4W_1 ~ W_2W_3`, but this
  negative result remains labeled `conjecture` pending an expert/author check.
- Final `make check` passed 84 pytest tests, 24 Section 5 steps, 8 Huang
  artifacts, 8 bounded-search artifacts, 17 neighboring-factorization
  artifacts, 7 published block-transport artifacts, 3 substitution-transport
  artifacts, 2 generated Lean certificate checks, and the 696-job Lean build.

## 2026-08-22 - arbitrary Baykur--Korkmaz W-block classification

- Source-locked the definitions of `W_1,W_2,W_3,W_4` to the primary
  arXiv:1510.00089v2 TeX archive and re-audited the common decomposition
  `W_1=P x Q`, `W_2=R x`, `W_3=P E Q`, `W_4=R E`, where
  `E=(t_c1,t_c2)^6` is a 12-factor block with `product(E)=x=t_c`.
- Proved the exact arbitrary-word theorem in `Gamma_2^1`: two literal finite
  products of the four W-blocks are pure-Hurwitz equivalent if and only if
  their three invariants
  `k=sum(a_i)`, `n=4a_1+6a_2+16a_3+18a_4`, and
  `s=3a_1+2a_2+2a_3+a_4` agree. The integer kernel is generated primitively by
  `(1,-1,-1,1)`, yielding the monoid presentation
  `N^4 / <e_1+e_4=e_2+e_3>` and a deterministic unique normal form.
- Constructed deterministic pure-Hurwitz certificates from adjacent central
  block exchanges and the 77-move `W_4W_1 -> W_2W_3` shuttle. The concrete
  requested certificates have 266 and 930 elementary moves; all replay logs
  record and independently check each local state and total product.
- Exhaustively compared all 87,381 literal W-words of block length at most 8
  with the predicted normal form. This is a bounded falsification audit, not
  the proof of the theorem; the proof is the symbolic shuttle, kernel, and
  normal-form argument.
- Established the conservative geometric consequence for
  `D_(m,r)=W_1^(m-r)W_2^rW_3^rW_4^(m-r)`: the words are equivalent in
  `Gamma_2^1`, have type `(22m,4m)`, product `t_delta^(2m)`, and preserve the
  distinguished section of square `-2m`. They give at least `m+1` distinct
  indecomposable summand-type profiles; no claim is made about inequivalent
  gluing hypersurfaces or an exhaustive classification of decompositions.
- Added a nine-section specialist report, a schematic block diagram, eight
  deterministic W-block artifacts, independent replay/tamper tests, and a
  Lean proof of the invariant-kernel arithmetic. The abstract shuttle is
  standard; the exact W-relation, arbitrary-word classification, and geometric
  family remain `conjecture` as novelty claims pending author/expert review.
- Final `make check` passed 113 pytest tests, 24 Section 5 steps, 8 Huang
  artifacts, 8 bounded-search artifacts, 17 neighboring-factorization
  artifacts, 1 boundary audit, 2 marked-lift artifacts, 7 published-block
  artifacts, 3 substitution artifacts, 8 W-block artifacts, 2 generated Lean
  certificate checks, and the complete 3017-job Lean build.

## 2026-08-22 - embedded W decompositions and adjacent rigidity

- Upgraded the W profile family to a theorem about one fixed sectioned
  fibration for each `m`. Transporting the native cut systems of all
  `D_(m,r)` into `X_m`, the cut-and-cap Euler multiset is
  `{3^(m-r),4^r,14^r,15^(m-r)}`. It recovers `r`, so the `m+1` full prime
  neck systems are inequivalent even under arbitrary ambient diffeomorphisms.
  This proves unbounded decomposition complexity along the family `X_m`, not
  infinitely many decompositions on one fixed four-manifold.
- Refined the result to individual necks. Across all `(m+1)(2m-1)` neck
  occurrences there are exactly `(m+1)^2-2` ambient-diffeomorphism orbits.
  The only collisions are literal common `W1^j` prefixes and `W4^j` suffixes;
  each one system has `2m-1` pairwise inequivalent necks. Necessity uses the
  Euler/signature pair of the two capped sides, while sufficiency applies the
  arbitrary-W theorem separately on those sides.
- Proved a genus-2 Kodaira-dimension-one type-profile rigidity result. A
  decomposable example has exactly two summands, each of type `(6,2)` or
  `(20,0)`, so the total type uniquely determines the summand
  diffeomorphism-type multiset. Any positive answer to Baykur's Problem 9 in
  genus 2 must therefore use same-profile fibration, gluing, or embedded-neck
  data rather than different summand types.
- The primary Park source audit found his Proposition 29 already lists the
  same two numerical `(22,4)` split patterns. Park's `Z(2)` is not `W3`
  because their fundamental groups differ. The remaining `Z(1)` versus `W4`
  and `X(4)` comparisons are blocked by six curves defined only in EPS
  figures; no exact comparison is admitted until those encodings and three
  lantern relations are independently checked. The arXiv-v2 source archive
  SHA-256 is
  `d1bced130e9ce528b456738ca363a3ea17dc0b8316f9f6443d00dabf484519b1`.
- Added five deterministic geometric-decomposition artifacts, tamper tests,
  the ten-section theorem report, and a ranked adjacent-beam report. Novelty
  of the W application and packaged rigidity result remains unconfirmed.
- Final `make check` passed 136 pytest tests, 24 Section 5 steps, 8 Huang
  artifacts, 8 bounded-search artifacts, 17 neighboring-factorization
  artifacts, 1 boundary audit, 2 marked-lift artifacts, 7 published-block
  artifacts, 3 substitution artifacts, 8 W-block artifacts, 5 geometric
  artifacts, 2 generated Lean certificate checks, and the complete 3017-job
  Lean build.

## 2026-08-22 - hostile audit, novelty boundary, and next-theorem decision

- Hostile-audited the ambient cut-system and individual-neck theorems. The
  complete-system proof survives: the intrinsic complement invariant
  \(e(P_v)-2b_0(\partial P_v)\) gives
  \(\{3^{m-r},4^r,14^r,15^{m-r}\}\) and recovers \(r\). This proves only
  \(d_{\mathrm{emb}}\geq m+1\), not exhaustiveness.
- Corrected the individual-neck argument: aggregate side type \((n,s)\) does
  not determine the boundary exponent \(k\). The explicit counterexample is
  \(W_3^3\) versus \(W_2^2W_4^2\), both of type \((48,6)\) but with boundary
  powers 3 and 4. The complete collision calculation now checks the full
  \((k,n,s)\) data and uses a relative sidewise Hurwitz lemma.
- Wrote the twelve-level equivalence-relation map, focused primary-source
  literature map, and conservative novelty boundary. The local W shuttle is a
  straightforward application of standard transport; the unbounded ambient
  cut-system result and exact displayed-neck orbit formula remain the
  strongest plausibly new statements, pending expert confirmation.
- Completed targeted small-case screens. For \(m=1\), every prime split has
  exactly two summands and one of the two numerical profiles
  \((4,3)+(18,1)\) or \((6,2)+(16,2)\), but same-profile neck orbits remain
  unclassified. In genus-two Kodaira dimension one, only the three rigid
  profiles \((12,4),(26,2),(40,0)\) occur.
- Screened out the naive \(W_2W_5^\phi\) family, conditional on the standard
  source-chain/Humphries identification: Auroux's central-factor lemma removes
  every \(W_5\) conjugation relative to the native cut. The primary next goal
  is therefore the type-\((12,4)\) Matsumoto self-sum stabilizer/gluing/neck
  problem; the secondary beam is exhaustive classification for \(m=1\).
- Added the six requested audit/decision reports and a sixth deterministic
  geometric artifact. Final make check passed 140 pytest tests, every
  regeneration check (including 6 geometric artifacts), 2 generated Lean
  certificate checks, and the complete 3017-job Lean build.

## 2026-08-22 - Matsumoto pointed Torelli and ambient-neck verdict

- Formulated labeled, section-preserving Matsumoto self-sum gluings as the
  double quotient `A_F \\ Gamma_(2,1) / A_F`, where
  `A_F={phi:F^phi~_H F}`. Exact self-equivalences realize the entire
  symplectic stabilizer of the vanishing lattice, reducing same-free-homology
  candidates to pointed Torelli.
- A disagreement between the closed and pointed exact models stopped the
  search. The corrected one-section map kills the braid full twist and `r^2`
  but retains `[r,sigma_1]` until the marked point is forgotten. All prior
  pointed claims were rerun in a direct `S_(2,1)` model and an independent
  surface-group outer-automorphism model.
- The matching finite normalizer has two orbits on separating curves. This
  reduced the natural test to `d=(t_4 t_3)^6` but did not itself prove
  `d notin A_F`; curve-orbit separation and mapping-class stabilizer
  membership were kept distinct.
- Replaced the earlier bounded negative search by an exact local invariant.
  With `J=B_0B_1B_2c`, every factor of `F` lies in `C(J)`, a condition
  preserved by each Hurwitz move, while six factors of `F^d` fail it. Hence
  `d notin A_F`, `F^d not~_H F`, and `F F^d not~_H F F`.
- Identified the certified commutators `[J,f_i]` exactly as point pushes along
  inverse vanishing loops. The candidate `k=[1234554321,t_1]` pushes
  `x_2 x_1^-1`; a complete 216-state class-two outer quotient proves only
  `k notin <B_0,B_1,B_2,c>`, not `k notin A_F`.
- Proved the geometric stopping lemma: after forgetting the section, any
  Birman point-push gluing is isotopic to the untwisted fiber gluing, and a
  collar-supported diffeomorphism carries the native seam to itself. Thus
  `d` fails the same-fibration gate while `k` cannot change the unsectioned
  ambient neck. The final verdict is `structural Torelli reduction only`, not
  ambient nonuniqueness and not full rigidity.
- Added five end-stage reports, exact pushing-loop and finite-quotient audits,
  tamper tests, and updated specifications. Final gate passed 161 Python tests,
  every deterministic artifact check, and the 3017-job Lean build.

## 2026-08-22 - empirical research-method repository

- Reconstructed both projects chronologically from this log, surviving
  reports/certificates/tests, artifact times, and the timestamped session
  record. The reconstruction preserves the initial figure gate, boundary
  detour, incomplete `(a,b,r)` family framing, pointed-model disagreement,
  missing-`k` hostile-audit correction, and final stopping decisions.
- Added a ranked table of 18 decisive research moments, a failures and
  near-misses audit with preventive rules, a high-leverage technique audit,
  and a scope map separating general methods from low-dimensional-topology and
  project-specific tricks.
- Derived the ten-stage `RESEARCH_PLAYBOOK.md` and operational
  `RESEARCH_HEURISTICS.md` only after the empirical audit. Every stage records
  its source-project basis and an exit gate.
- Added ten domain-neutral templates for project start, literature mapping,
  category/equivalence, representation ladders, claim ledgers, computational
  artifacts, hostile audits, novelty audits, expert briefs, and project
  retrospectives.
- Added a comparative synthesis answering the twelve requested questions and
  ending with exactly ten episode-supported core principles. A dedicated test
  checks the required files, sections, empirical structure, template
  neutrality, and internal links.
- Final `make check` passed 169 Python tests, every deterministic artifact
  check, and the complete 3017-job Lean build.
