"""Embedded fiber-sum cut systems for the Baykur--Korkmaz W family.

The algebraic equivalence of the words ``D_(m,r)`` is proved elsewhere.  This
module records the additional, purely topological observation needed to turn
their different summand profiles into inequivalent *embedded decomposition
systems* inside one fixed total space.

If ``Y`` is an iterated fiber-sum neck system and ``P_v`` is a component of
its complement with ``d_v`` boundary components, capping those boundaries by
``Sigma_2 x D^2`` gives the corresponding closed summand ``X_v``.  Therefore

    e(X_v) = e(P_v) + d_v e(Sigma_2) = e(P_v) - 2 d_v.

A diffeomorphism carrying one neck system to another preserves ``e(P_v)`` and
``d_v``.  Hence the multiset of capped Euler characteristics is an invariant
even when the diffeomorphism is not required to preserve the fibration or its
section.  For ``D_(m,r)`` that multiset recovers ``r``.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
from typing import Any, Mapping

from .certificate import CertificateError, certificate_json
from .w_block_geometry import (
    W_BLOCK_TYPES,
    admissible_proper_type_splits,
    d_fiber_sum_profile,
    satisfies_genus2_type_constraints,
)


SCHEMA = "huang-hurwitz/geometric-decomposition-audit/v1"
INDEPENDENT_SCHEMA = "huang-hurwitz/geometric-decomposition-independent-check/v1"
KAPPA_ONE_SCHEMA = "huang-hurwitz/genus2-kappa-one-decomposition-audit/v1"
INDIVIDUAL_NECK_SCHEMA = "huang-hurwitz/individual-neck-orbit-audit/v3"
NEXT_THEOREM_SMALL_CASE_SCHEMA = (
    "huang-hurwitz/next-theorem-small-case-audit/v1"
)
FIBER_GENUS = 2
FIBER_EULER = 2 - 2 * FIBER_GENUS


@dataclass(frozen=True, slots=True)
class WSummandData:
    label: str
    nonseparating: int
    separating: int
    critical_points: int
    euler_characteristic: int
    signature: int
    c1_squared: int
    fundamental_group: str
    total_space_status: str
    total_space: str
    section_square: int
    indecomposable: bool
    indecomposability_basis: str


def genus2_euler(nonseparating: int, separating: int) -> int:
    """Euler characteristic of a genus-two Lefschetz fibration over S^2."""

    return nonseparating + separating - 4


def genus2_signature(nonseparating: int, separating: int) -> int:
    """Hyperelliptic genus-two signature ``-(3n+s)/5``."""

    numerator = 3 * nonseparating + separating
    if numerator % 5:
        raise ValueError("3n+s must be divisible by 5 for the signature formula")
    return -(numerator // 5)


def _summand(
    label: str,
    fundamental_group: str,
    total_space_status: str,
    total_space: str,
    indecomposability_basis: str,
) -> WSummandData:
    index = int(label[1:])
    nonseparating, separating = W_BLOCK_TYPES[index]
    euler = genus2_euler(nonseparating, separating)
    signature = genus2_signature(nonseparating, separating)
    return WSummandData(
        label=label,
        nonseparating=nonseparating,
        separating=separating,
        critical_points=nonseparating + separating,
        euler_characteristic=euler,
        signature=signature,
        c1_squared=2 * euler + 3 * signature,
        fundamental_group=fundamental_group,
        total_space_status=total_space_status,
        total_space=total_space,
        section_square=-1,
        indecomposable=True,
        indecomposability_basis=indecomposability_basis,
    )


W_SUMMANDS: Mapping[int, WSummandData] = {
    1: _summand(
        "W1",
        "Z^2",
        "diffeomorphic",
        "(S^2 x T^2) # 3 CPbar^2",
        "Baykur--Korkmaz Proposition 9",
    ),
    2: _summand(
        "W2",
        "Z^2",
        "diffeomorphic",
        "(S^2 x T^2) # 4 CPbar^2",
        "Baykur--Korkmaz Proposition 9",
    ),
    3: _summand(
        "W3",
        "Z/2",
        "homeomorphic",
        "Enriques surface # 2 CPbar^2",
        (
            "no proper type split satisfies all three necessary conditions in "
            "Baykur--Korkmaz Lemma 5"
        ),
    ),
    4: _summand(
        "W4",
        "1",
        "diffeomorphic",
        "CP^2 # 12 CPbar^2",
        "Baykur--Korkmaz Proposition 9",
    ),
}


def _validate_m_r(m: int, r: int) -> None:
    if not isinstance(m, int) or isinstance(m, bool) or m < 1:
        raise ValueError("m must be a positive integer")
    if not isinstance(r, int) or isinstance(r, bool) or not 0 <= r <= m:
        raise ValueError("r must be an integer with 0 <= r <= m")


def d_linear_cut_system(m: int, r: int) -> dict[str, Any]:
    """Return the native path-shaped prime cut system for ``D_(m,r)``."""

    _validate_m_r(m, r)
    profile = d_fiber_sum_profile(m, r)
    labels = profile.block_word
    vertex_count = len(labels)
    if vertex_count != 2 * m:
        raise AssertionError("D_(m,r) must have exactly 2m W summands")

    vertices = []
    for index, block_index in enumerate(labels):
        degree = 1 if index in (0, vertex_count - 1) else 2
        summand = W_SUMMANDS[block_index]
        piece_euler = summand.euler_characteristic - degree * FIBER_EULER
        recovered = piece_euler + degree * FIBER_EULER
        if recovered != summand.euler_characteristic:
            raise AssertionError("cut-and-cap Euler reconstruction failed")
        vertices.append(
            {
                "index": index,
                "block": summand.label,
                "degree_in_cut_tree": degree,
                "boundary_components": degree,
                "complement_piece_euler": piece_euler,
                "recovered_capped_euler": recovered,
                "capped_type": [summand.nonseparating, summand.separating],
                "capped_signature": summand.signature,
                "capped_fundamental_group": summand.fundamental_group,
                "section_piece": f"sphere with {degree} open disk(s) removed",
                "section_square_contribution": -1,
            }
        )

    edges = [
        {
            "index": index,
            "vertices": [index, index + 1],
            "neck": "Sigma_2 x S^1",
            "native_gluing_mapping_class": "identity in Mod(Sigma_2)",
            "native_section_gluing": "identity in the one-pointed marking",
        }
        for index in range(vertex_count - 1)
    ]
    capped_eulers = sorted(
        summand.euler_characteristic for summand in (W_SUMMANDS[i] for i in labels)
    )
    type_multiset = sorted([list(W_BLOCK_TYPES[i]) for i in labels])
    expected_eulers = sorted(
        [3] * (m - r) + [4] * r + [14] * r + [15] * (m - r)
    )
    if capped_eulers != expected_eulers:
        raise AssertionError("D_(m,r) capped Euler multiset formula failed")
    return {
        "m": m,
        "r": r,
        "factorization": (
            f"W1^{m-r} W2^{r} W3^{r} W4^{m-r}"
        ),
        "block_word": [f"W{i}" for i in labels],
        "cut_tree": {
            "kind": "path",
            "vertices": vertex_count,
            "edges": vertex_count - 1,
        },
        "vertices": vertices,
        "edges": edges,
        "closed_summand_euler_multiset": capped_eulers,
        "closed_summand_type_multiset": type_multiset,
        "r_recovered_as_multiplicity_of_euler_4": capped_eulers.count(4),
        "total": {
            "nonseparating": profile.nonseparating,
            "separating": profile.separating,
            "critical_points": profile.nonseparating + profile.separating,
            "euler_characteristic": profile.nonseparating + profile.separating - 4,
            "signature": genus2_signature(
                profile.nonseparating, profile.separating
            ),
            "c1_squared": (
                2 * (profile.nonseparating + profile.separating - 4)
                + 3
                * genus2_signature(profile.nonseparating, profile.separating)
            ),
            "fundamental_group": "1",
            "boundary_power": profile.boundary_power,
            "section_square": profile.section_square,
            "summands": vertex_count,
            "necks": vertex_count - 1,
        },
    }


def embedded_cut_invariant(m: int, r: int) -> tuple[int, ...]:
    """Invariant of the ambient-diffeomorphism orbit of the full cut system."""

    return tuple(d_linear_cut_system(m, r)["closed_summand_euler_multiset"])


def d_cut_systems_pairwise_inequivalent(m: int) -> bool:
    """Whether the ``m+1`` systems have distinct capped-Euler multisets."""

    _validate_m_r(m, 0)
    invariants = [embedded_cut_invariant(m, r) for r in range(m + 1)]
    return len(set(invariants)) == m + 1


def _validate_edge(m: int, edge: int) -> None:
    _validate_m_r(m, 0)
    if (
        not isinstance(edge, int)
        or isinstance(edge, bool)
        or not 1 <= edge < 2 * m
    ):
        raise ValueError("edge must be an integer with 1 <= edge < 2m")


def individual_neck_side_types(
    m: int, r: int, edge: int
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return the unordered capped-side ``(n,s)`` types of one native neck.

    ``edge`` is the number of W blocks on the left of the path edge.  The
    unordered pair is intrinsic because an ambient diffeomorphism may exchange
    the two sides of a separating neck.
    """

    _validate_m_r(m, r)
    _validate_edge(m, edge)
    labels = d_fiber_sum_profile(m, r).block_word
    left_n = sum(W_SUMMANDS[index].nonseparating for index in labels[:edge])
    left_s = sum(W_SUMMANDS[index].separating for index in labels[:edge])
    sides = (
        (left_n, left_s),
        (22 * m - left_n, 4 * m - left_s),
    )
    return tuple(sorted(sides))


def individual_neck_side_w_invariants(
    m: int, r: int, edge: int
) -> tuple[tuple[int, int, int], tuple[int, int, int]]:
    """Return the unordered sidewise ``(k,n,s)`` W-invariant triples.

    The cut-and-cap Euler/signature invariant recovers only ``(n,s)``.  The
    arbitrary-W classification additionally requires ``k``, the number of
    W-blocks and boundary-twist exponent on that side.  Keeping this helper
    separate prevents the topological necessity invariant from being confused
    with the stronger algebraic data used for sufficiency.
    """

    _validate_m_r(m, r)
    _validate_edge(m, edge)
    labels = d_fiber_sum_profile(m, r).block_word
    left_n = sum(W_SUMMANDS[index].nonseparating for index in labels[:edge])
    left_s = sum(W_SUMMANDS[index].separating for index in labels[:edge])
    right_n = 22 * m - left_n
    right_s = 4 * m - left_s
    return tuple(
        sorted(
            (
                (edge, left_n, left_s),
                (2 * m - edge, right_n, right_s),
            )
        )
    )


def individual_neck_invariant(
    m: int, r: int, edge: int
) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return the unordered capped-side ``(Euler, signature)`` pair."""

    return tuple(
        sorted(
            (
                genus2_euler(nonseparating, separating),
                genus2_signature(nonseparating, separating),
            )
            for nonseparating, separating in individual_neck_side_types(
                m, r, edge
            )
        )
    )


def individual_neck_orbit_audit_data(max_m: int = 6) -> dict[str, Any]:
    """Enumerate and classify individual native D-family neck orbits.

    Necessity uses the Euler characteristics and signatures of the two
    cut-and-capped sides.  Sufficiency uses the arbitrary-W theorem separately
    on the two sides, so no Hurwitz move crosses the selected neck.
    """

    if not isinstance(max_m, int) or isinstance(max_m, bool) or max_m < 1:
        raise ValueError("max_m must be a positive integer")
    cases = []
    for m in range(1, max_m + 1):
        groups: dict[
            tuple[tuple[int, int], tuple[int, int]], list[dict[str, int]]
        ] = {}
        occurrence_records = []
        within_system_distinct = True
        for r in range(m + 1):
            system_keys = []
            for edge in range(1, 2 * m):
                side_types = individual_neck_side_types(m, r, edge)
                side_w_invariants = individual_neck_side_w_invariants(
                    m, r, edge
                )
                side_euler_signature = individual_neck_invariant(m, r, edge)
                system_keys.append(side_types)
                groups.setdefault(side_types, []).append({"r": r, "edge": edge})
                occurrence_records.append(
                    {
                        "r": r,
                        "edge": edge,
                        "side_types": [list(item) for item in side_types],
                        "side_w_invariants": [
                            list(item) for item in side_w_invariants
                        ],
                        "side_euler_signature": [
                            list(item) for item in side_euler_signature
                        ],
                    }
                )
            within_system_distinct &= len(system_keys) == len(set(system_keys))

        collisions = []
        for side_types, occurrences in sorted(groups.items()):
            if len(occurrences) <= 1:
                continue
            first_w_invariants = individual_neck_side_w_invariants(
                m, occurrences[0]["r"], occurrences[0]["edge"]
            )
            if any(
                individual_neck_side_w_invariants(
                    m, occurrence["r"], occurrence["edge"]
                )
                != first_w_invariants
                for occurrence in occurrences[1:]
            ):
                raise AssertionError(
                    "matching side (n,s) types do not have matching boundary powers"
                )
            collisions.append(
                {
                    "side_types": [list(item) for item in side_types],
                    "side_w_invariants": [
                        list(item) for item in first_w_invariants
                    ],
                    "boundary_power_check": True,
                    "side_euler_signature": [
                        list(item)
                        for item in individual_neck_invariant(
                            m, occurrences[0]["r"], occurrences[0]["edge"]
                        )
                    ],
                    "occurrences": occurrences,
                }
            )

        expected_collision_occurrences = []
        for size in range(1, m):
            expected_collision_occurrences.append(
                [
                    {"r": r, "edge": size}
                    for r in range(0, m - size + 1)
                ]
            )
            expected_collision_occurrences.append(
                [
                    {"r": r, "edge": 2 * m - size}
                    for r in range(0, m - size + 1)
                ]
            )
        observed_collision_occurrences = [
            collision["occurrences"] for collision in collisions
        ]
        if sorted(observed_collision_occurrences, key=str) != sorted(
            expected_collision_occurrences, key=str
        ):
            raise AssertionError("unexpected individual-neck collision pattern")

        occurrence_count = (m + 1) * (2 * m - 1)
        orbit_count = len(groups)
        expected_orbits = (m + 1) ** 2 - 2
        if orbit_count != expected_orbits:
            raise AssertionError("individual-neck orbit formula failed")
        cases.append(
            {
                "m": m,
                "neck_occurrences": occurrence_count,
                "ambient_diffeomorphism_orbits": orbit_count,
                "expected_orbits": expected_orbits,
                "within_each_system_pairwise_inequivalent": within_system_distinct,
                "occurrences": occurrence_records,
                "collision_orbits": collisions,
            }
        )

    return json.loads(
        json.dumps(
            {
                "schema": INDIVIDUAL_NECK_SCHEMA,
                "claim_levels": {
                    "cut_and_cap_euler_signature_invariant": "exact_external",
                    "boundary_exponent_collision_check": "exact_external",
                    "sidewise_W_equivalence": "exact_external",
                    "orbit_formula": "exact_external",
                    "finite_enumeration": "bounded_search",
                    "geometric_correspondence": "assumption",
                    "novelty": "conjecture",
                },
                "theorem": (
                    "Among the (m+1)(2m-1) individual neck occurrences in the "
                    "D_(m,r) systems, there are exactly (m+1)^2-2 orbits under "
                    "Diff(X_m). Every one system has 2m-1 distinct neck orbits."
                ),
                "complete_collision_description": (
                    "For each 1<=j<m, the occurrences (r,j) with 0<=r<=m-j "
                    "share the literal prefix W1^j, and the occurrences "
                    "(r,2m-j) with 0<=r<=m-j share the literal suffix W4^j. "
                    "These and equality of an occurrence are the only orbit "
                    "collisions."
                ),
                "necessity": (
                    "cutting one neck and formally capping the two sides records "
                    "their unordered Euler/signature pair; this recovers the "
                    "unordered (n,s) side types and is preserved by ambient "
                    "diffeomorphisms"
                ),
                "matching_type_warning": {
                    "same_n_s_does_not_force_same_k": True,
                    "counterexample": {
                        "left": {"word": "W3^3", "k": 3, "n": 48, "s": 6},
                        "right": {
                            "word": "W2^2 W4^2",
                            "k": 4,
                            "n": 48,
                            "s": 6,
                        },
                        "consequence": (
                            "the two sides have different products t_delta^3 and "
                            "t_delta^4, so the arbitrary-W theorem cannot be applied "
                            "from (n,s) alone"
                        ),
                    },
                },
                "sufficiency": (
                    "at every invariant collision the two sides have equal "
                    "W invariants (k,n,s); apply the arbitrary-W pure-Hurwitz "
                    "classification independently on both sides, with no move "
                    "crossing the selected neck"
                ),
                "relative_sidewise_hurwitz_lemma": {
                    "algebra": (
                        "if A~A' and B~B' by pure Hurwitz moves and the paired "
                        "side products are equal powers of t_delta, replay the A "
                        "moves in the left interval and the B moves in the right "
                        "interval; no move crosses the A|B cut"
                    ),
                    "geometry": (
                        "realize the two move sequences by base half-twists "
                        "supported in disjoint critical-value disks separated by "
                        "the chosen circle; the resulting section-preserving "
                        "fibration isomorphism is fixed near that circle"
                    ),
                    "global_conjugation_used": False,
                    "moves_crossing_cut": False,
                },
                "count": (
                    "(m+1)(2m-1) - 2*sum_(j=1)^(m-1)(m-j) "
                    "= (m+1)^2-2"
                ),
                "finite_audit": cases,
            },
            sort_keys=True,
        )
    )


def verify_individual_neck_orbit_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != INDIVIDUAL_NECK_SCHEMA:
        raise CertificateError("unsupported individual-neck orbit audit schema")
    if data != individual_neck_orbit_audit_data():
        raise CertificateError("individual-neck orbit audit does not match regeneration")


def small_m_exhaustive_audit(min_m: int = 2, max_m: int = 4) -> dict[str, Any]:
    """Exhaust all proposed cut systems and all pairs for a finite m range."""

    if (
        not isinstance(min_m, int)
        or isinstance(min_m, bool)
        or not isinstance(max_m, int)
        or isinstance(max_m, bool)
        or min_m < 1
        or max_m < min_m
    ):
        raise ValueError("require integers 1 <= min_m <= max_m")
    cases = []
    total_profiles = 0
    total_pairs = 0
    for m in range(min_m, max_m + 1):
        profiles = [d_linear_cut_system(m, r) for r in range(m + 1)]
        pair_checks = []
        for left in range(m + 1):
            for right in range(left + 1, m + 1):
                total_pairs += 1
                pair_checks.append(
                    {
                        "left_r": left,
                        "right_r": right,
                        "left_invariant": profiles[left][
                            "closed_summand_euler_multiset"
                        ],
                        "right_invariant": profiles[right][
                            "closed_summand_euler_multiset"
                        ],
                        "distinguished": (
                            profiles[left]["closed_summand_euler_multiset"]
                            != profiles[right]["closed_summand_euler_multiset"]
                        ),
                    }
                )
        total_profiles += len(profiles)
        cases.append(
            {
                "m": m,
                "profiles": [
                    {
                        "r": profile["r"],
                        "block_word": profile["block_word"],
                        "closed_summand_euler_multiset": profile[
                            "closed_summand_euler_multiset"
                        ],
                        "r_recovered": profile[
                            "r_recovered_as_multiplicity_of_euler_4"
                        ],
                    }
                    for profile in profiles
                ],
                "pair_checks": pair_checks,
                "all_pairs_distinguished": all(
                    check["distinguished"] for check in pair_checks
                ),
            }
        )
    return {
        "scope": {"min_m": min_m, "max_m": max_m},
        "profiles_checked": total_profiles,
        "unordered_pairs_checked": total_pairs,
        "cases": cases,
        "all_pairs_distinguished": all(
            case["all_pairs_distinguished"] for case in cases
        ),
        "role": "bounded falsification of the formulas; not the general proof",
    }


def geometric_decomposition_audit_data() -> dict[str, Any]:
    """Return the deterministic theorem and small-case audit."""

    summands = [asdict(W_SUMMANDS[index]) for index in sorted(W_SUMMANDS)]
    data = {
        "schema": SCHEMA,
        "claim_levels": {
            "W_word_equivalence": "exact_external",
            "source_summand_identifications": "assumption",
            "summand_arithmetic": "exact_external",
            "cut_and_cap_euler_invariant": "exact_external",
            "ambient_pair_inequivalence": "exact_external",
            "small_m_enumeration": "bounded_search",
            "section_preserving_interpretation": "assumption",
            "novelty": "conjecture",
        },
        "equivalence_levels": {
            "A_profile": "same multiset of (n,s) summand types",
            "B_summands": (
                "after a permutation, corresponding capped summand Lefschetz "
                "fibrations are isomorphic"
            ),
            "C_gluing": (
                "Level B plus matching fibered gluing classes modulo summand "
                "automorphisms"
            ),
            "D_sectioned_embedded": (
                "a section-preserving fibration automorphism carries the full "
                "fiber-sum neck system to the other"
            ),
            "E_ambient_smooth_pair": (
                "an arbitrary diffeomorphism of the total 4-manifold carries "
                "the full neck system to the other, with no fibration or "
                "section condition"
            ),
            "hierarchy": (
                "D-equivalence implies E-equivalence; therefore proving "
                "non-equivalence even at E is stronger than the requested "
                "D-level conclusion"
            ),
        },
        "source_lock": {
            "Baykur_Korkmaz": "https://arxiv.org/abs/1510.00089v2",
            "input_words": "source-locked by search/w_block_classification_audit.json",
            "factorization_correspondence": (
                "Baykur--Hayano, arXiv:1504.03051v2, Theorems 1.1 and 3.1"
            ),
            "fiber_sum_definition_and_indecomposability": (
                "Baykur--Korkmaz Section 2 and Proposition 9"
            ),
        },
        "summands": summands,
        "theorem": {
            "statement": (
                "For every m>=1, one fixed sectioned genus-2 Lefschetz "
                "fibration (X_m,f_m,S_m) contains m+1 iterated fiber-sum neck "
                "systems into 2m indecomposable summands, and no diffeomorphism "
                "of X_m carries the full r-system to the r'-system for r!=r'."
            ),
            "section_square": "S_m^2=-2m",
            "fibration_type": ["22m", "4m"],
            "total_euler": "26m-4",
            "total_signature": "-14m",
            "total_c1_squared": "10m-8",
            "total_fundamental_group": "1",
            "symplectic_kodaira_dimension": "2",
            "decomposition_count_lower_bound": "d_emb(X_m,f_m,S_m)>=m+1",
            "unboundedness": "sup d_emb(X,f,S)=infinity",
        },
        "stretch_goal": {
            "all_prime_decompositions_classified": False,
            "proved_statement": (
                "the displayed D_(m,r) systems give at least m+1 ambient-"
                "diffeomorphism orbits"
            ),
            "missing_for_equality": (
                "a theorem forcing every prime fiber-sum cut system in X_m "
                "to arise from the displayed W-block systems"
            ),
            "forbidden_upgrade": "do not claim #Dec(X_m)=m+1",
        },
        "distinguishing_invariant": {
            "name": "cut-and-cap Euler multiset",
            "definition": (
                "for each complement piece P_v with d_v boundary components, "
                "record e(P_v)+d_v e(Sigma_2)=e(P_v)-2d_v"
            ),
            "diffeomorphism_invariance_proof": (
                "a diffeomorphism of pairs permutes complement components and "
                "preserves both their Euler characteristics and boundary counts"
            ),
            "D_m_r_formula": (
                "{3^(m-r),4^r,14^r,15^(m-r)} as a multiset"
            ),
            "recovery_of_r": "r is the multiplicity of 4 (equivalently 14)",
            "consequence": (
                "the cut systems are inequivalent under arbitrary ambient "
                "diffeomorphisms, hence under section-preserving fibration "
                "automorphisms, and are not ambiently isotopic"
            ),
        },
        "native_gluing": {
            "mapping_class": "identity in Mod(Sigma_2) on every path edge",
            "section_marking": "identity in the one-pointed marking",
            "double_coset_computation_needed": False,
            "reason": (
                "the complement/cap invariant distinguishes the systems before "
                "any gluing-map or automorphism-group calculation is required"
            ),
        },
        "automorphism_orbit": {
            "full_automorphism_group_computed": False,
            "orbit_result": (
                "the m+1 systems lie in distinct orbits even under Diff(X_m), "
                "which contains the sectioned-fibration automorphism group"
            ),
            "orbit_checker": "compare the exact cut-and-cap Euler multisets",
        },
        "small_m_exhaustive": small_m_exhaustive_audit(2, 4),
        "limits": [
            (
                "The individual-neck refinement classifies only the necks "
                "occurring in the displayed D_(m,r) systems, not arbitrary "
                "fiber-sum hypersurfaces in X_m."
            ),
            "It does not compute gluing double cosets or the full automorphism group.",
            "It does not prove that the displayed systems exhaust all prime decompositions of X_m.",
            "It does not assert infinitely many decompositions of one single X; the lower bound grows along X_m.",
            "The novelty of the exact family remains unconfirmed by authors or specialists.",
        ],
    }
    return json.loads(json.dumps(data, sort_keys=True))


def verify_geometric_decomposition_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError("unsupported geometric decomposition audit schema")
    if data != geometric_decomposition_audit_data():
        raise CertificateError("geometric decomposition audit does not match regeneration")


def independent_check_geometric_decomposition(
    audit: Mapping[str, Any],
) -> dict[str, Any]:
    """Independently check the finite tables without calling their generator."""

    if audit.get("schema") != SCHEMA:
        raise CertificateError("unsupported geometric decomposition audit schema")
    small = audit.get("small_m_exhaustive")
    if not isinstance(small, Mapping):
        raise CertificateError("small-m audit must be an object")
    cases = small.get("cases")
    if not isinstance(cases, list):
        raise CertificateError("small-m cases must be a list")

    profiles_checked = 0
    pairs_checked = 0
    for case in cases:
        if not isinstance(case, Mapping):
            raise CertificateError("small-m case must be an object")
        m = case.get("m")
        if not isinstance(m, int) or isinstance(m, bool) or m < 1:
            raise CertificateError("small-m case has invalid m")
        profiles = case.get("profiles")
        if not isinstance(profiles, list) or len(profiles) != m + 1:
            raise CertificateError(f"m={m} has invalid profile list")
        invariants: dict[int, list[int]] = {}
        for profile in profiles:
            if not isinstance(profile, Mapping):
                raise CertificateError("profile must be an object")
            r = profile.get("r")
            if not isinstance(r, int) or isinstance(r, bool) or not 0 <= r <= m:
                raise CertificateError(f"m={m} has invalid r")
            expected = sorted(
                [3] * (m - r) + [4] * r + [14] * r + [15] * (m - r)
            )
            if profile.get("closed_summand_euler_multiset") != expected:
                raise CertificateError(f"m={m}, r={r} has wrong Euler multiset")
            if profile.get("r_recovered") != expected.count(4):
                raise CertificateError(f"m={m}, r={r} has wrong recovered r")
            invariants[r] = expected
            profiles_checked += 1
        if set(invariants) != set(range(m + 1)):
            raise CertificateError(f"m={m} does not contain every r")
        pair_checks = case.get("pair_checks")
        if not isinstance(pair_checks, list):
            raise CertificateError(f"m={m} pair checks must be a list")
        expected_pair_count = m * (m + 1) // 2
        if len(pair_checks) != expected_pair_count:
            raise CertificateError(f"m={m} has wrong pair-check count")
        observed_pairs: set[tuple[int, int]] = set()
        for pair in pair_checks:
            if not isinstance(pair, Mapping):
                raise CertificateError("pair check must be an object")
            left = pair.get("left_r")
            right = pair.get("right_r")
            if (
                not isinstance(left, int)
                or isinstance(left, bool)
                or not isinstance(right, int)
                or isinstance(right, bool)
                or not 0 <= left < right <= m
            ):
                raise CertificateError(f"m={m} has invalid pair indices")
            if pair.get("left_invariant") != invariants[left]:
                raise CertificateError(f"m={m} pair has wrong left invariant")
            if pair.get("right_invariant") != invariants[right]:
                raise CertificateError(f"m={m} pair has wrong right invariant")
            if pair.get("distinguished") is not True:
                raise CertificateError(f"m={m} pair is not distinguished")
            observed_pairs.add((left, right))
            pairs_checked += 1
        if len(observed_pairs) != expected_pair_count:
            raise CertificateError(f"m={m} pair checks are incomplete or duplicated")

    if small.get("profiles_checked") != profiles_checked:
        raise CertificateError("small-m profile total mismatch")
    if small.get("unordered_pairs_checked") != pairs_checked:
        raise CertificateError("small-m pair total mismatch")
    if small.get("all_pairs_distinguished") is not True:
        raise CertificateError("small-m global result is not true")
    return {
        "schema": INDEPENDENT_SCHEMA,
        "checker": (
            "direct integer reconstruction of every r-profile and every "
            "unordered pair; does not call d_linear_cut_system or "
            "small_m_exhaustive_audit"
        ),
        "audit_sha256": hashlib.sha256(
            certificate_json(audit).encode("ascii")
        ).hexdigest(),
        "profiles_checked": profiles_checked,
        "unordered_pairs_checked": pairs_checked,
        "every_profile_reconstructed": True,
        "every_pair_checked": True,
        "all_pairs_distinguished": True,
    }


def verify_geometric_decomposition_independent_check(
    data: Mapping[str, Any], audit: Mapping[str, Any]
) -> None:
    if data.get("schema") != INDEPENDENT_SCHEMA:
        raise CertificateError(
            "unsupported geometric decomposition independent-check schema"
        )
    if data != independent_check_geometric_decomposition(audit):
        raise CertificateError(
            "geometric decomposition independent check does not match audit"
        )


def genus2_kappa_one_decomposition_audit_data() -> dict[str, Any]:
    """Audit the type rigidity of decomposable genus-two kappa-one fibrations.

    A nontrivial relatively minimal genus-two summand satisfies ``n+7s>=20``.
    A minimal genus-two total space of symplectic Kodaira dimension one has
    ``c1^2=(n+7s-40)/5=0``.  Hence a decomposable example has exactly two
    summands and equality holds for each.  The remaining integer calculation
    is exhaustive.
    """

    equality_types = []
    for separating in range(0, 20 // 7 + 1):
        nonseparating = 20 - 7 * separating
        if satisfies_genus2_type_constraints(nonseparating, separating):
            equality_types.append((nonseparating, separating))
    equality_types = sorted(equality_types)
    if equality_types != [(6, 2), (20, 0)]:
        raise AssertionError("unexpected equality types on n+7s=20")

    profiles_by_total: dict[tuple[int, int], list[tuple[tuple[int, int], ...]]] = {}
    for left_index, left in enumerate(equality_types):
        for right in equality_types[left_index:]:
            total = (left[0] + right[0], left[1] + right[1])
            profiles_by_total.setdefault(total, []).append(tuple(sorted((left, right))))
    rows = []
    for total, profiles in sorted(profiles_by_total.items()):
        rows.append(
            {
                "total_type": list(total),
                "summand_type_multiset": [list(item) for item in profiles[0]],
                "profile_count": len(set(profiles)),
                "summand_total_spaces": [
                    (
                        "(S^2 x T^2) # 4 CPbar^2"
                        if item == (6, 2)
                        else "CP^2 # 13 CPbar^2"
                    )
                    for item in profiles[0]
                ],
            }
        )
    return {
        "schema": KAPPA_ONE_SCHEMA,
        "claim_levels": {
            "type_arithmetic": "exact_external",
            "genus2_constraints": "assumption",
            "summand_diffeomorphism_types": "assumption",
            "genus2_type_profile_rigidity": "exact_external",
            "novelty": "conjecture",
        },
        "hypotheses": [
            "relatively minimal nontrivial genus-2 Lefschetz fibration",
            "a nontrivial fiber-sum decomposition exists",
            "the fiber sum total is minimal and has symplectic Kodaira dimension 1",
        ],
        "formulas": {
            "c1_squared": "(n+7s-40)/5",
            "kappa_one_total": "n+7s=40",
            "each_nontrivial_summand": "n_i+7s_i>=20",
        },
        "proof": [
            "three nontrivial summands would force n+7s>=60, contradicting n+7s=40",
            "a decomposable example therefore has exactly two summands",
            "both summands attain equality n_i+7s_i=20",
            "the congruence n_i+2s_i=0 mod 10 and the remaining constraints leave only (6,2) and (20,0)",
            "the total type uniquely determines how many summands have each type",
            "Baykur--Korkmaz Proposition 9 fixes the smooth total space for each of these two types",
        ],
        "equality_summand_types": [list(item) for item in equality_types],
        "possible_total_profiles": rows,
        "theorem": (
            "A decomposable genus-2 kappa-one Lefschetz fibration has exactly "
            "two indecomposable summands, and its total (n,s)-type uniquely "
            "determines their diffeomorphism-type multiset."
        ),
        "research_consequence": (
            "a genus-2 kappa-one nonuniqueness result cannot be detected by "
            "different summand types or underlying summand diffeomorphism "
            "types; it must distinguish fibration structures, gluing classes, "
            "or embedded necks within one of the three fixed profiles"
        ),
        "remaining_profiles": {
            "(12,4)": "(6,2)+(6,2)",
            "(26,2)": "(6,2)+(20,0)",
            "(40,0)": "(20,0)+(20,0)",
        },
        "Baykur_problem_9_scope": (
            "This gives a negative answer only to the genus-two, "
            "summand-diffeomorphism-profile version. It does not rule out "
            "different gluing or embedded decompositions with the same summands, "
            "nor does it address higher fiber genus."
        ),
    }


def verify_genus2_kappa_one_decomposition_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != KAPPA_ONE_SCHEMA:
        raise CertificateError("unsupported genus-two kappa-one audit schema")
    if data != genus2_kappa_one_decomposition_audit_data():
        raise CertificateError(
            "genus-two kappa-one decomposition audit does not match regeneration"
        )


def next_theorem_small_case_audit_data() -> dict[str, Any]:
    """Audit the smallest cases for the two serious next-theorem directions.

    This is a targeted arithmetic and structural screen, not a bounded Hurwitz
    search.  It records exactly what genus-two geography proves for ``m=1``
    and why the naive mixed-profile kappa-one gluing family using ``W5`` is
    expected to collapse by Auroux's central-factor lemma.
    """

    m1_splits = admissible_proper_type_splits(22, 4)
    expected_m1_splits = (((4, 3), (18, 1)), ((6, 2), (16, 2)))
    if m1_splits != expected_m1_splits:
        raise AssertionError("unexpected admissible type splits for (22,4)")

    total_weight = 22 + 7 * 4
    minimum_summand_weight = 20
    maximum_summands = total_weight // minimum_summand_weight
    if (total_weight, maximum_summands) != (50, 2):
        raise AssertionError("m=1 summand bound failed")

    kappa_one = genus2_kappa_one_decomposition_audit_data()
    if kappa_one["remaining_profiles"] != {
        "(12,4)": "(6,2)+(6,2)",
        "(26,2)": "(6,2)+(20,0)",
        "(40,0)": "(20,0)+(20,0)",
    }:
        raise AssertionError("kappa-one profile screen changed")

    w5_factor_labels = (
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
        "c5",
        "c4",
        "c3",
        "c2",
        "c1",
    ) * 2
    if set(w5_factor_labels) != {"c1", "c2", "c3", "c4", "c5"}:
        raise AssertionError("W5 does not contain every declared chain generator")

    return json.loads(
        json.dumps(
            {
                "schema": NEXT_THEOREM_SMALL_CASE_SCHEMA,
                "claim_levels": {
                    "m1_type_profile_exhaustiveness": "exact_external",
                    "genus2_geography_constraints": "assumption",
                    "m1_ambient_orbit_exhaustiveness": "conjecture",
                    "W5_source_word": "assumption",
                    "W5_Humphries_generation": "assumption",
                    "W5_conjugation_collapse": "exact_external",
                    "kappa_one_same_profile_existence": "conjecture",
                },
                "direction_A_m1": {
                    "total_type": [22, 4],
                    "total_n_plus_7s": total_weight,
                    "minimum_nontrivial_summand_n_plus_7s": (
                        minimum_summand_weight
                    ),
                    "maximum_number_of_nontrivial_summands": maximum_summands,
                    "admissible_prime_type_profiles": [
                        [list(left), list(right)] for left, right in m1_splits
                    ],
                    "proved": (
                        "every prime fiber-sum decomposition has exactly two "
                        "summands and one of the two displayed numerical profiles"
                    ),
                    "not_proved": (
                        "there are exactly two ambient Diff(X_1)-orbits of prime "
                        "cut systems; same-profile summand fibrations, gluings, and "
                        "neck embeddings remain unclassified"
                    ),
                    "m2_started": False,
                    "reason_m2_deferred": (
                        "m=1 reveals no invariant or classification mechanism that "
                        "upgrades numerical profile exhaustiveness to neck-orbit "
                        "exhaustiveness"
                    ),
                },
                "direction_B_kappa_one": {
                    "profiles": kappa_one["remaining_profiles"],
                    "Baykur_problem_9_relation": (
                        "the genus-two specialization is rigid at the coarse level "
                        "of summand total-space diffeomorphism types; same-profile "
                        "gluing or embedded-neck nonuniqueness would be a strictly "
                        "finer question, not a positive answer to Problem 9 as stated"
                    ),
                    "standard_mixed_profile_screen": {
                        "candidate": "W2 W5^phi of total type (26,2)",
                        "W5_factor_labels": list(w5_factor_labels),
                        "generation_input": (
                            "the five source chain twists are the standard Humphries "
                            "generators of Gamma_2^1"
                        ),
                        "structural_result": (
                            "because W5 factors the central t_delta and its factors "
                            "generate the relevant group, Auroux Lemma 6(b) gives "
                            "W5^phi ~_H W5 for every phi"
                        ),
                        "relative_consequence": (
                            "W2 W5^phi ~_H W2 W5 by moves confined to the W5 side, "
                            "so the selected native neck is preserved"
                        ),
                        "double_coset_consequence": (
                            "the W5-side automorphism image is the whole mapping "
                            "class group, so the ordinary gluing double-coset set is "
                            "a singleton"
                        ),
                        "verdict": (
                            "the standard W2/W5 conjugation family cannot produce "
                            "same-profile neck nonuniqueness"
                        ),
                    },
                    "smallest_surviving_test": (
                        "the homogeneous (12,4) profile built from two type-(6,2) "
                        "blocks, where the Matsumoto monodromy subgroup is not "
                        "assumed to be the full mapping class group"
                    ),
                },
            },
            sort_keys=True,
        )
    )


def verify_next_theorem_small_case_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != NEXT_THEOREM_SMALL_CASE_SCHEMA:
        raise CertificateError("unsupported next-theorem small-case audit schema")
    if data != next_theorem_small_case_audit_data():
        raise CertificateError(
            "next-theorem small-case audit does not match regeneration"
        )
