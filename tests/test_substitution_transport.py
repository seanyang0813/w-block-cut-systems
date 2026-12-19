from __future__ import annotations

import copy

import pytest
from hypothesis import given, settings
from hypothesis import strategies as st

from huang_hurwitz.block_transport import (
    apply_hurwitz_steps,
    equal_product_block_shuttle_steps,
)
from huang_hurwitz.certificate import CertificateError, replay_certificate
from huang_hurwitz.factorization import Factorization
from huang_hurwitz.substitution_transport import (
    ExactFreeGroupModel,
    FreeByCentralModel,
    combined_instance,
    local_instance,
    substitution_transport_audit_data,
    verify_substitution_transport_audit,
    w1w4_to_w2w3_certificate,
    w4w1_to_w2w3_certificate,
)


def _product(factors, model):
    return Factorization(tuple(factors)).product(model)


def test_equal_product_block_shuttle_for_two_nontrivial_outer_blocks():
    names = ("h", "u1", "u2", "u3", "v1", "v2", "p1", "p2")
    model = ExactFreeGroupModel(names, "free model for a universal test")
    h, u1, u2, u3, v1, v2, p1, p2 = (
        model.generator(index) for index in range(1, len(names) + 1)
    )
    u_prefix = (u1, u2, u3)
    u_last = model.multiply(model.inverse(_product(u_prefix, model)), h)
    v_prefix = (v1, v2)
    v_last = model.multiply(model.inverse(_product(v_prefix, model)), h)
    left = u_prefix + (u_last,)
    middle = (p1, p2)
    right = v_prefix + (v_last,)

    assert model.equal(_product(left, model), _product(right, model))
    source = Factorization(left + middle + right)
    expected = Factorization(right + middle + left)
    steps = equal_product_block_shuttle_steps(4, 2, 3)
    moved = apply_hurwitz_steps(source, steps, model)

    assert len(steps) == 4 * 2 + 4 * 3 + 2 * 3 + 3 * 2
    assert moved.equal(expected, model)


@settings(max_examples=60, deadline=None)
@given(
    left_count=st.integers(min_value=1, max_value=4),
    middle_count=st.integers(min_value=0, max_value=4),
    right_count=st.integers(min_value=1, max_value=4),
    prefix_count=st.integers(min_value=0, max_value=2),
    suffix_count=st.integers(min_value=0, max_value=2),
)
def test_equal_product_block_shuttle_is_context_stable(
    left_count, middle_count, right_count, prefix_count, suffix_count
):
    names = tuple(f"g{index}" for index in range(1, 20))
    model = ExactFreeGroupModel(names, "property test free group")
    generators = [model.generator(index) for index in range(1, 20)]
    h = generators[0]
    cursor = 1

    prefix = tuple(generators[cursor : cursor + prefix_count])
    cursor += prefix_count
    left_prefix = tuple(generators[cursor : cursor + left_count - 1])
    cursor += left_count - 1
    left_last = model.multiply(model.inverse(_product(left_prefix, model)), h)
    left = left_prefix + (left_last,)
    middle = tuple(generators[cursor : cursor + middle_count])
    cursor += middle_count
    right_prefix = tuple(generators[cursor : cursor + right_count - 1])
    cursor += right_count - 1
    right_last = model.multiply(
        model.inverse(_product(right_prefix, model)), h
    )
    right = right_prefix + (right_last,)
    suffix = tuple(generators[cursor : cursor + suffix_count])

    source = Factorization(prefix + left + middle + right + suffix)
    expected = Factorization(prefix + right + middle + left + suffix)
    steps = equal_product_block_shuttle_steps(
        left_count,
        middle_count,
        right_count,
        offset=prefix_count,
    )
    moved = apply_hurwitz_steps(source, steps, model)

    assert len(steps) == (
        middle_count * right_count
        + left_count * right_count
        + right_count * (right_count - 1)
        + left_count * middle_count
    )
    assert moved.equal(expected, model)


def test_baykur_korkmaz_local_substitution_path_is_77_moves():
    instance = local_instance()
    certificate = w4w1_to_w2w3_certificate()
    replay = replay_certificate(certificate, instance.model)

    assert replay.steps_checked == 77
    assert replay.final.equal(instance.target, instance.model)
    assert instance.model.equal(
        instance.expansion.product(instance.model), instance.common_factor
    )


def test_baykur_korkmaz_full_pair_path_is_210_moves():
    instance = combined_instance()
    certificate = w1w4_to_w2w3_certificate()
    replay = replay_certificate(certificate, instance.model)

    assert replay.steps_checked == 210
    assert replay.final.equal(instance.target, instance.model)
    assert all(
        instance.model.equal(word.product(instance.model), instance.boundary_total)
        for word in (instance.w1, instance.w2, instance.w3, instance.w4)
    )


def test_substitution_transport_audit_records_claim_boundary():
    data = substitution_transport_audit_data()
    verify_substitution_transport_audit(data)

    assert data["certificates"]["published_W4W1_to_W2W3"][
        "operation_count"
    ] == 77
    assert data["certificates"]["survey_W1W4_to_W2W3"][
        "operation_count"
    ] == 210
    assert data["mathematical_interpretation"]["pure_hurwitz_equivalent"]
    assert data["claim_status"]["literature_novelty"] == "conjecture"
    assert not data["geometry_audit"]["figure_encoding_used"]


def test_substitution_certificate_rejects_bad_position():
    instance = local_instance()
    certificate = w4w1_to_w2w3_certificate()
    tampered = copy.deepcopy(certificate)
    tampered["steps"][0]["index"] = 99
    with pytest.raises(CertificateError, match="step 0 failed"):
        replay_certificate(tampered, instance.model)


def test_substitution_audit_rejects_tampering():
    data = substitution_transport_audit_data()
    tampered = copy.deepcopy(data)
    tampered["cheap_invariants"]["signature"] = -13
    with pytest.raises(CertificateError, match="exact regeneration"):
        verify_substitution_transport_audit(tampered)


def test_universal_models_reject_noncanonical_encoded_words():
    free_model = ExactFreeGroupModel(("a",), "test")
    with pytest.raises(ValueError, match="freely reduced"):
        free_model.decode([1, -1])
    with pytest.raises(ValueError, match="nonzero"):
        free_model.decode([0])

    central_model = FreeByCentralModel(("a",), "test")
    with pytest.raises(ValueError, match="freely reduced"):
        central_model.decode({"free_word": [1, -1], "central_power": 0})
    with pytest.raises(ValueError, match="nonzero"):
        central_model.decode({"free_word": [0], "central_power": 0})


@pytest.mark.parametrize("value", [-1, True, 1.5])
def test_shuttle_rejects_invalid_counts(value):
    with pytest.raises(ValueError, match="factor count"):
        equal_product_block_shuttle_steps(value, 1, 1)  # type: ignore[arg-type]
