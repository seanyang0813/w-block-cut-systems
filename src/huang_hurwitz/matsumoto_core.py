"""Finite two-path core graphs for the all-word monodromy subgroup theorem.

Input letters 1,2 denote b,d. Core-graph labels 1,2,3,4 denote b,c,d0,d1.
This checks finite graph properties; the interpretation as abstract subgroup
types and the ambient-conjugacy consequences are ordinary proofs.
"""

from itertools import product

from .free_group import reduce_letters

ALPHABET = (-2,-1,1,2)


def reduced_input(word):
    word = tuple(word)
    if any(type(a) is not int or abs(a) not in (1,2) for a in word):
        raise ValueError("b,d words require signed integer generators 1,2")
    return reduce_letters(word)


def strip_outer_b(word):
    w = reduced_input(word)
    left, right = 0,len(w)
    while left < right and abs(w[left]) == 1:
        left += 1
    while right > left and abs(w[right-1]) == 1:
        right -= 1
    return w[left:right]


def type_row(word):
    word = reduced_input(word)
    v = strip_outer_b(word)
    return core_row(word,v,d_index=2)


def core_row(word,v,*,d_index):
    """Build the same two-path witness for a parsed b,d or b,c,d input."""
    if not v:
        return {"word": list(word), "stripped_word": [], "core": None,
                "K_type": "H", "even_type": "F3", "virtual_Euler": -1}
    length = len(v)
    paths = [([0]+list(range(2,2+length-1))+[1]),
             ([0]+list(range(2+length-1,2+2*(length-1)))+[1])]
    edges = set()

    def add(x,label,y):
        edges.add((x,label,y))
        edges.add((y,-label,x))

    for point in (0,1):
        for label in (1,2):
            add(point,label,point)
    for which,path in enumerate(paths):
        for index,a in enumerate(v):
            label = (1 if a > 0 else -1)*(3+which if abs(a)==d_index else abs(a))
            add(path[index],label,path[index+1])
    vertices = list(range(2*length))
    adjacency = {x: [] for x in vertices}
    outgoing = {}
    for x,label,y in edges:
        if outgoing.setdefault((x,label),y) != y:
            raise AssertionError("two-path graph is not folded")
        if abs(label) in (3,4):
            adjacency[x].append(y)
    unseen, components = set(vertices),[]
    while unseen:
        todo, component = [min(unseen)],set()
        while todo:
            x = todo.pop()
            if x in component:
                continue
            component.add(x)
            todo.extend(adjacency[x])
        unseen -= component
        directed = sum(1 for x,label,y in edges if x in component and abs(label) in (3,4))
        components.append({"vertices": sorted(component),"rank": directed//2-len(component)+1})
    same = any(0 in row["vertices"] and 1 in row["vertices"] for row in components)
    ranks = [row["rank"] for row in components]
    if same and ranks == [1]:
        kind, even, chi = "H *_<a> H","F4 * Z2",-2
    elif not same and all(rank == 0 for rank in ranks):
        kind, even, chi = "H * H","F7",-3
    else:
        raise AssertionError("unexpected D-subgraph pattern")
    rank = len(edges)//2-len(vertices)+1
    if rank != 5:
        raise AssertionError("Q does not have rank five")
    return {"word": list(word),"stripped_word": list(v),
            "core": {"vertices": vertices,"paths": paths,"edges": [list(e) for e in sorted(edges)],
                     "rank_Q": rank,"D_components": components,"endpoints_same_D_component": same},
            "K_type": kind,"even_type": even,"virtual_Euler": chi}


def reduced_ball(bound):
    for n in range(bound+1):
        for word in product(ALPHABET,repeat=n):
            if all(a != -b for a,b in zip(word,word[1:])):
                yield word


def core_audit():
    rows = [type_row(word) for word in reduced_ball(6)]
    commutator = (2,1,2,-1,-2,1,-2,-1)
    stress = []
    for n,q in ((1,1),(2,2),(3,3),(-1,1),(-3,-3),(8,8)):
        power_d = (2 if n > 0 else -2,) * abs(n)
        w = commutator if q > 0 else tuple(-a for a in reversed(commutator))
        row = type_row(power_d + w*abs(q))
        row.update({"N": n,"q": q})
        if row["K_type"] != "H * H":
            raise AssertionError("collision stress word is not mixed")
        stress.append(row)
    counts = {kind: sum(row["K_type"] == kind for row in rows) for kind in ("H","H *_<a> H","H * H")}
    return {"schema": "huang-hurwitz/matsumoto-core-types/v1",
            "enumeration": {"alphabet": list(ALPHABET),"max_length": 6,"input_count": len(rows),
                            "pruning": "adjacent inverse pairs excluded: inputs are unique reduced free words",
                            "state_cap": None},
            "counts": counts,"rows": rows,"equal_profile_stress": stress,
            "scope": "Finite folded-graph witnesses and arithmetic, not a Hurwitz replay or proof by sampling.",
            "not_checked": ["the source-locked embedding theorem", "all-word subgroup interpretation by enumeration",
                            "Hurwitz sufficiency for words of the same group type", "boundary lift equality"],
            "claim_levels": {"finite_graphs": "exact_external","group_type_theorem": "exact_external",
                             "geometric_correspondence": "assumption"}}
