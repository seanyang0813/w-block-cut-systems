#!/usr/bin/env python3
"""Independent stdlib sparse-polynomial replay; imports no generator or math model."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = "matsumoto-cocore-linear/v1"
NAMES = ["q", "r", "s", "a", "e1", "e2", "e3", "e4"]
ZERO_POWER = (0,) * len(NAMES)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def constant(value):
    return {ZERO_POWER: value} if value else {}


def variable(index):
    powers = list(ZERO_POWER)
    powers[index] = 1
    return {tuple(powers): 1}


def add(left, right):
    result = dict(left)
    for powers, coefficient in right.items():
        result[powers] = result.get(powers, 0) + coefficient
        if result[powers] == 0:
            del result[powers]
    return result


def neg(value):
    return {powers: -coefficient for powers, coefficient in value.items()}


def multiply(left, right):
    result = {}
    for a, ca in left.items():
        for b, cb in right.items():
            result = add(result, {tuple(x+y for x, y in zip(a, b)): ca*cb})
    return result


def decode_poly(value):
    require(type(value) is dict, "polynomial must be a dictionary")
    result = {}
    for key, coefficient in value.items():
        require(type(key) is str, "bad monomial key")
        parts = key.split(",")
        require(len(parts) == len(NAMES) and all(x.isdecimal() for x in parts),
                "bad monomial exponents")
        powers = tuple(map(int, parts))
        require(key == ",".join(map(str, powers)), "noncanonical monomial")
        require(type(coefficient) is int and coefficient != 0, "bad coefficient")
        result[powers] = coefficient
    return result


def decode(value, rows, cols):
    require(type(value) is list and len(value) == rows, "wrong row count")
    require(all(type(row) is list and len(row) == cols for row in value),
            "wrong column count")
    return [[decode_poly(cell) for cell in row] for row in value]


def zero(rows, cols):
    return [[{} for _ in range(cols)] for _ in range(rows)]


def identity(size):
    return [[constant(int(i == j)) for j in range(size)] for i in range(size)]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def matmul(left, right):
    require(len(left[0]) == len(right), "incompatible matrix product")
    result = zero(len(left), len(right[0]))
    for i in range(len(left)):
        for j in range(len(right[0])):
            for k in range(len(right)):
                result[i][j] = add(result[i][j], multiply(left[i][k], right[k][j]))
    return result


def shear(matrix):
    size = len(matrix)
    result = identity(2*size)
    for i in range(size):
        for j in range(size):
            result[i][j+size] = matrix[i][j]
    return result


def verify(data):
    require(data["schema"] == REGISTRY and data["symbols"] == NAMES, "unknown schema")
    require(data["scope"] == "symbolic integral homology and slice-exponent arithmetic only; no geometric realization or isotopy certificate",
            "invalid evidence scope")
    require(data["source_inputs"] == [
        "Budney-Gabai Lemma 5.5: oriented cocore action",
        "Niu Proposition 2.6: calibrated central pair-of-pants slice",
        "Matsumoto ruled model: bisection degree two",
    ], "altered source inputs")
    q, r, s = [variable(i) for i in range(3)]
    cases = [
        ("common_slice_sum", 2, [(0, 1, q), (0, 1, r), (0, 1, s)]),
        ("inverse_cancellation", 2, [(0, 1, q), (0, 1, neg(q))]),
        ("three_cuff_total_is_not_componentwise", 3,
         [(0, 1, q), (1, 2, q), (0, 2, neg(q))]),
    ]
    require(type(data["cases"]) is list and len(data["cases"]) == len(cases),
            "missing or extra cases")
    for case, (name, size, prescription) in zip(data["cases"], cases):
        require(case["name"] == name and type(case["cuff_count"]) is int
                and case["cuff_count"] == size, "wrong case")
        require(len(case["steps"]) == len(prescription), "missing steps")
        current, ordered = zero(size, size), identity(2*size)
        coefficient_sum = {}
        for position, (step, (i, j, coefficient)) in enumerate(zip(case["steps"], prescription)):
            require(type(step["position"]) is int and step["position"] == position,
                    "invalid zero-based position")
            require(step["operation"] == "add_oriented_barbell"
                    and step["relation"] == REGISTRY + "/cocore-action", "unknown operation")
            require(step["cuffs"] == [i, j]
                    and all(type(x) is int for x in step["cuffs"]), "wrong cuffs")
            require(decode_poly(step["coefficient"]) == coefficient, "wrong prescribed power")
            require(decode(step["input"], size, size) == current, "input mismatch")
            delta = zero(size, size)
            delta[j][i], delta[i][j] = coefficient, neg(coefficient)
            after = [[add(current[x][y], delta[x][y]) for y in range(size)]
                     for x in range(size)]
            ordered = matmul(ordered, shear(delta))
            require(ordered == shear(after), "ordered shear product mismatch")
            require(decode(step["output"], size, size) == after, "output mismatch")
            require(step["checker_result"] is True, "failed recorded checker")
            current = after
            coefficient_sum = add(coefficient_sum, coefficient)
        require(decode(case["final_variation"], size, size) == current, "wrong endpoint")
        require(decode(case["ordered_shear_product"], 2*size, 2*size) == ordered,
                "wrong product")
        require(all(add(current[i][j], current[j][i]) == {}
                    for i in range(size) for j in range(size)), "variation not skew")
        form = zero(2*size, 2*size)
        for i in range(size):
            form[i][i+size] = form[i+size][i] = constant(1)
        require(matmul(matmul(transpose(ordered), form), ordered) == form,
                "double form not preserved")
        require(case["double_form_preserved"] is True, "false isometry flag")
        components = (identity(3) if size == 3 else
                      [[constant(x) for x in row]
                       for row in [[1, -1, 0, 0], [0, 0, 1, -1]]])
        count = len(components[0])
        require(decode(case["component_classes"], size, count) == components,
                "wrong component classes")
        motion = matmul(current, components)
        require(decode(case["component_motion"], size, count) == motion, "wrong disk motion")
        total = matmul(motion, [[constant(1)] for _ in range(count)])
        require(decode(case["total_component_motion"], size, 1) == total, "wrong total motion")
        require(total == zero(size, 1), "negative control lost its total cancellation")
        if size == 2:
            exponents = [[coefficient_sum], [neg(coefficient_sum)], [neg(coefficient_sum)]]
            require(decode(case["calibrated_boundary_exponents"], 3, 1) == exponents,
                    "slice exponent mismatch")
        if name != "inverse_cancellation":
            require(motion != zero(size, count), "componentwise negative control disappeared")
        else:
            require(current == zero(size, size) and coefficient_sum == {},
                    "inverse pair failed to cancel both data")

    lattice = data["ruled_lattice"]
    form = zero(6, 6)
    form[0][1] = form[1][0] = constant(1)
    for i in range(2, 6):
        form[i][i] = constant(-1)
    sphere = [[{}], [variable(3)], *[[variable(i)] for i in range(4, 8)]]
    fiber = [[constant(x)] for x in [2, 1, -1, -1, -1, -1]]
    candidate = [[{}], [variable(3)], *[[{}] for _ in range(4)]]
    for key, expected in [("form", form), ("sphere", sphere), ("fiber", fiber),
                          ("square_zero_candidate", candidate)]:
        require(decode(lattice[key], len(expected), len(expected[0])) == expected,
                "wrong ruled-model input")
    for key, left, right in [("sphere_square", sphere, sphere),
                             ("bisection_pairing", fiber, sphere),
                             ("square_zero_pairing", fiber, candidate)]:
        require(decode(lattice[key], 1, 1) == matmul(matmul(transpose(left), form), right),
                "wrong ruled pairing")
    expected_square = {}
    for i in range(4, 8):
        expected_square = add(expected_square, neg(multiply(variable(i), variable(i))))
    require(decode(lattice["sphere_square"], 1, 1) == [[expected_square]], "wrong square identity")
    require(decode(lattice["square_zero_pairing"], 1, 1) ==
            [[multiply(constant(2), variable(3))]], "wrong degree-two identity")
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificate", nargs="?",
                        default=str(ROOT / "search/matsumoto_cocore_certificate.json"))
    args = parser.parse_args()
    verify(json.loads(Path(args.certificate).read_text()))
    print("PASS symbolic cocore replay, ordered shear products, componentwise controls, ruled pairing")
    print("Scope: exact algebra of stated geometric inputs; no ambient repair or disk isotopy proved.")


if __name__ == "__main__":
    main()
