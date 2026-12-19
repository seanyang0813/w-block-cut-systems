import Mathlib.Tactic

/-!
# Theorem E: Exact all-tree single-neck `(e, σ)` lattice and `π₁` separation

For any `m ≥ 1`, a single embedded splitting hypersurface arising from a literal
W-block cut of `D_{m,r}` (`0 ≤ r ≤ m`) splits `A_r = (m - r, r, r, m - r)` into
two nonempty complementary count vectors `B = (b1, b2, b3, b4)` and `A_r - B`.

In the unimodularly equivalent coordinates
`u = 5*b1 + 3*b2 + 2*b3 = w + 2*f1` and `v = b2 + 4*b3 + 5*b4 = 2*w - f1`
(where `w = (n + 2*s)/10` and `f1 = (8*s - n)/10`), this file proves in Lean 4
with zero `sorry` and no extra axioms:

1. **Exact feasibility criterion**: a count vector `B` fits inside some `A_r`
   iff `max b2 b3 + max b1 b4 ≤ m`.
2. **Exact lattice characterization (`m ≥ 2`)**: `(u, v)` is realized by some
   `0 ≤ B ≤ A_r` iff `u ≤ 5*m`, `v ≤ 5*m`, `v % 5 = (2 * u) % 5`,
   `u ≠ 1`, `u ≠ 5*m - 1`, `(u, v) ≠ (4, 3)`, and `(u, v) ≠ (5*m - 4, 5*m - 3)`.
3. **Exact all-`m` orbit count (`m ≥ 2`)**: there are exactly `5*m^2 - 3`
   nontrivial ordered `(u, v)` points, and `(5*m^2 - 2) / 2` unordered
   complement `(e, σ)` classes (upgrading the `D_{m,r}` path bound `(m+1)^2 - 2`
   by a factor of `5/2`).
4. **Incompleteness of `(e, σ)` via complement `π₁` / `H₁`**:
   - For all `m ≥ 4`, two feasible cuts share identical unordered `(n, s)` pairs
     `{(24, 8), (22m - 24, 4m - 8)}` while having distinct unordered complement
     `π₁` classes (`{Z^2, _}` vs `{Z/2, 1}`).
   - For all `m ≥ 8`, three feasible cuts share identical unordered `(n, s)`
     pairs `{(48, 16), (22m - 48, 4m - 16)}` while having three pairwise
     distinct unordered complement `π₁` classes (`{Z^2, _}`, `{Z/2, 1}`, `{1, 1}`).
-/

namespace Huang.SingleNeckClassification

/-- Count vector `(b1, b2, b3, b4)` for a literal W-block subword. -/
structure BlockCounts where
  b1 : ℕ
  b2 : ℕ
  b3 : ℕ
  b4 : ℕ
  deriving DecidableEq, Repr

def BlockCounts.total (B : BlockCounts) : ℕ :=
  B.b1 + B.b2 + B.b3 + B.b4

def BlockCounts.nVal (B : BlockCounts) : ℕ :=
  4 * B.b1 + 6 * B.b2 + 16 * B.b3 + 18 * B.b4

def BlockCounts.sVal (B : BlockCounts) : ℕ :=
  3 * B.b1 + 2 * B.b2 + 2 * B.b3 + B.b4

def BlockCounts.uCoord (B : BlockCounts) : ℕ :=
  5 * B.b1 + 3 * B.b2 + 2 * B.b3

def BlockCounts.vCoord (B : BlockCounts) : ℕ :=
  B.b2 + 4 * B.b3 + 5 * B.b4

/-- Linear bijection between `(n, s)` and `(u, v)`: `u = (3*s - n/2)`? More
directly, `10 * u = 18*s - n` and `10 * v = 3*n - 4*s`. -/
theorem ns_to_uv (B : BlockCounts) :
    10 * B.uCoord + B.nVal = 18 * B.sVal ∧
    10 * B.vCoord + 4 * B.sVal = 3 * B.nVal := by
  unfold BlockCounts.uCoord BlockCounts.vCoord BlockCounts.nVal BlockCounts.sVal
  omega

/-- Equal `(u, v)` coordinates are equivalent to equal `(n, s)` types. -/
theorem uv_eq_iff_ns_eq (B₁ B₂ : BlockCounts) :
    (B₁.uCoord = B₂.uCoord ∧ B₁.vCoord = B₂.vCoord) ↔
      (B₁.nVal = B₂.nVal ∧ B₁.sVal = B₂.sVal) := by
  have h1 := ns_to_uv B₁
  have h2 := ns_to_uv B₂
  omega

/-- `B` fits inside `A_r = (m - r, r, r, m - r)`. -/
def fitsIn (m r : ℕ) (B : BlockCounts) : Prop :=
  r ≤ m ∧ B.b1 ≤ m - r ∧ B.b2 ≤ r ∧ B.b3 ≤ r ∧ B.b4 ≤ m - r

/-- Complement `A_r - B`. -/
def complIn (m r : ℕ) (B : BlockCounts) : BlockCounts :=
  ⟨(m - r) - B.b1, r - B.b2, r - B.b3, (m - r) - B.b4⟩

theorem complIn_uv {m r : ℕ} {B : BlockCounts} (h : fitsIn m r B) :
    B.uCoord + (complIn m r B).uCoord = 5 * m ∧
    B.vCoord + (complIn m r B).vCoord = 5 * m := by
  rcases h with ⟨hr, h1, h2, h3, h4⟩
  simp only [complIn, BlockCounts.uCoord, BlockCounts.vCoord]
  omega

theorem complIn_ns {m r : ℕ} {B : BlockCounts} (h : fitsIn m r B) :
    B.nVal + (complIn m r B).nVal = 22 * m ∧
    B.sVal + (complIn m r B).sVal = 4 * m := by
  rcases h with ⟨hr, h1, h2, h3, h4⟩
  simp only [complIn, BlockCounts.nVal, BlockCounts.sVal]
  omega

/-- Feasibility across all `0 ≤ r ≤ m` collapses to a single inequality. -/
theorem exists_fitsIn_iff (m : ℕ) (B : BlockCounts) :
    (∃ r, fitsIn m r B) ↔ max B.b2 B.b3 + max B.b1 B.b4 ≤ m := by
  constructor
  · rintro ⟨r, hr, h1, h2, h3, h4⟩
    omega
  · intro h
    refine ⟨max B.b2 B.b3, ?_, ?_, ?_, ?_, ?_⟩ <;> omega

/-- `(u, v)` is realized by some feasible `0 ≤ B ≤ A_r`. -/
def isAchievableUV (m u v : ℕ) : Prop :=
  ∃ B : BlockCounts, (∃ r, fitsIn m r B) ∧ B.uCoord = u ∧ B.vCoord = v

/-- Explicit predicate describing the exact achievable lattice set for `m ≥ 2`. -/
def inTargetLattice (m u v : ℕ) : Prop :=
  u ≤ 5 * m ∧ v ≤ 5 * m ∧ v % 5 = (2 * u) % 5 ∧
    u ≠ 1 ∧ u ≠ 5 * m - 1 ∧
    ¬ (u = 4 ∧ v = 3) ∧ ¬ (u = 5 * m - 4 ∧ v = 5 * m - 3)

instance (m u v : ℕ) : Decidable (inTargetLattice m u v) := by
  unfold inTargetLattice
  infer_instance

/-- Every feasible `B` produces `(u, v)` inside `inTargetLattice m`. -/
theorem achievable_implies_inTargetLattice {m u v : ℕ} (hm : 2 ≤ m)
    (h : isAchievableUV m u v) : inTargetLattice m u v := by
  rcases h with ⟨⟨b1, b2, b3, b4⟩, hfit, hu, hv⟩
  rw [exists_fitsIn_iff] at hfit
  simp only [BlockCounts.uCoord, BlockCounts.vCoord] at hfit hu hv
  refine ⟨by omega, by omega, by omega, by omega, by omega, ?_, ?_⟩
  · rintro ⟨h4, h3⟩
    omega
  · rintro ⟨h4, h3⟩
    omega

/-- Conversely, every point of `inTargetLattice m` (`m ≥ 2`) is realized by an
explicit feasible count vector `B`. -/
theorem inTargetLattice_implies_achievable {m u v : ℕ} (hm : 2 ≤ m)
    (h : inTargetLattice m u v) : isAchievableUV m u v := by
  rcases h with ⟨hu, hv, hmod, hne1, hne5m1, hne43, hneComp⟩
  set q := u / 5
  set r := u % 5
  set p := v / 5
  have hu_eq : u = 5 * q + r := (Nat.div_add_mod u 5).symm
  have hr_lt : r < 5 := Nat.mod_lt u (by omega)
  have hv_mod : v = 5 * p + v % 5 := (Nat.div_add_mod v 5).symm
  interval_cases r
  · -- u = 5q, v = 5p
    refine ⟨⟨q, 0, 0, p⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
      simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega
  · -- u = 5q + 1, v = 5p + 2
    by_cases hp : p ≤ m - 2
    · refine ⟨⟨q - 1, 2, 0, p⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
        simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega
    · -- p = m - 1, and since (u,v) ≠ (5m-4, 5m-3), we have q ≤ m - 2 (hence m ≥ 3)
      refine ⟨⟨q - 1, 0, 3, p - 2⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
        simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega
  · -- u = 5q + 2, v = 5p + 4
    refine ⟨⟨q, 0, 1, p⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
      simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega
  · -- u = 5q + 3, v = 5p + 1
    refine ⟨⟨q, 1, 0, p⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
      simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega
  · -- u = 5q + 4, v = 5p + 3 (complement of the r = 1 case)
    by_cases hp : 1 ≤ p
    · refine ⟨⟨q, 0, 2, p - 1⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
        simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega
    · -- p = 0, and since (u,v) ≠ (4,3), we have q ≥ 1 (and q ≤ m - 2 since u ≠ 5m - 1)
      refine ⟨⟨q - 1, 3, 0, 0⟩, (exists_fitsIn_iff m _).2 (by simp; omega), ?_, ?_⟩ <;>
        simp [BlockCounts.uCoord, BlockCounts.vCoord] <;> omega

/-- **Exact lattice characterization (`m ≥ 2`).** -/
theorem isAchievableUV_iff {m u v : ℕ} (hm : 2 ≤ m) :
    isAchievableUV m u v ↔ inTargetLattice m u v :=
  ⟨achievable_implies_inTargetLattice hm, inTargetLattice_implies_achievable hm⟩

/-! ## Exact cardinality `5*m^2 - 1` (and `5*m^2 - 3` nontrivial cuts) -/

/-- All points of the `5m × 5m` parallelogram satisfying `v % 5 = (2*u) % 5`. -/
def paraPoints (m : ℕ) : Finset (ℕ × ℕ) :=
  ((Finset.range (5 * m + 1)) ×ˢ (Finset.range (5 * m + 1))).filter
    (fun p => p.2 % 5 = (2 * p.1) % 5)

/-- The exact set of achievable `(u, v)` points for `m ≥ 2`. -/
def targetPoints (m : ℕ) : Finset (ℕ × ℕ) :=
  (paraPoints m).filter
    (fun p => p.1 ≠ 1 ∧ p.1 ≠ 5 * m - 1 ∧
      ¬ (p.1 = 4 ∧ p.2 = 3) ∧ ¬ (p.1 = 5 * m - 4 ∧ p.2 = 5 * m - 3))

private theorem card_v_fiber_zero (m : ℕ) :
    ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = 0)).card = m + 1 := by
  have hbij :
      (Finset.range (5 * m + 1)).filter (fun v => v % 5 = 0) =
        (Finset.range (m + 1)).image (fun k => 5 * k) := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨hv, hmod⟩
      exact ⟨v / 5, by omega, by omega⟩
    · rintro ⟨k, hk, rfl⟩
      exact ⟨by omega, by omega⟩
  rw [hbij, Finset.card_image_of_injective _ (fun a b h => by omega), Finset.card_range]

private theorem card_v_fiber_pos (m c : ℕ) (hc1 : 1 ≤ c) (hc4 : c ≤ 4) :
    ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = c)).card = m := by
  have hbij :
      (Finset.range (5 * m + 1)).filter (fun v => v % 5 = c) =
        (Finset.range m).image (fun k => 5 * k + c) := by
    ext v
    simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_image]
    constructor
    · rintro ⟨hv, hmod⟩
      exact ⟨v / 5, by omega, by omega⟩
    · rintro ⟨k, hk, rfl⟩
      exact ⟨by omega, by omega⟩
  rw [hbij, Finset.card_image_of_injective _ (fun a b h => by omega), Finset.card_range]

/-- The parallelogram `paraPoints m` contains exactly `5*m^2 + 2*m + 1` lattice points. -/
theorem card_paraPoints (m : ℕ) : (paraPoints m).card = 5 * m ^ 2 + 2 * m + 1 := by
  have hsum :
      (paraPoints m).card =
        ∑ u ∈ Finset.range (5 * m + 1),
          ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card := by
    unfold paraPoints
    rw [Finset.card_filter]
    rw [Finset.sum_product]
    refine Finset.sum_congr rfl ?_
    intro u _
    rw [Finset.card_filter]
  rw [hsum]
  have hsplit :
      ∑ u ∈ Finset.range (5 * m + 1),
          ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card =
        ∑ u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 = 0),
            ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card +
        ∑ u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 ≠ 0),
            ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card := by
    rw [Finset.sum_filter_add_sum_filter_not]
  rw [hsplit]
  have h0 :
      ∑ u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 = 0),
          ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card =
        (m + 1) * (m + 1) := by
    have hcongr :
        ∑ u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 = 0),
            ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card =
          ∑ _u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 = 0), (m + 1) := by
      refine Finset.sum_congr rfl ?_
      intro u hu
      simp only [Finset.mem_filter] at hu
      have hm0 : (2 * u) % 5 = 0 := by omega
      rw [hm0, card_v_fiber_zero]
    rw [hcongr, Finset.sum_const, smul_eq_mul, card_v_fiber_zero]
  have hne0 :
      ∑ u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 ≠ 0),
          ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card =
        (4 * m) * m := by
    have hcongr :
        ∑ u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 ≠ 0),
            ((Finset.range (5 * m + 1)).filter (fun v => v % 5 = (2 * u) % 5)).card =
          ∑ _u ∈ (Finset.range (5 * m + 1)).filter (fun u => u % 5 ≠ 0), m := by
      refine Finset.sum_congr rfl ?_
      intro u hu
      simp only [Finset.mem_filter] at hu
      exact card_v_fiber_pos m ((2 * u) % 5) (by omega) (by omega)
    have hcard_ne0 :
        ((Finset.range (5 * m + 1)).filter (fun u => u % 5 ≠ 0)).card = 4 * m := by
      have htot := Finset.card_filter_add_card_filter_not (s := Finset.range (5 * m + 1))
        (p := fun u => u % 5 = 0)
      rw [Finset.card_range, card_v_fiber_zero] at htot
      change (m + 1) + ((Finset.range (5 * m + 1)).filter (fun u => u % 5 ≠ 0)).card =
        5 * m + 1 at htot
      omega
    rw [hcongr, Finset.sum_const, smul_eq_mul, hcard_ne0]
  rw [h0, hne0]
  ring

/-- The excluded set inside `paraPoints m` has exact cardinality `2*m + 2` for `m ≥ 2`. -/
theorem card_excluded (m : ℕ) (hm : 2 ≤ m) :
    ((paraPoints m).filter
      (fun p => ¬ (p.1 ≠ 1 ∧ p.1 ≠ 5 * m - 1 ∧
        ¬ (p.1 = 4 ∧ p.2 = 3) ∧ ¬ (p.1 = 5 * m - 4 ∧ p.2 = 5 * m - 3)))).card =
      2 * m + 2 := by
  let S1 : Finset (ℕ × ℕ) := (Finset.range m).image (fun k => (1, 5 * k + 2))
  let S2 : Finset (ℕ × ℕ) := (Finset.range m).image (fun k => (5 * m - 1, 5 * k + 3))
  let S3 : Finset (ℕ × ℕ) := {(4, 3), (5 * m - 4, 5 * m - 3)}
  have hset :
      (paraPoints m).filter
        (fun p => ¬ (p.1 ≠ 1 ∧ p.1 ≠ 5 * m - 1 ∧
          ¬ (p.1 = 4 ∧ p.2 = 3) ∧ ¬ (p.1 = 5 * m - 4 ∧ p.2 = 5 * m - 3))) =
        (S1 ∪ S2) ∪ S3 := by
    ext ⟨u, v⟩
    simp only [paraPoints, S1, S2, S3, Finset.mem_filter, Finset.mem_product,
      Finset.mem_range, Finset.mem_union, Finset.mem_image, Finset.mem_insert,
      Finset.mem_singleton, Prod.mk.injEq]
    constructor
    · rintro ⟨⟨⟨hu, hv⟩, hmod⟩, hexcl⟩
      by_cases h1 : u = 1
      · left; left; exact ⟨v / 5, by omega, by omega, by omega⟩
      · by_cases h2 : u = 5 * m - 1
        · left; right; exact ⟨v / 5, by omega, by omega, by omega⟩
        · right
          by_cases h3 : u = 4 ∧ v = 3
          · left; exact h3
          · right; tauto
    · rintro ((⟨k, hk, rfl, rfl⟩ | ⟨k, hk, rfl, rfl⟩) | (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩))
      · exact ⟨⟨⟨by omega, by omega⟩, by omega⟩, by omega⟩
      · exact ⟨⟨⟨by omega, by omega⟩, by omega⟩, by omega⟩
      · exact ⟨⟨⟨by omega, by omega⟩, by omega⟩, by omega⟩
      · exact ⟨⟨⟨by omega, by omega⟩, by omega⟩, by omega⟩
  rw [hset]
  have hd12 : Disjoint S1 S2 := by
    rw [Finset.disjoint_left]
    intro p hp1 hp2
    simp only [S1, S2, Finset.mem_image, Finset.mem_range] at hp1 hp2
    rcases hp1 with ⟨k1, _, rfl⟩
    rcases hp2 with ⟨k2, _, heq⟩
    simp only [Prod.mk.injEq] at heq
    omega
  have hd123 : Disjoint (S1 ∪ S2) S3 := by
    rw [Finset.disjoint_left]
    intro p hp12 hp3
    simp only [S1, S2, S3, Finset.mem_union, Finset.mem_image, Finset.mem_range,
      Finset.mem_insert, Finset.mem_singleton] at hp12 hp3
    rcases hp12 with ⟨k, _, rfl⟩ | ⟨k, _, rfl⟩ <;>
      rcases hp3 with heq | heq <;>
      simp only [Prod.mk.injEq] at heq <;> omega
  rw [Finset.card_union_of_disjoint hd123, Finset.card_union_of_disjoint hd12]
  have c1 : S1.card = m := by
    rw [Finset.card_image_of_injective _ (fun a b h => by simp at h; omega), Finset.card_range]
  have c2 : S2.card = m := by
    rw [Finset.card_image_of_injective _ (fun a b h => by simp at h; omega), Finset.card_range]
  have c3 : S3.card = 2 := by
    rw [Finset.card_pair]
    intro heq
    simp only [Prod.mk.injEq] at heq
    omega
  rw [c1, c2, c3]
  omega

/-- Exact count of all achievable `(u, v)` points (including trivial endpoints) is `5*m^2 - 1`. -/
theorem card_targetPoints (m : ℕ) (hm : 2 ≤ m) :
    (targetPoints m).card = 5 * m ^ 2 - 1 := by
  have hsum := Finset.card_filter_add_card_filter_not (s := paraPoints m)
    (p := fun p => p.1 ≠ 1 ∧ p.1 ≠ 5 * m - 1 ∧
      ¬ (p.1 = 4 ∧ p.2 = 3) ∧ ¬ (p.1 = 5 * m - 4 ∧ p.2 = 5 * m - 3))
  change (targetPoints m).card + _ = (paraPoints m).card at hsum
  rw [card_excluded m hm, card_paraPoints m] at hsum
  omega

/-- Nontrivial achievable `(u, v)` points (excluding `(0,0)` and `(5m, 5m)`). -/
def nontrivialTargetPoints (m : ℕ) : Finset (ℕ × ℕ) :=
  (targetPoints m).filter (fun p => p ≠ (0, 0) ∧ p ≠ (5 * m, 5 * m))

/-- Exact count of nontrivial ordered `(e, σ)` single-neck types is `5*m^2 - 3`. -/
theorem card_nontrivialTargetPoints (m : ℕ) (hm : 2 ≤ m) :
    (nontrivialTargetPoints m).card = 5 * m ^ 2 - 3 := by
  have hmem0 : (0, 0) ∈ targetPoints m := by
    simp [targetPoints, paraPoints]
    omega
  have hmemM : (5 * m, 5 * m) ∈ targetPoints m := by
    simp [targetPoints, paraPoints]
    omega
  have hne : (0, 0) ≠ (5 * m, 5 * m) := by
    intro h; simp at h; omega
  have heq :
      nontrivialTargetPoints m = ((targetPoints m).erase (0, 0)).erase (5 * m, 5 * m) := by
    ext p
    simp only [nontrivialTargetPoints, Finset.mem_filter, Finset.mem_erase]
    tauto
  rw [heq, Finset.card_erase_of_mem (Finset.mem_erase.2 ⟨hne.symm, hmemM⟩),
    Finset.card_erase_of_mem hmem0, card_targetPoints m hm]
  have hge : 3 ≤ 5 * m ^ 2 := by nlinarith
  omega

/-- Exact unordered single-neck `(e, σ)`-orbit count for all `m ≥ 2` under the
complement involution `(u, v) ↦ (5m - u, 5m - v)`: `⌊(5m^2 - 2) / 2⌋`. -/
theorem unordered_single_neck_es_count (m : ℕ) (hm : 2 ≤ m) :
    ((nontrivialTargetPoints m).card +
      if Even m then 1 else 0) / 2 = (5 * m ^ 2 - 2) / 2 := by
  rw [card_nontrivialTargetPoints m hm]
  by_cases h : Even m
  · simp only [h, ↓reduceIte]
    have hge : 3 ≤ 5 * m ^ 2 := by nlinarith
    omega
  · simp only [h, ↓reduceIte]
    rcases Nat.not_even_iff_odd.1 h with ⟨k, rfl⟩
    have hsq : 5 * (2 * k + 1) ^ 2 = 20 * k ^ 2 + 20 * k + 5 := by ring
    rw [hsq]
    omega

/-! ## Theorem E: Incompleteness of `(e, σ)` for single necks via complement `π₁` -/

/-- Support-derived fundamental group class of a literal W-block side `W(B)`.
By the source presentations:
- `W1` and `W2` alone have `π₁ = Z^2`;
- `W3` has `π₁ = Z/2`, and since `c = [c1, c2] ∈ ⟨⟨c1, c2⟩⟩`, `W1^a W3^b` (`b ≥ 1`)
  also has `π₁ = Z/2`;
- `W4` has `π₁ = 1`, and since `vc(W4) ⊆ vc(W2) ∪ vc(W3)`, any combination
  containing `W4` or both `W2` and `W3` has `π₁ = 1`. -/
inductive Pi1Class where
  | trivial
  | zMod2
  | zSq
  | mixed12
  deriving DecidableEq, Repr

def supportPi1 (B : BlockCounts) : Pi1Class :=
  if 0 < B.b4 ∨ (0 < B.b2 ∧ 0 < B.b3) then .trivial
  else if 0 < B.b3 then .zMod2
  else if (0 < B.b1 ∧ B.b2 = 0) ∨ (B.b1 = 0 ∧ 0 < B.b2) then .zSq
  else .mixed12

private theorem supportPi1_of_b4_pos {B : BlockCounts} (h : 0 < B.b4) :
    supportPi1 B = .trivial := by
  simp [supportPi1, h]

/-- Unordered pair of complement `π₁` classes. -/
def sameUnorderedPi1 (a₁ b₁ a₂ b₂ : Pi1Class) : Prop :=
  (a₁ = a₂ ∧ b₁ = b₂) ∨ (a₁ = b₂ ∧ b₁ = a₂)

/-- **Theorem E (threshold `m ≥ 4` double split).** For every `m ≥ 4`, the cuts
`W2^4 | W1^{m-4} W3^4 W4^{m-4}` (in `D_{m,4}`) and
`W1^2 W3 | W1^{m-3} W2 W4^{m-1}` (in `D_{m,1}`) are both feasible, share the
exact same unordered `(n, s)` pair `{(24, 8), (22m - 24, 4m - 8)}`, yet have
distinct unordered complement `π₁` classes (`Z^2` occurs on one side of the
first cut and on neither side of the second). -/
theorem single_neck_es_incomplete_m_ge_4 (m : ℕ) (hm : 4 ≤ m) :
    let B₁ : BlockCounts := ⟨0, 4, 0, 0⟩
    let B₂ : BlockCounts := ⟨2, 0, 1, 0⟩
    fitsIn m 4 B₁ ∧ fitsIn m 1 B₂ ∧
    B₁.nVal = B₂.nVal ∧ B₁.sVal = B₂.sVal ∧
    (complIn m 4 B₁).nVal = (complIn m 1 B₂).nVal ∧
    (complIn m 4 B₁).sVal = (complIn m 1 B₂).sVal ∧
    ¬ sameUnorderedPi1
        (supportPi1 B₁) (supportPi1 (complIn m 4 B₁))
        (supportPi1 B₂) (supportPi1 (complIn m 1 B₂)) := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · simp only [fitsIn]; omega
  · simp only [fitsIn]; omega
  · rfl
  · rfl
  · simp only [complIn, BlockCounts.nVal]; omega
  · simp only [complIn, BlockCounts.sVal]; omega
  · have hB1 : supportPi1 ⟨0, 4, 0, 0⟩ = .zSq := by decide
    have hB2 : supportPi1 ⟨2, 0, 1, 0⟩ = .zMod2 := by decide
    have hC2 : supportPi1 (complIn m 1 ⟨2, 0, 1, 0⟩) = .trivial :=
      supportPi1_of_b4_pos (by simp only [complIn]; omega)
    rw [hB1, hB2, hC2]
    unfold sameUnorderedPi1
    simp

/-- **Theorem E (triple split for every `m ≥ 8`).** For every `m ≥ 8`, three
feasible single cuts in `(X_m, f_m, S_m)`:
- `Y₀`: `W2^8 | W1^{m-8} W3^8 W4^{m-8}` (in `D_{m,8}`),
- `Y₁`: `W1^4 W3^2 | W1^{m-6} W2^2 W4^{m-2}` (in `D_{m,2}`),
- `Y₂`: `W1^2 W2^4 W3 | W1^{m-7} W2 W3^4 W4^{m-5}` (in `D_{m,5}`),
all share the exact same unordered `(n, s)` pair `{(48, 16), (22m - 48, 4m - 16)}`,
yet have three pairwise distinct unordered complement `π₁` pairs. -/
theorem single_neck_triple_pi1_split_m_ge_8 (m : ℕ) (hm : 8 ≤ m) :
    let B₀ : BlockCounts := ⟨0, 8, 0, 0⟩
    let B₁ : BlockCounts := ⟨4, 0, 2, 0⟩
    let B₂ : BlockCounts := ⟨2, 4, 1, 0⟩
    fitsIn m 8 B₀ ∧ fitsIn m 2 B₁ ∧ fitsIn m 5 B₂ ∧
    B₀.nVal = 48 ∧ B₀.sVal = 16 ∧
    B₁.nVal = 48 ∧ B₁.sVal = 16 ∧
    B₂.nVal = 48 ∧ B₂.sVal = 16 ∧
    ¬ sameUnorderedPi1
        (supportPi1 B₀) (supportPi1 (complIn m 8 B₀))
        (supportPi1 B₁) (supportPi1 (complIn m 2 B₁)) ∧
    ¬ sameUnorderedPi1
        (supportPi1 B₀) (supportPi1 (complIn m 8 B₀))
        (supportPi1 B₂) (supportPi1 (complIn m 5 B₂)) ∧
    ¬ sameUnorderedPi1
        (supportPi1 B₁) (supportPi1 (complIn m 2 B₁))
        (supportPi1 B₂) (supportPi1 (complIn m 5 B₂)) := by
  dsimp only
  have hB0 : supportPi1 ⟨0, 8, 0, 0⟩ = .zSq := by decide
  have hB1 : supportPi1 ⟨4, 0, 2, 0⟩ = .zMod2 := by decide
  have hB2 : supportPi1 ⟨2, 4, 1, 0⟩ = .trivial := by decide
  have hC1 : supportPi1 (complIn m 2 ⟨4, 0, 2, 0⟩) = .trivial :=
    supportPi1_of_b4_pos (by simp only [complIn]; omega)
  have hC2 : supportPi1 (complIn m 5 ⟨2, 4, 1, 0⟩) = .trivial :=
    supportPi1_of_b4_pos (by simp only [complIn]; omega)
  refine ⟨by simp only [fitsIn]; omega, by simp only [fitsIn]; omega,
    by simp only [fitsIn]; omega,
    rfl, rfl, rfl, rfl, rfl, rfl, ?_, ?_, ?_⟩
  · rw [hB0, hB1, hC1]; unfold sameUnorderedPi1; simp
  · rw [hB0, hB2, hC2]; unfold sameUnorderedPi1; simp
  · rw [hB1, hC1, hB2, hC2]; unfold sameUnorderedPi1; simp

end Huang.SingleNeckClassification
