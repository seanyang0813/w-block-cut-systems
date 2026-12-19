"""Exact peripheral marking and one-point surjectivity controls.

The JSON is a finite word/action audit, not a Hurwitz certificate or a
formal proof of the covering, Birman, or geometric deductions.
"""

from copy import deepcopy
from functools import lru_cache

from .boundary_lift import _inner_conjugator
from .braid import ArtinBraidModel
from .certificate import certificate_json
from .free_group import FreeGroupAutomorphism, FreeWord
from .matsumoto_boundary_kernel import even_schreier, quotient_image, quotient_reduce, sphere_action
from .pointed_outer import (
    BOUNDARY_WORD, PointedOuterAutomorphismModel, lift_even_orbifold_word,
    reduce_closed_surface_word,
)


SCHEMA = "huang-hurwitz/matsumoto-peripheral-pointed/v2"
REGISTRY = "matsumoto-elliptic-marking/v2"
RAW = ArtinBraidModel(6)
Q_BASIS = ((1, 1), (1, 2), (2, -1), (3, -1))
FILL = ((0, 0), (-1, 0), (1, 0), (0, 1))


def word(letters):
    return FreeWord.from_letters(letters)


def q_substitute(value, images):
    return quotient_reduce(word(value).substitute(tuple(word(x) for x in images)).letters)


def power(phi, n):
    if type(n) is not int or n < 0:
        raise ValueError("expected a nonnegative power")
    result = FreeGroupAutomorphism.identity(phi.rank)
    for _ in range(n):
        result = result.compose(phi)
    return result


def fill_vector(value):
    if any(type(x) is not int or not 1 <= abs(x) <= 4 for x in value):
        raise ValueError("expected a free rank-four word")
    return tuple(sum((1 if x > 0 else -1)*FILL[abs(x)-1][j] for x in value) for j in (0, 1))


def positive_conjugator(value, target):
    """Find C with value=C target C^-1, without permitting inversion."""
    if not isinstance(value, FreeWord) or not isinstance(target, FreeWord):
        raise ValueError("expected reduced free words")
    def cyclic(w):
        g, r = (), w.letters
        while len(r) > 1 and r[0] == -r[-1]:
            g, r = g+(r[0],), r[1:-1]
        return word(g), r
    g, r = cyclic(value)
    h, t = cyclic(target)
    for k in range(max(1, len(t))):
        if r == t[k:]+t[:k]:
            result = g*word(t[:k]).inverse()*h.inverse()
            if result*target*result.inverse() != value:
                raise AssertionError("incorrect positive conjugacy witness")
            return result
    raise ValueError("not positively conjugate")


def cover_rewrite(value):
    """Even C2-meridian word in the five-generator cover basis."""
    if any(type(x) is not int or not 1 <= abs(x) <= 6 for x in value) or len(value)%2:
        raise ValueError("expected an even six-cone meridian word")
    return word((1 if i%2 == 0 else -1)*abs(x) for i, x in enumerate(value) if abs(x) < 6)


@lru_cache(maxsize=1)
def _audit_cached():
    f = tuple(FreeWord.generator(i) for i in range(1, 5))
    mu = tuple(even_schreier(w) for w in ((1, 1), (2, 2), (-2, -1, 3, -2, -1, 3)))
    h1, h2 = f[0]*f[2], f[3]
    marking = (h1, h2, mu[0], mu[1])
    inverse_marking = tuple(word(w) for w in ((3,), (-1, 3, 4), (-3, 1), (2,)))
    if not all(x.substitute(inverse_marking) == f[i] for i, x in enumerate(marking)):
        raise AssertionError("surface marking lacks a left inverse")
    if not all(x.substitute(marking) == f[i] for i, x in enumerate(inverse_marking)):
        raise AssertionError("surface marking lacks a right inverse")
    comm = h1*h2*h1.inverse()*h2.inverse()
    if mu[0]*mu[1]*mu[2] != comm:
        raise AssertionError("peripheral surface relation failed")

    actions = []
    for name, braid in (("p", RAW.word(1, 5)), ("q", RAW.word(2, 4))):
        sphere = sphere_action(braid)
        images = tuple(quotient_image(word(w).substitute(sphere).letters) for w in ((1,), (2,), (1, 2, 3)))
        phi = FreeGroupAutomorphism(tuple(even_schreier(q_substitute(w, images)) for w in Q_BASIS))
        actions.append((name, braid, images, phi))
    deck = FreeGroupAutomorphism(tuple(even_schreier((3,)+w+(3,)) for w in Q_BASIS))
    pa, qa = actions[0][3], actions[1][3]
    if pa.compose(qa).compose(pa) != qa.compose(pa).compose(qa):
        raise AssertionError("quotient braid action failed")
    if power(pa.compose(qa), 3) != deck or power(deck, 2) != FreeGroupAutomorphism.identity(4):
        raise AssertionError("central deck action failed")
    action_rows = []
    for name, phi, permutation in (("p", pa, (2, 1, 3)), ("q", qa, (1, 3, 2)), ("deck", deck, (1, 2, 3))):
        witnesses = []
        for i, target in enumerate(permutation):
            image = phi.apply(mu[i])
            c = positive_conjugator(image, mu[target-1])
            witnesses.append({"source": i+1, "target": target, "image": list(image.letters), "conjugator": list(c.letters)})
        cols = (fill_vector(phi.apply(h1).letters), fill_vector(phi.apply(h2).letters))
        matrix = [[cols[j][i] for j in (0, 1)] for i in (0, 1)]
        action_rows.append({"name": name, "free_rank_four_images": [list(x.letters) for x in phi.images],
                            "peripheral_conjugacies": witnesses, "filled_matrix": matrix})

    sphere_to_Q = quotient_image((-5, -4, -3, -2, -1))
    if sphere_to_Q != (1,):
        raise AssertionError("sixth meridian image failed")
    punctures = []
    for i in range(1, 7):
        xi = (i,) if i < 6 else (-5, -4, -3, -2, -1)
        image = even_schreier(quotient_image(xi+xi))
        vector = fill_vector(image.letters)
        if vector != (0, 0):
            raise AssertionError("a filled source puncture survived")
        target = (1, 2, 3, 3, 2, 1)[i-1]
        c = positive_conjugator(image, mu[target-1])
        punctures.append({"source_puncture": i, "K_word": list(image.letters), "filled_vector": list(vector),
                          "target_peripheral": target, "positive_conjugator": list(c.letters)})

    model = PointedOuterAutomorphismModel()
    R = RAW.word(1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    pushes = []
    v = []
    for i in range(2, 6):
        m = RAW.word(*tuple(-k for k in range(i-1, 0, -1)))
        rho = m.multiply(R).multiply(m.inverse())
        tau = rho.multiply(R.inverse())
        gamma = tuple(_inner_conjugator(tau))
        if gamma != (i, -1):
            raise AssertionError("wrong point-push convention")
        vi = lift_even_orbifold_word(gamma)
        if not model.closed_inner_conjugator_matches(tau, vi):
            raise AssertionError("asserted surface push is incorrect")
        automorphism = model.automorphism(tau)
        residuals = [reduce_closed_surface_word(image*(vi*f[j]*vi.inverse()).inverse()).letters
                     for j, image in enumerate(automorphism.images)]
        pushes.append({"i": i, "transport": list(m.letters), "braid_word": list(tau.letters),
                       "sphere_inner_loop": list(gamma), "surface_loop": list(vi.letters),
                       "pointed_automorphism": [list(x.letters) for x in automorphism.images],
                       "closed_inner_residuals": [list(x) for x in residuals]})
        v.append(vi)
    inverse_v = tuple(word(w) for w in ((1, -2, 3, -4), (1, 1, -2, 3, -4), (2, 1, -2, 3, -4), (3, 1, -2, 3, -4)))
    if not all(x.substitute(inverse_v) == f[i] for i, x in enumerate(v)):
        raise AssertionError("point-push free-basis left inverse failed")
    if not all(x.substitute(tuple(v)) == f[i] for i, x in enumerate(inverse_v)):
        raise AssertionError("point-push free-basis right inverse failed")
    vi_Q = tuple(even_schreier(quotient_image((i, -1))) for i in range(2, 6))
    projection = [list(fill_vector(x.substitute(vi_Q).letters)) for x in inverse_v]
    old = ((0, 0), (1, 0), (0, 1), (-2, 1))
    if projection != [[a+b, b] for a, b in old]:
        raise AssertionError("known vanishing quotient disagrees beyond basis change")
    for (_, braid, _, _), row in zip(actions, action_rows[:2]):
        matrix = row["filled_matrix"]
        for j, image in enumerate(model.automorphism(braid).images):
            left = [sum((1 if x > 0 else -1)*projection[abs(x)-1][i] for x in image.letters) for i in (0, 1)]
            right = [sum(matrix[i][k]*projection[j][k] for k in (0, 1)) for i in (0, 1)]
            if left != right:
                raise AssertionError("actual pointed action does not intertwine the filled quotient")

    cap = tuple(FreeWord.generator(i) for i in range(1, 5))+(word((-1, 2, -3, 4)),)
    boundaries = (cover_rewrite(tuple(range(1, 7))), cover_rewrite((6,)+tuple(range(1, 7))+(6,)))
    if boundaries[0].substitute(cap) != BOUNDARY_WORD or boundaries[1].substitute(cap).letters:
        raise AssertionError("boundary/point conventions were conflated")
    z = RAW.central_full_twist()
    chain_boundary = RAW.word(2, 3, 4, 5).power(10)
    square = R.power(2)
    right = z.power(2).multiply(chain_boundary.inverse())
    if not RAW.equal(square, right):
        raise AssertionError("the single-cap raw chain identity failed")
    boundary_action = tuple(BOUNDARY_WORD*x*BOUNDARY_WORD.inverse() for x in f)
    if model.automorphism(z).images != boundary_action or model.automorphism(square).images != boundary_action:
        raise AssertionError("positive boundary framing unit was lost")
    relator = square.multiply(z.inverse())
    if model.automorphism(relator).images != f or relator.exponent_sum != -10:
        raise AssertionError("the single-cap kernel relator is incorrect")
    conjugates = []
    for i in range(1, 7):
        m = RAW.word(*tuple(-k for k in range(i-1, 0, -1)))
        value = m.multiply(relator).multiply(m.inverse())
        gamma = tuple(_inner_conjugator(value))
        xi = (i,) if i < 6 else (-5, -4, -3, -2, -1)
        if gamma != xi+xi:
            raise AssertionError("a normal-generator puncture square is missing")
        conjugates.append({"i": i, "transport": list(m.letters), "braid_word": list(value.letters), "sphere_inner_loop": list(gamma)})
    return {
        "schema": SCHEMA, "relation_registry": REGISTRY,
        "orbifold": {"presentation": "<X,Y,Z | (XYZ)^2=1>", "Z_in_X_Y_t": [-2, -1, 3],
                     "t_in_X_Y_Z": [1, 2, 3], "sphere_sixth_image": list(sphere_to_Q),
                     "odd_generators": ["X", "Y", "Z", "t"], "euler_characteristic": [-3, 2],
                     "even_cover_euler_characteristic": -3, "even_cover_genus": 1, "even_cover_punctures": 3},
        "even_basis_in_Q": [list(w) for w in Q_BASIS],
        "surface_marking": {"h1_h2_mu1_mu2": [list(x.letters) for x in marking],
                            "old_basis_in_marking": [list(x.letters) for x in inverse_marking],
                            "positive_peripherals": [list(x.letters) for x in mu],
                            "peripheral_product_equals_handle_commutator": list(comm.letters),
                            "mu3_in_marking": list(mu[2].substitute(inverse_marking).letters)},
        "source_Q_actions": [{"name": n, "braid_word": list(b.letters), "X_Y_t_images": [list(x) for x in images]}
                             for n, b, images, _ in actions],
        "actions": action_rows,
        "filling": {"free_basis_vectors": [list(x) for x in FILL], "source_peripherals": punctures,
                    "cover_a1_a2_a3_a4_vectors": projection, "previous_vanishing_quotient_vectors": [list(x) for x in old],
                    "change_from_previous_coordinates": [[1, 1], [0, 1]],
                    "group_quotient_proof": "In the exact free basis (h1,h2,mu1,mu2), killing the three peripherals leaves precisely [h1,h2]=1, hence Z^2, not just its abelianization."},
        "pointed": {"R_braid_word": list(R.letters), "lifted_boundaries": [list(x.letters) for x in boundaries],
                    "cap_a5": [-1, 2, -3, 4], "remaining_boundary": list(BOUNDARY_WORD.letters),
                    "pushes": pushes, "cover_basis_in_push_basis": [list(x.letters) for x in inverse_v]},
        "single_cap_kernel": {"full_twist": list(z.letters), "chain_four_boundary_twist": list(chain_boundary.letters),
                              "R_square": list(square.letters), "raw_identity_right": list(right.letters),
                              "kernel_relator": list(relator.letters), "exponent_sum": -10,
                              "positive_boundary_action": [list(w.letters) for w in boundary_action],
                              "puncture_square_conjugates": conjugates,
                              "deduction_scope": "The normal-closure kernel and mapping-class presentations use the ordinary covering/Birman/central-extension proof, not only these fixed-word identities."},
        "claim_levels": {"finite_word_and_action_checks": "exact_external", "ordinary_geometric_deductions": "exact_external"},
        "proof_reference": "reports/MATSUMOTO_ELLIPTIC_QUOTIENT_AND_POINTED_STABILIZER.md",
        "not_claimed": ["a complete Lean formalization", "surjectivity onto the full two-boundary mapping class group",
                        "a canonical universal-elliptic-family interpretation", "classification of arbitrary factorwise section lifts",
                        "a smooth-total-space classification or an ambient neck theorem"],
        "scope": "Finite peripheral/free-basis/point-push checks. Covering and Birman exact sequences, full stabilizer deductions and geometric correspondence remain ordinary proofs.",
    }


def audit():
    return deepcopy(_audit_cached())


def verify(data):
    if certificate_json(data) != certificate_json(_audit_cached()):
        raise ValueError("peripheral/pointed audit mismatch")
