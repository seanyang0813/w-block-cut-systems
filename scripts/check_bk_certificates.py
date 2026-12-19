#!/usr/bin/env python3
"""Independent replay checker for Baykur–Korkmaz certificates.

This checker intentionally avoids the repository certificate replay entry point.
It decodes each step state with the model and applies forward/inverse Hurwitz
moves directly on `Factorization`.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from huang_hurwitz.factorization import Factorization
from huang_hurwitz.substitution_transport import combined_instance, local_instance


KNOWN_CERTIFICATES = {
    "baykur_77": Path("certificates/baykur_korkmaz_w4w1_to_w2w3.json"),
    "three_summand": Path(
        "certificates/family_test_w4w1w2_to_w3w2w2.json"
    ),
}


def _instance_for(path: Path):
    if path == KNOWN_CERTIFICATES["baykur_77"]:
        return local_instance()
    if path == KNOWN_CERTIFICATES["three_summand"]:
        return combined_instance()
    raise ValueError(f"unknown certificate instance: {path}")


def _replay_independent(path: Path) -> None:
    data = json.loads(path.read_text(encoding="utf-8"))
    instance = _instance_for(path)
    model = instance.model

    current = Factorization(tuple(model.decode(item) for item in data["initial"]))
    for index, step in enumerate(data["steps"], start=1):
        recorded_before = Factorization(
            tuple(model.decode(item) for item in step["before"])
        )
        recorded_after = Factorization(
            tuple(model.decode(item) for item in step["after"])
        )
        if not current.equal(recorded_before, model):
            raise AssertionError(
                f"{path}: step {index}: before-state mismatch"
            )
        if step["kind"] == "forward_hurwitz":
            current = current.forward_hurwitz(int(step["index"]), model)
        elif step["kind"] == "inverse_hurwitz":
            current = current.inverse_hurwitz(int(step["index"]), model)
        else:
            raise AssertionError(
                f"{path}: step {index}: unsupported step kind {step['kind']!r}"
            )
        if not current.equal(recorded_after, model):
            raise AssertionError(f"{path}: step {index}: after-state mismatch")
    expected = Factorization(tuple(model.decode(item) for item in data["final"]))
    if not current.equal(expected, model):
        raise AssertionError(f"{path}: final state mismatch")
    print(f"[ok] {path} ({len(data['steps'])} steps)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "certificates",
        nargs="*",
        type=Path,
        help="certificate paths to replay (defaults: both known targets)",
    )
    args = parser.parse_args()
    selected = args.certificates or list(KNOWN_CERTIFICATES.values())

    for path in selected:
        if not path.exists():
            raise FileNotFoundError(f"certificate not found: {path}")
        _replay_independent(path)

    # Small structural check specific to local source model:
    loc = local_instance()
    print(
        "[check] local P factor count =",
        len(loc.label_map["P=W_1 before c"]),
    )
    print(
        "[check] local expansion product equals x:",
        loc.model.equal(loc.expansion.product(loc.model), loc.common_factor),
    )


if __name__ == "__main__":
    main()
