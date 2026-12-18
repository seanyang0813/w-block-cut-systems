import Mathlib.Data.Nat.Choose.Vandermonde
import Mathlib.GroupTheory.GroupAction.Basic
import Mathlib.Tactic

/-!
# Formal topological invariants, geography rigidity, all-`m` neck orbits, and combinatorial bounds

This module proves in Lean 4 (with zero `sorry` and no extra axioms):

1. Baykur--Korkmaz Lemma 5 arithmetic indecomposability of `(4,3), (6,2), (16,2), (18,1)`.
2. Exact `m = 1` prime profile exhaustiveness for type `(22, 4)`: every proper
   admissible split has two summands, either `{(4,3),(18,1)}` or `{(6,2),(16,2)}`.
3. Genus-2 `κ = 1` type rigidity: `n + 7s = 40` admits only two-summand
   decompositions with summands in `{(6,2), (20,0)}`, uniquely determined by
   the total `(n, s)`.
4. **Theorem D (all-`m` individual-neck orbit classification)**: exact iff
   characterization of unordered side `(n, s)` collisions across all `m ≥ 1`,
   and the orbit-count formula `(m + 1) * (2 * m - 1) - 2 * ∑_{j=1}^{m-1}(m - j) = (m + 1)^2 - 2`.
5. **Theorem C combinatorial identities**: Vandermonde's identity for the
   W-family and the orbit-stabilizer lower bound on `G`-orbits.
-/

namespace Huang.TopologicalInvariants

/-- Necessary numerical conditions of Baykur--Korkmaz Lemma 5 for a nontrivial
relatively minimal genus-two Lefschetz fibration of type `(n, s)`. -/
def satisfiesGenus2Constraints (n s : ℕ) : Prop :=
  (n + 2 * s) % 10 = 0 ∧ 3 + s ≤ 2 * n ∧ 20 ≤ n + 7 * s

theorem W1_indecomposable (n₁ s₁ n₂ s₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (hn : n₁ + n₂ = 4) (hs : s₁ + s₂ = 3) : False := by
  unfold satisfiesGenus2Constraints at h1 h2; omega

theorem W2_indecomposable (n₁ s₁ n₂ s₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (hn : n₁ + n₂ = 6) (hs : s₁ + s₂ = 2) : False := by
  unfold satisfiesGenus2Constraints at h1 h2; omega

theorem W3_indecomposable (n₁ s₁ n₂ s₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (hn : n₁ + n₂ = 16) (hs : s₁ + s₂ = 2) : False := by
  unfold satisfiesGenus2Constraints at h1 h2; omega

theorem W4_indecomposable (n₁ s₁ n₂ s₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (hn : n₁ + n₂ = 18) (hs : s₁ + s₂ = 1) : False := by
  unfold satisfiesGenus2Constraints at h1 h2; omega

/-- Every decomposition of a type-`(22,4)` fibration into three or more
admissible summands is impossible. -/
theorem m1_no_three_summands (n₁ s₁ n₂ s₂ n₃ s₃ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (h3 : satisfiesGenus2Constraints n₃ s₃)
    (hn : n₁ + n₂ + n₃ = 22) (hs : s₁ + s₂ + s₃ = 4) : False := by
  unfold satisfiesGenus2Constraints at h1 h2 h3; omega

/-- Exact `m = 1` prime profile exhaustiveness: every admissible two-summand
split of `(22, 4)` is either `{(4,3), (18,1)}` or `{(6,2), (16,2)}`. -/
theorem m1_two_summand_profiles (n₁ s₁ n₂ s₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (hn : n₁ + n₂ = 22) (hs : s₁ + s₂ = 4) :
    ((n₁, s₁) = (4, 3) ∧ (n₂, s₂) = (18, 1)) ∨
    ((n₁, s₁) = (18, 1) ∧ (n₂, s₂) = (4, 3)) ∨
    ((n₁, s₁) = (6, 2) ∧ (n₂, s₂) = (16, 2)) ∨
    ((n₁, s₁) = (16, 2) ∧ (n₂, s₂) = (6, 2)) := by
  unfold satisfiesGenus2Constraints at h1 h2
  have hs1 : s₁ ≤ 4 := by omega
  have hw1 : n₁ + 2 * s₁ = 10 ∨ n₁ + 2 * s₁ = 20 := by omega
  rcases hw1 with hw | hw <;> interval_cases s₁ <;>
    (try omega)
  · right; right; left; exact ⟨by ext <;> omega, by ext <;> omega⟩
  · left; exact ⟨by ext <;> omega, by ext <;> omega⟩
  · right; left; exact ⟨by ext <;> omega, by ext <;> omega⟩
  · right; right; right; exact ⟨by ext <;> omega, by ext <;> omega⟩

/-- A genus-2 `κ = 1` total space (`n + 7s = 40`) cannot split into 3 or more
nontrivial relatively minimal summands. -/
theorem kappa_one_no_three_summands (n₁ s₁ n₂ s₂ n₃ s₃ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (h3 : satisfiesGenus2Constraints n₃ s₃)
    (htot : (n₁ + n₂ + n₃) + 7 * (s₁ + s₂ + s₃) = 40) : False := by
  unfold satisfiesGenus2Constraints at h1 h2 h3; omega

/-- Equality types on the boundary line `n + 7s = 20`. -/
theorem kappa_one_equality_types (n s : ℕ)
    (h : satisfiesGenus2Constraints n s)
    (heq : n + 7 * s = 20) :
    (n, s) = (6, 2) ∨ (n, s) = (20, 0) := by
  unfold satisfiesGenus2Constraints at h
  have : (n = 6 ∧ s = 2) ∨ (n = 20 ∧ s = 0) := by omega
  rcases this with ⟨a, b⟩ | ⟨a, b⟩ <;> simp [a, b]

/-- Genus-2 `κ = 1` type-profile rigidity: any two admissible two-summand
splittings with the same total `(n, s)` on `n + 7s = 40` have the same
unordered multiset of summand types. -/
theorem kappa_one_two_summand_rigidity
    (n₁ s₁ n₂ s₂ m₁ t₁ m₂ t₂ : ℕ)
    (h1 : satisfiesGenus2Constraints n₁ s₁)
    (h2 : satisfiesGenus2Constraints n₂ s₂)
    (g1 : satisfiesGenus2Constraints m₁ t₁)
    (g2 : satisfiesGenus2Constraints m₂ t₂)
    (hk : (n₁ + n₂) + 7 * (s₁ + s₂) = 40)
    (hn : n₁ + n₂ = m₁ + m₂)
    (hs : s₁ + s₂ = t₁ + t₂) :
    ((n₁, s₁) = (m₁, t₁) ∧ (n₂, s₂) = (m₂, t₂)) ∨
    ((n₁, s₁) = (m₂, t₂) ∧ (n₂, s₂) = (m₁, t₁)) := by
  have h1eq : n₁ + 7 * s₁ = 20 := by
    unfold satisfiesGenus2Constraints at h1 h2; omega
  have h2eq : n₂ + 7 * s₂ = 20 := by
    unfold satisfiesGenus2Constraints at h1 h2; omega
  have g1eq : m₁ + 7 * t₁ = 20 := by
    unfold satisfiesGenus2Constraints at g1 g2; omega
  have g2eq : m₂ + 7 * t₂ = 20 := by
    unfold satisfiesGenus2Constraints at g1 g2; omega
  have hc1 := kappa_one_equality_types n₁ s₁ h1 h1eq
  have hc2 := kappa_one_equality_types n₂ s₂ h2 h2eq
  have hd1 := kappa_one_equality_types m₁ t₁ g1 g1eq
  have hd2 := kappa_one_equality_types m₂ t₂ g2 g2eq
  rcases hc1 with h | h <;> rcases hc2 with h' | h' <;>
    rcases hd1 with k | k <;> rcases hd2 with k' | k' <;>
    simp_all

/-! ## Theorem D: All-`m` individual-neck orbit classification for `D_{m,r}` -/

/-- Left-side `(n_L, s_L)` of the `e`-th native cut in `D_{m,r}`. -/
def leftType (m r e : ℕ) : ℤ × ℤ :=
  if e ≤ m then
    let a1 : ℤ := min e (m - r)
    let a2 : ℤ := e - a1
    (4 * a1 + 6 * a2, 3 * a1 + 2 * a2)
  else
    let a1 : ℤ := m - r
    let a2 : ℤ := r
    let a3 : ℤ := min (e - m) r
    let a4 : ℤ := (e - m) - a3
    (4 * a1 + 6 * a2 + 16 * a3 + 18 * a4, 3 * a1 + 2 * a2 + 2 * a3 + a4)

/-- Right-side `(n_R, s_R)` of the `e`-th native cut in `D_{m,r}`. -/
def rightType (m r e : ℕ) : ℤ × ℤ :=
  let p := leftType m r e
  (22 * (m : ℤ) - p.1, 4 * (m : ℤ) - p.2)

/-- Exact unordered-side-pair collision predicate for `D_{m,r}` necks. -/
def sameNeckInvariant (m r₁ e₁ r₂ e₂ : ℕ) : Prop :=
  (leftType m r₁ e₁ = leftType m r₂ e₂ ∧ rightType m r₁ e₁ = rightType m r₂ e₂) ∨
  (leftType m r₁ e₁ = rightType m r₂ e₂ ∧ rightType m r₁ e₁ = leftType m r₂ e₂)

/-- Linear functional `w(n, s) = (n + 2s)` (equal to `10 *` weight). -/
private def w10 (p : ℤ × ℤ) : ℤ := p.1 + 2 * p.2

/-- Linear functional `f(n, s) = 8s - n`. -/
private def fLin (p : ℤ × ℤ) : ℤ := 8 * p.2 - p.1

private theorem w10_leftType_le (m r e : ℕ) (h : e ≤ m) :
    w10 (leftType m r e) = 10 * (e : ℤ) := by
  simp only [leftType, h, ↓reduceIte, w10]; omega

private theorem w10_leftType_gt (m r e : ℕ) (h : m < e) :
    w10 (leftType m r e) = 20 * (e : ℤ) - 10 * (m : ℤ) := by
  have h' : ¬ e ≤ m := by omega
  simp only [leftType, h', ↓reduceIte, w10]; omega

private theorem fLin_leftType_le (m r e : ℕ) (h : e ≤ m) :
    fLin (leftType m r e) = 10 * (e : ℤ) + 10 * min (e : ℤ) ((m : ℤ) - r) := by
  simp only [leftType, h, ↓reduceIte, fLin]; omega

private theorem fLin_leftType_gt (m r e : ℕ) (h : m < e) :
    fLin (leftType m r e) =
      10 * (m : ℤ) + 10 * min (2 * (m : ℤ) - e) ((m : ℤ) - r) := by
  have h' : ¬ e ≤ m := by omega
  simp only [leftType, h', ↓reduceIte, fLin]; omega

private theorem w10_rightType (m r e : ℕ) :
    w10 (rightType m r e) = 30 * (m : ℤ) - w10 (leftType m r e) := by
  simp only [rightType, w10]; omega

private theorem fLin_rightType (m r e : ℕ) :
    fLin (rightType m r e) = 10 * (m : ℤ) - fLin (leftType m r e) := by
  simp only [rightType, fLin]; omega

/-- **Theorem D (all-`m` characterization).** Two native neck occurrences
`(r₁, e₁)` and `(r₂, e₂)` in `D_{m,r}` share their unordered capped-side
`(n, s)` invariant iff they are equal, share a pure `W1^j` prefix
(`1 ≤ j < m`, `r₁, r₂ ≤ m - j`), or share a pure `W4^j` suffix
(`1 ≤ j < m`, `r₁, r₂ ≤ m - j`). -/
theorem individual_neck_collision_iff (m r₁ e₁ r₂ e₂ : ℕ)
    (_hm : 1 ≤ m) (hr₁ : r₁ ≤ m) (hr₂ : r₂ ≤ m)
    (he₁ : 1 ≤ e₁) (he₁' : e₁ < 2 * m)
    (he₂ : 1 ≤ e₂) (he₂' : e₂ < 2 * m) :
    sameNeckInvariant m r₁ e₁ r₂ e₂ ↔
      (r₁ = r₂ ∧ e₁ = e₂) ∨
      (e₁ = e₂ ∧ e₁ < m ∧ r₁ ≤ m - e₁ ∧ r₂ ≤ m - e₁) ∨
      (e₁ = e₂ ∧ m < e₁ ∧ r₁ ≤ e₁ - m ∧ r₂ ≤ e₁ - m) := by
  constructor
  · intro h
    rcases h with ⟨hL, hR⟩ | ⟨hLR, _⟩
    · have hwL := congrArg w10 hL
      have hfL := congrArg fLin hL
      have hwR := congrArg w10 hR
      have hfR := congrArg fLin hR
      rw [w10_rightType, w10_rightType] at hwR
      rw [fLin_rightType, fLin_rightType] at hfR
      by_cases c1 : e₁ ≤ m <;> by_cases c2 : e₂ ≤ m
      · rw [w10_leftType_le _ _ _ c1, w10_leftType_le _ _ _ c2] at hwL
        rw [fLin_leftType_le _ _ _ c1, fLin_leftType_le _ _ _ c2] at hfL
        have : (e₁ = e₂ ∧ r₁ = r₂) ∨
               (e₁ = e₂ ∧ e₁ < m ∧ r₁ ≤ m - e₁ ∧ r₂ ≤ m - e₁) := by omega
        rcases this with ⟨he, hr⟩ | ⟨he, hlt, a, b⟩
        · exact Or.inl ⟨hr, he⟩
        · exact Or.inr (Or.inl ⟨he, hlt, a, b⟩)
      · have c2' : m < e₂ := by omega
        rw [w10_leftType_le _ _ _ c1, w10_leftType_gt _ _ _ c2'] at hwL
        omega
      · have c1' : m < e₁ := by omega
        rw [w10_leftType_gt _ _ _ c1', w10_leftType_le _ _ _ c2] at hwL
        omega
      · have c1' : m < e₁ := by omega
        have c2' : m < e₂ := by omega
        rw [w10_leftType_gt _ _ _ c1', w10_leftType_gt _ _ _ c2'] at hwR
        rw [fLin_leftType_gt _ _ _ c1', fLin_leftType_gt _ _ _ c2'] at hfR
        have : (e₁ = e₂ ∧ r₁ = r₂) ∨
               (e₁ = e₂ ∧ m < e₁ ∧ r₁ ≤ e₁ - m ∧ r₂ ≤ e₁ - m) := by omega
        rcases this with ⟨he, hr⟩ | ⟨he, hgt, a, b⟩
        · exact Or.inl ⟨hr, he⟩
        · exact Or.inr (Or.inr ⟨he, hgt, a, b⟩)
    · have hw := congrArg w10 hLR
      have hf := congrArg fLin hLR
      rw [w10_rightType] at hw
      rw [fLin_rightType] at hf
      by_cases c1 : e₁ ≤ m <;> by_cases c2 : e₂ ≤ m
      · rw [w10_leftType_le _ _ _ c1, w10_leftType_le _ _ _ c2] at hw
        omega
      · have c2' : m < e₂ := by omega
        rw [fLin_leftType_le _ _ _ c1, fLin_leftType_gt _ _ _ c2'] at hf
        omega
      · have c1' : m < e₁ := by omega
        rw [fLin_leftType_gt _ _ _ c1', fLin_leftType_le _ _ _ c2] at hf
        omega
      · have c1' : m < e₁ := by omega
        have c2' : m < e₂ := by omega
        rw [fLin_leftType_gt _ _ _ c1', fLin_leftType_gt _ _ _ c2'] at hf
        omega
  · rintro (⟨hr, he⟩ | ⟨he, hlt, a, b⟩ | ⟨he, hgt, a, b⟩)
    · subst hr; subst he; exact Or.inl ⟨rfl, rfl⟩
    · subst he
      left
      have hle : e₁ ≤ m := by omega
      have hL : leftType m r₁ e₁ = leftType m r₂ e₁ := by
        simp only [leftType, hle, ↓reduceIte, Prod.mk.injEq]
        constructor <;> omega
      refine ⟨hL, ?_⟩
      simp [rightType, hL]
    · subst he
      left
      have hgt' : ¬ e₁ ≤ m := by omega
      have hL : leftType m r₁ e₁ = leftType m r₂ e₁ := by
        simp only [leftType, hgt', ↓reduceIte, Prod.mk.injEq]
        constructor <;> omega
      refine ⟨hL, ?_⟩
      simp [rightType, hL]

/-- Exact arithmetic identity for the all-`m` individual-neck orbit count. -/
theorem individual_neck_orbit_count (m : ℕ) (hm : 1 ≤ m) :
    (m + 1) * (2 * m - 1) - 2 * ∑ j ∈ Finset.Ico 1 m, (m - j) =
      (m + 1) ^ 2 - 2 := by
  have hsum : ∀ k : ℕ, 2 * ∑ j ∈ Finset.Ico 1 (k + 1), (k + 1 - j) = (k + 1) * k := by
    intro k
    induction k with
    | zero => simp
    | succ k ih =>
        have hstep : ∑ j ∈ Finset.Ico 1 (k + 2), (k + 2 - j) =
            (k + 1) + ∑ j ∈ Finset.Ico 1 (k + 1), (k + 1 - j) := by
          rw [show Finset.Ico 1 (k + 2) = insert 1 (Finset.Ico 2 (k + 2)) by
            ext x; simp; omega]
          rw [Finset.sum_insert (by simp)]
          have hshift : ∑ j ∈ Finset.Ico 2 (k + 2), (k + 2 - j) =
              ∑ j ∈ Finset.Ico 1 (k + 1), (k + 1 - j) := by
            refine Finset.sum_bij (fun j _ => j - 1) ?_ ?_ ?_ ?_
            · intro j hj; simp at hj ⊢; omega
            · intro a ha b hb h; simp at ha hb; omega
            · intro b hb; refine ⟨b + 1, ?_, by omega⟩; simp at hb ⊢; omega
            · intro j hj; simp at hj; omega
          rw [hshift]; omega
        rw [hstep, mul_add, ih]
        ring
  obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : m ≠ 0)
  rw [hsum k]
  have h1 : 2 * (k + 1) - 1 = 2 * k + 1 := by omega
  have h2 : (k + 1 + 1) ^ 2 - 2 = k ^ 2 + 4 * k + 2 := by
    zify [show 2 ≤ (k + 1 + 1) ^ 2 by nlinarith]; ring
  rw [h1, h2]
  have hle : (k + 1) * k ≤ (k + 1 + 1) * (2 * k + 1) := by nlinarith
  zify [hle]
  ring

/-! ## Theorem C: Combinatorial identities for the exponential dual-tree bound -/

/-- Vandermonde identity specialized to the W-family sum `∑_{r=0}^m C(m, r)^2 = C(2m, m)`. -/
theorem vandermonde_sq_sum (m : ℕ) :
    ∑ r ∈ Finset.range (m + 1), m.choose r ^ 2 = (2 * m).choose m := by
  have h := Nat.add_choose_eq m m m
  calc
    ∑ r ∈ Finset.range (m + 1), m.choose r ^ 2
        = ∑ r ∈ Finset.range (m + 1), m.choose r * m.choose (m - r) := by
            refine Finset.sum_congr rfl ?_
            intro r hr
            rw [Nat.choose_symm (by simp at hr; omega), sq]
    _ = ∑ ij ∈ Finset.antidiagonal m, m.choose ij.1 * m.choose ij.2 := by
            exact (Finset.Nat.sum_antidiagonal_eq_sum_range_succ
              (fun i j => m.choose i * m.choose j) m).symm
    _ = (m + m).choose m := h.symm
    _ = (2 * m).choose m := by rw [two_mul]

/-- Orbit-stabilizer lower bound: for a finite group `G` acting on a finite set
`X`, the number of `G`-orbits is at least `|X| / |G|`, written multiplicatively
without rounding loss. -/
theorem card_le_card_group_mul_card_orbits
    (G X : Type*) [Group G] [MulAction G X] [Fintype G] [Fintype X]
    [Fintype (Quotient (MulAction.orbitRel G X))] :
    Fintype.card X ≤ Fintype.card G * Fintype.card (Quotient (MulAction.orbitRel G X)) := by
  classical
  have hsum :
      ∑ q : Quotient (MulAction.orbitRel G X),
          Fintype.card {x : X // Quotient.mk (MulAction.orbitRel G X) x = q} =
        Fintype.card X := by
    simpa using (Fintype.card_sigma (α := fun q : Quotient (MulAction.orbitRel G X) =>
      {x : X // Quotient.mk (MulAction.orbitRel G X) x = q})).symm.trans
      (Fintype.card_congr (Equiv.sigmaFiberEquiv (Quotient.mk (MulAction.orbitRel G X))))
  rw [← hsum]
  calc
    ∑ q : Quotient (MulAction.orbitRel G X),
        Fintype.card {x : X // Quotient.mk (MulAction.orbitRel G X) x = q}
        ≤ ∑ _q : Quotient (MulAction.orbitRel G X), Fintype.card G := by
            refine Finset.sum_le_sum ?_
            intro q _
            induction q using Quotient.inductionOn with
            | h x =>
                have hf : Function.Surjective
                    (fun g : G => (⟨g • x, Quotient.sound ⟨g, rfl⟩⟩ :
                      {y : X // Quotient.mk (MulAction.orbitRel G X) y =
                        Quotient.mk (MulAction.orbitRel G X) x})) := by
                  rintro ⟨y, hy⟩
                  obtain ⟨g, hg⟩ := Quotient.exact hy
                  exact ⟨g, Subtype.ext hg⟩
                exact Fintype.card_le_of_surjective _ hf
    _ = Fintype.card (Quotient (MulAction.orbitRel G X)) * Fintype.card G := by simp
    _ = Fintype.card G * Fintype.card (Quotient (MulAction.orbitRel G X)) := mul_comm _ _

end Huang.TopologicalInvariants
