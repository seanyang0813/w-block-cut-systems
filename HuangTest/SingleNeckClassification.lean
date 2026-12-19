import Huang.SingleNeckClassification

namespace HuangTest

open Huang.SingleNeckClassification

example : (nontrivialTargetPoints 2).card = 17 := card_nontrivialTargetPoints 2 (by omega)
example : (nontrivialTargetPoints 3).card = 42 := card_nontrivialTargetPoints 3 (by omega)
example : (nontrivialTargetPoints 4).card = 77 := card_nontrivialTargetPoints 4 (by omega)

example (m : ℕ) (hm : 2 ≤ m) :
    ((nontrivialTargetPoints m).card + if Even m then 1 else 0) / 2 = (5 * m ^ 2 - 2) / 2 :=
  unordered_single_neck_es_count m hm

example (m : ℕ) (hm : 4 ≤ m) := single_neck_es_incomplete_m_ge_4 m hm
example (m : ℕ) (hm : 8 ≤ m) := single_neck_triple_pi1_split_m_ge_8 m hm

end HuangTest
