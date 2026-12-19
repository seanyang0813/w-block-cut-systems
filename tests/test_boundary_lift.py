from __future__ import annotations

import copy

import pytest

from huang_hurwitz.boundary_lift import (
    boundary_lift_audit_data,
    verify_boundary_lift_audit,
)
from huang_hurwitz.certificate import CertificateError


def test_boundary_lift_difference_is_an_explicit_noncentral_point_push_cocycle():
    data = boundary_lift_audit_data()

    assert data["total_comparison"]["both_equal_full_twist_in_raw_b6"]
    assert data["total_comparison"]["raw_total_difference_is_identity"]
    components = data["componentwise_difference"]
    assert [item["identity_in_raw_b6"] for item in components] == [
        True,
        True,
        True,
        True,
        False,
        False,
        False,
        False,
    ]
    assert all(item["identity_in_closed_genus2"] for item in components)
    assert [
        item["sphere_pi1_inner_conjugator"] for item in components[4:]
    ] == [
        [-5, -4, -3, -2, -1, -1],
        [5, 1, -2, -1],
        [4, 1, 2, -3, -2, -1],
        [-3, -2, -1, -3, -2, -1],
    ]
    assert all(
        item["noncentrality_witness_generator"] is not None
        for item in components[4:]
    )
    assert data["recognizable_witnesses"]["kappa_7_separating"][
        "loop_notation"
    ] == "(x_1*x_2*x_3)^-2"
    assert data["ordered_transported_cocycle"][-1][
        "cumulative_product_is_identity"
    ]


def test_boundary_lift_audit_rejects_tampering():
    data = boundary_lift_audit_data()
    verify_boundary_lift_audit(data)
    tampered = copy.deepcopy(data)
    tampered["classification"]["standard_central_element"] = True
    with pytest.raises(CertificateError, match="exact regeneration"):
        verify_boundary_lift_audit(tampered)
