"""Finite degree-three diagnostics, not subgroup or Hurwitz classification."""
from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json
from math import gcd
from pathlib import Path

from .certificate import certificate_json
from .class_three_groupoid import IDENTITY, GENERATORS, encode_groupoid, fold
from .matsumoto_class_two_collision import source_normalizer_words
from .matsumoto_zero_sector import source_words
from .two_boundary_groupoid import (
    extension_generator, old_action, old_inverse_action, positive_boundary_twists,
    push_basis, raw_generator, raw_word, TO_OLD,
)

SCHEMA = "huang-hurwitz/matsumoto-degree-three-diagnostic/v1"
REGISTRY = "integral-magnus-three-two-object/v1"
ROOT = Path(__file__).resolve().parents[2]


def leading_witness(value):
    if value.project_two() != IDENTITY.project_two() or value == IDENTITY:
        raise ValueError("expected a nonzero degree-three state with trivial class-two image")
    differences = [(i, j, x-y) for i, (w, e) in enumerate(zip(value.images, GENERATORS))
                   for j, (x, y) in enumerate(zip(w, e)) if x != y]
    if not differences or any(j < 30 for i, j, x in differences):
        raise ValueError("expected a nonzero cubic based-action witness")
    i, j, x = differences[0]
    offset = j-30
    return {"generator": i+1, "monomial": [offset//25+1, offset//5%5+1, offset%5+1],
            "coefficient": x, "based_content": gcd(*(v for i, j, v in differences))}


@lru_cache(maxsize=1)
def _audit():
    previous = json.loads((ROOT/"search/matsumoto_framed_collision.json").read_text())
    actual = tuple(raw_generator(i) for i in range(1, 6))+push_basis()+tuple(extension_generator(i) for i in range(1, 6))
    states = tuple(map(encode_groupoid, actual))
    for s, a in zip(states, actual):
        if s.inverse() != encode_groupoid(a.inverse()) or s.compose(s.inverse()) != IDENTITY:
            raise AssertionError("signed actual primitive inverse failed")
    source = tuple(encode_groupoid(raw_word(w)) for w in source_words())
    if any(s != fold(w, states[:5]) for s, w in zip(source, source_words())):
        raise AssertionError("literal source composition failed")
    units = tuple(map(encode_groupoid, positive_boundary_twists()))
    if units[0] == units[1] or any(s == IDENTITY for s in units):
        raise AssertionError("boundary frames collapsed")
    if fold((1,2,3,4)*2, source) != units[0].compose(units[1]):
        raise AssertionError("Matsumoto boundary product failed")
    j = fold((1,2,3,4), source)
    c = source[3]
    commutator = j.compose(c).compose(j.inverse()).compose(c.inverse())
    boundary_word = (4,5)*6+(-1,-2)*6
    if commutator != fold(boundary_word, states[:5]):
        raise AssertionError("raw boundary-kernel control changed")
    value = IDENTITY
    for i, x in enumerate(previous["geometric_word"]):
        value = value.compose(states[abs(x)-1] if x > 0 else states[-x-1].inverse())
        if value.project_two().as_dict() != previous["framed_steps"][i]["output"]:
            raise AssertionError("degree-two prefix projection failed")
    if not value.valid():
        raise AssertionError("actual conjugator lost an inverse or boundary")
    sign, index, w = source_normalizer_words()[0]
    residual = value.compose(source[index]).compose(value.inverse()).compose(fold(w, source).inverse())
    p = states[5]
    r = fold((1,2,-1,-2), states[5:9])
    left = p.compose(c).compose(p.inverse())
    pr = p.compose(r)
    right = pr.compose(c).compose(pr.inverse())
    if left != right:
        raise AssertionError("the separating-factor negative control changed")
    primitives = []
    for i, (a, s) in enumerate(zip(actual, states), 1):
        primitives.append({"letter": i,
            "old_images": [list(w.letters) for w in old_action(a).images],
            "old_inverse_images": [list(w.letters) for w in old_inverse_action(a).images],
            "old_inverse_arc": list(TO_OLD.apply(a.arc.inverse()).letters), "state": s.as_dict()})
    return {"schema": SCHEMA, "relation_registry": REGISTRY,
        "inputs": {name: sha256((ROOT/"search"/name).read_bytes()).hexdigest() for name in
                   ("matsumoto_framed_collision.json", "matsumoto_class_two_collision.json")},
        "coordinates": {"basis": "old a_i=x_i*x_6, rank five",
            "series": "augmentation coefficients, lexicographic degrees 1,2,3; x_i maps to 1+X_i",
            "arc": "inverse of the connecting-arc prefix, with both boundary units retained"},
        "primitives": primitives,
        "source_words": [list(w) for w in source_words()],
        "source_states": [s.as_dict() for s in source],
        "boundary_units": [s.as_dict() for s in units],
        "separating_source": {"state": c.as_dict(), "witness": leading_witness(c)},
        "raw_capping_control": {"chain_word": list(boundary_word), "state": commutator.as_dict(),
                                "witness": leading_witness(commutator)},
        "known_conjugator": {"word": previous["geometric_word"], "endpoint": value.as_dict(),
                             "class_two_prefixes_checked": len(previous["geometric_word"])},
        "fixed_source_relation": {"source_index": index, "target_word": list(w),
            "residual": residual.as_dict(), "witness": leading_witness(residual),
            "interpretation": "One old source-word expression does not persist unchanged; this is not failure of subgroup membership."},
        "separating_factor_blindness": {"P_c_P_inverse": left.as_dict(), "PR_c_PR_inverse": right.as_dict(),
            "equal": True, "interpretation": "The two mixed factorizations still have identical separating factors at this truncation."},
        "claim_levels": {"finite_integer_diagnostics": "exact_external"},
        "scope": "Finite representation diagnostics, not a Hurwitz certificate, exhaustive search or complete higher-image-kernel calculation.",
        "not_claimed": ["Failure of all conjugators", "Failure of the known g to conjugate the whole degree-three subgroups",
            "Hurwitz or fibration inequivalence of the mixed pair", "A full degree-three image-kernel presentation",
            "A complete Lean formalization or novelty"]}


def audit():
    return deepcopy(_audit())


def verify(data):
    if certificate_json(data) != certificate_json(_audit()):
        raise ValueError("degree-three diagnostic artifact mismatch")
