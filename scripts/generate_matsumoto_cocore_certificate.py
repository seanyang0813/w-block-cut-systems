#!/usr/bin/env python3
"""Emit symbolic variation replays, not an embedded-diffeomorphism certificate."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from sympy import Matrix, Poly, eye, symbols, zeros

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "search/matsumoto_cocore_certificate.json"
NAMES = ["q", "r", "s", "a", "e1", "e2", "e3", "e4"]
VARS = symbols(" ".join(NAMES))
q, r, s, a, *exceptional = VARS
REGISTRY = "matsumoto-cocore-linear/v1"


def encode(matrix):
    return [[{",".join(map(str, powers)): int(coefficient)
              for powers, coefficient in Poly(cell, *VARS).terms()
              if coefficient != 0} for cell in row]
            for row in matrix.tolist()]


def edge(size, i, j, coefficient):
    result = zeros(size)
    result[j, i] = coefficient
    result[i, j] = -coefficient
    return result


def shear(matrix):
    size = matrix.rows
    return eye(size).row_join(matrix).col_join(zeros(size).row_join(eye(size)))


def make_case(name, size, instructions, components, surface_exponents=False):
    current = zeros(size)
    steps = []
    coefficient_sum = 0
    for position, (i, j, coefficient) in enumerate(instructions):
        delta = edge(size, i, j, coefficient)
        after = current + delta
        assert shear(current) * shear(delta) == shear(after)
        steps.append({
            "position": position, "operation": "add_oriented_barbell",
            "relation": REGISTRY + "/cocore-action",
            "cuffs": [i, j], "coefficient": encode(Matrix([[coefficient]]))[0][0],
            "input": encode(current), "output": encode(after),
            "checker_result": True,
        })
        current = after
        coefficient_sum += coefficient
    form = zeros(size).row_join(eye(size)).col_join(eye(size).row_join(zeros(size)))
    total_shear = shear(current)
    assert total_shear.T * form * total_shear == form
    result = {
        "name": name, "cuff_count": size, "steps": steps,
        "final_variation": encode(current), "ordered_shear_product": encode(total_shear),
        "component_classes": encode(components),
        "component_motion": encode(current * components),
        "total_component_motion": encode(current * components * Matrix.ones(components.cols, 1)),
        "double_form_preserved": True,
    }
    if surface_exponents:
        result["calibrated_boundary_exponents"] = encode(
            Matrix([coefficient_sum, -coefficient_sum, -coefficient_sum]))
    return result


def artifact():
    signed_disks = Matrix([[1, -1, 0, 0], [0, 0, 1, -1]])
    form = zeros(6)
    form[0, 1] = form[1, 0] = 1
    for i in range(2, 6):
        form[i, i] = -1
    sphere = Matrix([0, a, *exceptional])
    fiber = Matrix([2, 1, -1, -1, -1, -1])
    square_zero_candidate = Matrix([0, a, 0, 0, 0, 0])
    return {
        "schema": REGISTRY,
        "symbols": NAMES,
        "scope": "symbolic integral homology and slice-exponent arithmetic only; no geometric realization or isotopy certificate",
        "source_inputs": [
            "Budney-Gabai Lemma 5.5: oriented cocore action",
            "Niu Proposition 2.6: calibrated central pair-of-pants slice",
            "Matsumoto ruled model: bisection degree two",
        ],
        "cases": [
            make_case("common_slice_sum", 2,
                      [(0, 1, q), (0, 1, r), (0, 1, s)], signed_disks, True),
            make_case("inverse_cancellation", 2,
                      [(0, 1, q), (0, 1, -q)], signed_disks, True),
            make_case("three_cuff_total_is_not_componentwise", 3,
                      [(0, 1, q), (1, 2, q), (0, 2, -q)], eye(3)),
        ],
        "ruled_lattice": {
            "form": encode(form), "sphere": encode(sphere), "fiber": encode(fiber),
            "sphere_square": encode(sphere.T * form * sphere),
            "bisection_pairing": encode(fiber.T * form * sphere),
            "square_zero_candidate": encode(square_zero_candidate),
            "square_zero_pairing": encode(fiber.T * form * square_zero_candidate),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = json.dumps(artifact(), indent=2, sort_keys=True) + "\n"
    if args.check:
        if not OUTPUT.exists() or OUTPUT.read_text() != text:
            raise SystemExit("cocore certificate is missing or stale")
        print("checked deterministic symbolic cocore certificate")
    else:
        OUTPUT.write_text(text)
        print("wrote symbolic cocore certificate; no geometric realization asserted")


if __name__ == "__main__":
    main()
