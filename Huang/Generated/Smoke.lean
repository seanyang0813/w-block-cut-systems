/- This file is generated from certificates/lean-smoke.json. Do not edit. -/
import Huang.CertificateKernel
import Mathlib.GroupTheory.FreeGroup.Reduce

namespace Huang.Generated.Smoke

open Huang

abbrev G := FreeGroup String

def generatedStart : Factorization G :=
  [(FreeGroup.of "a"), (FreeGroup.of "b"), (FreeGroup.of "b")⁻¹ * (FreeGroup.of "a")⁻¹]

def generatedOperations : List (EquivalenceOp G) :=
  [ .hurwitz (.forward 0),
    .hurwitz (.inverse 0),
    .globalConjugation ((FreeGroup.of "a")),
    .globalConjugation ((FreeGroup.of "a")⁻¹),
    .cyclic 1,
    .cyclic 2 ]

def generatedExpected : Factorization G :=
  [(FreeGroup.of "a"), (FreeGroup.of "b"), (FreeGroup.of "b")⁻¹ * (FreeGroup.of "a")⁻¹]

def generatedCertificate : Certificate G where
  start := generatedStart
  operations := generatedOperations
  expected := generatedExpected

theorem generated_replays : generatedCertificate.Valid := by
  unfold Certificate.Valid generatedCertificate
  decide

theorem generated_start_is_identity :
    IsIdentityFactorization generatedCertificate.start := by
  unfold IsIdentityFactorization generatedCertificate total generatedStart
  decide

theorem generated_preserves_identity :
    IsIdentityFactorization generatedCertificate.expected :=
  generatedCertificate.preservesIdentity
    generated_replays
    generated_start_is_identity

end Huang.Generated.Smoke
