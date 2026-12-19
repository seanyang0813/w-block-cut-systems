"""Replay and hard-rejection tests for the symbolic, non-geometric certificate."""
import copy
import json
from pathlib import Path
import runpy

import pytest

ROOT = Path(__file__).resolve().parents[1]
VERIFY = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_cocore_certificate.py"))["verify"]


def test_symbolic_cocore_certificate():
    assert VERIFY(json.loads((ROOT / "search/matsumoto_cocore_certificate.json").read_text()))


@pytest.mark.parametrize("mutation", [
    "position", "operation", "input", "output", "checker", "scope", "case", "power", "ruled",
])
def test_rejects_malformed_cocore_certificate(mutation):
    data = copy.deepcopy(json.loads((ROOT / "search/matsumoto_cocore_certificate.json").read_text()))
    step = data["cases"][0]["steps"][0]
    if mutation == "position":
        step["position"] = True
    elif mutation == "operation":
        step["operation"] = "straighten_disks"
    elif mutation in ("input", "output"):
        step[mutation][0][0] = {"0,0,0,0,0,0,0,0": 1}
    elif mutation == "checker":
        step["checker_result"] = False
    elif mutation == "scope":
        data["scope"] = "embedded extension proved"
    elif mutation == "case":
        data["cases"].pop()
    elif mutation == "power":
        step["coefficient"] = {}
    elif mutation == "ruled":
        data["ruled_lattice"]["square_zero_pairing"] = [[{}]]
    with pytest.raises(ValueError):
        VERIFY(data)
