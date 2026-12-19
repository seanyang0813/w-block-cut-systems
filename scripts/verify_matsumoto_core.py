#!/usr/bin/env python3
"""Independent finite core-graph checker, with no generator/project imports.

Validates the entire labelled graph from its two source paths, foldedness,
cycle ranks and D-only connectivity. The all-word identification with the
actual monodromy subgroup is an ordinary proof, not a finite search result.
"""

from itertools import product
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
ALPHABET = (-2,-1,1,2)


def word(value,rank=2):
    if not isinstance(value,list) or any(type(a) is not int or not 1<=abs(a)<=rank for a in value):
        raise ValueError("invalid free word")
    if any(a == -b for a,b in zip(value,value[1:])):
        raise ValueError("input is not reduced")
    return tuple(value)


def reduce_word(letters):
    result = []
    for a in letters:
        if result and result[-1] == -a:
            result.pop()
        else:
            result.append(a)
    return tuple(result)


def components(vertices,edges,only_D):
    adjacency = {x:set() for x in vertices}
    for x,label,y in edges:
        if not only_D or abs(label) in (3,4):
            adjacency[x].add(y)
    remaining,answer = set(vertices),[]
    while remaining:
        reached,frontier = set(),{min(remaining)}
        while frontier:
            reached |= frontier
            frontier = {y for x in frontier for y in adjacency[x]} - reached
        remaining -= reached
        count = sum(1 for x,label,y in edges if x in reached and (not only_D or abs(label) in (3,4)))
        answer.append({"vertices":sorted(reached),"rank":count//2-len(reached)+1})
    return answer


def check_row(row,expected_word,*,rank=2,d_index=2):
    if not isinstance(row,dict) or word(row.get("word"),rank) != expected_word:
        raise ValueError("incorrect input row")
    stripped = list(expected_word)
    while stripped and abs(stripped[0]) != d_index:
        stripped.pop(0)
    while stripped and abs(stripped[-1]) != d_index:
        stripped.pop()
    if word(row.get("stripped_word"),rank) != tuple(stripped):
        raise ValueError("incorrect double-coset representative")
    if not stripped:
        if row.get("core") is not None:
            raise ValueError("empty case has an unexpected core")
        expected = "H","F3",-1
    else:
        core = row.get("core")
        if not isinstance(core,dict):
            raise ValueError("missing core")
        vertices = core.get("vertices")
        size = 2*len(stripped)
        if vertices != list(range(size)) or any(type(x) is not int for x in vertices):
            raise ValueError("incorrect vertices")
        paths = core.get("paths")
        if not isinstance(paths,list) or len(paths) != 2:
            raise ValueError("incorrect path count")
        interior = []
        for path in paths:
            if (not isinstance(path,list) or len(path) != len(stripped)+1 or
                    any(type(x) is not int or x not in vertices for x in path) or path[0] != 0 or path[-1] != 1):
                raise ValueError("incorrect path endpoints or length")
            interior.extend(path[1:-1])
        if len(interior) != len(set(interior)) or set(interior) != set(range(2,size)):
            raise ValueError("path interiors are not disjoint")
        expected_edges = set()
        for point in (0,1):
            for label in (1,2):
                expected_edges |= {(point,label,point),(point,-label,point)}
        for which,path in enumerate(paths):
            for i,a in enumerate(stripped):
                label = (1 if a > 0 else -1)*(3+which if abs(a)==d_index else abs(a))
                x,y = path[i:i+2]
                expected_edges |= {(x,label,y),(y,-label,x)}
        data_edges = core.get("edges")
        if not isinstance(data_edges,list):
            raise ValueError("missing edges")
        edges = set()
        for edge in data_edges:
            if not isinstance(edge,list) or len(edge) != 3 or any(type(x) is not int for x in edge):
                raise ValueError("malformed edge")
            if tuple(edge) in edges:
                raise ValueError("duplicate directed edge")
            edges.add(tuple(edge))
        if edges != expected_edges:
            raise ValueError("edges do not match the source-labelled paths")
        outgoing = [(x,label) for x,label,y in edges]
        if len(outgoing) != len(set(outgoing)):
            raise ValueError("graph is not folded")
        whole = components(vertices,edges,False)
        if len(whole) != 1 or whole[0]["rank"] != 5 or type(core.get("rank_Q")) is not int or core["rank_Q"] != 5:
            raise ValueError("incorrect full graph rank")
        dparts = components(vertices,edges,True)
        if core.get("D_components") != dparts:
            raise ValueError("incorrect D-components")
        if any(type(part.get("rank")) is not int or any(type(v) is not int for v in part["vertices"]) for part in core["D_components"]):
            raise ValueError("malformed D-component arithmetic")
        same = any(0 in part["vertices"] and 1 in part["vertices"] for part in dparts)
        if type(core.get("endpoints_same_D_component")) is not bool or core["endpoints_same_D_component"] != same:
            raise ValueError("incorrect D-connectivity flag")
        if same and [part["rank"] for part in dparts] == [1]:
            expected = "H *_<a> H","F4 * Z2",-2
        elif not same and all(part["rank"] == 0 for part in dparts):
            expected = "H * H","F7",-3
        else:
            raise ValueError("unexpected graph type: theorem needs reassessment")
    if (row.get("K_type"),row.get("even_type"),row.get("virtual_Euler")) != expected or type(row.get("virtual_Euler")) is not int:
        raise ValueError("incorrect interpreted type or Euler characteristic")
    return expected[0]


def verify(data):
    if not isinstance(data,dict) or data.get("schema") != "huang-hurwitz/matsumoto-core-types/v1":
        raise ValueError("unknown core schema")
    meta = data.get("enumeration",{})
    if (meta.get("alphabet") != list(ALPHABET) or any(type(x) is not int for x in meta["alphabet"])
            or type(meta.get("max_length")) is not int or meta["max_length"] != 6
            or type(meta.get("input_count")) is not int or meta["input_count"] != 1457
            or meta.get("state_cap") is not None
            or meta.get("pruning") != "adjacent inverse pairs excluded: inputs are unique reduced free words"):
        raise ValueError("incorrect enumeration")
    inputs = [w for n in range(7) for w in product(ALPHABET,repeat=n) if all(a != -b for a,b in zip(w,w[1:]))]
    rows = data.get("rows")
    if not isinstance(rows,list) or len(rows) != len(inputs):
        raise ValueError("incorrect grid length")
    counts = {name:0 for name in ("H","H *_<a> H","H * H")}
    for row,w in zip(rows,inputs):
        counts[check_row(row,w)] += 1
    if data.get("counts") != counts or any(type(v) is not int for v in data["counts"].values()):
        raise ValueError("incorrect counts")
    stress = data.get("equal_profile_stress")
    params = ((1,1),(2,2),(3,3),(-1,1),(-3,-3),(8,8))
    if not isinstance(stress,list) or len(stress) != len(params):
        raise ValueError("incorrect stress table")
    commutator = (2,1,2,-1,-2,1,-2,-1)
    for row,(n,q) in zip(stress,params):
        if type(row.get("N")) is not int or type(row.get("q")) is not int or (row["N"],row["q"]) != (n,q):
            raise ValueError("incorrect stress powers")
        base = (2 if n > 0 else -2,)*abs(n)
        w = commutator if q > 0 else tuple(-a for a in reversed(commutator))
        full = reduce_word(base + w*abs(q))
        if check_row(row,full) != "H * H":
            raise ValueError("stress case is not mixed")
    return len(rows),counts


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/"search/matsumoto_core_types.json"
    rows,counts = verify(json.loads(path.read_text()))
    print(f"PASS {rows} reduced words and six stress graphs: {counts}")
    print("Scope: finite graph witnesses; the all-word monodromy classification requires its ordinary proof")


if __name__ == "__main__":
    main()
