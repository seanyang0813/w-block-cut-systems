import Huang.WBlockClassification

namespace HuangTest.WBlockClassification

open Huang Huang.WBlockClassification

section Abstract

variable {G : Type*} [Group G] (d : WBlockData G)

example : PureHurwitzEquiv (d.eval [.W4, .W1]) (d.eval [.W2, .W3]) :=
  d.shuttle_W4W1_W2W3

example (w₁ w₂ : List WBlock)
    (hk : invK w₁ = invK w₂)
    (hn : invN w₁ = invN w₂)
    (hs : invS w₁ = invS w₂) :
    PureHurwitzEquiv (d.eval w₁) (d.eval w₂) :=
  d.equal_invariants_implies_pureHurwitzEquiv hk hn hs

example
    (hz_inf : Function.Injective (fun n : ℕ => d.z ^ n))
    (isSep : G → Bool)
    (hsep_conj : ∀ c g : G, isSep (conjL c g) = isSep g)
    (hl1 : (d.block .W1).length = 7)
    (hl2 : (d.block .W2).length = 8)
    (hl3 : (d.block .W3).length = 18)
    (hl4 : (d.block .W4).length = 19)
    (hs1 : (d.block .W1).countP isSep = 3)
    (hs2 : (d.block .W2).countP isSep = 2)
    (hs3 : (d.block .W3).countP isSep = 2)
    (hs4 : (d.block .W4).countP isSep = 1)
    (w₁ w₂ : List WBlock) :
    PureHurwitzEquiv (d.eval w₁) (d.eval w₂) ↔
      (invK w₁ = invK w₂ ∧ invN w₁ = invN w₂ ∧ invS w₁ = invS w₂) :=
  d.wBlock_classification_iff hz_inf isSep hsep_conj hl1 hl2 hl3 hl4 hs1 hs2 hs3 hs4 w₁ w₂

end Abstract

end HuangTest.WBlockClassification
