"""Deterministic bounded bidirectional search for Hurwitz certificates."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Iterable, Mapping, Sequence

from .braid import BraidWord
from .certificate import CertificateBuilder, CertificateError
from .factorization import Factorization
from .genus2 import GenusTwoHyperellipticModel
from .huang import (
    ALPHA,
    BAYKUR_KORKMAZ,
    D_FACTOR,
    E_FACTOR,
    F_FACTOR,
    GAMMA,
    G_FACTOR,
    HAMADA,
    MODEL,
    PHI,
    SIGMA,
    XIAO,
)


StateKey = tuple[Any, ...]
FRONTIER_CLOSURE_SCHEMA = "huang-hurwitz/frontier-closure/v1"


@dataclass(frozen=True, slots=True)
class SearchMove:
    kind: str
    index: int | None = None
    amount: int | None = None

    def apply(
        self,
        state: Factorization[BraidWord],
        model: GenusTwoHyperellipticModel,
    ) -> Factorization[BraidWord]:
        if self.kind == "forward_hurwitz" and self.index is not None:
            return state.forward_hurwitz(self.index, model)
        if self.kind == "inverse_hurwitz" and self.index is not None:
            return state.inverse_hurwitz(self.index, model)
        if self.kind == "cyclic_permutation" and self.amount is not None:
            return state.cyclic_left(self.amount)
        raise CertificateError(f"malformed search move {self!r}")

    def inverse(self, length: int) -> "SearchMove":
        if self.kind == "forward_hurwitz":
            return SearchMove("inverse_hurwitz", index=self.index)
        if self.kind == "inverse_hurwitz":
            return SearchMove("forward_hurwitz", index=self.index)
        if self.kind == "cyclic_permutation" and self.amount is not None:
            return SearchMove("cyclic_permutation", amount=(-self.amount) % length)
        raise CertificateError(f"cannot invert search move {self!r}")

    def as_dict(self) -> dict[str, Any]:
        result: dict[str, Any] = {"kind": self.kind}
        if self.index is not None:
            result["index"] = self.index
        if self.amount is not None:
            result["amount"] = self.amount
        return result


@dataclass(frozen=True, slots=True)
class _Predecessor:
    parent: StateKey
    move: SearchMove


@dataclass(frozen=True, slots=True)
class _Node:
    state: Factorization[BraidWord]
    predecessors: tuple[_Predecessor, ...]
    depth: int


@dataclass(frozen=True, slots=True)
class BidirectionalResult:
    found: bool
    operations: tuple[SearchMove, ...]
    shortest_paths: tuple[tuple[SearchMove, ...], ...]
    shortest_path_count: int
    shortest_move_sequences: tuple[tuple[SearchMove, ...], ...]
    shortest_move_sequence_count: int
    shortest_path_count_exact: bool
    all_shortest_paths_enumerated: bool
    all_shortest_move_sequences_enumerated: bool
    minimality_certified: bool
    max_depth: int
    include_cyclic: bool
    total_product_is_identity: bool
    model_kind: str
    canonical_state_description: str
    visited_forward: int
    visited_backward: int
    generated_edges: int
    state_cap_per_direction: int
    truncated: bool
    exhausted_within_bound: bool
    canonical_start: str
    canonical_goal: str

    def as_dict(self) -> dict[str, Any]:
        return {
            "algorithm": "deterministic bidirectional breadth-first search",
            "found": self.found,
            "depth": len(self.operations) if self.found else None,
            "operations": [operation.as_dict() for operation in self.operations],
            "shortest_path_count": self.shortest_path_count,
            "shortest_path_counting": "distinct canonical state sequences",
            "shortest_move_sequence_count": self.shortest_move_sequence_count,
            "shortest_path_count_exact": self.shortest_path_count_exact,
            "all_shortest_paths_enumerated": self.all_shortest_paths_enumerated,
            "all_shortest_move_sequences_enumerated": (
                self.all_shortest_move_sequences_enumerated
            ),
            "shortest_paths": [
                [operation.as_dict() for operation in path]
                for path in self.shortest_paths
            ],
            "shortest_move_sequences": [
                [operation.as_dict() for operation in path]
                for path in self.shortest_move_sequences
            ],
            "minimality_certified": self.minimality_certified,
            "bounds": {
                "max_depth": self.max_depth,
                "state_cap_per_direction": self.state_cap_per_direction,
                "move_set": [
                    "forward_hurwitz at every adjacent position",
                    "inverse_hurwitz at every adjacent position",
                    *( ["cyclic left by every nonzero amount"] if self.include_cyclic else [] ),
                ],
            },
            "canonicalization": {
                "state": self.canonical_state_description,
                "model_kind": self.model_kind,
                "digest": "SHA-256 is report-only; equality uses the full exact tuple",
                "start_digest": self.canonical_start,
                "goal_digest": self.canonical_goal,
            },
            "pruning_invariants": [
                "fixed factor count",
                (
                    f"identity total monodromy in the exact {self.model_kind} model"
                    if self.total_product_is_identity
                    else f"fixed arbitrary total monodromy in the exact {self.model_kind} model"
                ),
                "canonical visited-state deduplication",
                "every declared move generated from every expanded state",
                "no heuristic or beam pruning",
            ],
            "statistics": {
                "visited_forward": self.visited_forward,
                "visited_backward": self.visited_backward,
                "visited_total_before_intersection_dedup": self.visited_forward
                + self.visited_backward,
                "generated_edges": self.generated_edges,
                "truncated": self.truncated,
            },
            "exhausted_within_bound": self.exhausted_within_bound,
        }


def bidirectional_search(
    start: Factorization[BraidWord],
    goal: Factorization[BraidWord],
    *,
    model: GenusTwoHyperellipticModel = MODEL,
    max_depth: int,
    include_cyclic: bool = False,
    state_cap_per_direction: int = 100_000,
    enumerate_all_shortest: bool = False,
    shortest_path_cap: int = 100_000,
) -> BidirectionalResult:
    if max_depth < 0:
        raise ValueError("search depth must be nonnegative")
    if (
        not isinstance(state_cap_per_direction, int)
        or isinstance(state_cap_per_direction, bool)
        or state_cap_per_direction <= 0
    ):
        raise ValueError("search state cap must be a positive integer")
    if (
        not isinstance(shortest_path_cap, int)
        or isinstance(shortest_path_cap, bool)
        or shortest_path_cap <= 0
    ):
        raise ValueError("shortest-path cap must be a positive integer")
    if len(start.factors) != len(goal.factors):
        raise ValueError("search endpoints must have the same factor count")
    start_product = start.product(model)
    if not model.equal(start_product, goal.product(model)):
        raise ValueError("search endpoints have different exact total products")
    total_product_is_identity = model.equal(start_product, model.identity())
    if include_cyclic and not total_product_is_identity:
        raise ValueError(
            "cyclic permutations preserve the search total only for identity "
            "factorizations; use Hurwitz-only search for an arbitrary total"
        )
    forward_depth = (max_depth + 1) // 2
    backward_depth = max_depth // 2
    forward, forward_edges, forward_truncated = _enumerate_states(
        start,
        depth_bound=forward_depth,
        include_cyclic=include_cyclic,
        model=model,
        state_cap=state_cap_per_direction,
    )
    backward, backward_edges, backward_truncated = _enumerate_states(
        goal,
        depth_bound=backward_depth,
        include_cyclic=include_cyclic,
        model=model,
        state_cap=state_cap_per_direction,
    )
    meetings = [
        key
        for key in forward
        if key in backward
        and forward[key].depth + backward[key].depth <= max_depth
    ]
    operations: tuple[SearchMove, ...] = ()
    shortest_paths: tuple[tuple[SearchMove, ...], ...] = ()
    shortest_move_sequences: tuple[tuple[SearchMove, ...], ...] = ()
    shortest_path_count = 0
    shortest_move_sequence_count = 0
    found = bool(meetings)
    if meetings:
        shortest_distance = min(
            forward[key].depth + backward[key].depth for key in meetings
        )
        central_forward_depth = (shortest_distance + 1) // 2
        central_backward_depth = shortest_distance // 2
        central_meetings = [
            key
            for key in meetings
            if forward[key].depth == central_forward_depth
            and backward[key].depth == central_backward_depth
        ]
        if not central_meetings:
            raise AssertionError("shortest path has no central meeting state")
        forward_counts: dict[StateKey, int] = {}
        backward_counts: dict[StateKey, int] = {}
        shortest_move_sequence_count = sum(
            _path_count(forward, key, forward_counts)
            * _path_count(backward, key, backward_counts)
            for key in central_meetings
        )
        forward_state_counts: dict[StateKey, int] = {}
        backward_state_counts: dict[StateKey, int] = {}
        shortest_path_count = sum(
            _state_path_count(forward, key, forward_state_counts)
            * _state_path_count(backward, key, backward_state_counts)
            for key in central_meetings
        )
        meeting = min(central_meetings, key=_key_order)
        left_path = _one_path_from_root(forward, meeting)
        right_from_goal = _one_path_from_root(backward, meeting)
        right_path = tuple(
            move.inverse(len(start.factors)) for move in reversed(right_from_goal)
        )
        operations = left_path + right_path
        if len(operations) != shortest_distance:
            raise AssertionError("reconstructed path has the wrong shortest length")
        replayed = apply_search_path(start, operations, model=model)
        if not replayed.equal(goal, model):
            raise AssertionError("bidirectional path reconstruction failed")
        if (
            enumerate_all_shortest
            and shortest_move_sequence_count <= shortest_path_cap
        ):
            materialized: list[tuple[SearchMove, ...]] = []
            for central in sorted(central_meetings, key=_key_order):
                left_paths = _all_paths_from_root(forward, central)
                goal_to_central_paths = _all_paths_from_root(backward, central)
                for left in left_paths:
                    for goal_to_central in goal_to_central_paths:
                        central_to_goal = tuple(
                            move.inverse(len(start.factors))
                            for move in reversed(goal_to_central)
                        )
                        materialized.append(left + central_to_goal)
            shortest_move_sequences = tuple(
                sorted(materialized, key=_operation_sequence_key)
            )
            if len(shortest_move_sequences) != shortest_move_sequence_count:
                raise AssertionError("shortest move-sequence count mismatch")
            state_path_representatives: dict[
                tuple[StateKey, ...], tuple[SearchMove, ...]
            ] = {}
            for path in shortest_move_sequences:
                if not apply_search_path(start, path, model=model).equal(goal, model):
                    raise AssertionError("enumerated shortest path failed replay")
                state_path_representatives.setdefault(
                    _state_sequence_key(start, path, model), path
                )
            shortest_paths = tuple(
                sorted(
                    state_path_representatives.values(),
                    key=_operation_sequence_key,
                )
            )
            if len(shortest_paths) != shortest_path_count:
                raise AssertionError("shortest state-path count mismatch")
            operations = shortest_paths[0]
    truncated = forward_truncated or backward_truncated
    return BidirectionalResult(
        found=found,
        operations=operations,
        shortest_paths=shortest_paths,
        shortest_path_count=shortest_path_count,
        shortest_move_sequences=shortest_move_sequences,
        shortest_move_sequence_count=shortest_move_sequence_count,
        shortest_path_count_exact=not truncated,
        all_shortest_paths_enumerated=(
            not found
            or (
                enumerate_all_shortest
                and not truncated
                and len(shortest_paths) == shortest_path_count
            )
        ),
        all_shortest_move_sequences_enumerated=(
            not found
            or (
                enumerate_all_shortest
                and not truncated
                and len(shortest_move_sequences) == shortest_move_sequence_count
            )
        ),
        minimality_certified=found and not truncated,
        max_depth=max_depth,
        include_cyclic=include_cyclic,
        total_product_is_identity=total_product_is_identity,
        model_kind=str(model.descriptor().get("kind", type(model).__name__)),
        canonical_state_description=_canonical_state_description(model),
        visited_forward=len(forward),
        visited_backward=len(backward),
        generated_edges=forward_edges + backward_edges,
        state_cap_per_direction=state_cap_per_direction,
        truncated=truncated,
        exhausted_within_bound=not found and not truncated,
        canonical_start=_key_digest(_state_key(start, model)),
        canonical_goal=_key_digest(_state_key(goal, model)),
    )


def apply_search_path(
    start: Factorization[BraidWord],
    operations: Sequence[SearchMove],
    *,
    model: GenusTwoHyperellipticModel = MODEL,
) -> Factorization[BraidWord]:
    state = start
    for operation in operations:
        state = operation.apply(state, model)
    return state


def search_certificate(
    start: Factorization[BraidWord],
    result: BidirectionalResult,
    *,
    title: str,
    metadata: Mapping[str, Any],
    model: GenusTwoHyperellipticModel = MODEL,
) -> dict[str, Any]:
    if not result.found:
        raise ValueError("cannot build a certificate from an unsuccessful search")
    builder = CertificateBuilder(
        start,
        model,
        title=title,
        identity_claim=model.equal(start.product(model), model.identity()),
        metadata={**metadata, "search": result.as_dict()},
    )
    for operation in result.operations:
        if operation.kind == "forward_hurwitz":
            builder.forward_hurwitz(int(operation.index))
        elif operation.kind == "inverse_hurwitz":
            builder.inverse_hurwitz(int(operation.index))
        elif operation.kind == "cyclic_permutation":
            builder.cyclic_permutation(int(operation.amount))
        else:
            raise AssertionError(f"unexpected search operation {operation.kind}")
    return builder.as_dict()


def frontier_closure_certificate(
    start: Factorization[BraidWord],
    goal: Factorization[BraidWord],
    *,
    model: GenusTwoHyperellipticModel = MODEL,
    max_depth: int,
    include_cyclic: bool = False,
    state_cap_per_direction: int = 100_000,
    metadata: Mapping[str, Any] | None = None,
) -> dict[str, Any]:
    """Commit to complete deterministic BFS frontiers through ``max_depth``.

    The certificate is compact: it stores SHA-256 commitments to full exact
    canonical state keys and declared edges. Verification regenerates every
    state and edge from the encoded endpoints and compares the commitments.
    """

    if max_depth < 0:
        raise ValueError("search depth must be nonnegative")
    if (
        not isinstance(state_cap_per_direction, int)
        or isinstance(state_cap_per_direction, bool)
        or state_cap_per_direction <= 0
    ):
        raise ValueError("search state cap must be a positive integer")
    if len(start.factors) != len(goal.factors):
        raise ValueError("search endpoints must have the same factor count")
    start_product = start.product(model)
    goal_product = goal.product(model)
    if not model.equal(start_product, goal_product):
        raise ValueError("search endpoints have different exact total products")
    total_product_is_identity = model.equal(start_product, model.identity())
    if include_cyclic and not total_product_is_identity:
        raise ValueError(
            "cyclic permutations preserve the search total only for identity "
            "factorizations; use Hurwitz-only search for an arbitrary total"
        )

    forward_depth = (max_depth + 1) // 2
    backward_depth = max_depth // 2
    forward, forward_edges, forward_truncated = _enumerate_states(
        start,
        depth_bound=forward_depth,
        include_cyclic=include_cyclic,
        model=model,
        state_cap=state_cap_per_direction,
    )
    backward, backward_edges, backward_truncated = _enumerate_states(
        goal,
        depth_bound=backward_depth,
        include_cyclic=include_cyclic,
        model=model,
        state_cap=state_cap_per_direction,
    )
    if forward_truncated or backward_truncated:
        raise CertificateError(
            "cannot certify frontier closure after reaching a directional state cap"
        )
    meetings = sorted(
        (
            (key, forward[key].depth, backward[key].depth)
            for key in forward
            if key in backward
            and forward[key].depth + backward[key].depth <= max_depth
        ),
        key=lambda item: _key_order(item[0]),
    )
    meeting_records = [
        [_key_order(key), forward_distance, backward_distance]
        for key, forward_distance, backward_distance in meetings
    ]
    move_set = [
        "forward_hurwitz at every adjacent position",
        "inverse_hurwitz at every adjacent position",
        *(
            ["cyclic left by every nonzero amount"]
            if include_cyclic
            else []
        ),
    ]
    return {
        "schema": FRONTIER_CLOSURE_SCHEMA,
        "group": dict(model.descriptor()),
        "metadata": dict(metadata or {}),
        "initial": [model.encode(factor) for factor in start.factors],
        "goal": [model.encode(factor) for factor in goal.factors],
        "total_product": model.encode(start_product),
        "total_product_is_identity": total_product_is_identity,
        "bounds": {
            "max_depth": max_depth,
            "forward_depth": forward_depth,
            "backward_depth": backward_depth,
            "state_cap_per_direction": state_cap_per_direction,
            "move_set": move_set,
        },
        "canonicalization": {
            "state": _canonical_state_description(model),
            "collection_order": "ASCII canonical JSON of the full exact keys",
            "digest": "SHA-256 commitments are checked by full deterministic regeneration",
        },
        "forward": _enumeration_commitment(
            forward,
            depth_bound=forward_depth,
            include_cyclic=include_cyclic,
            model=model,
            generated_edges=forward_edges,
        ),
        "backward": _enumeration_commitment(
            backward,
            depth_bound=backward_depth,
            include_cyclic=include_cyclic,
            model=model,
            generated_edges=backward_edges,
        ),
        "intersection": {
            "count_with_combined_depth_at_most_bound": len(meetings),
            "records_sha256": _json_digest(meeting_records),
            "minimum_combined_depth": (
                min(left + right for _, left, right in meetings)
                if meetings
                else None
            ),
        },
        "no_path_within_bound": not meetings,
        "closure_claim": (
            "every declared successor of every state strictly before each "
            "directional depth bound was generated and canonically deduplicated"
        ),
    }


def verify_frontier_closure_certificate(
    data: Mapping[str, Any],
    *,
    model: GenusTwoHyperellipticModel = MODEL,
) -> None:
    """Regenerate a frontier-closure certificate and reject any mismatch."""

    if not isinstance(data, Mapping):
        raise CertificateError("frontier certificate must be a JSON object")
    if data.get("schema") != FRONTIER_CLOSURE_SCHEMA:
        raise CertificateError(
            f"unsupported frontier schema {data.get('schema')!r}"
        )
    if data.get("group") != dict(model.descriptor()):
        raise CertificateError("frontier certificate group descriptor mismatch")
    initial = _decode_search_state(data.get("initial"), model)
    goal = _decode_search_state(data.get("goal"), model)
    bounds = data.get("bounds")
    if not isinstance(bounds, Mapping):
        raise CertificateError("frontier bounds must be an object")
    max_depth = bounds.get("max_depth")
    state_cap = bounds.get("state_cap_per_direction")
    if not isinstance(max_depth, int) or isinstance(max_depth, bool):
        raise CertificateError("frontier max_depth must be an integer")
    if not isinstance(state_cap, int) or isinstance(state_cap, bool):
        raise CertificateError("frontier state cap must be an integer")
    move_set = bounds.get("move_set")
    if not isinstance(move_set, list):
        raise CertificateError("frontier move set must be a list")
    include_cyclic = any(
        item == "cyclic left by every nonzero amount" for item in move_set
    )
    metadata = data.get("metadata")
    if not isinstance(metadata, Mapping):
        raise CertificateError("frontier metadata must be an object")
    rebuilt = frontier_closure_certificate(
        initial,
        goal,
        model=model,
        max_depth=max_depth,
        include_cyclic=include_cyclic,
        state_cap_per_direction=state_cap,
        metadata=metadata,
    )
    actual_json = json.dumps(data, sort_keys=True, separators=(",", ":"))
    expected_json = json.dumps(rebuilt, sort_keys=True, separators=(",", ":"))
    if actual_json != expected_json:
        raise CertificateError("frontier certificate does not match regeneration")


XIAO_PRE_ROTATION_TARGET = Factorization(
    (D_FACTOR, SIGMA, E_FACTOR, GAMMA, F_FACTOR, G_FACTOR, ALPHA)
)


@lru_cache(maxsize=None)
def xiao_segment_search() -> BidirectionalResult:
    return bidirectional_search(
        XIAO.factors,
        XIAO_PRE_ROTATION_TARGET,
        max_depth=3,
        include_cyclic=False,
        enumerate_all_shortest=True,
    )


@lru_cache(maxsize=None)
def xiao_shorter_search() -> BidirectionalResult:
    return bidirectional_search(
        XIAO.factors,
        HAMADA.factors,
        max_depth=3,
        include_cyclic=True,
    )


@lru_cache(maxsize=None)
def xiao_full_search() -> BidirectionalResult:
    return bidirectional_search(
        XIAO.factors,
        HAMADA.factors,
        max_depth=4,
        include_cyclic=True,
        enumerate_all_shortest=True,
    )


@lru_cache(maxsize=None)
def conjugator_sweep() -> dict[str, Any]:
    hyperelliptic = MODEL.word(1, 2, 3, 4).power(5)
    candidates: tuple[tuple[str, BraidWord], ...] = (
        ("identity", MODEL.identity()),
        ("huang_phi", PHI),
        ("huang_phi_times_iota", MODEL.multiply(PHI, hyperelliptic)),
        ("phi_inverse", MODEL.inverse(PHI)),
        ("t1^-2_t5^-1", MODEL.word(-1, -1, -5)),
        ("t1^2_t5", MODEL.word(1, 1, 5)),
    )
    seen_conjugated: dict[StateKey, str] = {}
    records: list[dict[str, Any]] = []
    for name, candidate in candidates:
        conjugated = BAYKUR_KORKMAZ.factors.global_conjugate(candidate, MODEL)
        key = _state_key(conjugated, MODEL)
        if key in seen_conjugated:
            records.append(
                {
                    "name": name,
                    "word": MODEL.encode(candidate),
                    "duplicate_global_action_of": seen_conjugated[key],
                    "useful_distinct": False,
                }
            )
            continue
        seen_conjugated[key] = name
        result = bidirectional_search(
            conjugated,
            HAMADA.factors,
            max_depth=4,
            include_cyclic=True,
        )
        records.append(
            {
                "name": name,
                "word": MODEL.encode(candidate),
                "duplicate_global_action_of": None,
                "useful_distinct": result.found,
                "post_conjugation_search": result.as_dict(),
            }
        )
    useful = [record["name"] for record in records if record.get("useful_distinct")]
    return {
        "candidate_count": len(candidates),
        "candidate_words": "explicit finite list in this file",
        "post_conjugation_bounds": {
            "max_depth": 4,
            "moves": "all forward/inverse Hurwitz moves and every nonzero cyclic amount",
        },
        "records": records,
        "useful_distinct_candidates": useful,
        "alternative_to_huang_found": any(name != "huang_phi" for name in useful),
    }


@lru_cache(maxsize=None)
def search_report_data() -> dict[str, Any]:
    segment = xiao_segment_search()
    shorter = xiao_shorter_search()
    full = xiao_full_search()
    if not segment.found or len(segment.operations) != 3:
        raise AssertionError("failed to rediscover the three-move Xiao segment")
    if shorter.found or not shorter.exhausted_within_bound:
        raise AssertionError("depth-3 Xiao shorter search was not exhaustively negative")
    if not full.found or len(full.operations) != 4:
        raise AssertionError("failed to rediscover the full four-move Xiao path")
    return {
        "schema": "huang-hurwitz/search-results/v1",
        "model": dict(MODEL.descriptor()),
        "experiments": {
            "xiao_nontrivial_hurwitz_segment": segment.as_dict(),
            "xiao_to_hamada_shorter_than_paper": shorter.as_dict(),
            "xiao_to_hamada_full_baseline": full.as_dict(),
            "bk_global_conjugator_sweep": conjugator_sweep(),
        },
    }


def render_search_markdown(data: Mapping[str, Any]) -> str:
    experiments = data["experiments"]
    lines = [
        "# Bounded bidirectional search report",
        "",
        "All hashes use the full exact `(flipper identify, integral homology)`",
        "factor keys. SHA-256 values below are only compact report digests.",
        "",
    ]
    for name in (
        "xiao_nontrivial_hurwitz_segment",
        "xiao_to_hamada_shorter_than_paper",
        "xiao_to_hamada_full_baseline",
    ):
        result = experiments[name]
        lines.extend(
            [
                f"## {name}",
                "",
                f"- Found: `{result['found']}`",
                f"- Depth: `{result['depth']}`; bound: `<= {result['bounds']['max_depth']}`",
                f"- Minimality certified: `{result['minimality_certified']}`",
                f"- Shortest state paths: `{result['shortest_path_count']}` "
                f"(exact: `{result['shortest_path_count_exact']}`; all emitted: "
                f"`{result['all_shortest_paths_enumerated']}`)",
                f"- Shortest labeled move sequences: "
                f"`{result['shortest_move_sequence_count']}` "
                f"(all emitted: `{result['all_shortest_move_sequences_enumerated']}`)",
                f"- Exhausted within bound: `{result['exhausted_within_bound']}`",
                f"- Visited: `{result['statistics']['visited_forward']}` forward + "
                f"`{result['statistics']['visited_backward']}` backward states",
                f"- Generated edges: `{result['statistics']['generated_edges']}`",
                "- Operations: `"
                + json.dumps(result["operations"], separators=(",", ":"))
                + "`",
                "",
            ]
        )
        if result["all_shortest_paths_enumerated"] and result["shortest_paths"]:
            lines.extend(
                ["One labeled operation representative per shortest state path:", ""]
            )
            for number, path in enumerate(result["shortest_paths"], start=1):
                lines.append(
                    f"{number}. `"
                    + json.dumps(path, separators=(",", ":"))
                    + "`"
                )
            lines.append("")
    sweep = experiments["bk_global_conjugator_sweep"]
    lines.extend(
        [
            "## bk_global_conjugator_sweep",
            "",
            f"Tested exactly `{sweep['candidate_count']}` listed conjugator words, then",
            "searched to depth 4 using every forward/inverse Hurwitz move and every",
            "nonzero cyclic rotation amount.",
            "",
            f"Useful distinct candidates: `{sweep['useful_distinct_candidates']}`.",
            f"Alternative to Huang found: `{sweep['alternative_to_huang_found']}`.",
            "",
        ]
    )
    for record in sweep["records"]:
        if record.get("duplicate_global_action_of"):
            outcome = f"same global action as {record['duplicate_global_action_of']}"
        else:
            outcome = f"found={record['post_conjugation_search']['found']}"
        lines.append(f"- `{record['name']}` `{record['word']}`: {outcome}")
    lines.append("")
    return "\n".join(lines)


def _enumerate_states(
    root: Factorization[BraidWord],
    *,
    depth_bound: int,
    include_cyclic: bool,
    model: GenusTwoHyperellipticModel,
    state_cap: int,
) -> tuple[dict[StateKey, _Node], int, bool]:
    root_key = _state_key(root, model)
    nodes: dict[StateKey, _Node] = {
        root_key: _Node(root, (), 0)
    }
    frontier = [root_key]
    generated_edges = 0
    truncated = False
    for depth in range(depth_bound):
        next_frontier: list[StateKey] = []
        for key in frontier:
            node = nodes[key]
            for move in _moves(node.state, include_cyclic=include_cyclic):
                neighbor = move.apply(node.state, model)
                generated_edges += 1
                if len(neighbor.factors) != len(root.factors):
                    raise AssertionError("search move changed factor count")
                neighbor_key = _state_key(neighbor, model)
                predecessor = _Predecessor(key, move)
                existing = nodes.get(neighbor_key)
                if existing is not None:
                    if (
                        existing.depth == depth + 1
                        and predecessor not in existing.predecessors
                    ):
                        nodes[neighbor_key] = _Node(
                            existing.state,
                            existing.predecessors + (predecessor,),
                            existing.depth,
                        )
                    continue
                if len(nodes) >= state_cap:
                    truncated = True
                    return nodes, generated_edges, truncated
                nodes[neighbor_key] = _Node(
                    neighbor,
                    (predecessor,),
                    depth + 1,
                )
                next_frontier.append(neighbor_key)
        frontier = next_frontier
        if not frontier:
            break
    return nodes, generated_edges, truncated


def _moves(
    state: Factorization[BraidWord], *, include_cyclic: bool
) -> Iterable[SearchMove]:
    for index in range(len(state.factors) - 1):
        yield SearchMove("forward_hurwitz", index=index)
        yield SearchMove("inverse_hurwitz", index=index)
    if include_cyclic and len(state.factors) > 1:
        for amount in range(1, len(state.factors)):
            yield SearchMove("cyclic_permutation", amount=amount)


def _path_count(
    nodes: Mapping[StateKey, _Node],
    key: StateKey,
    memo: dict[StateKey, int],
) -> int:
    if key in memo:
        return memo[key]
    node = nodes[key]
    if node.depth == 0:
        memo[key] = 1
        return 1
    count = sum(_path_count(nodes, edge.parent, memo) for edge in node.predecessors)
    memo[key] = count
    return count


def _state_path_count(
    nodes: Mapping[StateKey, _Node],
    key: StateKey,
    memo: dict[StateKey, int],
) -> int:
    if key in memo:
        return memo[key]
    node = nodes[key]
    if node.depth == 0:
        memo[key] = 1
        return 1
    distinct_parents = {edge.parent for edge in node.predecessors}
    count = sum(
        _state_path_count(nodes, parent, memo) for parent in distinct_parents
    )
    memo[key] = count
    return count


def _one_path_from_root(
    nodes: Mapping[StateKey, _Node], key: StateKey
) -> tuple[SearchMove, ...]:
    reversed_path: list[SearchMove] = []
    cursor = key
    while nodes[cursor].depth:
        predecessors = sorted(nodes[cursor].predecessors, key=_predecessor_order)
        if not predecessors:
            raise AssertionError("non-root search node has no predecessor")
        edge = predecessors[0]
        reversed_path.append(edge.move)
        cursor = edge.parent
    reversed_path.reverse()
    return tuple(reversed_path)


def _all_paths_from_root(
    nodes: Mapping[StateKey, _Node], key: StateKey
) -> tuple[tuple[SearchMove, ...], ...]:
    memo: dict[StateKey, tuple[tuple[SearchMove, ...], ...]] = {}

    def visit(cursor: StateKey) -> tuple[tuple[SearchMove, ...], ...]:
        if cursor in memo:
            return memo[cursor]
        node = nodes[cursor]
        if node.depth == 0:
            result: tuple[tuple[SearchMove, ...], ...] = ((),)
        else:
            paths: list[tuple[SearchMove, ...]] = []
            for edge in sorted(node.predecessors, key=_predecessor_order):
                paths.extend(path + (edge.move,) for path in visit(edge.parent))
            result = tuple(sorted(paths, key=_operation_sequence_key))
        memo[cursor] = result
        return result

    return visit(key)


def _state_key(
    state: Factorization[BraidWord], model: GenusTwoHyperellipticModel
) -> StateKey:
    return tuple(model.canonical_key(factor) for factor in state.factors)


def _decode_search_state(
    data: Any, model: GenusTwoHyperellipticModel
) -> Factorization[BraidWord]:
    if not isinstance(data, list):
        raise CertificateError("frontier endpoint must be a factor list")
    try:
        return Factorization(tuple(model.decode(item) for item in data))
    except (TypeError, ValueError) as error:
        raise CertificateError(f"invalid frontier endpoint: {error}") from error


def _enumeration_commitment(
    nodes: Mapping[StateKey, _Node],
    *,
    depth_bound: int,
    include_cyclic: bool,
    model: GenusTwoHyperellipticModel,
    generated_edges: int,
) -> dict[str, Any]:
    layers: list[dict[str, Any]] = []
    expanded_layers: list[dict[str, Any]] = []
    all_state_records: list[str] = []
    recomputed_edge_count = 0
    for depth in range(depth_bound + 1):
        keys = sorted(
            (key for key, node in nodes.items() if node.depth == depth),
            key=_key_order,
        )
        state_records = [_key_order(key) for key in keys]
        all_state_records.extend(state_records)
        layers.append(
            {
                "depth": depth,
                "state_count": len(keys),
                "states_sha256": _json_digest(state_records),
            }
        )
        if depth == depth_bound:
            continue
        edge_records: list[list[Any]] = []
        for key in keys:
            state = nodes[key].state
            for move in _moves(state, include_cyclic=include_cyclic):
                neighbor = move.apply(state, model)
                edge_records.append(
                    [_key_order(key), move.as_dict(), _key_order(_state_key(neighbor, model))]
                )
        edge_records.sort(
            key=lambda record: json.dumps(
                record, sort_keys=True, separators=(",", ":"), ensure_ascii=True
            )
        )
        recomputed_edge_count += len(edge_records)
        expanded_layers.append(
            {
                "depth": depth,
                "source_state_count": len(keys),
                "declared_edge_count": len(edge_records),
                "edges_sha256": _json_digest(edge_records),
            }
        )
    if recomputed_edge_count != generated_edges:
        raise AssertionError("frontier edge commitment disagrees with enumeration")
    return {
        "depth_bound": depth_bound,
        "visited_state_count": len(nodes),
        "visited_states_sha256": _json_digest(sorted(all_state_records)),
        "generated_edge_count": generated_edges,
        "layers": layers,
        "expanded_layers": expanded_layers,
        "frontier_closed": True,
        "truncated": False,
    }


def _json_digest(value: Any) -> str:
    encoded = json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=True,
    )
    return hashlib.sha256(encoded.encode("ascii")).hexdigest()


def _key_digest(key: Any) -> str:
    return _json_digest(key)


def _key_order(key: StateKey) -> str:
    return json.dumps(key, separators=(",", ":"), ensure_ascii=True)


def _move_order(move: SearchMove) -> tuple[str, int, int]:
    return (
        move.kind,
        -1 if move.index is None else move.index,
        -1 if move.amount is None else move.amount,
    )


def _predecessor_order(edge: _Predecessor) -> tuple[tuple[str, int, int], str]:
    return _move_order(edge.move), _key_order(edge.parent)


def _operation_sequence_key(
    operations: Sequence[SearchMove],
) -> tuple[tuple[str, int, int], ...]:
    return tuple(_move_order(move) for move in operations)


def _state_sequence_key(
    start: Factorization[BraidWord],
    operations: Sequence[SearchMove],
    model: Any,
) -> tuple[StateKey, ...]:
    state = start
    keys = [_state_key(state, model)]
    for move in operations:
        state = move.apply(state, model)
        keys.append(_state_key(state, model))
    return tuple(keys)


def _canonical_state_description(model: Any) -> str:
    kind = str(model.descriptor().get("kind", type(model).__name__))
    if kind == "faithful_hyperelliptic_genus2":
        factor_key = "(flipper identify, integral H_1 matrix)"
    elif kind == "artin_braid":
        factor_key = "faithful Artin free-group automorphism"
    elif kind == "permutation":
        factor_key = "exact permutation image tuple"
    else:
        factor_key = f"exact {kind} canonical"
    return f"ordered tuple of per-factor {factor_key} keys"
