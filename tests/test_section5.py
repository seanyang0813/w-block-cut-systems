from __future__ import annotations

import copy

import pytest

from huang_hurwitz.certificate import CertificateError
from huang_hurwitz.section5 import (
    DISPLAY,
    STATES,
    generate_section5_certificate,
    positive_braid_witness,
    render_section5_latex,
    render_section5_markdown,
    section5_json,
    verify_section5_certificate,
)


def test_every_section5_displayed_equality_replays():
    certificate = generate_section5_certificate()
    verify_section5_certificate(certificate)
    assert len(certificate["steps"]) == 24
    assert certificate["relation_registry"]["schema"].endswith("/v1")
    assert certificate["final_state"] == "identity"
    assert certificate["final_tokens"] == []
    assert {step["to"] for step in certificate["steps"]} == set(STATES) - {"hamada"}
    assert all(step["independent_check"]["equal"] for step in certificate["steps"])
    assert all(
        step["independent_check"]["left_digest"]
        == step["independent_check"]["right_digest"]
        for step in certificate["steps"]
    )


def test_section5_serialization_and_rendering_are_deterministic():
    certificate = generate_section5_certificate()
    assert section5_json(certificate) == section5_json(generate_section5_certificate())
    markdown = render_section5_markdown(certificate)
    latex = render_section5_latex(certificate)
    assert "baykur_korkmaz_terminal" in markdown
    assert "capped_4_chain" in markdown
    assert "\\begin{enumerate}" in latex
    assert all(display in markdown for display in (DISPLAY["hamada"], DISPLAY["identity"]))


def test_positive_braid_witness_names_every_local_relation():
    witness = positive_braid_witness(tuple("42112311"), tuple("11211243"))
    assert witness
    assert all(item["relation"].startswith(("braid_", "commutation_")) for item in witness)


@pytest.mark.parametrize(
    "tamper", ["registry", "position", "relation", "after", "digest"]
)
def test_section5_tampering_is_rejected(tamper):
    certificate = copy.deepcopy(generate_section5_certificate())
    if tamper == "registry":
        certificate["relation_registry"]["schema"] = "unversioned"
    elif tamper == "position":
        certificate["steps"][2]["applications"][0]["position"][0] += 1
    elif tamper == "relation":
        certificate["steps"][2]["applications"][0]["relation"] = "visual_similarity"
    elif tamper == "after":
        certificate["steps"][5]["after_tokens"][0] = "1"
    else:
        certificate["steps"][8]["independent_check"]["left_digest"] = "0" * 64
    with pytest.raises(CertificateError):
        verify_section5_certificate(certificate)
