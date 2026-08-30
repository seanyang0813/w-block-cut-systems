"""Universal substitution transport and the Baykur--Korkmaz 26-factor pair.

The computational model in this module is intentionally *more universal* than
the genus-two mapping class group.  For the local certificate it is the group

    <context generators, x, e_1,...,e_k | e_1 ... e_k = x>,

which is a free group after eliminating ``e_k``.  Thus exact free reduction is
a faithful equality checker for precisely the one relation used by the proof.
Every specialization of the generators into a mapping class group therefore
inherits the certified Hurwitz path.

The second model adjoins a central generator ``z`` and the two relations saying
that the unexpanded words ``W_1`` and ``W_2`` have product ``z``.  Eliminating
one factor from each relation identifies the presented group with ``F_n x Z``.
It certifies the optional block swap ``W_1 W_4 -> W_4 W_1`` without assuming a
faithful finite presentation of the whole mapping class group.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from functools import lru_cache
from typing import Any, Iterable, Mapping, TypeVar

from .block_transport import (
    block_exchange_forward_positions,
    equal_product_block_shuttle_steps,
)
from .certificate import (
    CertificateBuilder,
    CertificateError,
    certificate_json,
    replay_certificate,
)
from .factorization import Factorization
from .free_group import FreeWord


SCHEMA = "huang-hurwitz/substitution-transport-audit/v1"
SOURCE = {
    "paper": (
        "R. Inanc Baykur and Mustafa Korkmaz, Small Lefschetz fibrations "
        "and exotic 4-manifolds"
    ),
    "arxiv": "1510.00089v2",
    "url": "https://arxiv.org/abs/1510.00089v2",
    "downloaded_pdf_sha256": (
        "63297b4a2d54a3ae8605e4486d2d6719b7faca48b020541f7367f5641a3beb3b"
    ),
    "source_archive_sha256": (
        "676d5906286dc7e453a3c2e792d9236b9b2553da4d103ec5a616aeee3b73cd39"
    ),
    "textual_inputs": [
        "W_1=e x_1 x_2 x_3 d c x_4=t_delta",
        "W_2=(B_0 B_1 B_2 c)^2=t_delta",
        "W_3=e x_1 x_2 x_3 d (c_1 c_2)^6 x_4=t_delta",
        "W_4=B_0 B_1 B_2 c B_0 B_1 B_2 (c_1 c_2)^6=t_delta",
        "hat(W)_6=W_4 W_1",
    ],
}

W1_LABELS = ("e", "x_1", "x_2", "x_3", "d", "c", "x_4")
W2_LABELS = ("B_0", "B_1", "B_2", "c", "B_0", "B_1", "B_2", "c")
EXPANSION_LABELS = ("c_1", "c_2") * 6
W3_LABELS = W1_LABELS[:5] + EXPANSION_LABELS + W1_LABELS[6:]
W4_LABELS = W2_LABELS[:7] + EXPANSION_LABELS

ElementT = TypeVar("ElementT")


@dataclass(frozen=True, slots=True)
class FreeElement:
    """An element of a finite-rank free group."""

    word: FreeWord


@dataclass(frozen=True, slots=True)
class ExactFreeGroupModel:
    """Exact free reduction with a stable, self-describing JSON codec."""

    generator_names: tuple[str, ...]
    presentation: str

    def identity(self) -> FreeElement:
        return FreeElement(FreeWord(()))

    def multiply(self, left: FreeElement, right: FreeElement) -> FreeElement:
        self._validate(left)
        self._validate(right)
        return FreeElement(left.word * right.word)

    def inverse(self, element: FreeElement) -> FreeElement:
        self._validate(element)
        return FreeElement(element.word.inverse())

    def equal(self, left: FreeElement, right: FreeElement) -> bool:
        self._validate(left)
        self._validate(right)
        return left == right

    def encode(self, element: FreeElement) -> Any:
        self._validate(element)
        return list(element.word.letters)

    def decode(self, data: Any) -> FreeElement:
        if not isinstance(data, list):
            raise ValueError("a free-group word must be a JSON list")
        if any(
            not isinstance(letter, int)
            or isinstance(letter, bool)
            or letter == 0
            for letter in data
        ):
            raise ValueError("free-group letters must be nonzero integers")
        reduced = FreeWord.from_letters(data)
        if tuple(data) != reduced.letters:
            raise ValueError("free-group JSON words must be freely reduced")
        element = FreeElement(reduced)
        self._validate(element)
        return element

    def format(self, element: FreeElement) -> str:
        self._validate(element)
        if not element.word.letters:
            return "1"
        return " ".join(
            self.generator_names[abs(letter) - 1]
            + ("^-1" if letter < 0 else "")
            for letter in element.word.letters
        )

    def descriptor(self) -> Mapping[str, Any]:
        return {
            "kind": "exact_free_group",
            "rank": len(self.generator_names),
            "generators": list(self.generator_names),
            "normal_form": "freely reduced signed generator word",
            "presentation": self.presentation,
            "equality": "literal equality of unique reduced normal forms",
        }

    def generator(self, index: int) -> FreeElement:
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("free generator index must be an integer")
        element = FreeElement(FreeWord.generator(index))
        self._validate(element)
        return element

    def _validate(self, element: FreeElement) -> None:
        if not isinstance(element, FreeElement):
            raise TypeError("expected a FreeElement")
        rank = len(self.generator_names)
        if any(abs(letter) > rank for letter in element.word.letters):
            raise ValueError(f"free group has generators 1 through {rank}")


@dataclass(frozen=True, slots=True)
class FreeCentralElement:
    """Normal form ``free_word * z^central_power`` in ``F_n x Z``."""

    word: FreeWord
    central_power: int


@dataclass(frozen=True, slots=True)
class FreeByCentralModel:
    """Faithful normal forms for a free group times one central copy of Z."""

    generator_names: tuple[str, ...]
    presentation: str

    def identity(self) -> FreeCentralElement:
        return FreeCentralElement(FreeWord(()), 0)

    def multiply(
        self, left: FreeCentralElement, right: FreeCentralElement
    ) -> FreeCentralElement:
        self._validate(left)
        self._validate(right)
        return FreeCentralElement(
            left.word * right.word,
            left.central_power + right.central_power,
        )

    def inverse(self, element: FreeCentralElement) -> FreeCentralElement:
        self._validate(element)
        return FreeCentralElement(
            element.word.inverse(), -element.central_power
        )

    def equal(
        self, left: FreeCentralElement, right: FreeCentralElement
    ) -> bool:
        self._validate(left)
        self._validate(right)
        return left == right

    def encode(self, element: FreeCentralElement) -> Any:
        self._validate(element)
        return {
            "free_word": list(element.word.letters),
            "central_power": element.central_power,
        }

    def decode(self, data: Any) -> FreeCentralElement:
        if not isinstance(data, Mapping):
            raise ValueError("a free-by-central element must be a JSON object")
        if set(data) != {"free_word", "central_power"}:
            raise ValueError("free-by-central encoding has unexpected fields")
        word_data = data["free_word"]
        power = data["central_power"]
        if not isinstance(word_data, list) or any(
            not isinstance(letter, int)
            or isinstance(letter, bool)
            or letter == 0
            for letter in word_data
        ):
            raise ValueError("free_word must be a list of nonzero integers")
        if not isinstance(power, int) or isinstance(power, bool):
            raise ValueError("central_power must be an integer")
        reduced = FreeWord.from_letters(word_data)
        if tuple(word_data) != reduced.letters:
            raise ValueError("free_word must be freely reduced")
        element = FreeCentralElement(reduced, power)
        self._validate(element)
        return element

    def format(self, element: FreeCentralElement) -> str:
        self._validate(element)
        free_part = " ".join(
            self.generator_names[abs(letter) - 1]
            + ("^-1" if letter < 0 else "")
            for letter in element.word.letters
        )
        central_part = (
            ""
            if element.central_power == 0
            else f"z^{element.central_power}"
        )
        return " ".join(part for part in (free_part, central_part) if part) or "1"

    def descriptor(self) -> Mapping[str, Any]:
        return {
            "kind": "exact_free_group_times_central_Z",
            "free_rank": len(self.generator_names),
            "free_generators": list(self.generator_names),
            "central_generator": "z",
            "normal_form": "freely reduced word followed by z^k",
            "presentation": self.presentation,
            "equality": "literal equality of unique F_n times Z normal forms",
        }

    def generator(self, index: int) -> FreeCentralElement:
        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("free generator index must be an integer")
        element = FreeCentralElement(FreeWord.generator(index), 0)
        self._validate(element)
        return element

    def central(self, power: int = 1) -> FreeCentralElement:
        if not isinstance(power, int) or isinstance(power, bool):
            raise TypeError("central power must be an integer")
        return FreeCentralElement(FreeWord(()), power)

    def _validate(self, element: FreeCentralElement) -> None:
        if not isinstance(element, FreeCentralElement):
            raise TypeError("expected a FreeCentralElement")
        rank = len(self.generator_names)
        if any(abs(letter) > rank for letter in element.word.letters):
            raise ValueError(f"free group has generators 1 through {rank}")
        if not isinstance(element.central_power, int) or isinstance(
            element.central_power, bool
        ):
            raise TypeError("central power must be an integer")


@dataclass(frozen=True, slots=True)
class LocalInstance:
    model: ExactFreeGroupModel
    source: Factorization[FreeElement]
    target: Factorization[FreeElement]
    expansion: Factorization[FreeElement]
    common_factor: FreeElement
    label_map: Mapping[str, Any]


@dataclass(frozen=True, slots=True)
class CombinedInstance:
    model: FreeByCentralModel
    source: Factorization[FreeCentralElement]
    intermediate: Factorization[FreeCentralElement]
    target: Factorization[FreeCentralElement]
    w1: Factorization[FreeCentralElement]
    w2: Factorization[FreeCentralElement]
    w3: Factorization[FreeCentralElement]
    w4: Factorization[FreeCentralElement]
    expansion: Factorization[FreeCentralElement]
    common_factor: FreeCentralElement
    boundary_total: FreeCentralElement
    label_map: Mapping[str, Any]


def _product(
    factors: Iterable[ElementT], model: Any
) -> ElementT:
    return Factorization(tuple(factors)).product(model)


@lru_cache(maxsize=1)
def local_instance() -> LocalInstance:
    """Build the universal one-relator instance for ``W_4 W_1 -> W_2 W_3``."""

    names = tuple(
        [f"r_{index}" for index in range(1, 8)]
        + [f"p_{index}" for index in range(1, 6)]
        + ["q", "x"]
        + [f"e_{index}" for index in range(1, 12)]
    )
    model = ExactFreeGroupModel(
        names,
        (
            "<r_1,...,r_7,p_1,...,p_5,q,x,e_1,...,e_12 | "
            "e_1...e_12=x>; eliminate e_12 to obtain the displayed free group"
        ),
    )
    generators = [model.generator(index) for index in range(1, len(names) + 1)]
    r = generators[:7]
    p = generators[7:12]
    q = generators[12]
    x = generators[13]
    expansion_prefix = generators[14:]
    last_expansion = model.multiply(
        model.inverse(_product(expansion_prefix, model)), x
    )
    expansion = tuple(expansion_prefix) + (last_expansion,)

    source = Factorization(tuple(r) + expansion + tuple(p) + (x, q))
    target = Factorization(tuple(r) + (x,) + tuple(p) + expansion + (q,))
    expansion_factorization = Factorization(expansion)
    if not model.equal(expansion_factorization.product(model), x):
        raise AssertionError("universal expansion product is not x")

    return LocalInstance(
        model=model,
        source=source,
        target=target,
        expansion=expansion_factorization,
        common_factor=x,
        label_map={
            "R=W_2 without its last c": [
                model.encode(factor) for factor in r
            ],
            "P=W_1 before c": [model.encode(factor) for factor in p],
            "Q=W_1 after c": [model.encode(q)],
            "x=t_c": model.encode(x),
            "E=(t_c1*t_c2)^6": [
                model.encode(factor) for factor in expansion
            ],
        },
    )


@lru_cache(maxsize=1)
def combined_instance() -> CombinedInstance:
    """Build the universal ``F_n x Z`` instance for the full 210-move path."""

    names = tuple(
        [f"p_{index}" for index in range(1, 6)]
        + ["x"]
        + [f"r_{index}" for index in range(1, 7)]
        + [f"e_{index}" for index in range(1, 12)]
    )
    model = FreeByCentralModel(
        names,
        (
            "universal presentation with product(W_1)=product(W_2)=z, "
            "product(E)=x, and central z; eliminate q, r_7, and e_12 "
            "to obtain F_23 x Z"
        ),
    )
    generators = [model.generator(index) for index in range(1, len(names) + 1)]
    p = generators[:5]
    x = generators[5]
    r_prefix = generators[6:12]
    expansion_prefix = generators[12:]
    z = model.central()

    p_product = _product(p, model)
    q = model.multiply(
        model.multiply(model.inverse(x), model.inverse(p_product)), z
    )
    r_prefix_product = _product(r_prefix, model)
    r_last = model.multiply(
        model.multiply(model.inverse(r_prefix_product), z),
        model.inverse(x),
    )
    r = tuple(r_prefix) + (r_last,)
    expansion_last = model.multiply(
        model.inverse(_product(expansion_prefix, model)), x
    )
    expansion = tuple(expansion_prefix) + (expansion_last,)

    w1 = Factorization(tuple(p) + (x, q))
    w2 = Factorization(r + (x,))
    w3 = Factorization(tuple(p) + expansion + (q,))
    w4 = Factorization(r + expansion)
    expansion_factorization = Factorization(expansion)
    for name, word in (("W_1", w1), ("W_2", w2), ("W_3", w3), ("W_4", w4)):
        if not model.equal(word.product(model), z):
            raise AssertionError(f"universal {name} total is not z")
    if not model.equal(expansion_factorization.product(model), x):
        raise AssertionError("universal expansion product is not x")

    source = Factorization(w1.factors + w4.factors)
    intermediate = Factorization(w4.factors + w1.factors)
    target = Factorization(w2.factors + w3.factors)
    return CombinedInstance(
        model=model,
        source=source,
        intermediate=intermediate,
        target=target,
        w1=w1,
        w2=w2,
        w3=w3,
        w4=w4,
        expansion=expansion_factorization,
        common_factor=x,
        boundary_total=z,
        label_map={
            "P=W_1 before c": [model.encode(factor) for factor in p],
            "Q=W_1 after c": [model.encode(q)],
            "R=W_2 without its last c": [
                model.encode(factor) for factor in r
            ],
            "x=t_c": model.encode(x),
            "E=(t_c1*t_c2)^6": [
                model.encode(factor) for factor in expansion
            ],
            "z=t_delta": model.encode(z),
        },
    )


def _append_steps(builder: CertificateBuilder[Any], steps: Iterable[tuple[str, int]]) -> None:
    for direction, position in steps:
        if direction == "forward":
            builder.forward_hurwitz(position)
        elif direction == "inverse":
            builder.inverse_hurwitz(position)
        else:  # pragma: no cover - generated internally
            raise AssertionError(f"unknown Hurwitz direction {direction!r}")


@lru_cache(maxsize=1)
def _local_certificate_cached() -> dict[str, Any]:
    instance = local_instance()
    steps = equal_product_block_shuttle_steps(12, 5, 1, offset=7)
    builder = CertificateBuilder(
        instance.source,
        instance.model,
        title="Baykur-Korkmaz W_4 W_1 to W_2 W_3 by substitution transport",
        metadata={
            "claim_status": "exact_external",
            "source": SOURCE,
            "source_labels": list(W4_LABELS + W1_LABELS),
            "target_labels": list(W2_LABELS + W3_LABELS),
            "universal_hypothesis": "product(E)=x",
            "universal_model_reason": (
                "the one-relator presentation is free after eliminating e_12"
            ),
            "factor_blocks": dict(instance.label_map),
            "phase_operation_counts": [5, 12, 0, 60],
            "indices": "zero-based",
        },
    )
    _append_steps(builder, steps)
    if not builder.current.equal(instance.target, instance.model):
        raise AssertionError("77-move substitution transport missed W_2 W_3")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, instance.model)
    if not replay.final.equal(instance.target, instance.model):
        raise AssertionError("77-move substitution certificate failed replay")
    return certificate


def w4w1_to_w2w3_certificate() -> dict[str, Any]:
    return json.loads(certificate_json(_local_certificate_cached()))


@lru_cache(maxsize=1)
def _combined_certificate_cached() -> dict[str, Any]:
    instance = combined_instance()
    outer_positions = block_exchange_forward_positions(7, 19)
    shuttle_steps = equal_product_block_shuttle_steps(12, 5, 1, offset=7)
    builder = CertificateBuilder(
        instance.source,
        instance.model,
        title="Baykur-Korkmaz W_1 W_4 to W_2 W_3",
        metadata={
            "claim_status": "exact_external",
            "source": SOURCE,
            "source_labels": list(W1_LABELS + W4_LABELS),
            "intermediate_labels": list(W4_LABELS + W1_LABELS),
            "target_labels": list(W2_LABELS + W3_LABELS),
            "universal_hypotheses": [
                "product(W_1)=product(W_4)=z",
                "z is central",
                "product(E)=x",
            ],
            "universal_model_reason": (
                "the presentation becomes F_23 times Z after eliminating "
                "q, r_7, and e_12"
            ),
            "factor_blocks": dict(instance.label_map),
            "phase_operation_counts": [133, 5, 12, 0, 60],
            "indices": "zero-based",
        },
    )
    for position in outer_positions:
        builder.forward_hurwitz(position)
    if not builder.current.equal(instance.intermediate, instance.model):
        raise AssertionError("central block exchange missed W_4 W_1")
    _append_steps(builder, shuttle_steps)
    if not builder.current.equal(instance.target, instance.model):
        raise AssertionError("210-move path missed W_2 W_3")
    certificate = builder.as_dict()
    replay = replay_certificate(certificate, instance.model)
    if not replay.final.equal(instance.target, instance.model):
        raise AssertionError("210-move substitution certificate failed replay")
    return certificate


def w1w4_to_w2w3_certificate() -> dict[str, Any]:
    return json.loads(certificate_json(_combined_certificate_cached()))


def substitution_transport_audit_data() -> dict[str, Any]:
    return json.loads(json.dumps(_audit_cached(), sort_keys=True))


@lru_cache(maxsize=1)
def _audit_cached() -> dict[str, Any]:
    local = local_instance()
    combined = combined_instance()
    local_certificate = w4w1_to_w2w3_certificate()
    combined_certificate = w1w4_to_w2w3_certificate()
    local_bytes = certificate_json(local_certificate).encode("ascii")
    combined_bytes = certificate_json(combined_certificate).encode("ascii")

    return {
        "schema": SCHEMA,
        "claim_status": {
            "source_reconstruction": "exact_external",
            "universal_block_shuttle": "exact_external",
            "lean_77_move_replay": "formal",
            "W4W1_to_W2W3": "exact_external",
            "W1W4_to_W2W3": "exact_external",
            "literature_novelty": "conjecture",
        },
        "conventions": {
            "product": "ordered left-to-right; mapping classes act rightmost first",
            "forward_hurwitz": "(a,b)->(a*b*a^-1,a)",
            "inverse_hurwitz": "(a,b)->(b,b^-1*a*b)",
            "indices": "zero-based",
        },
        "source": SOURCE,
        "words": {
            "W_1": list(W1_LABELS),
            "W_2": list(W2_LABELS),
            "W_3": list(W3_LABELS),
            "W_4": list(W4_LABELS),
            "published_hat_W_6": list(W4_LABELS + W1_LABELS),
            "alternative": list(W2_LABELS + W3_LABELS),
            "factor_counts": {"W_1": 7, "W_2": 8, "W_3": 18, "W_4": 19},
            "types": {
                "W_1": [4, 3],
                "W_2": [6, 2],
                "W_3": [16, 2],
                "W_4": [18, 1],
            },
        },
        "cheap_invariants": {
            "both_factor_count": 26,
            "both_type": [22, 4],
            "both_total": "t_delta^2 in Gamma_2^1",
            "distinguished_section_self_intersection": -2,
            "euler_characteristic": 22,
            "signature": -14,
            "c1_squared": 2,
            "chi_h": 2,
            "factor_multiset": "identical before Hurwitz transport",
        },
        "geometry_audit": {
            "figure_encoding_used": False,
            "reason": (
                "the primary source uses the same literal symbols c,c_1,c_2 "
                "and explicitly states (t_c1*t_c2)^6=t_c"
            ),
            "required_relation": "product(E)=x",
            "local_universal_check": local.model.equal(
                local.expansion.product(local.model), local.common_factor
            ),
            "combined_universal_check": combined.model.equal(
                combined.expansion.product(combined.model),
                combined.common_factor,
            ),
        },
        "universal_theorem": {
            "statement": (
                "If product(U)=product(V), then U*P*V is pure-Hurwitz "
                "equivalent to V*P*U for every factor block P"
            ),
            "four_phases": [
                "inverse-exchange P and V",
                "forward-exchange U and V",
                "undo the factor-position full twist on V",
                "forward-exchange U and the conjugated P block",
            ],
            "move_count_formula": "n*m+k*m+m*(m-1)+k*n",
            "parameters": {
                "k=length(U)": 12,
                "n=length(P)": 5,
                "m=length(V)": 1,
            },
            "specialized_move_count": 77,
            "faithful_universal_model": dict(local.model.descriptor()),
        },
        "certificates": {
            "published_W4W1_to_W2W3": {
                "path": "certificates/baykur_korkmaz_w4w1_to_w2w3.json",
                "operation_count": 77,
                "phase_operation_counts": [5, 12, 0, 60],
                "sha256": hashlib.sha256(local_bytes).hexdigest(),
                "endpoint_verified": True,
            },
            "survey_W1W4_to_W2W3": {
                "path": "certificates/baykur_korkmaz_w1w4_to_w2w3.json",
                "operation_count": 210,
                "phase_operation_counts": [133, 5, 12, 0, 60],
                "sha256": hashlib.sha256(combined_bytes).hexdigest(),
                "endpoint_verified": True,
                "faithful_universal_model": dict(combined.model.descriptor()),
            },
        },
        "mathematical_interpretation": {
            "pure_hurwitz_equivalent": True,
            "global_conjugation_used": False,
            "chain_substitution_used_during_path": False,
            "source_chain_relation_used_as_input": True,
            "fibration_statement": (
                "the genus-2 fiber sums encoded by W_4 W_1 and W_2 W_3 "
                "are isomorphic with their distinguished (-2)-sections"
            ),
            "metric_claim": "none; the displayed paths are not claimed shortest",
        },
        "literature_status": {
            "primary_source_compares_pair": False,
            "primary_source_publishes": "W_4 W_1 as hat(W)_6",
            "exact_expression_search_found_prior_classification": False,
            "claim": (
                "no prior statement of this equivalence was located; this is "
                "not a proof of global literature novelty"
            ),
        },
    }


def verify_substitution_transport_audit(data: Mapping[str, Any]) -> None:
    if data.get("schema") != SCHEMA:
        raise CertificateError(
            f"unsupported substitution-transport schema {data.get('schema')!r}"
        )
    if data != substitution_transport_audit_data():
        raise CertificateError(
            "substitution-transport audit does not match exact regeneration"
        )
