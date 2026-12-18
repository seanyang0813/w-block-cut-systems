import Huang.BlockShuttle
import Huang.WBlockFamily
import Mathlib.Data.List.Perm.Basic

/-!
# Complete literal W-block classification in Lean 4

For any group `G` and source-locked block data `WBlockData G` satisfying
`E.prod = x`, `z ∈ center G`, `(P ++ [x] ++ Q).prod = z`, and
`(R ++ [x]).prod = z`, this file proves:

1. `W4 W1 ~_H W2 W3` by pure Hurwitz moves (directly from
   `equal_product_block_shuttle`).
2. Sufficiency: equal `(k, n, s)` implies `PureHurwitzEquiv (eval w₁) (eval w₂)`
   for arbitrary finite literal W-words.
3. Full classification (`iff`): if `z` has infinite order and `isSep` is a
   conjugacy-invariant predicate matching the separating/total lengths of
   `W1, W2, W3, W4`, then `PureHurwitzEquiv (eval w₁) (eval w₂)` iff
   `(invK, invN, invS) w₁ = (invK, invN, invS) w₂`.
-/

namespace Huang.WBlockClassification

open Huang

inductive WBlock where
  | W1
  | W2
  | W3
  | W4
  deriving DecidableEq, Repr

def invK (w : List WBlock) : Nat := w.length

def invN (w : List WBlock) : Nat :=
  4 * w.count .W1 + 6 * w.count .W2 + 16 * w.count .W3 + 18 * w.count .W4

def invS (w : List WBlock) : Nat :=
  3 * w.count .W1 + 2 * w.count .W2 + 2 * w.count .W3 + 1 * w.count .W4

def sortedWord (a1 a2 a3 a4 : Nat) : List WBlock :=
  List.replicate a1 .W1 ++ List.replicate a2 .W2 ++
    List.replicate a3 .W3 ++ List.replicate a4 .W4

theorem count_sortedWord (a1 a2 a3 a4 : Nat) (b : WBlock) :
    (sortedWord a1 a2 a3 a4).count b =
      match b with
      | .W1 => a1
      | .W2 => a2
      | .W3 => a3
      | .W4 => a4 := by
  cases b <;> simp [sortedWord, List.count_append, List.count_replicate]

theorem length_eq_sum_counts (w : List WBlock) :
    w.length = w.count .W1 + w.count .W2 + w.count .W3 + w.count .W4 := by
  induction w with
  | nil => simp
  | cons b rest ih =>
      cases b <;> simp [ih] <;> omega

theorem perm_sortedWord (w : List WBlock) :
    w.Perm (sortedWord (w.count .W1) (w.count .W2) (w.count .W3) (w.count .W4)) := by
  rw [List.perm_iff_count]
  intro b
  rw [count_sortedWord]
  cases b <;> rfl

structure WBlockData (G : Type*) [Group G] where
  P : Factorization G
  Q : Factorization G
  R : Factorization G
  E : Factorization G
  x : G
  z : G
  hE : E.prod = x
  hz_center : z ∈ Subgroup.center G
  hW1 : (P ++ [x] ++ Q).prod = z
  hW2 : (R ++ [x]).prod = z

namespace WBlockData

variable {G : Type*} [Group G] (d : WBlockData G)

def block : WBlock → Factorization G
  | .W1 => d.P ++ [d.x] ++ d.Q
  | .W2 => d.R ++ [d.x]
  | .W3 => d.P ++ d.E ++ d.Q
  | .W4 => d.R ++ d.E

def eval (w : List WBlock) : Factorization G :=
  w.flatMap d.block

@[simp] theorem eval_nil : d.eval [] = [] := rfl

@[simp] theorem eval_cons (b : WBlock) (w : List WBlock) :
    d.eval (b :: w) = d.block b ++ d.eval w := rfl

@[simp] theorem eval_append (w₁ w₂ : List WBlock) :
    d.eval (w₁ ++ w₂) = d.eval w₁ ++ d.eval w₂ := by
  simp [eval, List.flatMap_append]

theorem block_prod (b : WBlock) : (d.block b).prod = d.z := by
  cases b with
  | W1 => exact d.hW1
  | W2 => exact d.hW2
  | W3 => simpa [block, List.prod_append, d.hE] using d.hW1
  | W4 => simpa [block, List.prod_append, d.hE] using d.hW2

theorem block_prod_mem_center (b : WBlock) : (d.block b).prod ∈ Subgroup.center G := by
  rw [d.block_prod]
  exact d.hz_center

theorem eval_prod (w : List WBlock) : (d.eval w).prod = d.z ^ w.length := by
  induction w with
  | nil => simp
  | cons b rest ih =>
      simp [eval_cons, List.prod_append, d.block_prod, ih, pow_succ']

/-- The universal shuttle `W4 W1 ~_H W2 W3` derived from `equal_product_block_shuttle`. -/
theorem shuttle_W4W1_W2W3 :
    PureHurwitzEquiv (d.eval [.W4, .W1]) (d.eval [.W2, .W3]) := by
  have hshuttle :
      PureHurwitzEquiv (d.E ++ d.P ++ [d.x]) ([d.x] ++ d.P ++ d.E) :=
    PureHurwitzEquiv.equal_product_block_shuttle d.E d.P [d.x] (by simpa using d.hE)
  have h := PureHurwitzEquiv.append_right d.Q (PureHurwitzEquiv.append_left d.R hshuttle)
  simpa [eval, block, List.append_assoc] using h

theorem shuttle_W2W3_W4W1 :
    PureHurwitzEquiv (d.eval [.W2, .W3]) (d.eval [.W4, .W1]) :=
  d.shuttle_W4W1_W2W3.symm

/-- Any permutation of W-blocks induces a pure-Hurwitz equivalence. -/
theorem eval_perm {w₁ w₂ : List WBlock} (h : w₁.Perm w₂) :
    PureHurwitzEquiv (d.eval w₁) (d.eval w₂) := by
  induction h with
  | nil => exact PureHurwitzEquiv.refl _
  | cons b _ ih => exact PureHurwitzEquiv.append_left (d.block b) ih
  | swap b₁ b₂ rest =>
      have hswap : PureHurwitzEquiv (d.block b₂ ++ d.block b₁) (d.block b₁ ++ d.block b₂) :=
        PureHurwitzEquiv.central_block_swap (d.block_prod_mem_center b₂) (d.block b₁)
      simpa [eval, List.append_assoc] using PureHurwitzEquiv.append_right (d.eval rest) hswap
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

theorem shuttle_step (a1 a2 a3 a4 : Nat) :
    PureHurwitzEquiv
      (d.eval (sortedWord a1 (a2 + 1) (a3 + 1) a4))
      (d.eval (sortedWord (a1 + 1) a2 a3 (a4 + 1))) := by
  have hp1 : (sortedWord a1 (a2 + 1) (a3 + 1) a4).Perm
      ([WBlock.W2, WBlock.W3] ++ sortedWord a1 a2 a3 a4) := by
    rw [List.perm_iff_count]
    intro b
    cases b <;> simp [count_sortedWord]
  have hp2 : ([WBlock.W4, WBlock.W1] ++ sortedWord a1 a2 a3 a4).Perm
      (sortedWord (a1 + 1) a2 a3 (a4 + 1)) := by
    rw [List.perm_iff_count]
    intro b
    cases b <;> simp [count_sortedWord]
  have h1 := d.eval_perm hp1
  have h2 := PureHurwitzEquiv.append_right (d.eval (sortedWord a1 a2 a3 a4)) d.shuttle_W2W3_W4W1
  have h2' :
      PureHurwitzEquiv
        (d.eval ([WBlock.W2, WBlock.W3] ++ sortedWord a1 a2 a3 a4))
        (d.eval ([WBlock.W4, WBlock.W1] ++ sortedWord a1 a2 a3 a4)) := by
    simpa [eval_append] using h2
  have h3 := d.eval_perm hp2
  exact h1.trans (h2'.trans h3)

theorem shuttle_iter (q a1 a2 a3 a4 : Nat) :
    PureHurwitzEquiv
      (d.eval (sortedWord a1 (a2 + q) (a3 + q) a4))
      (d.eval (sortedWord (a1 + q) a2 a3 (a4 + q))) := by
  induction q generalizing a1 a2 a3 a4 with
  | zero => simp [PureHurwitzEquiv.refl]
  | succ q ih =>
      have h1 : PureHurwitzEquiv
          (d.eval (sortedWord a1 (a2 + (q + 1)) (a3 + (q + 1)) a4))
          (d.eval (sortedWord (a1 + 1) (a2 + q) (a3 + q) (a4 + 1))) := by
        simpa [Nat.add_assoc] using d.shuttle_step a1 (a2 + q) (a3 + q) a4
      have h2 := ih (a1 + 1) a2 a3 (a4 + 1)
      have hsum1 : a1 + 1 + q = a1 + (q + 1) := by omega
      have hsum4 : a4 + 1 + q = a4 + (q + 1) := by omega
      rw [hsum1, hsum4] at h2
      exact h1.trans h2

/-- **Sufficiency**: equal `(k, n, s)` implies pure-Hurwitz equivalence for
arbitrary finite literal W-block words. -/
theorem equal_invariants_implies_pureHurwitzEquiv {w₁ w₂ : List WBlock}
    (hk : invK w₁ = invK w₂)
    (hn : invN w₁ = invN w₂)
    (hs : invS w₁ = invS w₂) :
    PureHurwitzEquiv (d.eval w₁) (d.eval w₂) := by
  set a1 := w₁.count .W1
  set a2 := w₁.count .W2
  set a3 := w₁.count .W3
  set a4 := w₁.count .W4
  set b1 := w₂.count .W1
  set b2 := w₂.count .W2
  set b3 := w₂.count .W3
  set b4 := w₂.count .W4
  have hk_int : (a1 : ℤ) + a2 + a3 + a4 = b1 + b2 + b3 + b4 := by
    have h1 := length_eq_sum_counts w₁
    have h2 := length_eq_sum_counts w₂
    unfold invK at hk
    omega
  have hn_int : 4 * (a1 : ℤ) + 6 * a2 + 16 * a3 + 18 * a4 =
      4 * b1 + 6 * b2 + 16 * b3 + 18 * b4 := by
    unfold invN at hn; omega
  have hs_int : 3 * (a1 : ℤ) + 2 * a2 + 2 * a3 + a4 =
      3 * b1 + 2 * b2 + 2 * b3 + b4 := by
    unfold invS at hs; omega
  have hker :=
    (WBlockFamily.equal_invariants_iff_kernel
      (a1 : ℤ) (a2 : ℤ) (a3 : ℤ) (a4 : ℤ)
      (b1 : ℤ) (b2 : ℤ) (b3 : ℤ) (b4 : ℤ)).mp
      ⟨hk_int, hn_int, hs_int⟩
  obtain ⟨t, ht1, ht2, ht3, ht4⟩ := hker
  have hsort1 : PureHurwitzEquiv (d.eval w₁) (d.eval (sortedWord a1 a2 a3 a4)) :=
    d.eval_perm (perm_sortedWord w₁)
  have hsort2 : PureHurwitzEquiv (d.eval (sortedWord b1 b2 b3 b4)) (d.eval w₂) :=
    (d.eval_perm (perm_sortedWord w₂)).symm
  by_cases hnonneg : 0 ≤ t
  · let q : ℕ := t.toNat
    have hq : (q : ℤ) = t := Int.toNat_of_nonneg hnonneg
    have e1 : a1 = b1 + q := by omega
    have e2 : b2 = a2 + q := by omega
    have e3 : b3 = a3 + q := by omega
    have e4 : a4 = b4 + q := by omega
    have hmid : PureHurwitzEquiv
        (d.eval (sortedWord a1 a2 a3 a4))
        (d.eval (sortedWord b1 b2 b3 b4)) := by
      rw [e1, e2, e3, e4]
      exact (d.shuttle_iter q b1 a2 a3 b4).symm
    exact hsort1.trans (hmid.trans hsort2)
  · let q : ℕ := (-t).toNat
    have hq : (q : ℤ) = -t := Int.toNat_of_nonneg (by omega)
    have e1 : b1 = a1 + q := by omega
    have e2 : a2 = b2 + q := by omega
    have e3 : a3 = b3 + q := by omega
    have e4 : b4 = a4 + q := by omega
    have hmid : PureHurwitzEquiv
        (d.eval (sortedWord a1 a2 a3 a4))
        (d.eval (sortedWord b1 b2 b3 b4)) := by
      rw [e1, e2, e3, e4]
      exact d.shuttle_iter q a1 b2 b3 a4
    exact hsort1.trans (hmid.trans hsort2)

theorem eval_length_formula
    (h1 : (d.block .W1).length = 7)
    (h2 : (d.block .W2).length = 8)
    (h3 : (d.block .W3).length = 18)
    (h4 : (d.block .W4).length = 19)
    (w : List WBlock) :
    (d.eval w).length = invN w + invS w := by
  induction w with
  | nil => simp [invN, invS]
  | cons b rest ih =>
      cases b <;> simp [eval_cons, h1, h2, h3, h4, ih, invN, invS] <;> omega

theorem eval_countP_formula (isSep : G → Bool)
    (h1 : (d.block .W1).countP isSep = 3)
    (h2 : (d.block .W2).countP isSep = 2)
    (h3 : (d.block .W3).countP isSep = 2)
    (h4 : (d.block .W4).countP isSep = 1)
    (w : List WBlock) :
    (d.eval w).countP isSep = invS w := by
  induction w with
  | nil => simp [invS]
  | cons b rest ih =>
      cases b <;>
        simp [eval_cons, List.countP_append, h1, h2, h3, h4, ih, invS] <;>
        omega

/-- **Complete literal W-block classification theorem.** -/
theorem wBlock_classification_iff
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
      (invK w₁ = invK w₂ ∧ invN w₁ = invN w₂ ∧ invS w₁ = invS w₂) := by
  constructor
  · intro heq
    have hk : invK w₁ = invK w₂ := by
      have hp := heq.prod_eq
      rw [d.eval_prod w₁, d.eval_prod w₂] at hp
      exact hz_inf hp
    have hs : invS w₁ = invS w₂ := by
      have hc := heq.countP_eq hsep_conj
      rwa [d.eval_countP_formula isSep hs1 hs2 hs3 hs4 w₁,
        d.eval_countP_formula isSep hs1 hs2 hs3 hs4 w₂] at hc
    have hns : invN w₁ + invS w₁ = invN w₂ + invS w₂ := by
      have hl := heq.length_eq
      rwa [d.eval_length_formula hl1 hl2 hl3 hl4 w₁,
        d.eval_length_formula hl1 hl2 hl3 hl4 w₂] at hl
    exact ⟨hk, by omega, hs⟩
  · rintro ⟨hk, hn, hs⟩
    exact d.equal_invariants_implies_pureHurwitzEquiv hk hn hs

end WBlockData

end Huang.WBlockClassification
