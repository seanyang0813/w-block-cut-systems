"""Finite checks for the fresh Matsumoto audit; infinite proofs are in the report.

No infinite-group classification or four-dimensional geometry is proved by
sampling. The stabilization certificates are exact equalities already in B_6.
"""

from __future__ import annotations

from math import comb, gcd
from typing import Any

from .certificate import CertificateBuilder
from .factorization import Factorization
from .genus2 import GenusTwoHyperellipticModel, IDENTITY_4
from .matsumoto_infinite import (
    _matrix_vector, _plucker, _rational_rank, _splitting_profile_mod_two,
)
from .matsumoto_gluing import LATTICE_BASIS
from .neighbors import MATSUMOTO_BRAID_MODEL as MODEL, matsumoto_factorization


def _integer(value: int, name: str, minimum: int | None = None) -> None:
    if type(value) is not int:
        raise TypeError(f"{name} must be an integer")
    if minimum is not None and value < minimum:
        raise ValueError(f"{name} must be at least {minimum}")


def binomial_difference(order: int) -> tuple[int, ...]:
    """Coefficients of (1-t)^order; this is finite exact arithmetic."""
    _integer(order, "order", 0)
    return tuple((-1)**j * comb(order, j) for j in range(order + 1))


def profile_polynomial(depth: int, slope: int = 0) -> tuple[int, ...]:
    """Coefficients of (1-t)^depth (1-slope*t), including slope=0."""
    _integer(depth, "depth", 0)
    _integer(slope, "slope", 0)
    if slope == 1:
        raise ValueError("slope=1 duplicates the next augmentation depth")
    p = binomial_difference(depth)
    result = tuple((p[j] if j < len(p) else 0) - slope*(p[j-1] if j else 0)
                   for j in range(len(p)+1))
    return result[:-1] if result[-1] == 0 else result


def iterated_conjugator(depth: int, slope: int = 0):
    """u_(0,a)=d B2 d^-a B2^-1; u_(r+1,a)=[u_(r,a),B2]."""
    _integer(depth, "depth", 0)
    profile_polynomial(depth, slope)  # validates the nonredundant parameters
    b = matsumoto_factorization().factors[2]
    d = MODEL.word(4, 3).power(6)
    u = d.multiply(b).multiply(d.power(-slope)).multiply(b.inverse())
    for _ in range(depth):
        u = u.multiply(b).multiply(u.inverse()).multiply(b.inverse())
    return u


def absorption_steps(exponent: int) -> tuple[tuple[str, int], ...]:
    """F^(d^n) P -> F P for P=F^q, q=(12345)^2; 42+16|n| moves.

    Rotate P left three times so its fourth factor d is first. Strip one
    d from the conjugator by two inverse block exchanges (reverse for n<0),
    then undo the rotations. n=0 returns an empty replay.
    """
    _integer(exponent, "exponent")
    if exponent == 0:
        return ()
    rotate = tuple(("inverse", i) for _ in range(3) for i in range(8, 15))
    direction = "inverse" if exponent > 0 else "forward"
    strip = tuple((direction, i) for i in (*range(7, -1, -1), *range(8)))
    restore = tuple(("forward", i) for _, i in reversed(rotate))
    return rotate + strip * abs(exponent) + restore


def absorption_certificate(exponent: int) -> dict[str, Any]:
    _integer(exponent, "exponent")
    f = matsumoto_factorization()
    d = MODEL.word(4, 3).power(6)
    q = MODEL.word(1, 2, 3, 4, 5).power(2)
    p = f.global_conjugate(q, MODEL)
    if not MODEL.equal(p.factors[3], d):
        raise AssertionError("q c q^-1 is not d")
    if not MODEL.equal(f.product(MODEL), MODEL.central_full_twist()):
        raise AssertionError("source product is not the full twist")
    initial = Factorization(f.global_conjugate(d.power(exponent), MODEL).factors + p.factors)
    builder = CertificateBuilder(
        initial, MODEL,
        title=f"Matsumoto absorption F^(d^{exponent}) P -> F P",
        metadata={
            "n": exponent, "q": MODEL.encode(q),
            "scope": "pure Hurwitz in raw B_6; total product Delta^4, not identity",
            "algorithm": "cyclic rotation, two local exchanges per power, undo rotation",
        },
    )
    for direction, position in absorption_steps(exponent):
        if direction == "inverse":
            builder.inverse_hurwitz(position)
        else:
            builder.forward_hurwitz(position)
    if not builder.current.equal(Factorization(f.factors + p.factors), MODEL):
        raise AssertionError("absorption did not reach F P")
    return builder.as_dict()


def followup_audit() -> dict[str, Any]:
    f = matsumoto_factorization()
    closed = GenusTwoHyperellipticModel()
    b = closed.homology_matrix(f.factors[2])
    q = MODEL.word(1, 2, 3, 4, 5).power(2)
    q_matrix = closed.homology_matrix(q)
    combined = LATTICE_BASIS + tuple(_matrix_vector(q_matrix, v) for v in LATTICE_BASIS)
    rank = _rational_rank(combined)
    if rank != 4:
        raise AssertionError("C=F F^q has an unexpected homological fixed space")
    plane = ((-1, 0, 1, 0), (0, 0, 0, 1))
    planes = []
    for j in range(4):
        planes.append({
            "j": j, "basis": [list(v) for v in plane],
            "plucker": list(_plucker(plane)),
            "profile": list(_splitting_profile_mod_two(plane)),
        })
        plane = tuple(_matrix_vector(b, v) for v in plane)
    rows = []
    for depth in range(5):
        u = iterated_conjugator(depth)
        if closed.homology_matrix(u) != IDENTITY_4:
            raise AssertionError("iterated conjugator is not Torelli")
        coefficients = binomial_difference(depth + 1)
        rows.append({
            "r": depth, "u_word": MODEL.encode(u),
            "homology_identity": True,
            "external_Mess_formula": "mu(u_r)=(1-B2)^r e_(s_d)",
            "one_more_difference_coefficients": list(coefficients),
            "coefficient_content": gcd(*coefficients),
            "zero_at_t_1_order": depth + 1,
        })
    profiles = []
    for depth in range(3):
        for slope in (0, 2, 3):
            u = iterated_conjugator(depth, slope)
            if closed.homology_matrix(u) != IDENTITY_4:
                raise AssertionError("polynomial-profile conjugator is not Torelli")
            profiles.append({
                "r": depth, "a": slope,
                "polynomial_coefficients": list(profile_polynomial(depth, slope)),
                "homology_identity": True,
                "scope": "formula supplied by external Mess equivariance; finite arithmetic check",
            })
    return {
        "schema": "huang-hurwitz/matsumoto-followup/v1",
        "scope": "finite exact algebra only; all-integer and geometric proofs in report",
        "separate_paper_unchanged": True,
        "common_support_C": {
            "q_homology": [list(row) for row in q_matrix],
            "L_and_qL": [list(v) for v in combined],
            "rank_L_plus_qL": rank,
            "monodromy_fixed_dimension_C": 4-rank,
            "monodromy_fixed_dimension_V_r_n": 2,
        },
        "splitting_orbit_rows": planes,
        "iterated_commutator_rows": rows,
        "polynomial_profile_rows": profiles,
        "claim_levels": {
            "binomial_and_homology_checks": "exact_external",
            "two_parameter_classification": "exact_external",
            "polynomial_profile_obstruction": "exact_external",
            "three_parameter_family": "exact_external",
            "unsectioned_fibration_correspondence": "assumption",
            "arbitrary_ambient_neck_inequivalence": "conjecture",
            "novelty": "conjecture",
        },
        "not_checked": [
            "Mess theorem or imported H calculation",
            "infinite permutation-module filtration by enumeration",
            "four-manifold diffeomorphism or ambient neck inequivalence",
        ],
    }
