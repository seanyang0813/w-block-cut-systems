import Huang.WBlockFamily

namespace HuangTest.WBlockFamily

example :
    (1 + 1 : ℤ) = 1 + 1 ∧
    (4 + 18 : ℤ) = 6 + 16 ∧
    (3 + 1 : ℤ) = 2 + 2 :=
  Huang.WBlockFamily.base_relation_preserves_invariants

example (d1 d2 d3 d4 : ℤ)
    (hk : d1 + d2 + d3 + d4 = 0)
    (hn : 4 * d1 + 6 * d2 + 16 * d3 + 18 * d4 = 0)
    (hs : 3 * d1 + 2 * d2 + 2 * d3 + d4 = 0) :
    d2 = -d1 ∧ d3 = -d1 ∧ d4 = d1 :=
  Huang.WBlockFamily.integer_kernel_generated d1 d2 d3 d4 hk hn hs

end HuangTest.WBlockFamily
