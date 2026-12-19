# Literature comparison matrix

Status: hostile comparison completed at the level of logical implication,
not keyword coincidence. “Immediate corollary” means that the cited source
supplies the substantive monodromy relation and only the elementary
indecomposability/component-count argument in
`03_stabilization_attack.md` is added.

## 1. Comparison table

| Result | Genus | One fixed LF? | Arbitrarily many? | Indecomposable pieces? | Embedded systems? | Quotient by arbitrary \(\mathrm{Diff}^+(X)\)? |
|---|---|---|---|---|---|---|
| Auroux 2003 stable normal form | \(2\) | yes, after common stabilization | not stated by the theorem | not ensured | original interfaces not tracked | no |
| Auroux 2003, Lemma 8: \(U_1^2\sim_HU_0^3\), iterated | \(2\) | **yes** | **yes, \(m+1\)** | **yes**, after standard type constraints | **yes**, keep all literal block boundaries | **yes**, component count; immediate corollary |
| Auroux 2005 stable classification with sections | all \(g\) | yes, after common stabilization | not stated | not ensured | original interfaces not tracked | no |
| EHKT universal stabilization | \(g>2\) in the universal theorem | yes, after stabilization | not stated | not ensured | gluing choices erased, interfaces not classified | no |
| Endo--Kamada \((g+1)N_0\sim2N_1\), specialized to \(g=2\) | hyperelliptic, including \(2\) | **yes** | **yes**, by iteration | **yes** for the genus-two \(20/30\) blocks | **yes** | **yes**, same immediate corollary as Auroux |
| Baykur 2016 decomposition discussion | \(g\ge2\) | discusses stable-equivalence examples | “many,” not the exact embedded theorem | theorem fixes indecomposable inputs for a specified number of summands | compares decompositions/summand diffeomorphism types | no embedded-orbit theorem |
| Park 2017 genus-two decomposition analysis | \(2\) | isolated same-total/profile phenomena | no unbounded embedded conclusion | yes in cases analyzed | no orbit classification of interfaces | no |
| Baykur--Korkmaz W construction plus the present shuttle | \(2\) | **yes** | **yes, \(m+1\)** | **yes** | **yes, all with equal cardinality** | **yes**, intrinsic complement profile |
| Çengel--Karakurt partial decompositions | any applicable genus, over a disk | not the closed-fibration question | no | no | cuts used for signature calculation | no |
| Baykur--Hayano marked monodromy correspondence | general marked/multisection setting | supplies the equivalence dictionary | no decomposition family by itself | no | no splitting-system invariant | no |
| Lee--Serván section-orbit results | various Lefschetz fibrations | yes | concerns sections, not decompositions | not applicable | embedded sections, not splitting hypersurfaces | automorphisms of a fibration, not this arbitrary-ambient problem |

Primary sources:
[Auroux 2003](https://arxiv.org/abs/math/0204285),
[Auroux 2005](https://arxiv.org/abs/math/0412120),
[EHKT](https://arxiv.org/abs/1403.7946),
[Endo--Kamada](https://arxiv.org/abs/1306.2707),
[Baykur](https://arxiv.org/abs/1407.5351),
[Park](https://arxiv.org/abs/1507.04041),
[Baykur--Korkmaz](https://arxiv.org/abs/1510.00089),
[Baykur--Hayano](https://arxiv.org/abs/1504.03051v2),
[Çengel--Karakurt](https://arxiv.org/abs/1907.11507), and
[Lee--Serván](https://arxiv.org/abs/2409.15265).

## 2. Levels A--D

The comparison is clearest as a hierarchy:

| level | assertion | status in the decisive Auroux route |
|---|---|---|
| A | two different block factorizations are Hurwitz equivalent | explicitly published |
| B | they are fiber-sum presentations of one Lefschetz fibration | explicitly interpreted by Auroux |
| C | the presentations split into different numbers of indecomposable summands | published relation plus standard genus-two type constraints |
| D | the complete embedded systems are inequivalent modulo arbitrary ambient diffeomorphisms | immediate component-count corollary |

The primary question asks for Level D. It is not enough that the exact
phrase “ambiently inequivalent complete splitting systems” is absent from a
paper. The test is whether the conclusion follows directly from published
input. Here it does.

## 3. What the W theorem is and is not compared with

The W systems pass all six columns in the table, but so does the iterated
Auroux relation. Therefore the broad unboundedness statement is not a
defensible novelty claim.

The surviving mathematical distinction is narrower:

- Auroux's displayed systems have \(2m+r-1\) interfaces, so cardinality
  distinguishes them;
- every W system has \(2m-1\) interfaces;
- the W systems remain ambiently inequivalent only after comparing the
  intrinsic capped-complement Euler multiset; and
- the W equivalence is established in \(\Gamma_2^1\), preserving a
  distinguished section.

No source in the checked set was found to state this equal-cardinality
W-specific refinement. That negative search is not a novelty theorem, and
it is not needed for the audit verdict.

## 4. Exact literature conclusion

The strongest honest conclusion is:

> The exact broad theorem posed in the primary question is already an
> elementary consequence of Auroux's published genus-two Hurwitz relation
> (and independently of the corresponding Endo--Kamada chart relation),
> once standard indecomposability constraints and connected-component
> invariance are supplied.

The W calculation remains a nontrivial equal-cardinality refinement, but
its novelty and significance require a separately posed comparison rather
than relabeling the broad theorem.
