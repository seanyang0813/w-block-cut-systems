import Huang.CertificateKernel
import Mathlib.GroupTheory.Subgroup.Center

/-!
# Universal Hurwitz block-shuttle theorem

This module proves, in an arbitrary group `G`, that pure Hurwitz equivalence
(elementary forward/inverse Hurwitz moves without global conjugation) is an
equivalence relation and a congruence for list concatenation, preserves total
product, length, and conjugacy-invariant factor counts, satisfies the full-twist
identity `V ~_H V.map (conjL V.prod)`, and satisfies the equal-product block
shuttle theorem:

`U.prod = V.prod → PureHurwitzEquiv (U ++ P ++ V) (V ++ P ++ U)`.
-/

namespace Huang

section Conjugation

variable {G : Type*} [Group G]

@[simp] theorem conjL_one (g : G) : conjL 1 g = g := by
  simp [conjL]

@[simp] theorem conjL_self (g : G) : conjL g g = g := by
  simp [conjL]

theorem conjL_mul (a b g : G) : conjL (a * b) g = conjL a (conjL b g) := by
  simp [conjL, mul_assoc]

@[simp] theorem conjL_inv_cancel (a g : G) : conjL a⁻¹ (conjL a g) = g := by
  simp [conjL, mul_assoc]

@[simp] theorem conjL_cancel_inv (a g : G) : conjL a (conjL a⁻¹ g) = g := by
  simp [conjL, mul_assoc]

theorem conjL_conjL (a b g : G) :
    conjL (conjL a b) (conjL a g) = conjL (a * b) g := by
  simp [conjL, mul_assoc]

theorem conjL_mul_self_right (a b : G) : conjL (a * b) b = conjL a b := by
  simp [conjL, mul_assoc]

theorem conjL_of_mem_center {z : G} (hz : z ∈ Subgroup.center G) (g : G) :
    conjL z g = g := by
  rw [Subgroup.mem_center_iff] at hz
  simp [conjL, ← hz g]

theorem map_conjL_of_mem_center {z : G} (hz : z ∈ Subgroup.center G)
    (xs : Factorization G) :
    xs.map (conjL z) = xs := by
  induction xs with
  | nil => rfl
  | cons x rest ih => simp [conjL_of_mem_center hz x, ih]

end Conjugation

/-- Formal inverse of an elementary Hurwitz move. -/
def HurwitzOp.inv : HurwitzOp → HurwitzOp
  | .forward i => .inverse i
  | .inverse i => .forward i

section ReplayLemmas

variable {G : Type*} [Group G]

theorem forwardAt_inverseAt {index : Nat} {xs ys : Factorization G}
    (h : forwardAt index xs = some ys) :
    inverseAt index ys = some xs := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [forwardAt] at h
          | cons b rest =>
              simp only [forwardAt, Option.some.injEq] at h
              subst ys
              simp [inverseAt, mul_assoc]
  | succ index ih =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons first rest =>
          simp only [forwardAt] at h
          cases hstep : forwardAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys
              simp [inverseAt, ih hstep]

theorem inverseAt_forwardAt {index : Nat} {xs ys : Factorization G}
    (h : inverseAt index xs = some ys) :
    forwardAt index ys = some xs := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [inverseAt] at h
          | cons b rest =>
              simp only [inverseAt, Option.some.injEq] at h
              subst ys
              simp [forwardAt, mul_assoc]
  | succ index ih =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons first rest =>
          simp only [inverseAt] at h
          cases hstep : inverseAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys
              simp [forwardAt, ih hstep]

theorem applyHurwitz_inv {op : HurwitzOp} {xs ys : Factorization G}
    (h : applyHurwitz op xs = some ys) :
    applyHurwitz op.inv ys = some xs := by
  cases op with
  | forward i => exact forwardAt_inverseAt h
  | inverse i => exact inverseAt_forwardAt h

theorem replayHurwitz_append (ops₁ ops₂ : List HurwitzOp)
    (xs : Factorization G) :
    replayHurwitz (ops₁ ++ ops₂) xs =
      replayHurwitz ops₁ xs >>= replayHurwitz ops₂ := by
  induction ops₁ generalizing xs with
  | nil => simp [replayHurwitz]
  | cons op ops ih =>
      simp only [List.cons_append, replayHurwitz]
      cases hstep : applyHurwitz op xs with
      | none => simp
      | some mid => simp [ih mid]

theorem replayHurwitz_reverse {ops : List HurwitzOp} {xs ys : Factorization G}
    (h : replayHurwitz ops xs = some ys) :
    replayHurwitz (ops.reverse.map HurwitzOp.inv) ys = some xs := by
  induction ops generalizing xs with
  | nil =>
      simp only [replayHurwitz, Option.some.injEq] at h
      subst ys
      rfl
  | cons op rest ih =>
      simp only [replayHurwitz] at h
      cases hstep : applyHurwitz op xs with
      | none => simp [hstep] at h
      | some mid =>
          simp only [hstep] at h
          rw [List.reverse_cons, List.map_append, List.map_singleton,
            replayHurwitz_append, ih h]
          simp [replayHurwitz, applyHurwitz_inv hstep]

theorem forwardAt_append_right {index : Nat} {xs ys zs : Factorization G}
    (h : forwardAt index xs = some ys) :
    forwardAt index (xs ++ zs) = some (ys ++ zs) := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [forwardAt] at h
          | cons b rest =>
              simp only [forwardAt, Option.some.injEq] at h
              subst ys
              simp [forwardAt]
  | succ index ih =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons first rest =>
          simp only [forwardAt] at h
          cases hstep : forwardAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys
              simp [forwardAt, ih hstep]

theorem inverseAt_append_right {index : Nat} {xs ys zs : Factorization G}
    (h : inverseAt index xs = some ys) :
    inverseAt index (xs ++ zs) = some (ys ++ zs) := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [inverseAt] at h
          | cons b rest =>
              simp only [inverseAt, Option.some.injEq] at h
              subst ys
              simp [inverseAt]
  | succ index ih =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons first rest =>
          simp only [inverseAt] at h
          cases hstep : inverseAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys
              simp [inverseAt, ih hstep]

def HurwitzOp.shift (k : Nat) : HurwitzOp → HurwitzOp
  | .forward i => .forward (i + k)
  | .inverse i => .inverse (i + k)

theorem applyHurwitz_append_right {op : HurwitzOp} {xs ys zs : Factorization G}
    (h : applyHurwitz op xs = some ys) :
    applyHurwitz op (xs ++ zs) = some (ys ++ zs) := by
  cases op with
  | forward i => exact forwardAt_append_right h
  | inverse i => exact inverseAt_append_right h

theorem forwardAt_cons {index : Nat} {xs ys : Factorization G} (a : G)
    (h : forwardAt index xs = some ys) :
    forwardAt (index + 1) (a :: xs) = some (a :: ys) := by
  simp [forwardAt, h]

theorem inverseAt_cons {index : Nat} {xs ys : Factorization G} (a : G)
    (h : inverseAt index xs = some ys) :
    inverseAt (index + 1) (a :: xs) = some (a :: ys) := by
  simp [inverseAt, h]

theorem applyHurwitz_cons {op : HurwitzOp} {xs ys : Factorization G} (a : G)
    (h : applyHurwitz op xs = some ys) :
    applyHurwitz (op.shift 1) (a :: xs) = some (a :: ys) := by
  cases op with
  | forward i => exact forwardAt_cons a h
  | inverse i => exact inverseAt_cons a h

theorem replayHurwitz_append_right {ops : List HurwitzOp}
    {xs ys : Factorization G} (zs : Factorization G)
    (h : replayHurwitz ops xs = some ys) :
    replayHurwitz ops (xs ++ zs) = some (ys ++ zs) := by
  induction ops generalizing xs with
  | nil =>
      simp only [replayHurwitz, Option.some.injEq] at h
      subst ys
      rfl
  | cons op rest ih =>
      simp only [replayHurwitz] at h
      cases hstep : applyHurwitz op xs with
      | none => simp [hstep] at h
      | some mid =>
          simp only [hstep] at h
          simp [replayHurwitz, applyHurwitz_append_right hstep, ih h]

theorem replayHurwitz_cons {ops : List HurwitzOp}
    {xs ys : Factorization G} (a : G)
    (h : replayHurwitz ops xs = some ys) :
    replayHurwitz (ops.map (HurwitzOp.shift 1)) (a :: xs) = some (a :: ys) := by
  induction ops generalizing xs with
  | nil =>
      simp only [replayHurwitz, Option.some.injEq] at h
      subst ys
      rfl
  | cons op rest ih =>
      simp only [replayHurwitz] at h
      cases hstep : applyHurwitz op xs with
      | none => simp [hstep] at h
      | some mid =>
          simp only [hstep] at h
          simp [replayHurwitz, applyHurwitz_cons a hstep, ih h]

theorem forwardAt_length {index : Nat} {xs ys : Factorization G}
    (h : forwardAt index xs = some ys) : ys.length = xs.length := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [forwardAt] at h
          | cons b rest =>
              simp only [forwardAt, Option.some.injEq] at h
              subst ys; rfl
  | succ index ih =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons first rest =>
          simp only [forwardAt] at h
          cases hstep : forwardAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys; simp [ih hstep]

theorem inverseAt_length {index : Nat} {xs ys : Factorization G}
    (h : inverseAt index xs = some ys) : ys.length = xs.length := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [inverseAt] at h
          | cons b rest =>
              simp only [inverseAt, Option.some.injEq] at h
              subst ys; rfl
  | succ index ih =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons first rest =>
          simp only [inverseAt] at h
          cases hstep : inverseAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys; simp [ih hstep]

theorem forwardAt_countP {p : G → Bool}
    (hp : ∀ c g : G, p (conjL c g) = p g)
    {index : Nat} {xs ys : Factorization G}
    (h : forwardAt index xs = some ys) :
    ys.countP p = xs.countP p := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [forwardAt] at h
          | cons b rest =>
              simp only [forwardAt, Option.some.injEq] at h
              subst ys
              have hcb : p (a * b * a⁻¹) = p b := hp a b
              simp only [List.countP_cons, hcb]
              omega
  | succ index ih =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons first rest =>
          simp only [forwardAt] at h
          cases hstep : forwardAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys
              simp only [List.countP_cons, ih hstep]

theorem inverseAt_countP {p : G → Bool}
    (hp : ∀ c g : G, p (conjL c g) = p g)
    {index : Nat} {xs ys : Factorization G}
    (h : inverseAt index xs = some ys) :
    ys.countP p = xs.countP p := by
  induction index generalizing xs ys with
  | zero =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons a tail =>
          cases tail with
          | nil => simp [inverseAt] at h
          | cons b rest =>
              simp only [inverseAt, Option.some.injEq] at h
              subst ys
              have hca : p (b⁻¹ * a * b) = p a := by
                have := hp b⁻¹ a
                simpa [conjL] using this
              simp only [List.countP_cons, hca]
              omega
  | succ index ih =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons first rest =>
          simp only [inverseAt] at h
          cases hstep : inverseAt index rest with
          | none => simp [hstep] at h
          | some mid =>
              simp only [hstep, Option.map_some, Option.some.injEq] at h
              subst ys
              simp only [List.countP_cons, ih hstep]

end ReplayLemmas

/-- Pure Hurwitz equivalence: reachability by elementary forward and inverse
Hurwitz moves alone, without global conjugation. -/
def PureHurwitzEquiv [Group G] (xs ys : Factorization G) : Prop :=
  ∃ ops : List HurwitzOp, replayHurwitz ops xs = some ys

namespace PureHurwitzEquiv

variable {G : Type*} [Group G]

theorem refl (xs : Factorization G) : PureHurwitzEquiv xs xs :=
  ⟨[], rfl⟩

theorem symm {xs ys : Factorization G} (h : PureHurwitzEquiv xs ys) :
    PureHurwitzEquiv ys xs := by
  rcases h with ⟨ops, hops⟩
  exact ⟨ops.reverse.map HurwitzOp.inv, replayHurwitz_reverse hops⟩

theorem trans {xs ys zs : Factorization G}
    (h₁ : PureHurwitzEquiv xs ys) (h₂ : PureHurwitzEquiv ys zs) :
    PureHurwitzEquiv xs zs := by
  rcases h₁ with ⟨ops₁, h₁⟩
  rcases h₂ with ⟨ops₂, h₂⟩
  exact ⟨ops₁ ++ ops₂, by rw [replayHurwitz_append, h₁]; exact h₂⟩

theorem of_forward_zero (a b : G) (rest : Factorization G) :
    PureHurwitzEquiv (a :: b :: rest) (conjL a b :: a :: rest) :=
  ⟨[.forward 0], by simp [replayHurwitz, applyHurwitz, forwardAt, conjL]⟩

theorem of_inverse_zero (a b : G) (rest : Factorization G) :
    PureHurwitzEquiv (a :: b :: rest) (b :: conjL b⁻¹ a :: rest) :=
  ⟨[.inverse 0], by simp [replayHurwitz, applyHurwitz, inverseAt, conjL]⟩

theorem append_right {xs ys : Factorization G} (zs : Factorization G)
    (h : PureHurwitzEquiv xs ys) :
    PureHurwitzEquiv (xs ++ zs) (ys ++ zs) := by
  rcases h with ⟨ops, hops⟩
  exact ⟨ops, replayHurwitz_append_right zs hops⟩

theorem cons (a : G) {xs ys : Factorization G}
    (h : PureHurwitzEquiv xs ys) :
    PureHurwitzEquiv (a :: xs) (a :: ys) := by
  rcases h with ⟨ops, hops⟩
  exact ⟨ops.map (HurwitzOp.shift 1), replayHurwitz_cons a hops⟩

theorem append_left (zs : Factorization G) {xs ys : Factorization G}
    (h : PureHurwitzEquiv xs ys) :
    PureHurwitzEquiv (zs ++ xs) (zs ++ ys) := by
  induction zs with
  | nil => simpa using h
  | cons a rest ih => exact cons a ih

theorem append {xs₁ ys₁ xs₂ ys₂ : Factorization G}
    (h₁ : PureHurwitzEquiv xs₁ ys₁) (h₂ : PureHurwitzEquiv xs₂ ys₂) :
    PureHurwitzEquiv (xs₁ ++ xs₂) (ys₁ ++ ys₂) :=
  (append_right xs₂ h₁).trans (append_left ys₁ h₂)

theorem total_eq {xs ys : Factorization G} (h : PureHurwitzEquiv xs ys) :
    total xs = total ys := by
  rcases h with ⟨ops, hops⟩
  exact (replayHurwitz_total hops).symm

theorem prod_eq {xs ys : Factorization G} (h : PureHurwitzEquiv xs ys) :
    xs.prod = ys.prod :=
  total_eq h

theorem length_eq {xs ys : Factorization G} (h : PureHurwitzEquiv xs ys) :
    xs.length = ys.length := by
  rcases h with ⟨ops, hops⟩
  induction ops generalizing xs with
  | nil =>
      simp only [replayHurwitz, Option.some.injEq] at hops
      subst ys; rfl
  | cons op rest ih =>
      simp only [replayHurwitz] at hops
      cases hstep : applyHurwitz op xs with
      | none => simp [hstep] at hops
      | some mid =>
          simp only [hstep] at hops
          have hlen : mid.length = xs.length := by
            cases op with
            | forward i => exact forwardAt_length hstep
            | inverse i => exact inverseAt_length hstep
          exact (ih hops).symm ▸ hlen.symm

theorem countP_eq {p : G → Bool}
    (hp : ∀ c g : G, p (conjL c g) = p g)
    {xs ys : Factorization G} (h : PureHurwitzEquiv xs ys) :
    xs.countP p = ys.countP p := by
  rcases h with ⟨ops, hops⟩
  induction ops generalizing xs with
  | nil =>
      simp only [replayHurwitz, Option.some.injEq] at hops
      subst ys; rfl
  | cons op rest ih =>
      simp only [replayHurwitz] at hops
      cases hstep : applyHurwitz op xs with
      | none => simp [hstep] at hops
      | some mid =>
          simp only [hstep] at hops
          have hc : mid.countP p = xs.countP p := by
            cases op with
            | forward i => exact forwardAt_countP hp hstep
            | inverse i => exact inverseAt_countP hp hstep
          exact hc.symm.trans (ih hops)

/-- Moving a single factor `b` left across a block `A` via forward Hurwitz moves. -/
theorem forward_single_right (A : Factorization G) (b : G) :
    PureHurwitzEquiv (A ++ [b]) (conjL A.prod b :: A) := by
  induction A with
  | nil => simp [refl]
  | cons a rest ih =>
      have h1 : PureHurwitzEquiv (a :: (rest ++ [b])) (a :: conjL rest.prod b :: rest) :=
        cons a ih
      have h2 : PureHurwitzEquiv (a :: conjL rest.prod b :: rest)
          (conjL a (conjL rest.prod b) :: a :: rest) :=
        of_forward_zero a (conjL rest.prod b) rest
      simpa [conjL_mul, List.cons_append] using h1.trans h2

/-- Moving a block `A` right across a block `B` by forward Hurwitz moves
conjugates every factor of `B` by `A.prod`. -/
theorem forwardBlockExchange (A B : Factorization G) :
    PureHurwitzEquiv (A ++ B) (B.map (conjL A.prod) ++ A) := by
  induction B generalizing A with
  | nil => simp [refl]
  | cons b rest ih =>
      have h1 : PureHurwitzEquiv ((A ++ [b]) ++ rest) ((conjL A.prod b :: A) ++ rest) :=
        append_right rest (forward_single_right A b)
      have h2 : PureHurwitzEquiv (conjL A.prod b :: (A ++ rest))
          (conjL A.prod b :: (rest.map (conjL A.prod) ++ A)) :=
        cons (conjL A.prod b) (ih A)
      simpa [List.append_assoc] using h1.trans h2

/-- Moving a single factor `a` right across a block `B` via inverse Hurwitz moves. -/
theorem inverse_single_left (a : G) (B : Factorization G) :
    PureHurwitzEquiv (a :: B) (B ++ [conjL B.prod⁻¹ a]) := by
  induction B generalizing a with
  | nil => simp [refl]
  | cons b rest ih =>
      have h1 : PureHurwitzEquiv (a :: b :: rest) (b :: conjL b⁻¹ a :: rest) :=
        of_inverse_zero a b rest
      have h2 : PureHurwitzEquiv (b :: (conjL b⁻¹ a :: rest))
          (b :: (rest ++ [conjL rest.prod⁻¹ (conjL b⁻¹ a)])) :=
        cons b (ih (conjL b⁻¹ a))
      have hprod : conjL rest.prod⁻¹ (conjL b⁻¹ a) = conjL (b * rest.prod)⁻¹ a := by
        rw [← conjL_mul, mul_inv_rev]
      simpa [hprod] using h1.trans h2

/-- Moving a block `B` left across a block `A` by inverse Hurwitz moves
conjugates every factor of `A` by `B.prod⁻¹`. -/
theorem inverseBlockExchange (A B : Factorization G) :
    PureHurwitzEquiv (A ++ B) (B ++ A.map (conjL B.prod⁻¹)) := by
  induction A generalizing B with
  | nil => simp [refl]
  | cons a rest ih =>
      have h1 : PureHurwitzEquiv (a :: (rest ++ B))
          (a :: (B ++ rest.map (conjL B.prod⁻¹))) :=
        cons a (ih B)
      have h2 : PureHurwitzEquiv ((a :: B) ++ rest.map (conjL B.prod⁻¹))
          ((B ++ [conjL B.prod⁻¹ a]) ++ rest.map (conjL B.prod⁻¹)) :=
        append_right (rest.map (conjL B.prod⁻¹)) (inverse_single_left a B)
      simpa [List.append_assoc] using h1.trans h2

/-- A block with central product commutes past any adjacent block by pure Hurwitz moves. -/
theorem central_block_swap {A : Factorization G} (hA : A.prod ∈ Subgroup.center G)
    (B : Factorization G) :
    PureHurwitzEquiv (A ++ B) (B ++ A) := by
  simpa [map_conjL_of_mem_center hA B] using forwardBlockExchange A B

/-- Sliding a central block `W` past a right block `R` inside `L ++ W ++ R`. -/
theorem central_block_insert_right (L : Factorization G) {W : Factorization G}
    (hW : W.prod ∈ Subgroup.center G) (R : Factorization G) :
    PureHurwitzEquiv (L ++ W ++ R) (L ++ R ++ W) := by
  simpa [List.append_assoc] using append_left L (central_block_swap hW R)

private theorem full_twist_step (P Q : Factorization G) :
    PureHurwitzEquiv
      ((P ++ Q).map (conjL Q.prod))
      (Q.map (conjL (Q.prod * P.prod)) ++ P.map (conjL (Q.prod * P.prod))) := by
  induction P generalizing Q with
  | nil => simp [refl]
  | cons p rest ih =>
      have hhead :
          ((p :: rest) ++ Q).map (conjL Q.prod) =
            [conjL Q.prod p] ++ (rest ++ Q).map (conjL Q.prod) := by
        simp
      have h1 :
          PureHurwitzEquiv
            ([conjL Q.prod p] ++ (rest ++ Q).map (conjL Q.prod))
            (((rest ++ Q).map (conjL Q.prod)).map (conjL (conjL Q.prod p)) ++
              [conjL Q.prod p]) := by
        simpa using forwardBlockExchange [conjL Q.prod p] ((rest ++ Q).map (conjL Q.prod))
      have hmap :
          ((rest ++ Q).map (conjL Q.prod)).map (conjL (conjL Q.prod p)) ++
              [conjL Q.prod p] =
            (rest ++ (Q ++ [p])).map (conjL (Q ++ [p]).prod) := by
        simp only [List.map_map, List.map_append, List.map_singleton, List.prod_append,
          List.prod_singleton, List.append_assoc]
        congr 1
        · apply List.map_congr_left
          intro g _
          exact conjL_conjL Q.prod p g
        · congr 1
          · apply List.map_congr_left
            intro g _
            exact conjL_conjL Q.prod p g
          · congr 1
            exact (conjL_mul_self_right Q.prod p).symm
      have h2 := ih (Q ++ [p])
      rw [hhead]
      have h12 : PureHurwitzEquiv
          ([conjL Q.prod p] ++ (rest ++ Q).map (conjL Q.prod))
          ((Q ++ [p]).map (conjL ((Q ++ [p]).prod * rest.prod)) ++
            rest.map (conjL ((Q ++ [p]).prod * rest.prod))) :=
        h1.trans (hmap ▸ h2)
      have hassoc : (Q ++ [p]).prod * rest.prod = Q.prod * (p :: rest).prod := by
        simp [mul_assoc]
      have htarget :
          (Q ++ [p]).map (conjL ((Q ++ [p]).prod * rest.prod)) ++
              rest.map (conjL ((Q ++ [p]).prod * rest.prod)) =
            Q.map (conjL (Q.prod * (p :: rest).prod)) ++
              (p :: rest).map (conjL (Q.prod * (p :: rest).prod)) := by
        rw [hassoc]
        simp [List.append_assoc]
      exact htarget ▸ h12

/-- Full-twist identity: any factorization is pure-Hurwitz equivalent to its
simultaneous conjugate by its own total product. -/
theorem full_twist_equiv (V : Factorization G) :
    PureHurwitzEquiv V (V.map (conjL V.prod)) := by
  have hid : ∀ xs : Factorization G, xs.map (conjL (1 : G)) = xs := by
    intro xs
    induction xs with
    | nil => rfl
    | cons v rest ih => simp [conjL_one, ih]
  simpa [hid V] using full_twist_step V []

/-- **Universal equal-product block-shuttle theorem.**
In any group `G`, if `U.prod = V.prod`, then `U ++ P ++ V` is pure-Hurwitz
equivalent to `V ++ P ++ U` with no centrality hypothesis and no global
conjugation. -/
theorem equal_product_block_shuttle (U P V : Factorization G)
    (h : U.prod = V.prod) :
    PureHurwitzEquiv (U ++ P ++ V) (V ++ P ++ U) := by
  have h1 : PureHurwitzEquiv (U ++ (P ++ V))
      (P.map (conjL U.prod) ++ V.map (conjL U.prod) ++ U) := by
    simpa [List.map_append, List.append_assoc] using forwardBlockExchange U (P ++ V)
  have h2 : PureHurwitzEquiv
      (P.map (conjL U.prod) ++ V.map (conjL U.prod) ++ U)
      (P.map (conjL U.prod) ++ V ++ U) := by
    have hv : PureHurwitzEquiv (V.map (conjL U.prod)) V := by
      rw [h]; exact (full_twist_equiv V).symm
    exact append_right U (append_left (P.map (conjL U.prod)) hv)
  have h3 : PureHurwitzEquiv
      ((P.map (conjL U.prod) ++ V) ++ U)
      ((V ++ (P.map (conjL U.prod)).map (conjL V.prod⁻¹)) ++ U) :=
    append_right U (inverseBlockExchange (P.map (conjL U.prod)) V)
  have hcancel : (P.map (conjL U.prod)).map (conjL V.prod⁻¹) = P := by
    rw [h, List.map_map]
    conv_rhs => rw [← List.map_id P]
    apply List.map_congr_left
    intro g _
    exact conjL_inv_cancel V.prod g
  rw [hcancel] at h3
  have h12 : PureHurwitzEquiv (U ++ P ++ V) (P.map (conjL U.prod) ++ V ++ U) := by
    simpa [List.append_assoc] using h1.trans h2
  exact h12.trans (by simpa [List.append_assoc] using h3)

end PureHurwitzEquiv

end Huang
