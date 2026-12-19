from __future__ import annotations

import copy
import json
import runpy
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
GENERATOR = runpy.run_path(
    str(ROOT / "scripts" / "generate_lean_certificate.py"),
    run_name="lean_certificate_generator",
)


def smoke_data():
    return json.loads(
        (ROOT / "certificates" / "lean-smoke.json").read_text(encoding="utf-8")
    )


def substitution_data():
    return json.loads(
        (
            ROOT
            / "certificates"
            / "baykur_korkmaz_w4w1_to_w2w3.json"
        ).read_text(encoding="utf-8")
    )


def test_generated_lean_module_is_byte_stable_and_current():
    rendered = GENERATOR["render"](smoke_data())
    assert rendered == (ROOT / "Huang" / "Generated" / "Smoke.lean").read_text(
        encoding="utf-8"
    )
    substitution_rendered = GENERATOR["render_substitution"](
        substitution_data()
    )
    assert substitution_rendered == (
        ROOT / "Huang" / "Generated" / "SubstitutionTransport.lean"
    ).read_text(encoding="utf-8")


def test_lean_json_expected_state_is_independently_replayed():
    tampered = copy.deepcopy(smoke_data())
    tampered["expected"][0] = [2]
    with pytest.raises(ValueError, match="does not reach"):
        GENERATOR["validate_and_replay"](tampered)


def test_lean_json_rejects_noncanonical_words_and_moves():
    nonreduced = copy.deepcopy(smoke_data())
    nonreduced["start"][0] = [1, -1]
    with pytest.raises(ValueError, match="freely reduced"):
        GENERATOR["validate_and_replay"](nonreduced)

    out_of_range = copy.deepcopy(smoke_data())
    out_of_range["operations"][0]["index"] = 99
    with pytest.raises(IndexError):
        GENERATOR["validate_and_replay"](out_of_range)


def test_substitution_lean_generator_checks_every_declared_state():
    tampered = copy.deepcopy(substitution_data())
    tampered["steps"][0]["after"][0] = [2]
    with pytest.raises(ValueError, match="after-state mismatch"):
        GENERATOR["validate_substitution_certificate"](tampered)

    nonreduced = copy.deepcopy(substitution_data())
    nonreduced["initial"][0] = [1, -1]
    with pytest.raises(ValueError, match="freely reduced"):
        GENERATOR["validate_substitution_certificate"](nonreduced)
