"""Literal-word classifier and constructive positive certificates.

Input letters 1,2 mean b=B2,d=(43)^6. The classification's necessity is
an ordinary source-dependent proof, not a conclusion of this computation.
Sufficiency certificates below are full replay logs in actual raw B_6.
"""

from __future__ import annotations

from collections import defaultdict

from .certificate import CertificateBuilder
from .factorization import Factorization
from .matsumoto_core import reduced_ball, reduced_input
from .matsumoto_graph import GraphNormalForm, normal_form
from .matsumoto_gluing import _factor_stabilizer_positions
from .neighbors import matsumoto_factorization
from .braid_sphere import DiskBraidSphereModel

# Same actual B_6, different faithful representation: retaining the seventh
# puncture and the center avoids exponentially large expanded Artin images.
BRAID=DiskBraidSphereModel(6)


def inverse_word(word):
    return tuple(-a for a in reversed(word))


def split_outer_b(word):
    word = reduced_input(word)
    left, right = 0,len(word)
    lp,rp = 0,0
    while left < right and abs(word[left]) == 1:
        lp += word[left]
        left += 1
    while right > left and abs(word[right-1]) == 1:
        rp += word[right-1]
        right -= 1
    return lp,word[left:right],rp


def fingerprint(word):
    _,middle,_ = split_outer_b(word)
    return min(middle,inverse_word(middle))


def class_count(bound):
    """Exact number of fingerprint classes represented through b,d length n."""
    if type(bound) is not int or bound < 0:
        raise ValueError("word-length bound must be a nonnegative integer")
    return 1+(3**bound-(-1)**bound)//4


def to_braid(word):
    b = matsumoto_factorization().factors[2]
    d = BRAID.word(4,3).power(6)
    answer = BRAID.identity()
    for letter in reduced_input(word):
        g = b if abs(letter) == 1 else d
        answer = answer.multiply(g if letter > 0 else g.inverse())
    return answer


def alpha_normal_form(word, power):
    if type(power) is not int:
        raise ValueError("alpha exponent must be an integer")
    z = (2,3)*power if power >= 0 else (-3,-2)*(-power)
    image_b = normal_form(inverse_word(z)+(2,)+z)
    image_d = normal_form((4,))
    answer = GraphNormalForm()
    for letter in reduced_input(word):
        image = image_b if abs(letter) == 1 else image_d
        answer = answer.multiply(image if letter > 0 else image.inverse())
    return answer


def lies_in_bd(value):
    return (value.j_parity == 0 and
            all(s.a_power == 0 and all(abs(a) == 1 for a in s.word)
                for s in value.syllables))


def classification_table():
    rows,classes = [],defaultdict(list)
    middles = set()
    for index,word in enumerate(reduced_ball(6)):
        lp,middle,rp = split_outer_b(word)
        key = fingerprint(word)
        kind = "empty" if not middle else "pure" if all(abs(a) == 2 for a in middle) else "mixed"
        rows.append({"word": list(word),"left_b_power": lp,"middle": list(middle),
                     "right_b_power": rp,"fingerprint": list(key),"stratum": kind})
        classes[key].append(index)
        middles.add(middle)
    class_rows = [{"fingerprint": list(key),"members": classes[key]} for key in sorted(classes)]
    action = []
    for middle in sorted(middles):
        pure = all(abs(a) == 2 for a in middle)
        for k in range(-3,4):
            nf = alpha_normal_form(middle,k)
            inside = lies_in_bd(nf)
            if inside != (pure or k == 0):
                raise AssertionError("normalizer-action rigidity failed")
            action.append({"middle": list(middle),"power": k,"normal_form": nf.as_dict(),
                           "lies_in_bd": inside})
    return {"schema": "huang-hurwitz/matsumoto-word-classes/v1",
            "enumeration": {"alphabet": [-2,-1,1,2],"max_length": 6,"inputs": len(rows),
                            "pruning": "only adjacent inverse exclusions for reduced input words","state_cap": None},
            "rows": rows,"classes": class_rows,
            "counts": {"inputs": len(rows),"classes": len(classes),"empty_classes": 1,
                       "pure_classes": sum(bool(k) and all(abs(a) == 2 for a in k) for k in classes),
                       "mixed_classes": sum(any(abs(a) == 1 for a in k) for k in classes)},
            "class_count_formula": "1 + (3^n - (-1)^n)/4, for reduced input length at most n",
            "normalizer_action_grid": action,
            "claim_levels": {"finite_partition_and_actions": "exact_external",
                             "all_word_classification": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md",
            "scope": "Finite fingerprint and action table; all-word necessity is the separate ordinary source-dependent whole-ambient proof, not a computational or Lean theorem."}


def _apply(builder,steps,offset=0):
    for kind,index in steps:
        if kind == "forward":
            builder.forward_hurwitz(offset+index)
        elif kind == "inverse":
            builder.inverse_hurwitz(offset+index)
        else:
            raise AssertionError("unknown elementary operation")


def normalization_certificate(word):
    word = reduced_input(word)
    lp,middle,rp = split_outer_b(word)
    key = fingerprint(word)
    f = matsumoto_factorization()
    b = f.factors[2]
    u = to_braid(word)
    initial = Factorization(f.factors+f.global_conjugate(u,BRAID).factors)
    builder = CertificateBuilder(initial,BRAID,title="Normalize a Matsumoto b,d partial-conjugation word",
                                 metadata={"source_word_bd": list(word),"target_fingerprint_bd": list(key),
                                           "scope": "generalized Hurwitz in raw B6, total Delta^4; not identity",
                                           "algorithm": "strip right b, conjugate off left b, normalize first block, optional sign exchange"})
    positive = _factor_stabilizer_positions(2,8)  # F -> F^b
    negative = tuple(("inverse" if kind == "forward" else "forward",index) for kind,index in reversed(positive))

    def untwist(power,offset):
        for _ in range(abs(power)):
            _apply(builder,negative if power > 0 else positive,offset)

    untwist(rp,8)
    if lp:
        builder.global_conjugation(b.power(-lp))
        untwist(-lp,0)
    if key != middle:
        builder.global_conjugation(to_braid(middle).inverse())
        swap = tuple(("forward",i) for j in range(8) for i in range(7+j,j-1,-1))
        _apply(builder,swap)
    target = Factorization(f.factors+f.global_conjugate(to_braid(key),BRAID).factors)
    if not builder.current.equal(target,BRAID):
        raise AssertionError("normalization certificate has a wrong endpoint")
    return builder.as_dict()


POSITIVE_EXAMPLES = {
    "strip_right": (-2,1,-2,-1),
    "strip_left": (1,-2,1,-2),
    "invert_mixed": (2,1,2),
}
