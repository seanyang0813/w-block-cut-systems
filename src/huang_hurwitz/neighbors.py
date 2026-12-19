"""Text-only neighboring genus-2 factorization experiments.

The first corpus comes from Sakalli--Van Horn-Morris, arXiv:2303.01554.
Their Theorem 1.2 specifies the two one-boundary monodromies

    phi_1 = t_1 t_2 t_3 t_4,
    phi_2 = t_1 t_1 t_2 t_3 t_4,

and their Lemmas 6.2 and 8.3 state that the conjugated factorizations obtained
from the geometric rotations are Hurwitz equivalent using Hurwitz moves alone.
No figure-to-curve transcription is needed for these two standard-chain words.
"""

from __future__ import annotations

import hashlib
import json
from collections import Counter, deque
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Mapping

from .braid import ArtinBraidModel, BraidWord
from .certificate import (
    CertificateBuilder,
    CertificateError,
    certificate_json,
    replay_certificate,
)
from .factorization import Factorization
from .genus2 import GenusTwoHyperellipticModel
from .permutation import Permutation, PermutationModel
from .search import (
    BidirectionalResult,
    SearchMove,
    _enumerate_states,
    _moves,
    _state_key,
    bidirectional_search,
    frontier_closure_certificate,
    verify_frontier_closure_certificate,
)


SCHEMA = "huang-hurwitz/neighboring-factorizations/v3"
MODEL = ArtinBraidModel(5)
PERMUTATIONS = PermutationModel(5)
MATSUMOTO_BRAID_MODEL = ArtinBraidModel(6)
CLOSED_GENUS_TWO_MODEL = GenusTwoHyperellipticModel()
SOURCE = {
    "paper": (
        "Sumeyra Sakalli and Jeremy Van Horn-Morris, Singular fibers in "
        "algebraic fibrations of genus 2 and their monodromy factorizations"
    ),
    "arxiv": "2303.01554",
    "url": "https://arxiv.org/abs/2303.01554",
    "source_archive_sha256": (
        "270ba28498c8bb5752dadb597bf6884b145d54b6ee74a014e67b4dc404d0e9a8"
    ),
    "textual_inputs": [
        "Theorem 1.2: phi_1=t_1 t_2 t_3 t_4",
        "Theorem 1.2: phi_2=t_1 t_1 t_2 t_3 t_4",
        "Lemma 6.2: phi_1^k(phi_1) is Hurwitz equivalent to phi_1",
        "Lemma 8.3: phi_2^k(phi_2) is Hurwitz equivalent to phi_2",
    ],
}
MATSUMOTO_SOURCE = {
    "paper": "Mustafa Korkmaz, Noncomplex smooth 4-manifolds with Lefschetz fibrations",
    "arxiv": "math/0103135",
    "url": "https://arxiv.org/abs/math/0103135",
    "source_archive_sha256": (
        "2d8a6af46aa043ab51fc49cd0a3d4dd29c54917b902e71f170bd900033afcc42"
    ),
    "textual_input": (
        "Section 2 beta_k and beta formulas specialized to g=2, followed by "
        "Theorem 3.4"
    ),
}
BAYKUR_KORKMAZ_SOURCE = {
    "paper": "R. Inanc Baykur and Mustafa Korkmaz, Small Lefschetz fibrations and exotic 4-manifolds",
    "arxiv": "1510.00089v2",
    "url": "https://arxiv.org/abs/1510.00089v2",
    "source_archive_sha256": (
        "676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39"
    ),
    "textual_inputs": [
        "Equation (6): t_delta1 t_delta2=(t_1 t_2 t_3 t_4 t_5)^6",
        "Section 3.1: W_0=P_1(t_1t_2)^6P_2(t_4t_5)^6, with each P_i a product of three conjugates of t_3",
        "Section 3.1: after two 2-chain substitutions, conjugation by (t_4t_5t_4)^-1 is a lift of Matsumoto's factorization",
    ],
}
NEIGHBOR_BLOCK_RELATION_REGISTRY_VERSION = (
    "huang-hurwitz/neighbor-block-relation-registry/v1"
)


class NeighborBlockRelationRegistry:
    """Exact registry for the two Baykur--Korkmaz 2-chain regroupings."""

    def verify(self, name, left, right, parameters, model):
        definitions = {
            "baykur_korkmaz_left_2_chain": ((1, 2), "c"),
            "baykur_korkmaz_right_2_chain": ((4, 5), "c_prime"),
        }
        definition = definitions.get(name)
        if definition is None:
            return False
        chain, curve = definition
        if parameters != {
            "registry": NEIGHBOR_BLOCK_RELATION_REGISTRY_VERSION,
            "source": "Baykur--Korkmaz arXiv:1510.00089v2 Section 3.1",
            "chain_generators": list(chain),
            "power": 6,
            "separating_curve": curve,
        }:
            return False
        expected_left = tuple(
            model.word(generator) for _ in range(6) for generator in chain
        )
        expected_right = (model.word(*chain).power(6),)
        return (
            len(left) == len(expected_left)
            and all(
                model.equal(observed, expected)
                for observed, expected in zip(left, expected_left, strict=True)
            )
            and len(right) == 1
            and model.equal(right[0], expected_right[0])
        )


NEIGHBOR_BLOCK_RELATIONS = NeighborBlockRelationRegistry()


@dataclass(frozen=True, slots=True)
class RotationFamily:
    key: str
    letters: tuple[int, ...]
    rotation_order: int
    search_bound: int

    def base(self) -> Factorization[BraidWord]:
        return Factorization(tuple(MODEL.word(letter) for letter in self.letters))


FAMILIES = (
    RotationFamily("phi1", (1, 2, 3, 4), 5, 6),
    RotationFamily("phi2", (1, 1, 2, 3, 4), 4, 6),
)


@dataclass(frozen=True, slots=True)
class _TrackedChainFactor:
    factor: BraidWord
    origin_generator: int
    origin_occurrence: int
    conjugator: BraidWord


def baykur_korkmaz_matsumoto_rewrite_certificate() -> dict[str, Any]:
    """Return an exact replay log recovering the six suppressed ``P_i`` factors."""

    return json.loads(certificate_json(_baykur_korkmaz_rewrite_cached()))


@lru_cache(maxsize=1)
def _baykur_korkmaz_rewrite_cached() -> dict[str, Any]:
    model = MATSUMOTO_BRAID_MODEL
    occurrences = Counter()
    tracked: list[_TrackedChainFactor] = []
    for generator in (1, 2, 3, 4, 5) * 6:
        occurrences[generator] += 1
        tracked.append(
            _TrackedChainFactor(
                factor=model.word(generator),
                origin_generator=generator,
                origin_occurrence=occurrences[generator],
                conjugator=model.identity(),
            )
        )

    initial = Factorization(tuple(item.factor for item in tracked))
    if not model.equal(initial.product(model), model.central_full_twist()):
        raise AssertionError("Baykur--Korkmaz five-chain input is not the full twist")
    builder = CertificateBuilder(
        initial,
        model,
        title="Baykur-Korkmaz (6,2) rewrite and Matsumoto comparison endpoint",
        metadata={
            "source": BAYKUR_KORKMAZ_SOURCE,
            "purpose": (
                "recover the six suppressed P_i factors from the textual five-chain "
                "word, apply the two named 2-chain regroupings, and apply the source's "
                "stated global conjugation"
            ),
            "sorting_target": (
                "first three t_3 origins; all t_1,t_2 origins; last three t_3 "
                "origins; all t_4,t_5 origins"
            ),
            "factor_order": "left-to-right products; mapping classes act rightmost first",
        },
    )

    hurwitz_move_count = 0
    while True:
        inversion = next(
            (
                index
                for index in range(len(tracked) - 1)
                if _rewrite_rank(tracked[index]) > _rewrite_rank(tracked[index + 1])
            ),
            None,
        )
        if inversion is None:
            break
        left = tracked[inversion]
        right = tracked[inversion + 1]
        if right.origin_generator in (1, 2):
            builder.inverse_hurwitz(inversion)
            transformed_left = _TrackedChainFactor(
                factor=builder.current.factors[inversion + 1],
                origin_generator=left.origin_generator,
                origin_occurrence=left.origin_occurrence,
                conjugator=model.multiply(model.inverse(right.factor), left.conjugator),
            )
            tracked[inversion] = _TrackedChainFactor(
                factor=builder.current.factors[inversion],
                origin_generator=right.origin_generator,
                origin_occurrence=right.origin_occurrence,
                conjugator=right.conjugator,
            )
            tracked[inversion + 1] = transformed_left
        else:
            builder.forward_hurwitz(inversion)
            transformed_right = _TrackedChainFactor(
                factor=builder.current.factors[inversion],
                origin_generator=right.origin_generator,
                origin_occurrence=right.origin_occurrence,
                conjugator=model.multiply(left.factor, right.conjugator),
            )
            tracked[inversion] = transformed_right
            tracked[inversion + 1] = _TrackedChainFactor(
                factor=builder.current.factors[inversion + 1],
                origin_generator=left.origin_generator,
                origin_occurrence=left.origin_occurrence,
                conjugator=left.conjugator,
            )
        hurwitz_move_count += 1
        _check_tracked_chain_factors(tracked, model)

    target_origins = [
        *(3 for _ in range(3)),
        *(generator for _ in range(6) for generator in (1, 2)),
        *(3 for _ in range(3)),
        *(generator for _ in range(6) for generator in (4, 5)),
    ]
    if [item.origin_generator for item in tracked] != target_origins:
        raise AssertionError("Baykur--Korkmaz stable factor partition failed")
    if hurwitz_move_count != 108:
        raise AssertionError("Baykur--Korkmaz rewrite move count changed")

    p_factors = tracked[:3] + tracked[15:18]
    builder.data["metadata"]["recovered_p_factors"] = [
        {
            "block": "P_1" if index < 3 else "P_2",
            "block_position": index if index < 3 else index - 3,
            "origin": f"t_3 occurrence {item.origin_occurrence}",
            "factor": model.encode(item.factor),
            "conjugator": model.encode(item.conjugator),
            "verified_as_conjugate_of_t_3": True,
        }
        for index, item in enumerate(p_factors)
    ]
    builder.data["metadata"]["hurwitz_move_count"] = hurwitz_move_count

    left_parameters = _two_chain_parameters((1, 2), "c")
    builder.named_block_relation(
        3,
        12,
        (model.word(1, 2).power(6),),
        relation="baykur_korkmaz_left_2_chain",
        registry=NEIGHBOR_BLOCK_RELATIONS,
        parameters=left_parameters,
    )
    right_parameters = _two_chain_parameters((4, 5), "c_prime")
    builder.named_block_relation(
        7,
        12,
        (model.word(4, 5).power(6),),
        relation="baykur_korkmaz_right_2_chain",
        registry=NEIGHBOR_BLOCK_RELATIONS,
        parameters=right_parameters,
    )
    builder.global_conjugation(model.word(-4, -5, -4))
    certificate = builder.as_dict()
    replay = replay_certificate(
        certificate, model, block_registry=NEIGHBOR_BLOCK_RELATIONS
    )
    if len(replay.final.factors) != 8:
        raise AssertionError("Baykur--Korkmaz rewrite did not produce eight factors")
    return certificate


def _rewrite_rank(item: _TrackedChainFactor) -> int:
    if item.origin_generator == 3:
        return 0 if item.origin_occurrence <= 3 else 2
    if item.origin_generator in (1, 2):
        return 1
    return 3


def _check_tracked_chain_factors(
    tracked: list[_TrackedChainFactor], model: ArtinBraidModel
) -> None:
    for item in tracked:
        expected = model.multiply(
            model.multiply(item.conjugator, model.word(item.origin_generator)),
            model.inverse(item.conjugator),
        )
        if not model.equal(item.factor, expected):
            raise AssertionError("tracked factor lost its conjugate-of-generator form")


def _two_chain_parameters(chain: tuple[int, int], curve: str) -> dict[str, Any]:
    return {
        "registry": NEIGHBOR_BLOCK_RELATION_REGISTRY_VERSION,
        "source": "Baykur--Korkmaz arXiv:1510.00089v2 Section 3.1",
        "chain_generators": list(chain),
        "power": 6,
        "separating_curve": curve,
    }


def rotated_factorization(
    family: RotationFamily, exponent: int
) -> Factorization[BraidWord]:
    if not isinstance(exponent, int) or isinstance(exponent, bool):
        raise TypeError("rotation exponent must be an integer")
    base = family.base()
    total = base.product(MODEL)
    return base.global_conjugate(total.power(exponent), MODEL)


@lru_cache(maxsize=None)
def rotation_search(
    family: RotationFamily, exponent: int
) -> BidirectionalResult:
    if exponent <= 0 or exponent >= family.rotation_order:
        raise ValueError("rotation exponent must be a nontrivial residue")
    return bidirectional_search(
        family.base(),
        rotated_factorization(family, exponent),
        model=MODEL,
        max_depth=family.search_bound,
        include_cyclic=False,
        state_cap_per_direction=100_000,
        enumerate_all_shortest=True,
        shortest_path_cap=100_000,
    )


def neighboring_report_data() -> dict[str, Any]:
    return json.loads(json.dumps(_neighboring_report_cached()))


@lru_cache(maxsize=1)
def _neighboring_report_cached() -> dict[str, Any]:
    families: dict[str, Any] = {}
    for family in FAMILIES:
        base = family.base()
        total = base.product(MODEL)
        if not rotated_factorization(family, family.rotation_order).equal(base, MODEL):
            raise AssertionError(f"{family.key} rotation period did not close")
        rotations: list[dict[str, Any]] = []
        for exponent in range(1, family.rotation_order):
            goal = rotated_factorization(family, exponent)
            result = rotation_search(family, exponent)
            if not result.found or not result.minimality_certified:
                raise AssertionError(
                    f"failed to certify {family.key} rotation {exponent}"
                )
            lower_bound = frontier_closure_certificate(
                base,
                goal,
                model=MODEL,
                max_depth=len(result.operations) - 1,
                include_cyclic=False,
                state_cap_per_direction=100_000,
                metadata={
                    "family": family.key,
                    "rotation_exponent": exponent,
                    "purpose": "strict shortest-path lower bound",
                },
            )
            verify_frontier_closure_certificate(lower_bound, model=MODEL)
            if not lower_bound["no_path_within_bound"]:
                raise AssertionError("rotation lower-bound frontier unexpectedly met")
            rotations.append(
                {
                    "exponent": exponent,
                    "goal": [MODEL.encode(factor) for factor in goal.factors],
                    "search": result.as_dict(),
                    "lower_bound_frontier": lower_bound,
                }
            )
        families[family.key] = {
            "standard_generator_word": list(family.letters),
            "factor_count": len(base.factors),
            "total_word": MODEL.encode(total),
            "rotation_order": family.rotation_order,
            "rotation_convention": (
                "simultaneous conjugation of every factor by total_word^k"
            ),
            "orbit": _orbit_report(base),
            "rotations": rotations,
        }
    return {
        "schema": SCHEMA,
        "source": SOURCE,
        "additional_sources": [MATSUMOTO_SOURCE, BAYKUR_KORKMAZ_SOURCE],
        "model": dict(MODEL.descriptor()),
        "metric": {
            "moves": [
                "forward Hurwitz at every adjacent position",
                "inverse Hurwitz at every adjacent position",
            ],
            "cost": "one per move",
            "cyclic_permutations": False,
            "global_conjugation": "used only to define each target, not as a search move",
        },
        "families": families,
        "matsumoto_boundary_lift": _matsumoto_report(),
        "baykur_korkmaz_matsumoto_lift": _baykur_korkmaz_matsumoto_report(),
    }


def verify_neighboring_report(data: Mapping[str, Any]) -> None:
    if not isinstance(data, Mapping):
        raise CertificateError("neighbor report must be an object")
    rebuilt = neighboring_report_data()
    actual = json.dumps(data, sort_keys=True, separators=(",", ":"))
    expected = json.dumps(rebuilt, sort_keys=True, separators=(",", ":"))
    if actual != expected:
        raise CertificateError("neighbor report does not match exact regeneration")


def render_neighboring_markdown(data: Mapping[str, Any]) -> str:
    verify_neighboring_report(data)
    lines = [
        "# Neighboring genus-2 factorization search",
        "",
        "This first text-only corpus uses the standard-chain formulas for `phi_1`",
        "and `phi_2` in Sakalli--Van Horn-Morris (arXiv:2303.01554). No figure",
        "encoding enters these computations. Search is in the faithful Artin braid",
        "group `B_5`, before capping the boundary.",
        "",
    ]
    for family_name in ("phi1", "phi2"):
        family = data["families"][family_name]
        orbit = family["orbit"]
        lines.extend(
            [
                f"## {family_name}",
                "",
                f"- Word: `{family['standard_generator_word']}`",
                f"- Exact closed Hurwitz orbit: `{orbit['state_count']}` states",
                f"- Simple orbit graph: radius `{orbit['simple_graph']['radius']}`, "
                f"diameter `{orbit['simple_graph']['diameter']}`",
                f"- Projection to transposition tuples: bijective "
                f"`{orbit['permutation_projection']['bijective_on_orbit']}`",
                "",
                "| rotation exponent | exact distance | state geodesics | labeled sequences | lower frontier |",
                "|---:|---:|---:|---:|:---:|",
            ]
        )
        for rotation in family["rotations"]:
            search = rotation["search"]
            closure = rotation["lower_bound_frontier"]
            lines.append(
                f"| {rotation['exponent']} | {search['depth']} | "
                f"{search['shortest_path_count']} | "
                f"{search['shortest_move_sequence_count']} | "
                f"closed through {closure['bounds']['max_depth']} |"
            )
        lines.append("")
    matsumoto = data["matsumoto_boundary_lift"]
    pilot = matsumoto["half_monodromy_conjugation_pilot"]
    lines.extend(
        [
            "## Matsumoto boundary-lift pilot",
            "",
            "Korkmaz's textual `beta_k` formulas give all eight factors without a",
            "figure transcription. Their product is the full twist in faithful `B_6`",
            "and becomes the identity after passing to the closed genus-2 group.",
            "",
            f"- Exact type: `{matsumoto['type']}`; factor count: "
            f"`{matsumoto['factor_count']}`",
            f"- Product equals the `B_6` full twist: "
            f"`{matsumoto['checks']['braid_total_is_full_twist']}`",
            f"- Closed total is identity: "
            f"`{matsumoto['checks']['closed_total_is_identity']}`",
            f"- The half-monodromy conjugate is distinct in `B_6` but identical "
            f"after capping: `{pilot['distinct_in_b6']}` / "
            f"`{pilot['identical_after_capping']}`",
            f"- Pure-Hurwitz path through depth `{pilot['search']['bounds']['max_depth']}`: "
            f"`{pilot['search']['found']}`; frontier fully closed: "
            f"`{pilot['lower_bound_frontier']['no_path_within_bound']}`",
            "",
            "Thus this pilot certifies a pure-Hurwitz lower bound of at least",
            "seven moves. Under generalized equivalence the endpoints are already",
            "related by the global conjugation used to define the target, so this is",
            "a metric benchmark rather than an inequivalence question.",
            "",
        ]
    )
    comparison = data["baykur_korkmaz_matsumoto_lift"]
    derivation = comparison["derivation"]
    checks = comparison["comparison"]
    closure = comparison["lower_bound_frontier"]
    lines.extend(
        [
            "## Baykur--Korkmaz `(6,2)` reconstruction",
            "",
            "Baykur--Korkmaz suppress the six conjugates comprising `P_1` and",
            "`P_2`. A deterministic replay starts from `(12345)^6`, uses 108",
            "adjacent Hurwitz moves to expose the two chain blocks, applies two",
            "registered 2-chain regroupings, and then applies their stated",
            "conjugator `(454)^-1`.",
            "",
            f"- Replay steps: `{derivation['step_count']}` "
            f"(`{derivation['operation_counts']['forward_hurwitz']}` forward, "
            f"`{derivation['operation_counts']['inverse_hurwitz']}` inverse, two "
            "registered block relations, one global conjugation)",
            f"- Recovered suppressed factors: `{len(derivation['recovered_p_factors'])}`",
            f"- Distinct in faithful `B_6`: "
            f"`{checks['distinct_in_boundary_sensitive_b6']}`",
            f"- Factorwise identical to Matsumoto after capping: "
            f"`{checks['factorwise_identical_after_capping']}`",
            f"- Pure-Hurwitz path through depth "
            f"`{closure['bounds']['max_depth']}`: `False`; frontier fully closed: "
            f"`{closure['no_path_within_bound']}`",
            "",
            "This independently fills the algebraic gap left by the suppressed",
            "`P_i` factors and verifies the paper's closed genus-2 identification.",
            "The exact boundary-lift audit identifies the discrepancy as a",
            "noncentral even point-pushing cocycle in the capping kernel. Both",
            "totals are the same boundary multitwist and therefore encode two",
            "sections of square `-1`. The separate marked-lift certificate proves",
            "`M=A*A` and `R=A*(H*A*H^-1)` and replays `R` to `M` with twelve",
            "inverse Hurwitz moves and no global conjugation. Thus the point-push",
            "tuple is pure-Hurwitz trivial; the depth-6 closure and this replay give",
            "the current bracket `7 <= d <= 12`.",
            "",
        ]
    )
    lines.extend(
        [
            "## Interpretation",
            "",
            "These are exact minimal-path classifications for the rotation claims in",
            "the cited paper. The orbit projections are bijective, so this pilot is a",
            "calibration against finite Hurwitz combinatorics rather than evidence of",
            "a new mapping-class-group equivalence. The distance and geodesic-count",
            "figures are candidate computational observations until a dedicated",
            "literature review establishes novelty.",
            "",
        ]
    )
    return "\n".join(lines)


def matsumoto_factorization() -> Factorization[BraidWord]:
    model = MATSUMOTO_BRAID_MODEL

    def conjugate(conjugator: BraidWord, factor: BraidWord) -> BraidWord:
        return model.multiply(
            model.multiply(conjugator, factor), model.inverse(conjugator)
        )

    beta_0 = conjugate(model.word(1, 2, 3, 4), model.word(5))
    beta_1 = conjugate(model.word(1, 1, 2, 3), model.word(4))
    beta_2 = conjugate(model.word(2, 1, 1, 2), model.word(3))
    separating_c = model.word(2, 1).power(6)
    block = (beta_0, beta_1, beta_2, separating_c)
    return Factorization(block + block)


def _matsumoto_report() -> dict[str, Any]:
    model = MATSUMOTO_BRAID_MODEL
    factorization = matsumoto_factorization()
    block = Factorization(factorization.factors[:4])
    half_monodromy = block.product(model)
    conjugated = factorization.global_conjugate(half_monodromy, model)
    total = factorization.product(model)
    braid_total_is_full_twist = model.equal(total, model.central_full_twist())
    closed_total_is_identity = CLOSED_GENUS_TWO_MODEL.is_identity(total)
    if not braid_total_is_full_twist or not closed_total_is_identity:
        raise AssertionError("Matsumoto textual encoding failed its two total checks")
    if factorization.equal(conjugated, model):
        raise AssertionError("Matsumoto boundary conjugate unexpectedly collapsed in B_6")
    if not factorization.equal(conjugated, CLOSED_GENUS_TWO_MODEL):
        raise AssertionError("Matsumoto conjugate did not collapse after capping")
    result = bidirectional_search(
        factorization,
        conjugated,
        model=model,
        max_depth=6,
        include_cyclic=False,
        state_cap_per_direction=100_000,
    )
    if result.found or not result.exhausted_within_bound:
        raise AssertionError("Matsumoto depth-6 pilot was not exhaustively negative")
    lower_bound = frontier_closure_certificate(
        factorization,
        conjugated,
        model=model,
        max_depth=6,
        include_cyclic=False,
        state_cap_per_direction=100_000,
        metadata={
            "family": "matsumoto",
            "target": "global conjugate by the four-factor half monodromy",
            "purpose": "boundary-lift pure-Hurwitz lower bound",
        },
    )
    verify_frontier_closure_certificate(lower_bound, model=model)
    return {
        "source": MATSUMOTO_SOURCE,
        "model": dict(model.descriptor()),
        "closed_model": dict(CLOSED_GENUS_TWO_MODEL.descriptor()),
        "factor_count": 8,
        "type": [6, 2],
        "factors": [model.encode(factor) for factor in factorization.factors],
        "factor_labels": ["B_0", "B_1", "B_2", "c"] * 2,
        "factor_types": [
            "nonseparating",
            "nonseparating",
            "nonseparating",
            "separating",
        ]
        * 2,
        "checks": {
            "braid_total": model.encode(total),
            "braid_total_is_full_twist": braid_total_is_full_twist,
            "closed_total_is_identity": closed_total_is_identity,
            "closed_homology_matrix": [
                list(row) for row in CLOSED_GENUS_TWO_MODEL.homology_matrix(total)
            ],
        },
        "half_monodromy_conjugation_pilot": {
            "conjugator": model.encode(half_monodromy),
            "goal": [model.encode(factor) for factor in conjugated.factors],
            "distinct_in_b6": True,
            "identical_after_capping": True,
            "search": result.as_dict(),
            "lower_bound_frontier": lower_bound,
            "scope": (
                "pure Hurwitz moves in the boundary-sensitive B_6 model; no cyclic "
                "or global-conjugation search moves"
            ),
        },
    }


def _baykur_korkmaz_matsumoto_report() -> dict[str, Any]:
    model = MATSUMOTO_BRAID_MODEL
    certificate = baykur_korkmaz_matsumoto_rewrite_certificate()
    replay = replay_certificate(
        certificate, model, block_registry=NEIGHBOR_BLOCK_RELATIONS
    )
    reconstructed_lift = replay.final
    matsumoto = matsumoto_factorization()
    if reconstructed_lift.equal(matsumoto, model):
        raise AssertionError(
            "Baykur--Korkmaz lift unexpectedly equals Matsumoto in raw B_6"
        )
    if not reconstructed_lift.equal(matsumoto, CLOSED_GENUS_TWO_MODEL):
        raise AssertionError(
            "Baykur--Korkmaz lift did not become Matsumoto after capping"
        )
    if not model.equal(
        reconstructed_lift.product(model), model.central_full_twist()
    ):
        raise AssertionError("reconstructed Baykur--Korkmaz total is not the full twist")

    lower_bound = frontier_closure_certificate(
        reconstructed_lift,
        matsumoto,
        model=model,
        max_depth=6,
        include_cyclic=False,
        state_cap_per_direction=100_000,
        metadata={
            "family": "baykur_korkmaz_reverse_engineered_type_6_2",
            "target": "Korkmaz textual Matsumoto factorization",
            "purpose": "boundary-sensitive pure-Hurwitz lower bound",
        },
    )
    verify_frontier_closure_certificate(lower_bound, model=model)
    if not lower_bound["no_path_within_bound"]:
        raise AssertionError(
            "Baykur--Korkmaz/Matsumoto depth-6 frontiers unexpectedly met"
        )

    step_kinds = Counter(step["kind"] for step in certificate["steps"])
    expected_step_kinds = Counter(
        {
            "forward_hurwitz": 42,
            "inverse_hurwitz": 66,
            "named_block_relation": 2,
            "global_conjugation": 1,
        }
    )
    if step_kinds != expected_step_kinds:
        raise AssertionError("Baykur--Korkmaz rewrite operation counts changed")
    certificate_bytes = certificate_json(certificate).encode("ascii")
    regrouped = certificate["steps"][-1]["before"]
    return {
        "source": BAYKUR_KORKMAZ_SOURCE,
        "model": dict(model.descriptor()),
        "closed_model": dict(CLOSED_GENUS_TWO_MODEL.descriptor()),
        "derivation": {
            "certificate": "certificates/baykur_korkmaz_matsumoto_rewrite.json",
            "certificate_sha256": hashlib.sha256(certificate_bytes).hexdigest(),
            "schema": certificate["schema"],
            "step_count": len(certificate["steps"]),
            "operation_counts": {
                key: step_kinds[key] for key in sorted(step_kinds)
            },
            "relation_registry": NEIGHBOR_BLOCK_RELATION_REGISTRY_VERSION,
            "recovered_p_factors": certificate["metadata"]["recovered_p_factors"],
            "regrouped_factorization_before_source_conjugation": regrouped,
            "source_conjugator": [-4, -5, -4],
        },
        "comparison": {
            "reconstructed_endpoint": [
                model.encode(factor) for factor in reconstructed_lift.factors
            ],
            "matsumoto_endpoint": [
                model.encode(factor) for factor in matsumoto.factors
            ],
            "distinct_in_boundary_sensitive_b6": True,
            "factorwise_identical_after_capping": True,
            "both_b6_totals_are_full_twist": True,
            "pure_hurwitz_equivalent": True,
            "pure_hurwitz_equivalence_certificate": (
                "certificates/"
                "baykur_korkmaz_matsumoto_marked_equivalence.json"
            ),
            "pure_hurwitz_equivalence_operations": {
                "inverse_hurwitz": 12,
            },
            "interpretation": (
                "an exact reconstruction of Baykur--Korkmaz's suppressed P_i "
                "factors verifies their stated closed genus-2 identification. The "
                "raw distinction is a noncentral capping-kernel point-push cocycle "
                "between two ordered two-boundary lifts, but a separate exact "
                "pure-Hurwitz full-twist certificate proves it is presentation-level"
            ),
        },
        "lower_bound_frontier": lower_bound,
        "scope": (
            "pure Hurwitz moves in faithful B_6; no cyclic or global-conjugation "
            "search moves; the strict lower bound concerns only these displayed "
            "ordered B_6 representatives"
        ),
        "novelty_status": (
            "explicit point-push decomposition is a project computation; the "
            "Birman capping-kernel and Hurwitz-full-twist mechanisms are standard; "
            "no literature-novelty claim"
        ),
    }


def _orbit_report(root: Factorization[BraidWord]) -> dict[str, Any]:
    nodes, generated_edges, truncated = _enumerate_states(
        root,
        depth_bound=32,
        include_cyclic=False,
        model=MODEL,
        state_cap=100_000,
    )
    if truncated:
        raise AssertionError("neighbor orbit hit the exact state cap")
    maximum_root_distance = max(node.depth for node in nodes.values())
    if maximum_root_distance >= 32:
        raise AssertionError("neighbor orbit did not close within the declared depth")

    labeled_edges: list[list[Any]] = []
    adjacency: dict[Any, set[Any]] = {}
    loop_move_count = 0
    for key, node in nodes.items():
        targets: set[Any] = set()
        for move in _moves(node.state, include_cyclic=False):
            neighbor = move.apply(node.state, MODEL)
            neighbor_key = _state_key(neighbor, MODEL)
            if neighbor_key not in nodes:
                raise AssertionError("closed orbit emitted an unknown neighbor")
            labeled_edges.append(
                [_canonical_json(key), move.as_dict(), _canonical_json(neighbor_key)]
            )
            if neighbor_key == key:
                loop_move_count += 1
            else:
                targets.add(neighbor_key)
        adjacency[key] = targets
    labeled_edges.sort(key=_canonical_json)
    if len(labeled_edges) != generated_edges:
        raise AssertionError("closed-orbit edge count mismatch")

    graph = _all_pairs_graph_metrics(adjacency)
    projection_keys = {
        key: _permutation_state_key(_project_factorization(node.state))
        for key, node in nodes.items()
    }
    permutation_orbit = _permutation_orbit(_project_factorization(root))
    projected_set = set(projection_keys.values())
    if projected_set != permutation_orbit:
        raise AssertionError("exact and permutation Hurwitz orbits project differently")
    projection_injective = len(projected_set) == len(nodes)
    _check_projection_naturality(nodes, projection_keys)

    layer_histogram = Counter(node.depth for node in nodes.values())
    state_records = sorted(_canonical_json(key) for key in nodes)
    return {
        "state_count": len(nodes),
        "closed": True,
        "state_cap": 100_000,
        "enumeration_depth_cap": 32,
        "maximum_distance_from_base": maximum_root_distance,
        "root_layer_histogram": _histogram(layer_histogram),
        "declared_move_edge_count": generated_edges,
        "self_loop_move_count": loop_move_count,
        "states_sha256": _digest(state_records),
        "labeled_edges_sha256": _digest(labeled_edges),
        "simple_graph": graph,
        "permutation_projection": {
            "degree": 5,
            "state_count": len(permutation_orbit),
            "distinct_projected_state_count": len(projected_set),
            "bijective_on_orbit": projection_injective,
            "naturality_checked_for_every_declared_edge": True,
            "interpretation": (
                "each braid factor maps to its endpoint transposition in S_5"
            ),
        },
    }


def _all_pairs_graph_metrics(adjacency: Mapping[Any, set[Any]]) -> dict[str, Any]:
    eccentricities: Counter[int] = Counter()
    ordered_distances: Counter[int] = Counter()
    for source in adjacency:
        distances = {source: 0}
        queue = deque([source])
        while queue:
            current = queue.popleft()
            for neighbor in adjacency[current]:
                if neighbor not in distances:
                    distances[neighbor] = distances[current] + 1
                    queue.append(neighbor)
        if len(distances) != len(adjacency):
            raise AssertionError("closed Hurwitz orbit graph is disconnected")
        eccentricities[max(distances.values())] += 1
        ordered_distances.update(distances.values())
    degrees = Counter(len(neighbors) for neighbors in adjacency.values())
    degree_sum = sum(degree * count for degree, count in degrees.items())
    if degree_sum % 2:
        raise AssertionError("simple orbit graph has an odd degree sum")
    return {
        "vertex_count": len(adjacency),
        "undirected_edge_count": degree_sum // 2,
        "radius": min(eccentricities),
        "diameter": max(eccentricities),
        "degree_histogram": _histogram(degrees),
        "eccentricity_histogram": _histogram(eccentricities),
        "ordered_pair_distance_histogram": _histogram(ordered_distances),
    }


def _project_factorization(
    state: Factorization[BraidWord],
) -> Factorization[Permutation]:
    return Factorization(tuple(_project_word(factor) for factor in state.factors))


def _project_word(word: BraidWord) -> Permutation:
    result = PERMUTATIONS.identity()
    for letter in word.letters:
        index = abs(letter) - 1
        images = list(range(PERMUTATIONS.degree))
        images[index], images[index + 1] = images[index + 1], images[index]
        result = PERMUTATIONS.multiply(result, Permutation(tuple(images)))
    return result


def _permutation_state_key(state: Factorization[Permutation]) -> tuple[Any, ...]:
    return tuple(factor.images for factor in state.factors)


def _permutation_orbit(root: Factorization[Permutation]) -> set[tuple[Any, ...]]:
    root_key = _permutation_state_key(root)
    states = {root_key: root}
    queue = deque([root_key])
    while queue:
        key = queue.popleft()
        state = states[key]
        for index in range(len(state.factors) - 1):
            for neighbor in (
                state.forward_hurwitz(index, PERMUTATIONS),
                state.inverse_hurwitz(index, PERMUTATIONS),
            ):
                neighbor_key = _permutation_state_key(neighbor)
                if neighbor_key not in states:
                    states[neighbor_key] = neighbor
                    queue.append(neighbor_key)
    return set(states)


def _check_projection_naturality(
    nodes: Mapping[Any, Any], projection_keys: Mapping[Any, tuple[Any, ...]]
) -> None:
    for key, node in nodes.items():
        projected = _project_factorization(node.state)
        if _permutation_state_key(projected) != projection_keys[key]:
            raise AssertionError("stored projection key mismatch")
        for move in _moves(node.state, include_cyclic=False):
            exact_neighbor = move.apply(node.state, MODEL)
            exact_neighbor_key = _state_key(exact_neighbor, MODEL)
            projected_neighbor = _apply_permutation_move(projected, move)
            if (
                _permutation_state_key(projected_neighbor)
                != projection_keys[exact_neighbor_key]
            ):
                raise AssertionError("Hurwitz projection square failed to commute")


def _apply_permutation_move(
    state: Factorization[Permutation], move: SearchMove
) -> Factorization[Permutation]:
    if move.kind == "forward_hurwitz" and move.index is not None:
        return state.forward_hurwitz(move.index, PERMUTATIONS)
    if move.kind == "inverse_hurwitz" and move.index is not None:
        return state.inverse_hurwitz(move.index, PERMUTATIONS)
    raise AssertionError("neighbor projection only supports Hurwitz moves")


def _histogram(counter: Counter[int]) -> dict[str, int]:
    return {str(key): counter[key] for key in sorted(counter)}


def _canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def _digest(value: Any) -> str:
    return hashlib.sha256(_canonical_json(value).encode("ascii")).hexdigest()
