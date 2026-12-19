"""Complete actual four-push image: lower normal form and integral top kernel."""
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import prod
from pathlib import Path
import json
import sympy as sp
from sympy import ZZ
from sympy.matrices.normalforms import hermite_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.normalforms import smith_normal_decomp

from .class_two_groupoid import ia_coordinates
from .matsumoto_integral_three import decode, comm, conj, top, combine, ints
from .integral_lattice_witness import integer_preimages

ROOT = Path(__file__).resolve().parents[2]
SIGNED = tuple(x for i in range(1, 5) for x in (i, -i))


def integral_basis(a):
    a = sp.Matrix(a.rows, a.cols, [int(x) for x in a])
    rows, cols = list(a.T.rref()[1]), list(a.rref()[1])
    minor = a[rows, cols]
    h = hermite_normal_form(a[rows, :], D=abs(int(minor.det())))
    b = a[:, cols]*minor.inv()*h
    pre, inside = integer_preimages(a, b), h.inv()*a[rows, :]
    if a*pre != b or b*inside != a or any(x.q != 1 for x in inside):
        raise ValueError("integer basis containments failed")
    return b, rows, h.inv(), pre, inside


@lru_cache(maxsize=1)
def build():
    path = ROOT / "search/matsumoto_degree_three.json"
    data = json.loads(path.read_text())
    pushes = tuple(decode(x["state"]) for x in data["primitives"][5:9])
    lower = tuple(p.project_two() for p in pushes)
    differences = [sp.Matrix(p.linear)-sp.eye(5) for p in lower]
    if any(a*b != sp.zeros(5) for a in differences for b in differences):
        raise ValueError("linear quotient is not additive")
    linear = sp.Matrix.hstack(*(sp.Matrix(list(a)) for a in differences))
    lr = list(linear.T.rref()[1])
    pairs = list(combinations(range(4), 2))
    pair_states = [comm(pushes[i], pushes[j]) for i, j in pairs]
    central = sp.Matrix.hstack(*(sp.Matrix(ia_coordinates(s.project_two())) for s in pair_states))
    cr = list(central.T.rref()[1])
    if len(lr) != 4 or len(cr) != 6:
        raise ValueError("free class-two normal-form independence failed")
    origins = [{"left": i, "right_pair": [j, k],
                "vector": list(top(comm(pushes[i], pair_states[pairs.index((j, k))])))}
               for i in range(4) for j, k in pairs]
    from .matsumoto_integral_three import top_state
    states = [top_state(tuple(o["vector"])) for o in origins]
    rounds = []
    for position in range(8):
        inputs = sp.Matrix.hstack(*(sp.Matrix(top(s)) for s in states))
        basis, rows, inverse, pre, inside = integral_basis(inputs)
        actual = [combine(states, [int(x) for x in pre[:, j]]) for j in range(basis.cols)]
        missing, actions, seen = [], [], set()
        for letter in SIGNED:
            q = pushes[letter-1] if letter > 0 else pushes[-letter-1].inverse()
            cols, valid = [], True
            for j, state in enumerate(actual):
                acted = conj(q, state)
                v = sp.Matrix(top(acted))
                co = inverse*v[rows, :]
                if basis*co != v or any(x.q != 1 for x in co):
                    valid = False
                    key = top(acted)
                    if key not in seen:
                        seen.add(key)
                        missing.append((letter, j, acted))
                cols.append(co)
            if valid:
                actions.append({"generator": letter, "matrix": ints(sp.Matrix.hstack(*cols))})
        minor = basis[rows, :]
        if any(minor[i, j] for i in range(minor.rows) for j in range(i)):
            raise ValueError("basis minor is not triangular")
        rounds.append({"position": position, "operation": "actual-push-integral-orbit-closure",
                       "basis": ints(basis), "basis_from_inputs": ints(pre), "inputs_from_basis": ints(inside),
                       "pivot_rows": rows, "minor_determinant": prod(int(minor[i, i]) for i in range(minor.rows)),
                       "stable": not missing, "signed_actions": actions,
                       "next_inputs": [{"generator": i, "basis_index": j} for i, j, s in missing]})
        if not missing:
            break
        states = actual+[s for i, j, s in missing]
    else:
        raise ValueError("unfinished push kernel closure")
    if basis.cols != 30:
        raise ValueError("unexpected push top-kernel rank")
    positive = [sp.Matrix(row["matrix"])-sp.eye(30) for row in actions if row["generator"] > 0]
    if any(a*b != sp.zeros(30) for a in positive for b in positive):
        raise ValueError("fifth lower-central term did not vanish")
    brackets = sp.Matrix.hstack(*positive)
    diagonal, left, right = (x.to_Matrix() for x in smith_normal_decomp(DomainMatrix.from_Matrix(brackets).convert_to(ZZ)))
    if [abs(int(diagonal[i, i])) for i in range(30)] != [1]*10+[0]*20:
        raise ValueError("fourth lower-central lattice is not primitive rank ten")
    completion = left.inv()
    c = completion[:, :10]
    pre = right[:, :10]*sp.diag(*(1/diagonal[i, i] for i in range(10)))
    inside = left[:10, :]*brackets
    if brackets*pre != c or c*inside != brackets:
        raise ValueError("fourth lower-central containments failed")
    return {"schema": "huang-hurwitz/matsumoto-push-kernel/v1", "relation_registry": "actual-push-nilpotent-images/v1",
            "input_sha256": sha256(path.read_bytes()).hexdigest(),
            "lower": {"position": 0, "operation": "free-class-two-push-presentation",
                      "input": {"primitive_letters": [6, 7, 8, 9]},
                      "output": {"linear_columns": ints(linear), "linear_rows": lr, "linear_minor_determinant": int(linear[lr, :].det()),
                                 "commutator_columns": ints(central), "commutator_rows": cr,
                                 "commutator_minor_determinant": int(central[cr, :].det())}, "checker": True},
            "origins": origins, "rounds": rounds,
            "graded": {"position": 0, "operation": "primitive-fourth-lower-central-lattice",
                       "input": {"positive_generators": [1, 2, 3, 4]},
                       "output": {"completion": ints(completion), "inverse": ints(left),
                                  "basis_from_brackets": ints(pre), "brackets_from_basis": ints(inside)}, "checker": True},
            "lower_central_ranks": [4, 6, 20, 10], "nilpotency_class": 4,
            "claim_levels": {"complete_actual_push_images": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_COMPLETE_PUSH_IMAGE.md",
            "scope": "The images of the four specified actual pushes at framed classes two and three, not the full geometric push group.",
            "not_claimed": ["This presentation for the untruncated push group", "A full ambient normalizer classification",
                            "Hurwitz or sectioned-fibration equivalence", "A full Lean formalization or novelty"]}
