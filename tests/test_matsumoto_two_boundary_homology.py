from copy import deepcopy
import json
from pathlib import Path
import runpy

import pytest

from huang_hurwitz.matsumoto_two_boundary_homology import audit, generator_matrix, verify


ROOT = Path(__file__).resolve().parents[1]
CHECK = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_two_boundary_homology.py"))


def test_stored_obstruction_and_independent_square_zero_span():
    data = audit()
    assert json.loads((ROOT/"search/matsumoto_two_boundary_homology.json").read_text()) == data
    verify(data)
    assert CHECK["verify"](data) == (16, 8, [8, 32])


def test_exactly_four_mod_two_loops_are_not_detected():
    rows = audit()["rows"]
    assert sum(r["joined_order"] == 8 for r in rows) == 4
    assert sum(r["joined_order"] == 32 for r in rows) == 12
    assert all(r["normalizes_source_image"] == (r["joined_order"] == 8) for r in rows)


def test_explicit_second_handle_push_changes_the_full_generated_image():
    row = next(r for r in audit()["rows"] if r["push_loop_homology_mod2"] == [0, 1, 0, 0])
    assert row["elliptic_image_mod2"] == [1, 0]
    assert row["joined_order"] == 32


def test_mutation_does_not_poison_cached_expected_data():
    data = audit()
    data["base_group"] = []
    assert len(audit()["base_group"]) == 8


@pytest.mark.parametrize("field", ["registry", "scope", "claim", "source", "matrix", "push", "group", "order", "missing", "boolean", "capping", "unknown"])
def test_tampering_is_rejected_in_both_implementations(field):
    data = deepcopy(audit())
    row = next(r for r in data["rows"] if r["joined_order"] == 32)
    if field == "registry": data["relation_registry"] = "unregistered"
    elif field == "scope": data["not_claimed"] = []
    elif field == "claim": data["claim_levels"]["two_section_obstruction"] = "formal"
    elif field == "source": data["source"][0]["chain_word"] = []
    elif field == "matrix": data["source"][0]["integral_matrix"][0][0] = 2
    elif field == "push": row["push_matrix_mod2"] = 0
    elif field == "group": row["joined_group"][0] ^= 1
    elif field == "order": row["joined_order"] = 8
    elif field == "missing": data["rows"].pop()
    elif field == "boolean": data["base_order"] = True
    elif field == "capping": data["geometry"]["capping_matrix"][0][0] = 0
    else: data["ignored"] = True
    with pytest.raises(ValueError): verify(data)
    with pytest.raises(ValueError): CHECK["verify"](data)


@pytest.mark.parametrize("letter", [0, True, 6, -6])
def test_invalid_chain_letters_rejected(letter):
    with pytest.raises(ValueError): generator_matrix(letter)
