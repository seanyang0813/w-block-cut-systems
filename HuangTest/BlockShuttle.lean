import Huang.BlockShuttle

namespace HuangTest.BlockShuttle

open Huang

section Abstract

variable {G : Type*} [Group G]

example (U P V : Factorization G) (h : U.prod = V.prod) :
    PureHurwitzEquiv (U ++ P ++ V) (V ++ P ++ U) :=
  PureHurwitzEquiv.equal_product_block_shuttle U P V h

example (V : Factorization G) :
    PureHurwitzEquiv V (V.map (conjL V.prod)) :=
  PureHurwitzEquiv.full_twist_equiv V

example (L W R : Factorization G) (hW : W.prod ∈ Subgroup.center G) :
    PureHurwitzEquiv (L ++ W ++ R) (L ++ R ++ W) :=
  PureHurwitzEquiv.central_block_insert_right L hW R

end Abstract

end HuangTest.BlockShuttle
