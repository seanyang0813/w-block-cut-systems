import Huang
import Mathlib.GroupTheory.FreeGroup.Reduce

namespace HuangTest

open Huang

section Abstract

variable {G : Type*} [Group G]

example (a b : G) : forwardAt 0 [a, b] = some [a * b * a⁻¹, a] := rfl

example (a b : G) : inverseAt 0 [a, b] = some [b, b⁻¹ * a * b] := rfl

example (a : G) : forwardAt 0 [a] = none := rfl

example (a : G) : inverseAt 1 [a] = none := rfl

example (a b : G) :
    replayHurwitz [.forward 0, .inverse 0] [a, b] = some [a, b] := by
  simp [replayHurwitz, applyHurwitz, forwardAt, inverseAt, mul_assoc]

end Abstract

end HuangTest
