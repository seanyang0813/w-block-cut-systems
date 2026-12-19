from copy import deepcopy
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from fractions import Fraction

import pytest

from huang_hurwitz.certificate import replay_certificate
from huang_hurwitz.matsumoto_followup import (
    MODEL, absorption_certificate, absorption_steps, binomial_difference,
    followup_audit, profile_polynomial,
)

spec = spec_from_file_location("fresh_absorption_replayer", Path(__file__).resolve().parents[1] / "scripts/replay_matsumoto_absorption.py")
independent = module_from_spec(spec)
spec.loader.exec_module(independent)


@pytest.mark.parametrize("n", [-2, -1, 0, 1, 2])
def test_absorption_has_exact_endpoints_and_independent_replay(n):
    data = absorption_certificate(n)
    expected = 0 if n == 0 else 42 + 16*abs(n)
    assert replay_certificate(data, MODEL).steps_checked == expected
    assert independent.replay(data) == expected
    assert data["identity_claim"] is False


@pytest.mark.parametrize("field,value", [
    ("index", -1), ("index", True), ("index", 15),
    ("kind", "global_conjugation"), ("verified", False),
    ("invariant", "conjugate_product"), ("product_after", []),
])
def test_independent_replayer_rejects_malformed_steps(field, value):
    data = absorption_certificate(1)
    data["steps"][0][field] = value
    with pytest.raises(ValueError):
        independent.replay(data)


def test_replayer_rejects_false_endpoints_even_after_self_consistent_empty_log():
    data = absorption_certificate(1)
    data["steps"] = []
    data["final"] = deepcopy(data["initial"])
    with pytest.raises(ValueError, match="final endpoint"):
        independent.replay(data)


def test_filtration_witnesses_have_exact_order_and_primitive_content():
    # Taylor order at t=1: derivatives below order vanish, next is nonzero.
    for order in range(1, 9):
        coefficients = binomial_difference(order)
        for k in range(order):
            assert sum(a * j**k for j, a in enumerate(coefficients)) == 0
        assert sum(a * j**order for j, a in enumerate(coefficients)) != 0
        assert abs(coefficients[0]) == abs(coefficients[-1]) == 1
    data = followup_audit()
    assert len({tuple(row["plucker"]) for row in data["splitting_orbit_rows"]}) == 4
    assert all(row["profile"] == [1, 1] for row in data["splitting_orbit_rows"])
    assert all(row["homology_identity"] and row["coefficient_content"] == 1 for row in data["iterated_commutator_rows"])
    assert data["common_support_C"]["rank_L_plus_qL"] == 4
    assert data["common_support_C"]["monodromy_fixed_dimension_C"] == 0
    assert "four-manifold" in " ".join(data["not_checked"])


@pytest.mark.parametrize("value", [True, 1.5, "2"])
def test_algorithm_rejects_noninteger_parameters(value):
    with pytest.raises(TypeError):
        absorption_steps(value)
    with pytest.raises(TypeError):
        binomial_difference(value)


def test_polynomial_profiles_retain_more_than_depth_and_integer_content():
    # The extra rational root varies while order at 1 and primitive content agree.
    for r in range(4):
        p2, p3 = profile_polynomial(r, 2), profile_polynomial(r, 3)
        assert p2[0] == p3[0] == 1
        assert len(p2) == len(p3)
        for a, p, q in ((2, p2, p3), (3, p3, p2)):
            x = Fraction(1, a)
            assert sum(c*x**j for j, c in enumerate(p)) == 0
            assert sum(c*x**j for j, c in enumerate(q)) != 0
            for k in range(r):
                assert sum(c*j**k for j, c in enumerate(p)) == 0
            assert sum(c*j**r for j, c in enumerate(p)) != 0
    with pytest.raises(ValueError, match="duplicates"):
        profile_polynomial(0, 1)
