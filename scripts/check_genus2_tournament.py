#!/usr/bin/env python3
"""Audit the finite screen's data and concrete algebra, not its geometry."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from huang_hurwitz.certificate import replay_certificate
from huang_hurwitz.factorization import Factorization
from huang_hurwitz.genus2 import IDENTITY_4, matrix_multiply
from huang_hurwitz.neighbors import (
    CLOSED_GENUS_TWO_MODEL as CLOSED,
    MATSUMOTO_BRAID_MODEL as BRAID,
    matsumoto_factorization,
)
from huang_hurwitz.w_block_transport import actual_closed_w_instance


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "search/genus2_fixed_manifold_tournament.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def vector(matrix, value):
    return [sum(a * b for a, b in zip(row, value, strict=True)) for row in matrix]


def check_data(data, root=ROOT):
    require(data["schema"] == "huang-hurwitz/fixed-manifold-screen/v1", "unknown schema")
    require(data["verdict"] == "E. NO_GREEN_CANDIDATE", "wrong stopping verdict")
    require(data["winner"] is None, "no winner is certified by this screen")
    require(data["weights_percent"] == [30, 30, 15, 15, 10], "wrong weights")
    require(len(data["question_rubric"]) == 10, "ten questions required")
    require([c["id"] for c in data["candidates"]] == [f"C{i}" for i in range(1, 9)], "candidate set changed")
    for candidate in data["candidates"]:
        require(candidate["verdict"] == "RED", "unsupported GREEN/YELLOW promotion")
        require(len(candidate["gates"]) == 5, "five gates required")
        require(set(candidate["gates"]) <= {"pass", "fail", "unverified"}, "unknown gate status")
        require("fail" in candidate["gates"], "RED requires an explicit failed gate")
        require(candidate["geometry_risk"] in {"LOW", "MED", "HIGH"}, "unknown risk")
        require(len(candidate["scores"]) == 5, "five table scores required")
        require(all(type(s) is int and 0 <= s <= 10 for s in candidate["scores"]), "invalid table score")
        total = sum(s * w for s, w in zip(candidate["scores"], data["weights_percent"], strict=True))
        require(total == candidate["weighted_score_hundredths"], "weighted score mismatch")
        require(len(candidate["question_scores"]) == len(candidate["question_answers"]) == 10, "missing screening answer")
        require(all(type(s) is int and 0 <= s <= 2 for s in candidate["question_scores"]), "invalid question score")
        require(all(isinstance(a, str) and a.strip() for a in candidate["question_answers"]), "empty screening answer")
        require(all(s in data["sources"] for s in candidate["source_ids"]), "unknown source")
        require(candidate["rho"] in data["matrices"], "unknown matrix")
        require(candidate["torelli"] == (candidate["rho"] == "identity"), "Torelli bookkeeping mismatch")

    source_count = 0
    for source in data["sources"].values():
        if "path" not in source:
            continue  # Versioned HTML and inherited hashes are explicitly not local checks.
        path = (root / source["path"]).resolve()
        require(path.is_relative_to(root.resolve()), "source outside checkout")
        require(hashlib.sha256(path.read_bytes()).hexdigest() == source["sha256"], "source hash mismatch")
        source_count += 1

    factorization = matsumoto_factorization()
    c, b2 = factorization.factors[3], factorization.factors[2]
    commutator = c.multiply(b2).multiply(c.inverse()).multiply(b2.inverse())
    words = {
        "identity": c,
        "A": BRAID.word(1, 5),
        "t1_squared": BRAID.word(1, 1),
    }
    for name, word in words.items():
        require([list(r) for r in CLOSED.homology_matrix(word)] == data["matrices"][name], "matrix mismatch")
    require(CLOSED.homology_matrix(commutator) == IDENTITY_4, "commutator is not Torelli")
    require(not CLOSED.equal(commutator, CLOSED.identity()), "commutator unexpectedly trivial")
    require(CLOSED.equal(BRAID.word(1, 2).power(6), c), "two-chain words disagree")
    require(CLOSED.equal(actual_closed_w_instance().w1.product(CLOSED), CLOSED.identity()), "BK closed product changed")
    rational = Factorization(tuple(BRAID.word(i) for i in (1, 2, 3, 4, 5, 5, 4, 3, 2, 1) * 2))
    require(CLOSED.equal(rational.product(CLOSED), CLOSED.identity()), "rational factor product changed")
    require(set(i for f in rational.factors for i in f.letters) == set(range(1, 6)), "chain generator missing")

    cert = json.loads((root / "certificates/matsumoto_stabilizer_t1_t5.json").read_text())
    replay = replay_certificate(cert, BRAID)
    require(replay.final.equal(factorization.global_conjugate(words["A"], BRAID), BRAID), "A stabilizer endpoint mismatch")

    obstruction = data["homology_obstruction"]
    require(obstruction["kernel_basis"] == [[1, 0, 1, 0], [0, 1, 0, 1]], "kernel basis changed")
    require(obstruction["quotient_map"] == [[1, 0, -1, 0], [0, 1, 0, -1]], "quotient map changed")
    t = CLOSED.homology_matrix(words["t1_squared"])
    nilpotent = tuple(tuple(t[i][j] - IDENTITY_4[i][j] for j in range(4)) for i in range(4))
    require(matrix_multiply(nilpotent, nilpotent) == ((0, 0, 0, 0),) * 4, "all-power nilpotence failed")
    require(obstruction["test_vector"] == obstruction["kernel_basis"][1], "wrong test vector")
    require(obstruction["image_constant"] == obstruction["test_vector"], "wrong constant term")
    coefficient = vector(nilpotent, obstruction["test_vector"])
    require(coefficient == obstruction["image_linear_coefficient"] == [2, 0, 0, 0], "wrong image coefficient")
    require(vector(obstruction["quotient_map"], coefficient) == obstruction["quotient_image_coefficient"] == [2, 0], "wrong quotient obstruction")
    require(vector(nilpotent, obstruction["kernel_basis"][0]) == [0, 0, 0, 0], "first kernel generator should be fixed")
    # Source-word B2 sends b1 to b1+a1+a2: the raw C1/C2 signals
    # use the distinct planes span(a1, b1+j(a1+a2)), j=0,1,2.
    b2_matrix = CLOSED.homology_matrix(b2)
    require(vector(b2_matrix, [1, 0, 0, 0]) == [1, 0, 0, 0], "B2 does not fix a1")
    require(vector(b2_matrix, [0, 1, 0, 0]) == [1, 1, 1, 0], "B2 splitting action changed")
    return source_count


def main():
    text = ARTIFACT.read_text(encoding="utf-8")
    data = json.loads(text)
    require(text == json.dumps(data, indent=4, sort_keys=True) + "\n", "JSON formatting is not canonical")
    count = check_data(data)
    print(f"PASS eight screening rows, ten answers each, weights, {count} local source hashes")
    print("PASS exact source-word matrices/products, existing A replay, nilpotent all-power obstruction")
    print("Scope: data/algebra audit only; no ambient extension or infinite-family theorem is machine proved.")


if __name__ == "__main__":
    main()
