from __future__ import annotations

import copy
import json
from pathlib import Path
import runpy

import pytest


ROOT = Path(__file__).resolve().parents[1]
CHECK = runpy.run_path(str(ROOT / "scripts/check_genus2_tournament.py"))["check_data"]
DATA = json.loads((ROOT / "search/genus2_fixed_manifold_tournament.json").read_text())


def test_screen_data_and_exact_arithmetic():
    assert CHECK(DATA) == 12


@pytest.mark.parametrize("mutation", ["promotion", "score", "matrix", "quotient", "source", "question"])
def test_reject_malformed_or_overstated_screen(mutation):
    data = copy.deepcopy(DATA)
    if mutation == "promotion":
        data["candidates"][7]["verdict"] = "GREEN"
    elif mutation == "score":
        data["candidates"][0]["weighted_score_hundredths"] += 1
    elif mutation == "matrix":
        data["matrices"]["t1_squared"][0][1] = 0
    elif mutation == "quotient":
        data["homology_obstruction"]["quotient_image_coefficient"] = [0, 0]
    elif mutation == "source":
        data["sources"]["auroux"]["sha256"] = "0" * 64
    else:
        data["candidates"][0]["question_scores"][0] = 3
    with pytest.raises(ValueError):
        CHECK(data)
