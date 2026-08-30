"""Deterministic JSON certificates and a strict replay checker."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Generic, Mapping, TypeVar

from .factorization import Factorization
from .group import BlockRelationRegistry, GroupModel, RelationRegistry


ElementT = TypeVar("ElementT")
SCHEMA = "huang-hurwitz/factorization-certificate/v1"


class CertificateError(ValueError):
    """Raised when a certificate is malformed or fails replay."""


@dataclass(frozen=True, slots=True)
class ReplayReport(Generic[ElementT]):
    final: Factorization[ElementT]
    steps_checked: int
    identity_claim: bool


class CertificateBuilder(Generic[ElementT]):
    """Build a certificate while checking every emitted transition."""

    def __init__(
        self,
        initial: Factorization[ElementT],
        model: GroupModel[ElementT],
        *,
        title: str,
        identity_claim: bool = False,
        metadata: Mapping[str, Any] | None = None,
    ) -> None:
        if not isinstance(title, str) or not title.strip():
            raise ValueError("certificate title must be a nonempty string")
        self.model = model
        self.current = initial
        self.identity_claim = identity_claim
        if identity_claim and not model.equal(initial.product(model), model.identity()):
            raise CertificateError("the initial factorization is not the identity")
        self.data: dict[str, Any] = {
            "schema": SCHEMA,
            "title": title,
            "group": dict(model.descriptor()),
            "identity_claim": identity_claim,
            "metadata": dict(metadata or {}),
            "initial": self._encode_state(initial),
            "steps": [],
            "final": self._encode_state(initial),
        }

    def forward_hurwitz(self, index: int) -> "CertificateBuilder[ElementT]":
        after = self.current.forward_hurwitz(index, self.model)
        self._append(
            {"kind": "forward_hurwitz", "index": index},
            after,
            invariant="equal_product",
        )
        return self

    def inverse_hurwitz(self, index: int) -> "CertificateBuilder[ElementT]":
        after = self.current.inverse_hurwitz(index, self.model)
        self._append(
            {"kind": "inverse_hurwitz", "index": index},
            after,
            invariant="equal_product",
        )
        return self

    def global_conjugation(
        self, conjugator: ElementT
    ) -> "CertificateBuilder[ElementT]":
        after = self.current.global_conjugate(conjugator, self.model)
        self._append(
            {
                "kind": "global_conjugation",
                "conjugator": self.model.encode(conjugator),
            },
            after,
            invariant="conjugate_product",
        )
        return self

    def cyclic_permutation(self, amount: int) -> "CertificateBuilder[ElementT]":
        after = self.current.cyclic_left(amount)
        normalized = 0 if not self.current.factors else amount % len(self.current.factors)
        prefix = Factorization(self.current.factors[:normalized]).product(self.model)
        self._append(
            {
                "kind": "cyclic_permutation",
                "amount": amount,
                "normalized_amount": normalized,
                "prefix_product": self.model.encode(prefix),
            },
            after,
            invariant="cyclic_conjugate_product",
        )
        return self

    def named_relation(
        self,
        index: int,
        replacement: ElementT,
        *,
        relation: str,
        registry: RelationRegistry[ElementT],
        parameters: Mapping[str, Any] | None = None,
    ) -> "CertificateBuilder[ElementT]":
        if not isinstance(relation, str) or not relation:
            raise ValueError("relation name must be a nonempty string")
        left = self.current.factors[index]
        relation_parameters = dict(parameters or {})
        if not registry.verify(
            relation, left, replacement, relation_parameters, self.model
        ):
            raise CertificateError(f"named relation {relation!r} was not verified")
        if not self.model.equal(left, replacement):
            raise CertificateError(
                f"named relation {relation!r} does not preserve the group element"
            )
        after = self.current.replace(index, replacement)
        self._append(
            {
                "kind": "named_relation",
                "index": index,
                "relation": relation,
                "parameters": relation_parameters,
                "replacement": self.model.encode(replacement),
            },
            after,
            invariant="equal_product",
        )
        return self

    def named_block_relation(
        self,
        index: int,
        delete_count: int,
        replacements: tuple[ElementT, ...],
        *,
        relation: str,
        registry: BlockRelationRegistry[ElementT],
        parameters: Mapping[str, Any] | None = None,
    ) -> "CertificateBuilder[ElementT]":
        """Replace one contiguous factor block using a registered relation."""

        if not isinstance(index, int) or isinstance(index, bool):
            raise TypeError("block-relation index must be an integer")
        if not isinstance(delete_count, int) or isinstance(delete_count, bool):
            raise TypeError("block-relation delete_count must be an integer")
        if delete_count <= 0:
            raise ValueError("block-relation delete_count must be positive")
        if index < 0 or index + delete_count > len(self.current.factors):
            raise IndexError("block-relation range is out of bounds")
        if not isinstance(replacements, tuple) or not replacements:
            raise ValueError("block relation needs a nonempty replacement tuple")
        if not isinstance(relation, str) or not relation:
            raise ValueError("relation name must be a nonempty string")

        left = self.current.factors[index : index + delete_count]
        relation_parameters = dict(parameters or {})
        if not registry.verify(
            relation, left, replacements, relation_parameters, self.model
        ):
            raise CertificateError(f"named block relation {relation!r} was not verified")
        left_product = Factorization(left).product(self.model)
        right_product = Factorization(replacements).product(self.model)
        if not self.model.equal(left_product, right_product):
            raise CertificateError(
                f"named block relation {relation!r} does not preserve the group element"
            )
        after = Factorization(
            self.current.factors[:index]
            + replacements
            + self.current.factors[index + delete_count :]
        )
        self._append(
            {
                "kind": "named_block_relation",
                "index": index,
                "delete_count": delete_count,
                "relation": relation,
                "parameters": relation_parameters,
                "replacement": [
                    self.model.encode(factor) for factor in replacements
                ],
            },
            after,
            invariant="equal_product",
        )
        return self

    def as_dict(self) -> dict[str, Any]:
        return json.loads(certificate_json(self.data))

    def _append(
        self,
        operation: dict[str, Any],
        after: Factorization[ElementT],
        *,
        invariant: str,
    ) -> None:
        before_product = self.current.product(self.model)
        after_product = after.product(self.model)
        _check_invariant(
            invariant,
            self.current,
            after,
            before_product,
            after_product,
            operation,
            self.model,
        )
        if self.identity_claim and not self.model.equal(after_product, self.model.identity()):
            raise CertificateError("a step broke the claimed identity factorization")
        step = {
            **operation,
            "before": self._encode_state(self.current),
            "after": self._encode_state(after),
            "product_before": self.model.encode(before_product),
            "product_after": self.model.encode(after_product),
            "invariant": invariant,
            "verified": True,
        }
        self.data["steps"].append(step)
        self.current = after
        self.data["final"] = self._encode_state(after)

    def _encode_state(self, state: Factorization[ElementT]) -> list[Any]:
        return [self.model.encode(factor) for factor in state.factors]


def replay_certificate(
    data: Mapping[str, Any],
    model: GroupModel[ElementT],
    *,
    registry: RelationRegistry[ElementT] | None = None,
    block_registry: BlockRelationRegistry[ElementT] | None = None,
) -> ReplayReport[ElementT]:
    """Replay an untrusted certificate and reject any unsupported transition."""

    if not isinstance(data, Mapping):
        raise CertificateError("certificate must be a JSON object")
    if data.get("schema") != SCHEMA:
        raise CertificateError(f"unsupported certificate schema {data.get('schema')!r}")
    if data.get("group") != dict(model.descriptor()):
        raise CertificateError("certificate group descriptor does not match the checker")
    identity_claim = data.get("identity_claim")
    if not isinstance(identity_claim, bool):
        raise CertificateError("identity_claim must be a boolean")
    current = _decode_state(data.get("initial"), model)
    if identity_claim and not model.equal(current.product(model), model.identity()):
        raise CertificateError("initial identity claim failed")
    steps = data.get("steps")
    if not isinstance(steps, list):
        raise CertificateError("steps must be a list")

    for step_number, raw_step in enumerate(steps):
        if not isinstance(raw_step, Mapping):
            raise CertificateError(f"step {step_number} must be an object")
        try:
            before = _decode_state(raw_step.get("before"), model)
            if not current.equal(before, model):
                raise CertificateError("recorded before-state does not match replay state")
            kind = raw_step.get("kind")
            if kind == "forward_hurwitz":
                after = current.forward_hurwitz(_strict_int(raw_step, "index"), model)
                invariant = "equal_product"
            elif kind == "inverse_hurwitz":
                after = current.inverse_hurwitz(_strict_int(raw_step, "index"), model)
                invariant = "equal_product"
            elif kind == "global_conjugation":
                conjugator = model.decode(raw_step.get("conjugator"))
                after = current.global_conjugate(conjugator, model)
                invariant = "conjugate_product"
            elif kind == "cyclic_permutation":
                amount = _strict_int(raw_step, "amount")
                after = current.cyclic_left(amount)
                normalized = 0 if not current.factors else amount % len(current.factors)
                if raw_step.get("normalized_amount") != normalized:
                    raise CertificateError("incorrect normalized cyclic amount")
                prefix = Factorization(current.factors[:normalized]).product(model)
                if not model.equal(model.decode(raw_step.get("prefix_product")), prefix):
                    raise CertificateError("incorrect cyclic prefix product")
                invariant = "cyclic_conjugate_product"
            elif kind == "named_relation":
                if registry is None:
                    raise CertificateError("named relation requires a relation registry")
                index = _strict_int(raw_step, "index")
                if index < 0 or index >= len(current.factors):
                    raise CertificateError("named relation factor index is out of range")
                relation = raw_step.get("relation")
                parameters = raw_step.get("parameters")
                if not isinstance(relation, str) or not relation:
                    raise CertificateError("invalid relation name")
                if not isinstance(parameters, Mapping):
                    raise CertificateError("relation parameters must be an object")
                replacement = model.decode(raw_step.get("replacement"))
                left = current.factors[index]
                if not registry.verify(relation, left, replacement, parameters, model):
                    raise CertificateError(f"named relation {relation!r} failed")
                if not model.equal(left, replacement):
                    raise CertificateError(f"named relation {relation!r} changed the element")
                after = current.replace(index, replacement)
                invariant = "equal_product"
            elif kind == "named_block_relation":
                if block_registry is None:
                    raise CertificateError(
                        "named block relation requires a block relation registry"
                    )
                index = _strict_int(raw_step, "index")
                delete_count = _strict_int(raw_step, "delete_count")
                if delete_count <= 0:
                    raise CertificateError(
                        "block-relation delete_count must be positive"
                    )
                if index < 0 or index + delete_count > len(current.factors):
                    raise CertificateError("block-relation range is out of bounds")
                relation = raw_step.get("relation")
                parameters = raw_step.get("parameters")
                if not isinstance(relation, str) or not relation:
                    raise CertificateError("invalid block relation name")
                if not isinstance(parameters, Mapping):
                    raise CertificateError("block relation parameters must be an object")
                replacement_data = raw_step.get("replacement")
                if not isinstance(replacement_data, list) or not replacement_data:
                    raise CertificateError(
                        "block relation replacement must be a nonempty list"
                    )
                replacements = tuple(
                    model.decode(item) for item in replacement_data
                )
                left = current.factors[index : index + delete_count]
                if not block_registry.verify(
                    relation, left, replacements, parameters, model
                ):
                    raise CertificateError(
                        f"named block relation {relation!r} failed"
                    )
                left_product = Factorization(left).product(model)
                right_product = Factorization(replacements).product(model)
                if not model.equal(left_product, right_product):
                    raise CertificateError(
                        f"named block relation {relation!r} changed the element"
                    )
                after = Factorization(
                    current.factors[:index]
                    + replacements
                    + current.factors[index + delete_count :]
                )
                invariant = "equal_product"
            else:
                raise CertificateError(f"unknown operation kind {kind!r}")

            recorded_after = _decode_state(raw_step.get("after"), model)
            if not after.equal(recorded_after, model):
                raise CertificateError("recorded after-state does not match replay")
            before_product = current.product(model)
            after_product = after.product(model)
            if not model.equal(
                model.decode(raw_step.get("product_before")), before_product
            ):
                raise CertificateError("recorded pre-step product is incorrect")
            if not model.equal(
                model.decode(raw_step.get("product_after")), after_product
            ):
                raise CertificateError("recorded post-step product is incorrect")
            if raw_step.get("invariant") != invariant:
                raise CertificateError("recorded invariant does not match operation")
            if raw_step.get("verified") is not True:
                raise CertificateError("step is not marked verified")
            _check_invariant(
                invariant,
                current,
                after,
                before_product,
                after_product,
                raw_step,
                model,
            )
            if identity_claim and not model.equal(after_product, model.identity()):
                raise CertificateError("identity claim failed after step")
            current = after
        except (IndexError, TypeError, ValueError) as error:
            if isinstance(error, CertificateError):
                raise
            raise CertificateError(f"step {step_number} failed: {error}") from error

    recorded_final = _decode_state(data.get("final"), model)
    if not current.equal(recorded_final, model):
        raise CertificateError("recorded final state does not match replay")
    return ReplayReport(current, len(steps), identity_claim)


def certificate_json(data: Mapping[str, Any]) -> str:
    """Serialize with stable key ordering and a final newline."""

    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=True) + "\n"


def render_markdown(
    data: Mapping[str, Any],
    model: GroupModel[ElementT],
    *,
    registry: RelationRegistry[ElementT] | None = None,
    block_registry: BlockRelationRegistry[ElementT] | None = None,
) -> str:
    """Render a certificate as a compact, readable Markdown replay log."""

    replay_certificate(
        data, model, registry=registry, block_registry=block_registry
    )
    lines = [f"# {data['title']}", "", f"Schema: `{data['schema']}`", ""]
    initial = _decode_state(data["initial"], model)
    lines.extend(["Initial: " + _format_state(initial, model), ""])
    for number, step in enumerate(data["steps"], start=1):
        after = _decode_state(step["after"], model)
        detail = step["kind"]
        if "index" in step:
            detail += f" at {step['index']}"
        if "amount" in step:
            detail += f" by {step['amount']}"
        if "relation" in step:
            detail += f" ({step['relation']})"
        lines.append(f"{number}. `{detail}` -> {_format_state(after, model)}")
    final = _decode_state(data["final"], model)
    lines.extend(["", "Final: " + _format_state(final, model), ""])
    return "\n".join(lines)


def render_latex(
    data: Mapping[str, Any],
    model: GroupModel[ElementT],
    *,
    registry: RelationRegistry[ElementT] | None = None,
    block_registry: BlockRelationRegistry[ElementT] | None = None,
) -> str:
    """Render a replay log as standalone LaTeX-friendly source."""

    replay_certificate(
        data, model, registry=registry, block_registry=block_registry
    )
    title = _latex_escape(str(data["title"]))
    lines = [f"\\section*{{{title}}}", "\\begin{enumerate}"]
    for step in data["steps"]:
        after = _decode_state(step["after"], model)
        operation_label = str(step["kind"])
        if "relation" in step:
            operation_label += f" ({step['relation']})"
        operation = _latex_escape(operation_label)
        state = _latex_escape(_format_state(after, model))
        lines.append(f"  \\item \\texttt{{{operation}}}: \\texttt{{{state}}}")
    lines.extend(["\\end{enumerate}", ""])
    return "\n".join(lines)


def _decode_state(data: Any, model: GroupModel[ElementT]) -> Factorization[ElementT]:
    if not isinstance(data, list):
        raise CertificateError("factorization state must be a list")
    try:
        return Factorization(tuple(model.decode(item) for item in data))
    except (TypeError, ValueError) as error:
        raise CertificateError(f"invalid factorization state: {error}") from error


def _check_invariant(
    invariant: str,
    before: Factorization[ElementT],
    after: Factorization[ElementT],
    before_product: ElementT,
    after_product: ElementT,
    operation: Mapping[str, Any],
    model: GroupModel[ElementT],
) -> None:
    if invariant == "equal_product":
        valid = model.equal(before_product, after_product)
    elif invariant == "conjugate_product":
        conjugator = model.decode(operation.get("conjugator"))
        expected = model.multiply(
            model.multiply(conjugator, before_product), model.inverse(conjugator)
        )
        valid = model.equal(expected, after_product)
    elif invariant == "cyclic_conjugate_product":
        normalized = operation.get("normalized_amount")
        if not isinstance(normalized, int) or isinstance(normalized, bool):
            raise CertificateError("cyclic invariant needs an integer normalized amount")
        prefix = Factorization(before.factors[:normalized]).product(model)
        expected = model.multiply(
            model.multiply(model.inverse(prefix), before_product), prefix
        )
        valid = model.equal(expected, after_product)
    else:
        raise CertificateError(f"unknown invariant {invariant!r}")
    if not valid:
        raise CertificateError(f"operation failed invariant {invariant!r}")


def _strict_int(mapping: Mapping[str, Any], key: str) -> int:
    value = mapping.get(key)
    if not isinstance(value, int) or isinstance(value, bool):
        raise CertificateError(f"{key} must be an integer")
    return value


def _format_state(
    state: Factorization[ElementT], model: GroupModel[ElementT]
) -> str:
    return "(" + ", ".join(model.format(factor) for factor in state.factors) + ")"


def _latex_escape(text: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(character, character) for character in text)
