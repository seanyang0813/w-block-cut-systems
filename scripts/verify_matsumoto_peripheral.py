#!/usr/bin/env python3
"""Independent tuple-word and six-cone checks; no producer/model imports.

Only existing independent based/disk-Artin and free-word kernels are reused.
Closed-inner equalities are witnessed by reductions using the fixed
surface relator; no completeness claim about that reduction is needed.
"""

import json
from pathlib import Path
import runpy


ROOT = Path(__file__).resolve().parents[1]
PRIMITIVES = runpy.run_path(str(ROOT/"scripts/verify_matsumoto_boundary_kernel.py"))
ARTIN = runpy.run_path(str(ROOT/"scripts/replay_matsumoto_absorption.py"))["artin"]
red, inv, sub, compose, based, qred, project, same = (
    PRIMITIVES[k] for k in ("reduce", "inverse", "substitute", "compose", "action", "quotient", "project", "eq")
)
QB = ((1, 1), (1, 2), (2, -1), (3, -1))
ID4 = tuple((i,) for i in range(1, 5))
B = (1, -2, 3, -4, -1, 2, -3, 4)
CAP = ID4+((-1, 2, -3, 4),)
VECTORS = ((0, 0), (-1, 0), (1, 0), (0, 1))
conj = lambda g, w: red(g+w+inv(g))


def decode(value, rank):
    if not isinstance(value, list) or any(type(x) is not int or not 1 <= abs(x) <= rank for x in value):
        raise ValueError("malformed exact word")
    if red(value) != tuple(value):
        raise ValueError("nonreduced exact word")
    return tuple(value)


def qsub(value, images):
    return qred(sub(value, images))


def schreier(value):
    lookup = {(): 0}
    for i, w in enumerate(QB, 1):
        lookup[qred(w)], lookup[qred(inv(w))] = i, -i
    out, parity = [], 0
    for x in qred(value):
        term = qred(((1,) if parity else ())+(x,)+((-1,) if not parity else ()))
        if term not in lookup:
            raise ValueError("invalid Schreier term")
        if lookup[term]:
            out.append(lookup[term])
        parity ^= 1
    if parity:
        raise ValueError("odd orbifold word")
    return red(out)


def power(phi, n):
    out = ID4
    for _ in range(n):
        out = compose(out, phi)
    return out


def vector(w):
    return tuple(sum((1 if x > 0 else -1)*VECTORS[abs(x)-1][j] for x in w) for j in (0, 1))


def orbi_red(value):
    out = []
    for x in value:
        x = abs(x)
        if out and out[-1] == x:
            out.pop()
        else:
            out.append(x)
    return tuple(out)


def orbi_sub(value, images):
    return orbi_red(y for x in value for y in images[abs(x)-1])


def cover(value):
    if len(value)%2:
        raise ValueError("odd covering word")
    return red((1 if i%2 == 0 else -1)*abs(x) for i, x in enumerate(value) if abs(x) != 6)


def pointed_images(braid):
    out = tuple((i,) for i in range(1, 7))
    for x in braid:
        i = abs(x)
        gen = [(j,) for j in range(1, 7)]
        gen[i-1], gen[i] = ((i, i+1, i), (i,)) if x > 0 else ((i+1,), (i+1, i, i+1))
        out = tuple(orbi_sub(w, out) for w in gen)
    return tuple(sub(cover(orbi_red(out[i]+out[5])), CAP) for i in range(4))


def closed_reduce(value):
    # Each rule is a named use of B=1; a zero result proves the equality.
    rules = []
    for relator in (B, inv(B)):
        for i in range(8):
            cyc = relator[i:]+relator[:i]
            rules.extend((cyc[:n], inv(cyc[n:])) for n in range(5, 9))
    rules = sorted(set(rules), key=lambda x: (-len(x[0]), x[0]))
    value = red(value)
    while True:
        for i in range(len(value)):
            match = next(((a, b) for a, b in rules if value[i:i+len(a)] == a), None)
            if match is not None:
                a, b = match
                value = red(value[:i]+b+value[i+len(a):])
                break
        else:
            return value


def inner(phi):
    for row in sorted(phi, key=len, reverse=True):
        if len(row)%2:
            g = row[:len(row)//2]
            if phi == tuple(conj(g, (i,)) for i in range(1, 6)):
                return g
    raise ValueError("not a based inner action")


def verify(data):
    mu = ((1,), (3, 2), (-2, 4, -3, -1, -4))
    if mu != tuple(schreier(w) for w in ((1, 1), (2, 2), (-2, -1, 3)*2)):
        raise ValueError("incorrect peripheral rewriting")
    marking = ((1, 3), (4,), mu[0], mu[1])
    inverse_marking = ((3,), (-1, 3, 4), (-3, 1), (2,))
    if tuple(sub(w, marking) for w in inverse_marking) != ID4 or tuple(sub(w, inverse_marking) for w in marking) != ID4:
        raise ValueError("surface marking is not an actual free basis")
    comm = red(marking[0]+marking[1]+inv(marking[0])+inv(marking[1]))
    if red(mu[0]+mu[1]+mu[2]) != comm:
        raise ValueError("incorrect surface relation")
    mu3_new = sub(mu[2], inverse_marking)
    if red(x for x in mu3_new if abs(x) < 3) != (1, 2, -1, -2):
        raise ValueError("filling does not leave the torus presentation")

    source_actions, phis = [], []
    for name, braid in (("p", (1, 5)), ("q", (2, 4))):
        phi = based(braid)
        images = tuple(project(sub(w, phi)) for w in ((1,), (2,), (1, 2, 3)))
        source_actions.append({"name": name, "braid_word": list(braid), "X_Y_t_images": [list(x) for x in images]})
        # Exact Artin B3 action on X,Y,Z, not only its homology.
        xyz = ((1,), (2,), (-2, -1, 3))
        expected_xyz = ((1, 2, -1), (1,), xyz[2]) if name == "p" else ((1,), qred((2,)+xyz[2]+(-2,)), (2,))
        if tuple(qsub(w, images) for w in xyz) != expected_xyz:
            raise ValueError("not the claimed three-puncture Artin action")
        phis.append(tuple(schreier(qsub(w, images)) for w in QB))
    deck = tuple(schreier((3,)+w+(3,)) for w in QB)
    p, q = phis
    if compose(compose(p, q), p) != compose(compose(q, p), q) or power(compose(p, q), 3) != deck or power(deck, 2) != ID4:
        raise ValueError("braid/deck relations failed")
    actions = data.get("actions")
    if not isinstance(actions, list) or len(actions) != 3:
        raise ValueError("missing peripheral action")
    expected_actions = []
    for row, name, phi, permutation in zip(actions, ("p", "q", "deck"), (p, q, deck), ((2, 1, 3), (1, 3, 2), (1, 2, 3))):
        witnesses = row.get("peripheral_conjugacies")
        if not isinstance(witnesses, list) or len(witnesses) != 3:
            raise ValueError("missing positive peripheral witnesses")
        expected = []
        for i, (witness, target) in enumerate(zip(witnesses, permutation)):
            image = sub(mu[i], phi)
            c = decode(witness.get("conjugator"), 4)
            if conj(c, mu[target-1]) != image:
                raise ValueError("not a positive peripheral conjugacy")
            expected.append({"source": i+1, "target": target, "image": list(image), "conjugator": list(c)})
        columns = (vector(sub(marking[0], phi)), vector(sub(marking[1], phi)))
        matrix = [[columns[j][i] for j in (0, 1)] for i in (0, 1)]
        expected_actions.append({"name": name, "free_rank_four_images": [list(w) for w in phi], "peripheral_conjugacies": expected, "filled_matrix": matrix})
    same([x["filled_matrix"] for x in expected_actions], [[[1, 1], [0, 1]], [[1, 0], [-1, 1]], [[-1, 0], [0, -1]]])
    punctures = []
    supplied_punctures = data.get("filling", {}).get("source_peripherals")
    if not isinstance(supplied_punctures, list) or len(supplied_punctures) != 6:
        raise ValueError("missing source peripheral witnesses")
    for i in range(1, 7):
        x = (i,) if i < 6 else (-5, -4, -3, -2, -1)
        w = schreier(project(x+x))
        if vector(w) != (0, 0):
            raise ValueError("source peripheral not filled")
        target = (1, 2, 3, 3, 2, 1)[i-1]
        c = decode(supplied_punctures[i-1].get("positive_conjugator"), 4)
        if conj(c, mu[target-1]) != w:
            raise ValueError("incorrect source peripheral conjugacy")
        punctures.append({"source_puncture": i, "K_word": list(w), "filled_vector": [0, 0],
                          "target_peripheral": target, "positive_conjugator": list(c)})

    R = (1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    pushes, loops = [], []
    for i in range(2, 6):
        m = tuple(-j for j in range(i-1, 0, -1))
        tau = red(conj(m, R)+inv(R))
        gamma = inner(based(tau))
        if gamma != (i, -1):
            raise ValueError("wrong inner-loop sign convention")
        v = sub(cover(orbi_red(gamma)), CAP)
        phi = pointed_images(tau)
        residuals = [closed_reduce(red(w+inv(conj(v, (j,))))) for j, w in enumerate(phi, 1)]
        if any(residuals):
            raise ValueError("incorrect surface point-push loop")
        loops.append(v)
        pushes.append({"i": i, "transport": list(m), "braid_word": list(tau), "sphere_inner_loop": list(gamma),
                       "surface_loop": list(v), "pointed_automorphism": [list(w) for w in phi],
                       "closed_inner_residuals": [list(w) for w in residuals]})
    inverse_v = ((1, -2, 3, -4), (1, 1, -2, 3, -4), (2, 1, -2, 3, -4), (3, 1, -2, 3, -4))
    if tuple(sub(w, loops) for w in inverse_v) != ID4 or tuple(sub(w, inverse_v) for w in loops) != ID4:
        raise ValueError("point-push loops do not give the exact free-basis inverse")
    viq = tuple(schreier(project((i, -1))) for i in range(2, 6))
    projection = [list(vector(sub(w, viq))) for w in inverse_v]
    old = ((0, 0), (1, 0), (0, 1), (-2, 1))
    same(projection, [[a+b, b] for a, b in old])
    for source, row in zip(source_actions, expected_actions[:2]):
        for j, w in enumerate(pointed_images(tuple(source["braid_word"]))):
            left = [sum((1 if x > 0 else -1)*projection[abs(x)-1][i] for x in w) for i in (0, 1)]
            right = [sum(row["filled_matrix"][i][k]*projection[j][k] for k in (0, 1)) for i in (0, 1)]
            same(left, right)
    boundaries = (cover(tuple(range(1, 7))), cover((6,)+tuple(range(1, 7))+(6,)))
    if sub(boundaries[0], CAP) != B or sub(boundaries[1], CAP):
        raise ValueError("wrong boundary/marked-point convention")
    z, chain_boundary = (1, 2, 3, 4, 5)*6, (2, 3, 4, 5)*10
    square = red(R+R)
    right = red(z+z+inv(chain_boundary))
    if ARTIN(square) != ARTIN(right):
        raise ValueError("actual B6 single-cap chain identity failed")
    boundary_action = tuple(conj(B, (i,)) for i in range(1, 5))
    if pointed_images(z) != boundary_action or pointed_images(square) != boundary_action:
        raise ValueError("boundary unit or framing sign was lost")
    relator = red(square+inv(z))
    if pointed_images(relator) != ID4 or sum(1 if x > 0 else -1 for x in relator) != -10:
        raise ValueError("incorrect single-cap kernel relator")
    conjugates = []
    for i in range(1, 7):
        m = tuple(-j for j in range(i-1, 0, -1))
        value = conj(m, relator)
        gamma = inner(based(value))
        xi = (i,) if i < 6 else (-5, -4, -3, -2, -1)
        if gamma != xi+xi:
            raise ValueError("missing puncture-square normal generator")
        conjugates.append({"i": i, "transport": list(m), "braid_word": list(value), "sphere_inner_loop": list(gamma)})
    expected = {
        "schema": "huang-hurwitz/matsumoto-peripheral-pointed/v2", "relation_registry": "matsumoto-elliptic-marking/v2",
        "orbifold": {"presentation": "<X,Y,Z | (XYZ)^2=1>", "Z_in_X_Y_t": [-2, -1, 3], "t_in_X_Y_Z": [1, 2, 3],
                     "sphere_sixth_image": list(project((-5, -4, -3, -2, -1))), "odd_generators": ["X", "Y", "Z", "t"],
                     "euler_characteristic": [-3, 2], "even_cover_euler_characteristic": -3, "even_cover_genus": 1, "even_cover_punctures": 3},
        "even_basis_in_Q": [list(w) for w in QB],
        "surface_marking": {"h1_h2_mu1_mu2": [list(w) for w in marking], "old_basis_in_marking": [list(w) for w in inverse_marking],
                            "positive_peripherals": [list(w) for w in mu], "peripheral_product_equals_handle_commutator": list(comm),
                            "mu3_in_marking": list(mu3_new)},
        "source_Q_actions": source_actions, "actions": expected_actions,
        "filling": {"free_basis_vectors": [list(w) for w in VECTORS], "source_peripherals": punctures,
                    "cover_a1_a2_a3_a4_vectors": projection, "previous_vanishing_quotient_vectors": [list(w) for w in old],
                    "change_from_previous_coordinates": [[1, 1], [0, 1]],
                    "group_quotient_proof": "In the exact free basis (h1,h2,mu1,mu2), killing the three peripherals leaves precisely [h1,h2]=1, hence Z^2, not just its abelianization."},
        "pointed": {"R_braid_word": list(R), "lifted_boundaries": [list(w) for w in boundaries], "cap_a5": [-1, 2, -3, 4],
                    "remaining_boundary": list(B), "pushes": pushes, "cover_basis_in_push_basis": [list(w) for w in inverse_v]},
        "single_cap_kernel": {"full_twist": list(z), "chain_four_boundary_twist": list(chain_boundary),
                              "R_square": list(square), "raw_identity_right": list(right), "kernel_relator": list(relator), "exponent_sum": -10,
                              "positive_boundary_action": [list(w) for w in boundary_action], "puncture_square_conjugates": conjugates,
                              "deduction_scope": "The normal-closure kernel and mapping-class presentations use the ordinary covering/Birman/central-extension proof, not only these fixed-word identities."},
        "claim_levels": {"finite_word_and_action_checks": "exact_external", "ordinary_geometric_deductions": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_ELLIPTIC_QUOTIENT_AND_POINTED_STABILIZER.md",
        "not_claimed": ["a complete Lean formalization", "surjectivity onto the full two-boundary mapping class group",
                        "a canonical universal-elliptic-family interpretation", "classification of arbitrary factorwise section lifts",
                        "a smooth-total-space classification or an ambient neck theorem"],
        "scope": "Finite peripheral/free-basis/point-push checks. Covering and Birman exact sequences, full stabilizer deductions and geometric correspondence remain ordinary proofs.",
    }
    same(data, expected)
    return {"positive_peripheral_conjugacies": 9, "surface_pushes": 4, "filled_source_punctures": 6}


if __name__ == "__main__":
    with (ROOT/"search/matsumoto_peripheral.json").open() as handle:
        print("PASS independent peripheral marking, filling and pointed-loop audit:", verify(json.load(handle)))
    print("Scope: finite exact word/action checks; the full stabilizer and geometric deductions remain ordinary proofs.")
