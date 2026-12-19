#!/usr/bin/env python3
"""Finite module/cover controls for an ordinary non-FP2 theorem.

No search/producer imports. These finite calculations do NOT prove
the infinite homology calculation, which is in the accompanying report.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
N = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_marked_normal_form.py"))
ARTIFACT = ROOT / "search/matsumoto_finiteness.json"
PDF = ROOT / "papers/loeh_2019_group_cohomology.pdf"
PDF_SHA = "d4f2d819bfa85c57277db74bf749d05f03e85833c76e89eab99127f077d2cd76"
ALPHABET = (1, -1, 2, -2, 3)


def qnormal(word):
    """Syllables in F(a,b)*C2(c), not the marked factor group itself."""
    try:
        word = tuple(word)
    except TypeError as error:
        raise ValueError("expected a finite signed word") from error
    syllables = []
    for x in word:
        if type(x) is not int or not 1 <= abs(x) <= 3:
            raise ValueError("expected signed a,b,c letters")
        tag, value = (1, ()) if abs(x) == 3 else (0, (x,))
        if syllables and syllables[-1][0] == tag:
            old = syllables.pop()[1]
            if tag:
                continue
            value = N["red"](old + value)
        if tag or value:
            syllables.append((tag, value))
    return tuple(x for tag, value in syllables for x in ((3,) if tag else value))


def qball(radius):
    if type(radius) is not int or radius < 0:
        raise ValueError("expected a nonnegative exact radius")
    layer, result = [()], [()]
    for _ in range(radius):
        layer = [w + (x,) for w in layer for x in ALPHABET
                 if not w or (x != -w[-1] and not x == w[-1] == 3)]
        result.extend(layer)
    return tuple(result)


def graph_control(radius):
    """The induced finite Schreier subgraph, never a finite-group model."""
    vertices = qball(radius)
    available = set(vertices)
    edges = tuple((v, x, qnormal(v + (x,))) for v in vertices
                  for x in (1, 2, 3) if qnormal(v + (x,)) in available)
    parent = {v: v for v in vertices}

    def root(v):
        while v != parent[v]:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    # In each c-two-gon retain the edge from the representative NOT
    # ending in c. All other edges must form a connected tree.
    cycles, tree_edges = [], 0
    for v, x, end in edges:
        if x == 3 and v and v[-1] == 3:
            cycles.append(end)
            continue
        a, b = root(v), root(end)
        if a == b:
            raise ValueError("collapsed Schreier graph contains a cycle")
        parent[a] = b
        tree_edges += 1
    if len({root(v) for v in vertices}) != 1 or tree_edges != len(vertices)-1:
        raise ValueError("collapsed Schreier graph is not a tree")
    edge_set = {(v, x) for v, x, _ in edges}
    supports = []
    for v in cycles:
        end = qnormal(v + (3,))
        if (v, 3) not in edge_set or (end, 3) not in edge_set or qnormal(end + (3,)) != v:
            raise ValueError("a claimed c-two-gon is not a cycle")
        supports.extend(((v, 3), (end, 3)))
    if len(set(supports)) != 2*len(cycles):
        raise ValueError("c-two-gon basis has overlapping edge supports")
    rank = len(edges)-len(vertices)+1
    if rank != len(cycles) or rank != (4**radius-1)//3:
        raise ValueError("finite cycle-rank formula failed")
    return {"radius": radius, "vertices": len(vertices), "directed_positive_edges": len(edges),
            "tree_edges_after_collapse": tree_edges, "cycle_rank_Z_and_F2": rank,
            "basis_two_gons": len(cycles), "independent_disjoint_supports": True,
            "ordered_edges_sha256": sha256(canonical(edges).encode()).hexdigest()}


def factor_label(e_word):
    core, tail = N["split_core"](e_word)
    if tail or not core or len(core) % 2 != 1 or core != tuple(reversed(core)):
        raise ValueError("not a nonidentity core involution")
    return core[len(core)//2]


def source_label(word, actions):
    e, f = N["right_sweep"](tuple(word) + (4,) + N["inv"](word), actions)
    if f:
        raise ValueError("conjugated involution has a free suffix")
    return factor_label(e)


def canonical(data):
    return json.dumps(data, indent=2, sort_keys=True, allow_nan=False) + "\n"


@lru_cache(maxsize=1)
def _baseline():
    if PDF.exists() and sha256(PDF.read_bytes()).hexdigest() != PDF_SHA:
        raise ValueError("group homology primary source changed")
    prior = N["expected"]()
    actions = {row["input"]["source_letter"]: tuple(map(tuple, row["output"]["E_images"]))
               for row in prior["steps"] if row["operation"] == "direct-raw-conjugation-action"}
    rows = []

    def record(name, before, after):
        rows.append({"position": len(rows), "operation": name, "input": before,
                     "output": after, "checker": True})

    # A bounded consistency check for the ACTUAL action on conjugacy
    # classes. The full permutation-module identification is proved
    # from the whole centralizer and core theorems, not from this table.
    labels = {w: source_label(w, actions) for w in qball(4)}
    if len(set(labels.values())) != len(labels):
        raise ValueError("distinct Q indices collide in the tested core classes")
    checks = 0
    for w in qball(3):
        e, _ = N["right_sweep"](w + (4,) + N["inv"](w), actions)
        for x in (1, -1, 2, -2, 3, -3):
            label = factor_label(N["map_word"](e, actions[x], 6))
            if label != labels[qnormal((x,) + w)]:
                raise ValueError("actual factor-class transport disagrees with Q action")
            checks += 1
    c2 = N["map_word"](N["map_word"]((1,), actions[3], 6), actions[3], 6)
    if c2 == (1,) or factor_label(c2) != factor_label((1,)):
        raise ValueError("c² must fix the class, not the chosen involution")
    record("actual-source-conjugacy-class-module-window", {"index_radius": 4, "action_radius": 3},
           {"distinct_indices": len(labels), "signed_source_transports": checks,
            "c_squared_fixes_base_class": True, "c_squared_fixes_base_involution": False,
            "all_word_module_identification_formalized": False})

    for radius in range(7):
        record("finite-schreier-graph-cycle-basis", {"radius": radius}, graph_control(radius))

    # The raw extension has an integral character t with t(j)=1,
    # t(a)=t(b)=t(c)=0. This is NOT exp/15: subtract the free-suffix
    # charge first. An explicit negative control catches that shortcut.
    inputs = ((), (1,), (4,), (-4,), (4, 4), (1, 4, -1, -4), (3,), (1, 2, 3, 4),
              (3, 4, -3), (4, 1, 4, -1))
    cases = []
    for w in inputs:
        value = N["encoded"](w, actions)
        t = sum(1 if x > 0 else -1 for x in w if abs(x) == 4)
        charge = sum((1 if x > 0 else -1)*(1, 1, 12, 15)[abs(x)-1] for x in w)
        f_charge = sum((1 if x > 0 else -1)*(1, 1, 12)[abs(x)-1] for x in value["free"])
        if charge-f_charge != 15*t or t != len(value["core"])+2*value["central_power"]:
            raise ValueError("raw pullback character or parity condition failed")
        cases.append({"word": w, "t": t, "core_parity": len(value["core"]) % 2,
                      "central_power": value["central_power"]})
    raw_a = next(row["input"]["raw_word"] for row in prior["steps"]
                 if row["operation"] == "direct-raw-conjugation-action"
                 and row["input"]["source_letter"] == 1)
    a_charge = sum(1 if x > 0 else -1 for x in raw_a)
    if a_charge != 1 or a_charge % 15 == 0:
        raise ValueError("raw charge negative control failed")
    record("raw-central-pullback-character-controls", {"signed_source_inputs": inputs},
           {"cases": cases, "exp_a_not_divisible_by_15": True,
            "central_generator_t": 2, "complete_extension_identification_formalized": False})
    return {"schema": "huang-hurwitz/matsumoto-finiteness-controls/v1",
            "relation_registry": "matsumoto-finiteness-controls/v1",
            "external_source": {"path": str(PDF.relative_to(ROOT)), "sha256": PDF_SHA},
            "scope": {"finite_module_and_cover_controls": True,
                      "infinite_homology_and_non_FP2_formalized": False,
                      "new_elementary_Hurwitz_certificate": False,
                      "Hurwitz_or_fibration_classification": False,
                      "finite_graphs_are_full_group_models": False}, "steps": rows}


def expected():
    return json.loads(canonical(_baseline()))


def verify(data):
    if canonical(data) != canonical(_baseline()):
        raise ValueError("finiteness module/cover audit mismatch")
    return len(data["steps"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        ARTIFACT.write_text(canonical(expected()))
    count = verify(json.loads(ARTIFACT.read_text()))
    print(f"PASS independent finiteness controls: {count} operations; Schreier graph radii0..6")
    print("Scope: finite module/cover controls only; infinite homology and non-FP2 remain ordinary proofs.")


if __name__ == "__main__":
    main()
