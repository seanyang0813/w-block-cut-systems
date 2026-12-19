#!/usr/bin/env python3
"""Validate the JSON DTO and generate a byte-stable Lean replay module."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from huang_hurwitz.factorization import Factorization
from huang_hurwitz.free_group import FreeWord


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "certificates" / "lean-smoke.json"
OUTPUT = ROOT / "Huang" / "Generated" / "Smoke.lean"
SUBSTITUTION_INPUT = (
    ROOT / "certificates" / "baykur_korkmaz_w4w1_to_w2w3.json"
)
SUBSTITUTION_OUTPUT = (
    ROOT / "Huang" / "Generated" / "SubstitutionTransport.lean"
)
SCHEMA = "huang-hurwitz/lean-certificate/v1"
FACTORIZATION_CERTIFICATE_SCHEMA = "huang-hurwitz/factorization-certificate/v1"


class FreeWordModel:
    def identity(self):
        return FreeWord(())

    def multiply(self, left, right):
        return left * right

    def inverse(self, element):
        return element.inverse()

    def equal(self, left, right):
        return left == right


MODEL = FreeWordModel()


def decode_word(data: Any, generator_count: int) -> FreeWord:
    if not isinstance(data, list):
        raise ValueError("free-group word must be a list")
    if any(not isinstance(letter, int) or isinstance(letter, bool) or letter == 0 for letter in data):
        raise ValueError("free-group letters must be nonzero integers")
    if any(abs(letter) > generator_count for letter in data):
        raise ValueError("free-group letter exceeds declared generator count")
    if tuple(data) != FreeWord.from_letters(data).letters:
        raise ValueError("free-group JSON words must be freely reduced")
    return FreeWord(tuple(data))


def validate_and_replay(data: Any) -> tuple[list[str], Factorization[FreeWord], list[dict[str, Any]], Factorization[FreeWord]]:
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        raise ValueError("unsupported Lean certificate schema")
    if data.get("group") != "free_group":
        raise ValueError("Lean smoke checker accepts only free_group")
    generators = data.get("generators")
    if (
        not isinstance(generators, list)
        or not generators
        or any(not isinstance(name, str) or not name for name in generators)
        or len(set(generators)) != len(generators)
    ):
        raise ValueError("generators must be distinct nonempty strings")
    start_data = data.get("start")
    expected_data = data.get("expected")
    if not isinstance(start_data, list) or not isinstance(expected_data, list):
        raise ValueError("start and expected must be factor lists")
    start = Factorization(tuple(decode_word(word, len(generators)) for word in start_data))
    expected = Factorization(tuple(decode_word(word, len(generators)) for word in expected_data))
    operations = data.get("operations")
    if not isinstance(operations, list):
        raise ValueError("operations must be a list")
    current = start
    for number, operation in enumerate(operations):
        if not isinstance(operation, dict):
            raise ValueError(f"operation {number} must be an object")
        kind = operation.get("kind")
        if kind == "forward_hurwitz":
            current = current.forward_hurwitz(strict_nat(operation, "index"), MODEL)
        elif kind == "inverse_hurwitz":
            current = current.inverse_hurwitz(strict_nat(operation, "index"), MODEL)
        elif kind == "global_conjugation":
            current = current.global_conjugate(
                decode_word(operation.get("conjugator"), len(generators)), MODEL
            )
        elif kind == "cyclic_permutation":
            amount = strict_nat(operation, "amount")
            if current.factors and amount >= len(current.factors):
                raise ValueError("Lean JSON cyclic amounts must be canonical")
            current = current.cyclic_left(amount)
        else:
            raise ValueError(f"unknown operation {kind!r}")
    if current != expected:
        raise ValueError("Python replay does not reach independently supplied expected state")
    if start.product(MODEL) != MODEL.identity():
        raise ValueError("Lean smoke certificate start is not an identity factorization")
    return generators, start, operations, expected


def strict_nat(mapping: dict[str, Any], key: str) -> int:
    value = mapping.get(key)
    if not isinstance(value, int) or isinstance(value, bool) or value < 0:
        raise ValueError(f"{key} must be a natural number")
    return value


def lean_word(word: FreeWord, generators: list[str]) -> str:
    if not word.letters:
        return "1"
    factors = []
    for letter in word.letters:
        atom = f'(FreeGroup.of "{escape_lean(generators[abs(letter) - 1])}")'
        factors.append(atom if letter > 0 else f"{atom}⁻¹")
    return " * ".join(factors)


def lean_factorization(factors: Factorization[FreeWord], generators: list[str]) -> str:
    return "[" + ", ".join(lean_word(word, generators) for word in factors.factors) + "]"


def lean_operation(operation: dict[str, Any], generators: list[str]) -> str:
    kind = operation["kind"]
    if kind == "forward_hurwitz":
        return f".hurwitz (.forward {operation['index']})"
    if kind == "inverse_hurwitz":
        return f".hurwitz (.inverse {operation['index']})"
    if kind == "global_conjugation":
        word = decode_word(operation["conjugator"], len(generators))
        return f".globalConjugation ({lean_word(word, generators)})"
    if kind == "cyclic_permutation":
        return f".cyclic {operation['amount']}"
    raise AssertionError(kind)


def render(data: Any) -> str:
    generators, start, operations, expected = validate_and_replay(data)
    operations_lean = ",\n    ".join(lean_operation(operation, generators) for operation in operations)
    return f'''/- This file is generated from certificates/lean-smoke.json. Do not edit. -/
import Huang.CertificateKernel
import Mathlib.GroupTheory.FreeGroup.Reduce

namespace Huang.Generated.Smoke

open Huang

abbrev G := FreeGroup String

def generatedStart : Factorization G :=
  {lean_factorization(start, generators)}

def generatedOperations : List (EquivalenceOp G) :=
  [ {operations_lean} ]

def generatedExpected : Factorization G :=
  {lean_factorization(expected, generators)}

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
'''


def validate_substitution_certificate(
    data: Any,
) -> tuple[
    list[str],
    Factorization[FreeWord],
    list[dict[str, Any]],
    Factorization[FreeWord],
]:
    if (
        not isinstance(data, dict)
        or data.get("schema") != FACTORIZATION_CERTIFICATE_SCHEMA
    ):
        raise ValueError("unsupported substitution certificate schema")
    group = data.get("group")
    if not isinstance(group, dict) or group.get("kind") != "exact_free_group":
        raise ValueError("substitution Lean checker accepts only exact_free_group")
    generators = group.get("generators")
    if (
        not isinstance(generators, list)
        or not generators
        or any(not isinstance(name, str) or not name for name in generators)
        or len(set(generators)) != len(generators)
        or group.get("rank") != len(generators)
    ):
        raise ValueError("substitution generators must be distinct and complete")

    initial_data = data.get("initial")
    final_data = data.get("final")
    if not isinstance(initial_data, list) or not isinstance(final_data, list):
        raise ValueError("initial and final must be factor lists")
    start = Factorization(
        tuple(decode_word(word, len(generators)) for word in initial_data)
    )
    expected = Factorization(
        tuple(decode_word(word, len(generators)) for word in final_data)
    )

    raw_steps = data.get("steps")
    if not isinstance(raw_steps, list) or not raw_steps:
        raise ValueError("substitution steps must be a nonempty list")
    operations: list[dict[str, Any]] = []
    current = start
    for number, step in enumerate(raw_steps):
        if not isinstance(step, dict):
            raise ValueError(f"substitution step {number} must be an object")
        before_data = step.get("before")
        after_data = step.get("after")
        if not isinstance(before_data, list) or not isinstance(after_data, list):
            raise ValueError(f"substitution step {number} lacks complete states")
        before = Factorization(
            tuple(decode_word(word, len(generators)) for word in before_data)
        )
        after = Factorization(
            tuple(decode_word(word, len(generators)) for word in after_data)
        )
        if before != current:
            raise ValueError(f"substitution step {number} before-state mismatch")
        kind = step.get("kind")
        index = strict_nat(step, "index")
        if kind == "forward_hurwitz":
            current = current.forward_hurwitz(index, MODEL)
        elif kind == "inverse_hurwitz":
            current = current.inverse_hurwitz(index, MODEL)
        else:
            raise ValueError(
                f"substitution step {number} is not a pure Hurwitz move"
            )
        if current != after:
            raise ValueError(f"substitution step {number} after-state mismatch")
        operations.append({"kind": kind, "index": index})
    if current != expected:
        raise ValueError("substitution replay does not reach declared final state")
    return generators, start, operations, expected


def render_substitution(data: Any) -> str:
    generators, start, operations, expected = validate_substitution_certificate(data)
    operations_lean = ",\n    ".join(
        (
            f".forward {operation['index']}"
            if operation["kind"] == "forward_hurwitz"
            else f".inverse {operation['index']}"
        )
        for operation in operations
    )
    return f'''/- This file is generated from certificates/baykur_korkmaz_w4w1_to_w2w3.json. Do not edit. -/
import Huang.CertificateKernel
import Mathlib.GroupTheory.FreeGroup.Reduce

namespace Huang.Generated.SubstitutionTransport

open Huang

abbrev G := FreeGroup String

def generatedStart : Factorization G :=
  {lean_factorization(start, generators)}

def generatedOperations : List HurwitzOp :=
  [ {operations_lean} ]

def generatedExpected : Factorization G :=
  {lean_factorization(expected, generators)}

theorem generated_replays :
    replayHurwitz generatedOperations generatedStart = some generatedExpected := by
  decide

theorem generated_preserves_product :
    total generatedExpected = total generatedStart :=
  replayHurwitz_total generated_replays

end Huang.Generated.SubstitutionTransport
'''


def escape_lean(value: str) -> str:
    return value.replace("\\", "\\\\").replace('"', '\\"')


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = json.loads(INPUT.read_text(encoding="utf-8"))
    substitution_data = json.loads(
        SUBSTITUTION_INPUT.read_text(encoding="utf-8")
    )
    expected = render(data)
    substitution_expected = render_substitution(substitution_data)
    if args.check:
        stale = [
            path
            for path, rendered in (
                (OUTPUT, expected),
                (SUBSTITUTION_OUTPUT, substitution_expected),
            )
            if not path.exists() or path.read_text(encoding="utf-8") != rendered
        ]
        if stale:
            for path in stale:
                print(f"stale: {path.relative_to(ROOT)}")
            return 1
        print("checked 2 generated Lean certificates")
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(expected, encoding="utf-8")
    SUBSTITUTION_OUTPUT.write_text(substitution_expected, encoding="utf-8")
    print("generated 2 Lean certificates")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
