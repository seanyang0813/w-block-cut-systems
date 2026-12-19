"""Dual-tree invariants, exact small-m enumeration, and central-block insertion.

This module implements the computational companion to
``docs/06_dual_tree_exponential_nonuniqueness.md``:

* Center-based AHU canonicalization for vertex-weighted trees.
* Exact enumeration of non-isomorphic 4-colored trees with counts
  ``(m-r, r, r, m-r)`` for small ``m`` (using Prufer sequences).
* Exact path-count formula (with Burnside palindrome term) and the Cayley
  orbit-stabilizer exponential lower bound.
* Replayable pure-Hurwitz certificates for central-block insertion
  ``L * W * R -> L * R * W`` in ``combined_instance().model``.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
import itertools
import json
import math
from typing import Any, Sequence

from .block_transport import block_exchange_forward_positions
from .certificate import CertificateBuilder, replay_certificate
from .substitution_transport import combined_instance
from .w_block_geometry import W_BLOCK_TYPES
from .w_block_transport import (
    BLOCK_LABELS,
    _validate_symbol,
    block_word_to_factorization,
)


W_BLOCK_EULERS: dict[int, int] = {
    label: n + s - 4 for label, (n, s) in W_BLOCK_TYPES.items()
}


def _tree_centers(adj: Sequence[Sequence[int]]) -> tuple[int, ...]:
    """Return the 1 or 2 centers of a nonempty finite tree."""

    n = len(adj)
    if n == 0:
        raise ValueError("tree must be nonempty")
    if n == 1:
        return (0,)
    if n == 2:
        return (0, 1)
    degree = [len(neighbors) for neighbors in adj]
    leaves = deque(v for v in range(n) if degree[v] == 1)
    remaining = n
    while remaining > 2:
        layer_size = len(leaves)
        remaining -= layer_size
        for _ in range(layer_size):
            leaf = leaves.popleft()
            for neighbor in adj[leaf]:
                degree[neighbor] -= 1
                if degree[neighbor] == 1:
                    leaves.append(neighbor)
    return tuple(sorted(leaves))


def _rooted_ahu(
    adj: Sequence[Sequence[int]],
    weights: Sequence[int],
    root: int,
    parent: int = -1,
) -> tuple[Any, ...]:
    """Recursive AHU encoding of a vertex-weighted rooted tree."""

    children = sorted(
        _rooted_ahu(adj, weights, neighbor, root)
        for neighbor in adj[root]
        if neighbor != parent
    )
    return (weights[root], tuple(children))


def canonical_weighted_tree(
    edges: Sequence[tuple[int, int]],
    weights: Sequence[int],
) -> tuple[Any, ...]:
    """Return an isomorphism-invariant canonical key for a vertex-weighted tree."""

    n = len(weights)
    if n == 0:
        raise ValueError("tree must be nonempty")
    if len(edges) != n - 1:
        raise ValueError(f"a tree on {n} vertices must have {n - 1} edges")
    adj: list[list[int]] = [[] for _ in range(n)]
    seen_edges: set[tuple[int, int]] = set()
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n) or u == v:
            raise ValueError(f"invalid tree edge ({u}, {v})")
        edge = (u, v) if u < v else (v, u)
        if edge in seen_edges:
            raise ValueError(f"duplicate tree edge ({u}, {v})")
        seen_edges.add(edge)
        adj[u].append(v)
        adj[v].append(u)
    visited = [False] * n
    queue = deque([0])
    visited[0] = True
    reached = 0
    while queue:
        cur = queue.popleft()
        reached += 1
        for nxt in adj[cur]:
            if not visited[nxt]:
                visited[nxt] = True
                queue.append(nxt)
    if reached != n:
        raise ValueError("edges do not form a connected tree")
    centers = _tree_centers(adj)
    encodings = [_rooted_ahu(adj, weights, center) for center in centers]
    return min(encodings)


def _prufer_to_edges(code: Sequence[int]) -> tuple[tuple[int, int], ...]:
    """Decode a Prufer sequence of length n-2 into edges on {0,...,n-1}."""

    n = len(code) + 2
    degree = [1] * n
    for x in code:
        degree[x] += 1
    edges: list[tuple[int, int]] = []
    ptr = 0
    while degree[ptr] != 1:
        ptr += 1
    leaf = ptr
    for x in code:
        edges.append((leaf, x))
        degree[leaf] -= 1
        degree[x] -= 1
        if degree[x] == 1 and x < ptr:
            leaf = x
        else:
            ptr += 1
            while ptr < n and degree[ptr] != 1:
                ptr += 1
            leaf = ptr
    last = [i for i in range(n) if degree[i] == 1]
    if len(last) != 2:
        raise AssertionError("Prufer decoding did not leave two degree-1 vertices")
    edges.append((last[0], last[1]))
    return tuple(edges)


def exact_colored_path_count(m: int, r: int) -> int:
    """Exact number of non-isomorphic P_{2m} paths with counts (m-r,r,r,m-r)."""

    if not (isinstance(m, int) and not isinstance(m, bool) and m >= 1):
        raise ValueError("m must be a positive integer")
    if not (isinstance(r, int) and not isinstance(r, bool) and 0 <= r <= m):
        raise ValueError("r must satisfy 0 <= r <= m")
    total_words = math.comb(2 * m, m) * math.comb(m, r) ** 2
    palindromes = (
        math.comb(m, m // 2) * math.comb(m // 2, r // 2) ** 2
        if (m % 2 == 0 and r % 2 == 0)
        else 0
    )
    return (total_words + palindromes) // 2


def cayley_tree_lower_bound(m: int, r: int) -> int:
    """Exact ceiling orbit-stabilizer lower bound ceil((2m)^(2m-2) / ((m-r)! r!)^2)."""

    if not (isinstance(m, int) and not isinstance(m, bool) and m >= 1):
        raise ValueError("m must be a positive integer")
    if not (isinstance(r, int) and not isinstance(r, bool) and 0 <= r <= m):
        raise ValueError("r must satisfy 0 <= r <= m")
    labeled_trees = (2 * m) ** (2 * m - 2)
    group_order = (math.factorial(m - r) * math.factorial(r)) ** 2
    return (labeled_trees + group_order - 1) // group_order


def vandermonde_tree_lower_bound_fraction(m: int) -> tuple[int, int]:
    """Return exact (numerator, denominator) of (2m)^(2m-2) * C(2m, m) / (m!)^2."""

    if not (isinstance(m, int) and not isinstance(m, bool) and m >= 1):
        raise ValueError("m must be a positive integer")
    num = (2 * m) ** (2 * m - 2) * math.comb(2 * m, m)
    den = math.factorial(m) ** 2
    g = math.gcd(num, den)
    return (num // g, den // g)


def enumerate_nonisomorphic_trees(n: int) -> list[tuple[tuple[int, int], ...]]:
    """Enumerate all unlabeled trees on n vertices (exact, for small n)."""

    if not (isinstance(n, int) and not isinstance(n, bool) and n >= 1):
        raise ValueError("n must be a positive integer")
    if n == 1:
        return [()]
    if n == 2:
        return [((0, 1),)]
    if n > 8:
        raise ValueError("enumerate_nonisomorphic_trees is intended for n <= 8")
    unit_weights = (0,) * n
    seen: set[tuple[Any, ...]] = set()
    trees: list[tuple[tuple[int, int], ...]] = []
    for code in itertools.product(range(n), repeat=n - 2):
        edges = _prufer_to_edges(code)
        key = canonical_weighted_tree(edges, unit_weights)
        if key not in seen:
            seen.add(key)
            trees.append(edges)
    return trees


def _distinct_multiset_permutations(counts: tuple[int, int, int, int]) -> list[tuple[int, ...]]:
    """Generate all distinct tuples of W-block Euler weights with given counts."""

    total = sum(counts)
    result: list[tuple[int, ...]] = []
    current = [0] * total
    weights = tuple(W_BLOCK_EULERS[label] for label in BLOCK_LABELS)
    rem = list(counts)

    def backtrack(pos: int) -> None:
        if pos == total:
            result.append(tuple(current))
            return
        for idx in range(4):
            if rem[idx] > 0:
                rem[idx] -= 1
                current[pos] = weights[idx]
                backtrack(pos + 1)
                rem[idx] += 1

    backtrack(0)
    return result


def exact_colored_tree_count(m: int, r: int) -> int:
    """Exact count N_{m,r} of non-isomorphic weighted trees for (m, r)."""

    if not (isinstance(m, int) and not isinstance(m, bool) and m >= 1):
        raise ValueError("m must be a positive integer")
    if not (isinstance(r, int) and not isinstance(r, bool) and 0 <= r <= m):
        raise ValueError("r must satisfy 0 <= r <= m")
    if m > 3:
        raise ValueError("exact_colored_tree_count is restricted to m <= 3")
    counts = (m - r, r, r, m - r)
    labelings = _distinct_multiset_permutations(counts)
    unlabeled = enumerate_nonisomorphic_trees(2 * m)
    total = 0
    for edges in unlabeled:
        seen: set[tuple[Any, ...]] = set()
        for w in labelings:
            seen.add(canonical_weighted_tree(edges, w))
        total += len(seen)
    return total


def central_block_insertion_certificate(
    left_blocks: Sequence[int],
    inserted_block: int,
    right_blocks: Sequence[int],
    *,
    instance: Any | None = None,
) -> dict[str, Any]:
    """Certify the pure-Hurwitz slide ``L * W * R -> L * R * W`` in ``F_n x Z``.

    This realizes the algebraic step of Theorem B's inductive leaf attachment:
    because ``product(W) = t_delta`` is central, forward block exchange slides
    ``W`` past ``R`` without conjugating any factor of ``R``.
    """

    for symbol in left_blocks:
        _validate_symbol(symbol)
    _validate_symbol(inserted_block)
    for symbol in right_blocks:
        _validate_symbol(symbol)

    inst = instance or combined_instance()
    lengths = (
        len(inst.w1.factors),
        len(inst.w2.factors),
        len(inst.w3.factors),
        len(inst.w4.factors),
    )
    left_len = sum(lengths[s - 1] for s in left_blocks)
    inserted_len = lengths[inserted_block - 1]
    right_len = sum(lengths[s - 1] for s in right_blocks)

    source_word = tuple(left_blocks) + (inserted_block,) + tuple(right_blocks)
    target_word = tuple(left_blocks) + tuple(right_blocks) + (inserted_block,)
    source = block_word_to_factorization(source_word, instance=inst)
    target = block_word_to_factorization(target_word, instance=inst)

    builder = CertificateBuilder(
        source,
        inst.model,
        title=(
            f"Central-block insertion slide {source_word} -> {target_word}"
        ),
        metadata={
            "claim_status": "exact_external",
            "theorem": "Theorem B (central-block tree realization)",
            "left_blocks": list(left_blocks),
            "inserted_block": inserted_block,
            "right_blocks": list(right_blocks),
            "move_count_formula": "length(W) * length(R)",
            "global_conjugation_used": False,
            "indices": "zero-based",
        },
    )
    positions = block_exchange_forward_positions(
        inserted_len, right_len, offset=left_len
    )
    for pos in positions:
        builder.forward_hurwitz(pos)
    if not builder.current.equal(target, inst.model):
        raise AssertionError("central-block insertion slide missed target")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, inst.model)
    if replay.steps_checked != inserted_len * right_len or not replay.final.equal(
        target, inst.model
    ):
        raise AssertionError("central-block insertion certificate failed replay")
    return certificate


def verify_dual_tree_theorem_small_m(max_m: int = 3) -> dict[str, Any]:
    """Compute exact path counts, Cayley bounds, and tree counts for m <= 3."""

    if not (isinstance(max_m, int) and not isinstance(max_m, bool) and 1 <= max_m <= 3):
        raise ValueError("max_m must be an integer with 1 <= max_m <= 3")
    rows = []
    for m in range(1, max_m + 1):
        per_r = []
        for r in range(m + 1):
            paths = exact_colored_path_count(m, r)
            cayley = cayley_tree_lower_bound(m, r)
            trees = exact_colored_tree_count(m, r)
            if not (trees >= paths and trees >= cayley):
                raise AssertionError(
                    f"bound violated for m={m}, r={r}: trees={trees}, paths={paths}, cayley={cayley}"
                )
            per_r.append(
                {
                    "r": r,
                    "counts": [m - r, r, r, m - r],
                    "exact_paths": paths,
                    "cayley_lower_bound": cayley,
                    "exact_trees": trees,
                }
            )
        num, den = vandermonde_tree_lower_bound_fraction(m)
        rows.append(
            {
                "m": m,
                "old_linear_bound": m + 1,
                "total_exact_paths": sum(item["exact_paths"] for item in per_r),
                "total_cayley_lower_bound": sum(
                    item["cayley_lower_bound"] for item in per_r
                ),
                "vandermonde_lower_bound": [num, den],
                "vandermonde_lower_bound_ceil": (num + den - 1) // den,
                "total_exact_trees": sum(item["exact_trees"] for item in per_r),
                "per_r": per_r,
            }
        )
    return json.loads(json.dumps({"max_m": max_m, "cases": rows}, sort_keys=True))


def support_pi1_class(counts: tuple[int, int, int, int]) -> str | None:
    """Return the provable complement pi_1 class of a literal W-block side.

    Returns ``None`` only for ``supp == {1, 2}``, which is conservatively left
    undetermined so that all downstream counts remain strict lower bounds.
    """

    b1, b2, b3, b4 = counts
    if b4 > 0 or (b2 > 0 and b3 > 0):
        return "1"
    if b3 > 0:
        return "Z/2"
    if (b1 > 0 and b2 == 0) or (b1 == 0 and b2 > 0):
        return "Z^2"
    return None


def single_neck_es_formula(m: int) -> int:
    """Exact unordered (e, sigma) single-neck count across all trees in X_m."""

    if not (isinstance(m, int) and not isinstance(m, bool) and m >= 1):
        raise ValueError("m must be a positive integer")
    if m == 1:
        return 2
    return (5 * m * m - 2) // 2


def verify_single_neck_lattice_and_pi1(max_m: int = 8) -> dict[str, Any]:
    """Exhaustively check Theorem E's exact (e, sigma) count and pi_1 splits."""

    if not (isinstance(max_m, int) and not isinstance(max_m, bool) and 1 <= max_m <= 12):
        raise ValueError("max_m must be an integer with 1 <= max_m <= 12")
    rows = []
    for m in range(1, max_m + 1):
        ns_pairs: set[tuple[tuple[int, int], tuple[int, int]]] = set()
        pi1_by_ns: dict[
            tuple[tuple[int, int], tuple[int, int]], set[tuple[str, str]]
        ] = {}
        for r in range(m + 1):
            a = (m - r, r, r, m - r)
            for b1 in range(a[0] + 1):
                for b2 in range(a[1] + 1):
                    for b3 in range(a[2] + 1):
                        for b4 in range(a[3] + 1):
                            k = b1 + b2 + b3 + b4
                            if k == 0 or k == 2 * m:
                                continue
                            b = (b1, b2, b3, b4)
                            c = (a[0] - b1, a[1] - b2, a[2] - b3, a[3] - b4)
                            ns_b = (
                                4 * b1 + 6 * b2 + 16 * b3 + 18 * b4,
                                3 * b1 + 2 * b2 + 2 * b3 + b4,
                            )
                            ns_c = (22 * m - ns_b[0], 4 * m - ns_b[1])
                            pair = (ns_b, ns_c) if ns_b <= ns_c else (ns_c, ns_b)
                            ns_pairs.add(pair)
                            g_b = support_pi1_class(b)
                            g_c = support_pi1_class(c)
                            if g_b is not None and g_c is not None:
                                g_pair = (g_b, g_c) if g_b <= g_c else (g_c, g_b)
                                pi1_by_ns.setdefault(pair, set()).add(g_pair)
        expected = single_neck_es_formula(m)
        if len(ns_pairs) != expected:
            raise AssertionError(
                f"single-neck (e, sigma) count mismatch at m={m}: "
                f"{len(ns_pairs)} != {expected}"
            )
        extra_pi1 = sum(max(0, len(gs) - 1) for gs in pi1_by_ns.values())
        max_multiplicity = max((len(gs) for gs in pi1_by_ns.values()), default=1)
        rows.append(
            {
                "m": m,
                "d_mr_path_orbits": (m + 1) ** 2 - 2,
                "all_tree_es_orbits": len(ns_pairs),
                "formula_es_orbits": expected,
                "extra_provable_pi1_orbits": extra_pi1,
                "total_provable_single_neck_orbits": len(ns_pairs) + extra_pi1,
                "max_pi1_split_at_fixed_es": max_multiplicity,
            }
        )
    return json.loads(json.dumps({"max_m": max_m, "cases": rows}, sort_keys=True))
