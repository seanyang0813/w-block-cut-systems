"""Standalone verification gate for the W-block result package."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
from typing import Any, Callable

from .geometric_decomposition import (
    verify_geometric_decomposition_audit,
    verify_geometric_decomposition_independent_check,
)
from .genus2 import GenusTwoHyperellipticModel
from .substitution_transport import (
    combined_instance,
    local_instance,
    w4w1_to_w2w3_certificate,
)
from .w_block_audit import (
    independent_replay_certificate,
    verify_w_block_independent_replay,
)
from .w_block_transport import (
    actual_closed_w4w1_to_w2w3_certificate,
    verify_block_word_components_upto,
    w_family_3_summand_certificate,
    w_family_4_summand_certificate,
)


ROOT = Path(__file__).resolve().parents[2]

RAW_SHA256 = {
    "certificates/baykur_korkmaz_w4w1_to_w2w3.json": (
        "9cde13d6b078ee10369a454e58364b88dc29730def688ccd9f4d8e141c65c60d"
    ),
    "certificates/w_block_actual_closed_w4w1_to_w2w3.json": (
        "7d0a9b21d18d0aa478dd89af6fceea8fd8c829db8573642c3b1da1cd73e1ee59"
    ),
    "certificates/w_block_w1w2w4_to_w2_2w3.json": (
        "007fab6766231ca2809d319068346c1bcee9d74b5ca9457439d6d23c22fd9a75"
    ),
    "certificates/w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json": (
        "b37acbe759880dd12f1cc7e019009231b27bfe5655862f82ea3a6916b13f903b"
    ),
    "search/w_block_independent_replay.json": (
        "42e1d063d5f91c4bf0c88df1fb9607a21051ef70aeb32cfcfeaa5a764f568485"
    ),
    "search/w_block_short_word_classes.json": (
        "c7759feb57ec4bff7c1c01744564365fb62a4d61d269fd6bf9f35d9889c2f6f2"
    ),
    "search/geometric_decomposition_audit.json": (
        "1705222deebb6aa0d89ceb0f03ad842c842e422fa967c351a20115f142c6ca86"
    ),
    "search/geometric_decomposition_independent_check.json": (
        "4635c956ae2b188b6ac5dc13ed19636f77f234008df1b1596f8928bdb14fa5db"
    ),
}


def _load_json(relative: str) -> Any:
    with (ROOT / relative).open(encoding="utf-8") as source:
        return json.load(source)


def _check_raw_hashes() -> None:
    for relative, expected in RAW_SHA256.items():
        observed = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()
        if observed != expected:
            raise AssertionError(
                f"raw SHA-256 mismatch for {relative}: {observed} != {expected}"
            )


def _check_certificate(
    relative: str,
    generated: Callable[[], dict[str, Any]],
    model: Any,
    expected_moves: int,
) -> dict[str, Any]:
    stored = _load_json(relative)
    regenerated = generated()
    if stored != regenerated:
        raise AssertionError(f"{relative} does not match deterministic regeneration")
    replay = independent_replay_certificate(stored, model)
    if replay["operation_count"] != expected_moves:
        raise AssertionError(
            f"{relative} has {replay['operation_count']} moves, "
            f"expected {expected_moves}"
        )
    return replay


def verify_all() -> dict[str, Any]:
    """Regenerate and independently replay every retained artifact."""

    _check_raw_hashes()
    local = local_instance()
    combined = combined_instance()
    closed_model = GenusTwoHyperellipticModel()
    calibration = closed_model.calibration_report()
    if not all(calibration.values()):
        raise AssertionError(f"closed genus-two calibration failed: {calibration}")

    replays = {
        "universal_77": _check_certificate(
            "certificates/baykur_korkmaz_w4w1_to_w2w3.json",
            w4w1_to_w2w3_certificate,
            local.model,
            77,
        ),
        "actual_closed_77": _check_certificate(
            "certificates/w_block_actual_closed_w4w1_to_w2w3.json",
            actual_closed_w4w1_to_w2w3_certificate,
            closed_model,
            77,
        ),
        "three_summand_266": _check_certificate(
            "certificates/w_block_w1w2w4_to_w2_2w3.json",
            w_family_3_summand_certificate,
            combined.model,
            266,
        ),
        "stress_930": _check_certificate(
            "certificates/w_block_stress_w1_2w2w4_2_to_w2_3w3_2.json",
            w_family_4_summand_certificate,
            combined.model,
            930,
        ),
    }

    independent_log = _load_json("search/w_block_independent_replay.json")
    verify_w_block_independent_replay(independent_log)

    short_words = _load_json("search/w_block_short_word_classes.json")
    verify_block_word_components_upto(short_words)

    geometry = _load_json("search/geometric_decomposition_audit.json")
    independent_geometry = _load_json(
        "search/geometric_decomposition_independent_check.json"
    )
    verify_geometric_decomposition_audit(geometry)
    verify_geometric_decomposition_independent_check(
        independent_geometry, geometry
    )

    return {
        "status": "ok",
        "certificates": {
            name: replay["operation_count"] for name, replay in replays.items()
        },
        "every_certificate_step_and_product_replayed": True,
        "closed_mapping_class_calibration": calibration,
        "short_word_falsification": {
            "maximum_block_count": short_words["max_block_count"],
            "words_checked": short_words["words_checked"],
            "components": short_words["component_count"],
            "invariant_classes": short_words["invariant_class_count"],
        },
        "geometric_finite_audit": {
            "profiles_checked": independent_geometry["profiles_checked"],
            "unordered_pairs_checked": independent_geometry[
                "unordered_pairs_checked"
            ],
        },
        "scope": (
            "Python and Lean verify encoded algebra and finite artifacts; "
            "the geometric interpretation is an ordinary mathematical proof."
        ),
    }


def main() -> int:
    print(json.dumps(verify_all(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
