/- This file is generated from certificates/baykur_korkmaz_w4w1_to_w2w3.json. Do not edit. -/
import Huang.CertificateKernel
import Mathlib.GroupTheory.FreeGroup.Reduce

namespace Huang.Generated.SubstitutionTransport

open Huang

abbrev G := FreeGroup String

def generatedStart : Factorization G :=
  [(FreeGroup.of "r_1"), (FreeGroup.of "r_2"), (FreeGroup.of "r_3"), (FreeGroup.of "r_4"), (FreeGroup.of "r_5"), (FreeGroup.of "r_6"), (FreeGroup.of "r_7"), (FreeGroup.of "e_1"), (FreeGroup.of "e_2"), (FreeGroup.of "e_3"), (FreeGroup.of "e_4"), (FreeGroup.of "e_5"), (FreeGroup.of "e_6"), (FreeGroup.of "e_7"), (FreeGroup.of "e_8"), (FreeGroup.of "e_9"), (FreeGroup.of "e_10"), (FreeGroup.of "e_11"), (FreeGroup.of "e_11")⁻¹ * (FreeGroup.of "e_10")⁻¹ * (FreeGroup.of "e_9")⁻¹ * (FreeGroup.of "e_8")⁻¹ * (FreeGroup.of "e_7")⁻¹ * (FreeGroup.of "e_6")⁻¹ * (FreeGroup.of "e_5")⁻¹ * (FreeGroup.of "e_4")⁻¹ * (FreeGroup.of "e_3")⁻¹ * (FreeGroup.of "e_2")⁻¹ * (FreeGroup.of "e_1")⁻¹ * (FreeGroup.of "x"), (FreeGroup.of "p_1"), (FreeGroup.of "p_2"), (FreeGroup.of "p_3"), (FreeGroup.of "p_4"), (FreeGroup.of "p_5"), (FreeGroup.of "x"), (FreeGroup.of "q")]

def generatedOperations : List HurwitzOp :=
  [ .inverse 23,
    .inverse 22,
    .inverse 21,
    .inverse 20,
    .inverse 19,
    .forward 18,
    .forward 17,
    .forward 16,
    .forward 15,
    .forward 14,
    .forward 13,
    .forward 12,
    .forward 11,
    .forward 10,
    .forward 9,
    .forward 8,
    .forward 7,
    .forward 19,
    .forward 18,
    .forward 17,
    .forward 16,
    .forward 15,
    .forward 14,
    .forward 13,
    .forward 12,
    .forward 11,
    .forward 10,
    .forward 9,
    .forward 8,
    .forward 20,
    .forward 19,
    .forward 18,
    .forward 17,
    .forward 16,
    .forward 15,
    .forward 14,
    .forward 13,
    .forward 12,
    .forward 11,
    .forward 10,
    .forward 9,
    .forward 21,
    .forward 20,
    .forward 19,
    .forward 18,
    .forward 17,
    .forward 16,
    .forward 15,
    .forward 14,
    .forward 13,
    .forward 12,
    .forward 11,
    .forward 10,
    .forward 22,
    .forward 21,
    .forward 20,
    .forward 19,
    .forward 18,
    .forward 17,
    .forward 16,
    .forward 15,
    .forward 14,
    .forward 13,
    .forward 12,
    .forward 11,
    .forward 23,
    .forward 22,
    .forward 21,
    .forward 20,
    .forward 19,
    .forward 18,
    .forward 17,
    .forward 16,
    .forward 15,
    .forward 14,
    .forward 13,
    .forward 12 ]

def generatedExpected : Factorization G :=
  [(FreeGroup.of "r_1"), (FreeGroup.of "r_2"), (FreeGroup.of "r_3"), (FreeGroup.of "r_4"), (FreeGroup.of "r_5"), (FreeGroup.of "r_6"), (FreeGroup.of "r_7"), (FreeGroup.of "x"), (FreeGroup.of "p_1"), (FreeGroup.of "p_2"), (FreeGroup.of "p_3"), (FreeGroup.of "p_4"), (FreeGroup.of "p_5"), (FreeGroup.of "e_1"), (FreeGroup.of "e_2"), (FreeGroup.of "e_3"), (FreeGroup.of "e_4"), (FreeGroup.of "e_5"), (FreeGroup.of "e_6"), (FreeGroup.of "e_7"), (FreeGroup.of "e_8"), (FreeGroup.of "e_9"), (FreeGroup.of "e_10"), (FreeGroup.of "e_11"), (FreeGroup.of "e_11")⁻¹ * (FreeGroup.of "e_10")⁻¹ * (FreeGroup.of "e_9")⁻¹ * (FreeGroup.of "e_8")⁻¹ * (FreeGroup.of "e_7")⁻¹ * (FreeGroup.of "e_6")⁻¹ * (FreeGroup.of "e_5")⁻¹ * (FreeGroup.of "e_4")⁻¹ * (FreeGroup.of "e_3")⁻¹ * (FreeGroup.of "e_2")⁻¹ * (FreeGroup.of "e_1")⁻¹ * (FreeGroup.of "x"), (FreeGroup.of "q")]

theorem generated_replays :
    replayHurwitz generatedOperations generatedStart = some generatedExpected := by
  decide

theorem generated_preserves_product :
    total generatedExpected = total generatedStart :=
  replayHurwitz_total generated_replays

end Huang.Generated.SubstitutionTransport
