from __future__ import annotations

import json

import pytest

from huang_hurwitz.certificate import (
    CertificateBuilder,
    CertificateError,
    certificate_json,
    render_latex,
    render_markdown,
    replay_certificate,
)
from huang_hurwitz.factorization import Factorization
from huang_hurwitz.braid import ArtinBraidModel
from huang_hurwitz.permutation import Permutation, PermutationModel


MODEL = PermutationModel(4)
A = Permutation((1, 0, 2, 3))
B = Permutation((0, 2, 1, 3))
C = Permutation((0, 1, 3, 2))


def identity_factorization() -> Factorization[Permutation]:
    prefix = Factorization((A, B, C))
    return Factorization(prefix.factors + (MODEL.inverse(prefix.product(MODEL)),))


def example_certificate():
    builder = CertificateBuilder(
        identity_factorization(),
        MODEL,
        title="Kernel replay example",
        identity_claim=True,
        metadata={"purpose": "test"},
    )
    return (
        builder.forward_hurwitz(0)
        .inverse_hurwitz(1)
        .global_conjugation(B)
        .cyclic_permutation(2)
        .as_dict()
    )


def test_round_trip_and_renderers():
    certificate = example_certificate()
    serialized = certificate_json(certificate)
    assert serialized == certificate_json(json.loads(serialized))
    report = replay_certificate(json.loads(serialized), MODEL)
    assert report.steps_checked == 4
    assert report.identity_claim
    assert "forward_hurwitz" in render_markdown(certificate, MODEL)
    assert "\\begin{enumerate}" in render_latex(certificate, MODEL)


@pytest.mark.parametrize(
    ("path", "replacement"),
    [
        (("schema",), "wrong/v0"),
        (("steps", 0, "index"), 99),
        (("steps", 0, "verified"), False),
        (("steps", 1, "after", 0), [0, 1, 2, 3]),
        (("final", 0), [0, 1, 2, 3]),
    ],
)
def test_tampering_is_rejected(path, replacement):
    certificate = example_certificate()
    target = certificate
    for key in path[:-1]:
        target = target[key]
    target[path[-1]] = replacement
    with pytest.raises(CertificateError):
        replay_certificate(certificate, MODEL)


def test_invalid_hurwitz_positions_are_rejected():
    factorization = Factorization((A, B))
    with pytest.raises(IndexError):
        factorization.forward_hurwitz(-1, MODEL)
    with pytest.raises(IndexError):
        factorization.inverse_hurwitz(1, MODEL)
    with pytest.raises(TypeError):
        factorization.forward_hurwitz(True, MODEL)


def test_identity_claim_rejects_nonidentity_initial_state():
    with pytest.raises(CertificateError):
        CertificateBuilder(
            Factorization((A, B)),
            MODEL,
            title="not identity",
            identity_claim=True,
        )


class VersionedBraidRegistry:
    def verify(self, name, left, right, parameters, model):
        return (
            name == "braid_121_212"
            and parameters == {"registry": "test-relations/v1"}
            and model.equal(left, right)
        )


def test_named_relation_replays_and_renders_only_with_its_registry():
    model = ArtinBraidModel(3)
    registry = VersionedBraidRegistry()
    certificate = (
        CertificateBuilder(
            Factorization((model.word(1, 2, 1),)),
            model,
            title="Named relation example",
        )
        .named_relation(
            0,
            model.word(2, 1, 2),
            relation="braid_121_212",
            registry=registry,
            parameters={"registry": "test-relations/v1"},
        )
        .as_dict()
    )
    replay_certificate(certificate, model, registry=registry)
    assert "braid_121_212" in render_markdown(
        certificate, model, registry=registry
    )
    assert "braid\\_121\\_212" in render_latex(
        certificate, model, registry=registry
    )
    with pytest.raises(CertificateError, match="requires a relation registry"):
        replay_certificate(certificate, model)


class VersionedBlockRegistry:
    def verify(self, name, left, right, parameters, model):
        return (
            name == "group_braid_block"
            and parameters == {"registry": "test-block-relations/v1"}
            and left == (model.word(1), model.word(2), model.word(1))
            and right == (model.word(2, 1, 2),)
        )


def test_named_block_relation_replays_and_rejects_tampering():
    model = ArtinBraidModel(3)
    registry = VersionedBlockRegistry()
    certificate = (
        CertificateBuilder(
            Factorization((model.word(1), model.word(2), model.word(1))),
            model,
            title="Named block relation example",
        )
        .named_block_relation(
            0,
            3,
            (model.word(2, 1, 2),),
            relation="group_braid_block",
            registry=registry,
            parameters={"registry": "test-block-relations/v1"},
        )
        .as_dict()
    )
    report = replay_certificate(certificate, model, block_registry=registry)
    assert len(report.final.factors) == 1
    assert "group_braid_block" in render_markdown(
        certificate, model, block_registry=registry
    )
    with pytest.raises(
        CertificateError, match="requires a block relation registry"
    ):
        replay_certificate(certificate, model)

    tampered_count = json.loads(certificate_json(certificate))
    tampered_count["steps"][0]["delete_count"] = 4
    with pytest.raises(CertificateError, match="out of bounds"):
        replay_certificate(tampered_count, model, block_registry=registry)

    tampered_relation = json.loads(certificate_json(certificate))
    tampered_relation["steps"][0]["relation"] = "unknown"
    with pytest.raises(CertificateError, match="failed"):
        replay_certificate(tampered_relation, model, block_registry=registry)
