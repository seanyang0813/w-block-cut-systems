import Mathlib.Algebra.BigOperators.Group.List.Lemmas

/-!
# Abstract Hurwitz certificate kernel

This file proves only representation-independent group facts. It does not
formalize a mapping class group or justify any geometric curve encoding.
-/

namespace Huang

abbrev Factorization (G : Type*) := List G

def total [Mul G] [One G] (factors : Factorization G) : G :=
  factors.prod

def conjL [Group G] (conjugator element : G) : G :=
  conjugator * element * conjugator⁻¹

def forwardAt [Group G] : Nat → Factorization G → Option (Factorization G)
  | 0, a :: b :: rest => some ((a * b * a⁻¹) :: a :: rest)
  | index + 1, first :: rest => (forwardAt index rest).map (first :: ·)
  | _, _ => none

def inverseAt [Group G] : Nat → Factorization G → Option (Factorization G)
  | 0, a :: b :: rest => some (b :: (b⁻¹ * a * b) :: rest)
  | index + 1, first :: rest => (inverseAt index rest).map (first :: ·)
  | _, _ => none

theorem forward_pair_product [Group G] (a b : G) :
    (a * b * a⁻¹) * a = a * b := by
  simp [mul_assoc]

theorem inverse_pair_product [Group G] (a b : G) :
    b * (b⁻¹ * a * b) = a * b := by
  simp [mul_assoc]

theorem forwardAt_total [Group G] {index : Nat} {xs ys : Factorization G}
    (h : forwardAt index xs = some ys) :
    total ys = total xs := by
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
              simp [total, mul_assoc]
  | succ index ih =>
      cases xs with
      | nil => simp [forwardAt] at h
      | cons first rest =>
          simp only [forwardAt] at h
          cases hstep : forwardAt index rest with
          | none => simp [hstep] at h
          | some intermediate =>
            simp only [hstep, Option.map_some, Option.some.injEq] at h
            subst ys
            change first * total intermediate = first * total rest
            rw [ih hstep]

theorem inverseAt_total [Group G] {index : Nat} {xs ys : Factorization G}
    (h : inverseAt index xs = some ys) :
    total ys = total xs := by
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
              simp [total, mul_assoc]
  | succ index ih =>
      cases xs with
      | nil => simp [inverseAt] at h
      | cons first rest =>
          simp only [inverseAt] at h
          cases hstep : inverseAt index rest with
          | none => simp [hstep] at h
          | some intermediate =>
            simp only [hstep, Option.map_some, Option.some.injEq] at h
            subst ys
            change first * total intermediate = first * total rest
            rw [ih hstep]

inductive HurwitzOp where
  | forward (index : Nat)
  | inverse (index : Nat)
  deriving DecidableEq, Repr

def applyHurwitz [Group G] : HurwitzOp → Factorization G → Option (Factorization G)
  | .forward index, factors => forwardAt index factors
  | .inverse index, factors => inverseAt index factors

def replayHurwitz [Group G] :
    List HurwitzOp → Factorization G → Option (Factorization G)
  | [], factors => some factors
  | operation :: operations, factors =>
      applyHurwitz operation factors >>= replayHurwitz operations

theorem applyHurwitz_total [Group G] {operation : HurwitzOp}
    {xs ys : Factorization G} (h : applyHurwitz operation xs = some ys) :
    total ys = total xs := by
  cases operation with
  | forward index => exact forwardAt_total h
  | inverse index => exact inverseAt_total h

theorem replayHurwitz_total [Group G] {operations : List HurwitzOp}
    {xs ys : Factorization G} (h : replayHurwitz operations xs = some ys) :
    total ys = total xs := by
  induction operations generalizing xs with
  | nil =>
      simp only [replayHurwitz, Option.some.injEq] at h
      subst ys
      rfl
  | cons operation operations ih =>
      simp only [replayHurwitz] at h
      cases hstep : applyHurwitz operation xs with
      | none => simp [hstep] at h
      | some intermediate =>
          simp only [hstep] at h
          exact (ih h).trans (applyHurwitz_total hstep)

def globalConjugate [Group G] (conjugator : G)
    (factors : Factorization G) : Factorization G :=
  factors.map (conjL conjugator)

def cyclic (amount : Nat) (factors : Factorization G) : Factorization G :=
  factors.rotate amount

theorem globalConjugate_total [Group G] (conjugator : G)
    (factors : Factorization G) :
    total (globalConjugate conjugator factors) =
      conjL conjugator (total factors) := by
  induction factors with
  | nil => simp [total, globalConjugate, conjL]
  | cons factor factors ih =>
      change
        conjL conjugator factor * total (globalConjugate conjugator factors) =
          conjL conjugator (factor * total factors)
      rw [ih]
      simp [conjL, mul_assoc]

def IsIdentityFactorization [Group G] (factors : Factorization G) : Prop :=
  total factors = 1

theorem globalConjugate_identity [Group G] {conjugator : G}
    {factors : Factorization G} (h : IsIdentityFactorization factors) :
    IsIdentityFactorization (globalConjugate conjugator factors) := by
  rw [IsIdentityFactorization, globalConjugate_total, h]
  simp [conjL]

theorem cyclic_identity [Group G] {factors : Factorization G}
    (amount : Nat) (h : IsIdentityFactorization factors) :
    IsIdentityFactorization (cyclic amount factors) := by
  exact List.prod_rotate_eq_one_of_prod_eq_one h amount

inductive EquivalenceOp (G : Type*) where
  | hurwitz (operation : HurwitzOp)
  | globalConjugation (conjugator : G)
  | cyclic (amount : Nat)
  deriving DecidableEq, Repr

def applyEquivalence [Group G] :
    EquivalenceOp G → Factorization G → Option (Factorization G)
  | .hurwitz operation, factors => applyHurwitz operation factors
  | .globalConjugation conjugator, factors =>
      some (globalConjugate conjugator factors)
  | .cyclic amount, factors => some (cyclic amount factors)

def replayEquivalence [Group G] :
    List (EquivalenceOp G) → Factorization G → Option (Factorization G)
  | [], factors => some factors
  | operation :: operations, factors =>
      applyEquivalence operation factors >>= replayEquivalence operations

theorem applyEquivalence_identity [Group G] {operation : EquivalenceOp G}
    {xs ys : Factorization G} (hstep : applyEquivalence operation xs = some ys)
    (hx : IsIdentityFactorization xs) : IsIdentityFactorization ys := by
  cases operation with
  | hurwitz operation =>
      simp only [applyEquivalence] at hstep
      rw [IsIdentityFactorization, applyHurwitz_total hstep, hx]
  | globalConjugation conjugator =>
      simp only [applyEquivalence, Option.some.injEq] at hstep
      subst ys
      exact globalConjugate_identity hx
  | cyclic amount =>
      simp only [applyEquivalence, Option.some.injEq] at hstep
      subst ys
      exact cyclic_identity amount hx

theorem replayEquivalence_identity [Group G]
    {operations : List (EquivalenceOp G)} {xs ys : Factorization G}
    (hreplay : replayEquivalence operations xs = some ys)
    (hx : IsIdentityFactorization xs) : IsIdentityFactorization ys := by
  induction operations generalizing xs with
  | nil =>
      simp only [replayEquivalence, Option.some.injEq] at hreplay
      subst ys
      exact hx
  | cons operation operations ih =>
      simp only [replayEquivalence] at hreplay
      cases hstep : applyEquivalence operation xs with
      | none => simp [hstep] at hreplay
      | some intermediate =>
          simp only [hstep] at hreplay
          exact ih hreplay (applyEquivalence_identity hstep hx)

structure Certificate (G : Type*) where
  start : Factorization G
  operations : List (EquivalenceOp G)
  expected : Factorization G

def Certificate.Valid [Group G] (certificate : Certificate G) : Prop :=
  replayEquivalence certificate.operations certificate.start =
    some certificate.expected

theorem Certificate.preservesIdentity [Group G] {certificate : Certificate G}
    (hvalid : certificate.Valid)
    (hstart : IsIdentityFactorization certificate.start) :
    IsIdentityFactorization certificate.expected :=
  replayEquivalence_identity hvalid hstart

end Huang
