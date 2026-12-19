"""Finite falsification/calibration of the proved closed subgroup model."""

from __future__ import annotations

from itertools import product

from .genus2 import IDENTITY_4
from .matsumoto_graph import (
    GraphNormalForm, involution_conjugator, normal_form, source_generators,
    to_chain_word,
)
from .neighbors import CLOSED_GENUS_TWO_MODEL as CLOSED, MATSUMOTO_BRAID_MODEL as BRAID

ALPHABET = (-5,-4,-3,-2,-1,1,2,3,4,5)


def word_ball(bound):
    for size in range(bound+1):
        yield from product(ALPHABET, repeat=size)


def graph_audit():
    rows = []
    by_normal, by_closed = {}, {}
    j = normal_form((5,))
    for word in word_ball(3):
        nf = normal_form(word)
        representative = to_chain_word(word)
        closed = CLOSED.canonical_key(representative)
        if CLOSED.canonical_key(to_chain_word(nf.to_word())) != closed:
            raise AssertionError("normal form disagrees with actual closed representation")
        if by_normal.setdefault(nf.key(),closed) != closed or by_closed.setdefault(closed,nf.key()) != nf.key():
            raise AssertionError("calibration detected a collision or ambiguity")
        commutes = nf.multiply(j) == j.multiply(nf)
        if commutes != nf.is_in_H():
            raise AssertionError("centralizer membership prediction failed")
        rows.append({"word": list(word), "normal_form": nf.as_dict(),
                     "closed_equal": True, "centralizes_j": commutes})
    involutions = []
    for g in word_ball(2):
        input_word = g+(5,)+tuple(-a for a in reversed(g))
        nf = normal_form(input_word)
        conjugator = involution_conjugator(nf)
        expected = conjugator.to_word()+(5,)+tuple(-a for a in reversed(conjugator.to_word()))
        if not CLOSED.equal(to_chain_word(input_word),to_chain_word(expected)):
            raise AssertionError("involution conjugator fails actual closed equality")
        involutions.append({"g": list(g), "involution": list(input_word),
                            "conjugator": conjugator.as_dict(), "closed_equal": True})
    controls = []
    for name, word in (("j_squared",(5,5)),("j_c_commutator",(5,3,-5,-3))):
        chain = to_chain_word(word)
        raw_identity = BRAID.equal(chain,BRAID.identity())
        if normal_form(word) != GraphNormalForm() or not CLOSED.is_identity(chain) or raw_identity:
            raise AssertionError("boundary negative control failed")
        controls.append({"name": name, "word": list(word), "closed_identity": True,
                         "raw_B6_identity": False})
    zero_profile = (4,2,4,-2,-4,2,-4,-2)
    chain = to_chain_word(zero_profile)
    if normal_form(zero_profile) == GraphNormalForm() or CLOSED.is_identity(chain) or CLOSED.homology_matrix(chain) != IDENTITY_4:
        raise AssertionError("zero-homology control failed")
    return {
        "schema": "huang-hurwitz/matsumoto-graph-calibration/v1",
        "source_generators_abcdj": [list(g.letters) for g in source_generators()],
        "enumeration": {"alphabet": list(ALPHABET), "max_length": 3, "input_count": len(rows),
                        "pruning": "none", "state_cap": None,
                        "canonicalization": "unique index-two free-product normal form from the ordinary embedding proof"},
        "distinct_normal_forms": len(by_normal), "distinct_actual_closed_states": len(by_closed),
        "rows": rows, "involutions": involutions, "boundary_controls": controls,
        "zero_homology_control": {"word": list(zero_profile), "closed_nonidentity": True,
                                  "homology_identity": True},
        "claim_levels": {"finite_calibration": "exact_external", "embedding_theorem": "exact_external",
                         "geometric_correspondence": "assumption"},
        "not_checked": ["all-word injectivity by enumeration", "arbitrary ambient subgroup conjugacy",
                        "boundary lift equivalence", "Hurwitz equivalence of tuples"],
        "scope": "A finite comparison table, not a Hurwitz replay certificate or an exhaustive classification of mapping classes.",
    }
