import Huang.TopologicalInvariants

namespace HuangTest.TopologicalInvariants

open Huang.TopologicalInvariants

example (n₁ s₁ n₂ s₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (hn : n₁ + n₂ = 16) (hs : s₁ + s₂ = 2) : False :=
  W3_indecomposable n₁ s₁ n₂ s₂ h1 h2 hn hs

example (m : ℕ) (hm : 1 ≤ m) :
    (m + 1) * (2 * m - 1) - 2 * ∑ j ∈ Finset.Ico 1 m, (m - j) =
      (m + 1) ^ 2 - 2 :=
  individual_neck_orbit_count m hm

example (m : ℕ) :
    ∑ r ∈ Finset.range (m + 1), m.choose r ^ 2 = (2 * m).choose m :=
  vandermonde_sq_sum m

end HuangTest.TopologicalInvariants
