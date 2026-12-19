from copy import deepcopy
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.matsumoto_core import core_audit, strip_outer_b, type_row

ROOT = Path(__file__).resolve().parents[1]
verify = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_core.py"))["verify"]


@pytest.fixture(scope="module")
def audit():
    return core_audit()


def test_all_reduced_words_through_six_are_independently_checked(audit):
    assert verify(audit) == (1457,{"H":13,"H *_<a> H":292,"H * H":1152})


@pytest.mark.parametrize("w,kind", [((),"H"),((1,1),"H"),((1,2,2,-1),"H *_<a> H"),((2,1,2),"H * H"),((2,1,-2),"H * H")])
def test_expected_three_cases(w,kind):
    assert type_row(w)["K_type"] == kind


def test_stress_cases_remove_the_modp_divisibility_restrictions(audit):
    assert all(row["K_type"] == "H * H" for row in audit["equal_profile_stress"])
    assert any(row["N"] == row["q"] == 3 for row in audit["equal_profile_stress"])
    assert any(row["N"] == 1 for row in audit["equal_profile_stress"])


@pytest.mark.parametrize("change", ["edge","duplicate","path","rank","components","connectivity","kind","Euler_boolean","word_boolean","source","count","stress"])
def test_independent_checker_rejects_corruption(audit,change):
    data = deepcopy(audit)
    row = data["rows"][1]
    if change == "edge":
        row["core"]["edges"].pop()
    elif change == "duplicate":
        row["core"]["edges"].append(row["core"]["edges"][0])
    elif change == "path":
        row["core"]["paths"][0][-1] = 0
    elif change == "rank":
        row["core"]["rank_Q"] = 6
    elif change == "components":
        row["core"]["D_components"][0]["rank"] = True
    elif change == "connectivity":
        row["core"]["endpoints_same_D_component"] = False
    elif change == "kind":
        row["K_type"] = "H * H"
    elif change == "Euler_boolean":
        row["virtual_Euler"] = True
    elif change == "word_boolean":
        row["word"][0] = True
    elif change == "source":
        row["stripped_word"] = []
    elif change == "count":
        data["counts"]["H"] += 1
    else:
        data["equal_profile_stress"][0]["q"] = 0
    with pytest.raises(ValueError):
        verify(data)


@pytest.mark.parametrize("w", [(0,),(3,),(True,),(1.5,)])
def test_invalid_word_letters_rejected(w):
    with pytest.raises(ValueError):
        strip_outer_b(w)
