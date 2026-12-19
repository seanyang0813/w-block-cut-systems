"""Strict, step-by-step verification of every displayed equality in Section 5."""

from __future__ import annotations

import hashlib
import json
from collections import deque
from functools import lru_cache
from typing import Any, Iterable, Mapping, Sequence

from .braid import ArtinBraidModel, BraidWord, genus_two_chain_model
from .certificate import CertificateError, certificate_json


Token = str
Tokens = tuple[Token, ...]
SCHEMA = "huang-hurwitz/section5-word-certificate/v1"
RELATION_REGISTRY_SCHEMA = "huang-hurwitz/section5-relation-registry/v1"
RAW = ArtinBraidModel(5)
GENUS_TWO = genus_two_chain_model()


def _digits(text: str) -> Tokens:
    if any(character not in "1234" for character in text):
        raise ValueError(f"not a positive four-chain word: {text!r}")
    return tuple(text)


def _power(text: str, exponent: int) -> Tokens:
    return _digits(text) * exponent


def _conjugate(conjugator: BraidWord, element: BraidWord) -> BraidWord:
    return conjugator.multiply(element).multiply(conjugator.inverse())


SIGMA = RAW.word(1, 2).power(6)
GAMMA = RAW.word(3, 4).power(6)
NAMED_EXPANSIONS: Mapping[Token, BraidWord] = {
    "sigma": SIGMA,
    "gamma": GAMMA,
    "alpha": _conjugate(RAW.word(-4, -3), SIGMA),
    "D": _conjugate(RAW.word(2, 1, 1, 2), RAW.word(3)),
    "E": _conjugate(RAW.word(4, 4, -1, -1, -2), RAW.word(3)),
    "F": _conjugate(RAW.word(3, 4).power(-3), RAW.word(2)),
    "G": _conjugate(RAW.word(-4, -4, 1, 1, 2), RAW.word(3)),
    "Gprime": _conjugate(RAW.word(1, 1, 2), RAW.word(3)),
    "alphaprime": _conjugate(RAW.word(-3), SIGMA),
    "alphadoubleprime": _conjugate(RAW.word(-2, -3), SIGMA),
    "W": RAW.word(4, 3, 2, 1, 1, 2, 3, 4),
    "Wprime": RAW.word(3, 2, 1, 1, 2, 3),
}


def expand_tokens(tokens: Sequence[Token]) -> BraidWord:
    result = RAW.identity()
    for token in tokens:
        if token in {"1", "2", "3", "4"}:
            factor = RAW.word(int(token))
        elif token in NAMED_EXPANSIONS:
            factor = NAMED_EXPANSIONS[token]
        else:
            raise CertificateError(f"unknown Section 5 token {token!r}")
        result = RAW.multiply(result, factor)
    return result


DISPLAY: Mapping[str, str] = {
    "hamada": "alpha D sigma E gamma F G",
    "s5.1": "alpha D (12)^6 E (34)^6 F G",
    "s5.2": "alpha D (12)^3 211 211 E 44 3443 (34)^3 F G",
    "s5.3": "alpha D (12)^3 (211)(44)3(211)(3443)(34)^3 F G",
    "s5.4": "alpha D 2112 11(211)(44)3(211)(3443)2(34)^3 G",
    "s5.5": "alpha(2112)3(11)21144321134432(344344)G",
    "s5.6": "alpha211231121144321134432(3443)G'44",
    "s5.7": "alpha'42112311211443211344323443G'4",
    "s5.8": "alpha'(11211243)211443211344323443G'4",
    "s5.9": "alpha''(11243)211443211344323443G'4(112)",
    "s5.10": "alpha''(11243)211443211344323443(112)34",
    "s5.11": "1124321144321134432(11)3443234alpha''",
    "s5.12": "1124321144321134432113442324alpha''",
    "s5.13": "2112432114432113443211344234alpha'",
    "s5.14": "211243211443211344321134(2343)alpha'",
    "s5.15": "3211243211443211344321134234(12)^6",
    "s5.16": "32112432114432113443211(23423)(12)^6",
    "s5.17": "321124321144321134W23(12)^6",
    "s5.18": "3211243211(44321134)(23)W(12)^6",
    "s5.19": "3211243211(23433211)23W(12)^6",
    "s5.20": "32112W3321123W(12)^6",
    "s5.21": "321123321123WW(12)^6",
    "s5.22": "W'W'WW(12)^6",
    "s5.23": "(1234)^10",
    "identity": "I",
}


STATES: Mapping[str, Tokens] = {
    "hamada": ("alpha", "D", "sigma", "E", "gamma", "F", "G"),
    "s5.1": ("alpha", "D", *_power("12", 6), "E", *_power("34", 6), "F", "G"),
    "s5.2": (
        "alpha", "D", *_power("12", 3), *_digits("211211"), "E",
        *_digits("443443"), *_power("34", 3), "F", "G",
    ),
    "s5.3": (
        "alpha", "D", *_power("12", 3), *_digits("2114432113443"),
        *_power("34", 3), "F", "G",
    ),
    "s5.4": (
        "alpha", "D", *_digits("21121121144321134432"),
        *_power("34", 3), "G",
    ),
    "s5.5": (
        "alpha", *_digits("211231121144321134432344344"), "G",
    ),
    "s5.6": (
        "alpha", *_digits("2112311211443211344323443"), "Gprime", "4", "4",
    ),
    "s5.7": (
        "alphaprime", *_digits("42112311211443211344323443"), "Gprime", "4",
    ),
    "s5.8": (
        "alphaprime", *_digits("11211243211443211344323443"), "Gprime", "4",
    ),
    "s5.9": (
        "alphadoubleprime", *_digits("11243211443211344323443"),
        "Gprime", "4", *_digits("112"),
    ),
    "s5.10": (
        "alphadoubleprime", *_digits("1124321144321134432344311234"),
    ),
    "s5.11": (
        *_digits("1124321144321134432113443234"), "alphadoubleprime",
    ),
    "s5.12": (
        *_digits("1124321144321134432113442324"), "alphadoubleprime",
    ),
    "s5.13": (
        *_digits("2112432114432113443211344234"), "alphaprime",
    ),
    "s5.14": (
        *_digits("2112432114432113443211342343"), "alphaprime",
    ),
    "s5.15": (*_digits("3211243211443211344321134234"), *_power("12", 6)),
    "s5.16": (*_digits("3211243211443211344321123423"), *_power("12", 6)),
    "s5.17": (*_digits("321124321144321134"), "W", "2", "3", *_power("12", 6)),
    "s5.18": (
        *_digits("32112432114432113423"), "W", *_power("12", 6),
    ),
    "s5.19": (
        *_digits("32112432112343321123"), "W", *_power("12", 6),
    ),
    "s5.20": (
        *_digits("32112"), "W", *_digits("3321123"), "W", *_power("12", 6),
    ),
    "s5.21": (*_digits("321123321123"), "W", "W", *_power("12", 6)),
    "s5.22": ("Wprime", "Wprime", "W", "W", *_power("12", 6)),
    "s5.23": _power("1234", 10),
    "identity": (),
}


FIXED_REWRITES: Mapping[str, tuple[Tokens, Tokens, str]] = {
    "two_chain_sigma": (("sigma",), _power("12", 6), "2-chain relation"),
    "two_chain_gamma": (("gamma",), _power("34", 6), "2-chain relation"),
    "E_naturality": (
        (*_digits("211"), "E", *_digits("44")),
        (*_digits("443211"),),
        "definition of E, naturality, cancellation, and commutation",
    ),
    "F_naturality": (
        (*_power("34", 3), "F"),
        ("2", *_power("34", 3)),
        "definition F=(34)^-3(c_2) and naturality",
    ),
    "D_naturality": (
        ("D", *_digits("2112")),
        (*_digits("21123"),),
        "definition D=(2112)(c_3) and naturality",
    ),
    "Gprime_naturality": (
        ("4", "4", "G"),
        ("Gprime", "4", "4"),
        "G'=t_4^2(G) and naturality",
    ),
    "alphaprime_naturality": (
        ("4", "alpha"),
        ("alphaprime", "4"),
        "alpha'=t_4(alpha) and naturality",
    ),
    "alphadoubleprime_naturality": (
        ("alphaprime", *_digits("112")),
        (*_digits("112"), "alphadoubleprime"),
        "alpha''=(112)^-1(alpha') and naturality",
    ),
    "Gprime_definition": (
        ("Gprime", "4", *_digits("112")),
        (*_digits("11234"),),
        "G'=(112)(c_3), naturality, and 4 commuting with 1,2",
    ),
    "alpha_double_to_prime": (
        ("2", "alphadoubleprime"),
        ("alphaprime", "2"),
        "2 alpha'' = alpha' 2 by the curve definitions",
    ),
    "alpha_prime_to_sigma": (
        ("3", "alphaprime"),
        ("sigma", "3"),
        "alpha'=t_3^-1(sigma), hence 3 alpha'=sigma 3",
    ),
    "abbreviate_W": (
        _digits("43211234"), ("W",), "definition W=43211234",
    ),
    "abbreviate_Wprime": (
        _digits("321123"), ("Wprime",), "definition W'=321123",
    ),
    "W_commutes_1": (("W", "1"), ("1", "W"), "W fixes c_1"),
    "W_commutes_2": (("W", "2"), ("2", "W"), "W fixes c_2"),
    "W_commutes_3": (("W", "3"), ("3", "W"), "W fixes c_3"),
    "baykur_korkmaz_terminal": (
        ("Wprime", "Wprime", "W", "W", *_power("12", 6)),
        _power("1234", 10),
        "Baykur-Korkmaz Section 3.2 terminal identity",
    ),
}


def generate_section5_certificate() -> dict[str, Any]:
    builder = _Section5Builder("hamada")
    builder.transition(
        "s5.1",
        [
            _rewrite("two_chain_sigma"),
            _rewrite("two_chain_gamma"),
        ],
    )
    builder.transition(
        "s5.2",
        [
            _braid(_power("12", 3), _digits("211211"), occurrence=-1),
            _braid(_power("34", 3), _digits("443443"), occurrence=0),
        ],
    )
    builder.transition("s5.3", [_rewrite("E_naturality")])
    builder.transition(
        "s5.4",
        [
            _braid(_power("12", 3), _digits("211211")),
            _rewrite("F_naturality"),
        ],
    )
    builder.transition(
        "s5.5",
        [
            _rewrite("D_naturality"),
            _braid(_power("34", 3), _digits("344344")),
        ],
    )
    builder.transition("s5.6", [_rewrite("Gprime_naturality")])
    builder.transition(
        "s5.7",
        [
            _cyclic(-1),
            _rewrite("alphaprime_naturality"),
        ],
    )
    builder.transition(
        "s5.8", [_braid(_digits("42112311"), _digits("11211243"))]
    )
    builder.transition(
        "s5.9",
        [
            _rewrite("alphadoubleprime_naturality"),
            _cyclic(3),
        ],
    )
    builder.transition("s5.10", [_rewrite("Gprime_definition")])
    builder.transition(
        "s5.11",
        [
            _cyclic(1),
            _braid(_digits("344311"), _digits("113443")),
        ],
    )
    builder.transition("s5.12", [_braid(_digits("323"), _digits("232"))])
    builder.transition(
        "s5.13",
        [
            _braid(_digits("24"), _digits("42"), occurrence=-1),
            _rewrite("alpha_double_to_prime"),
            _cyclic(-1),
        ],
    )
    builder.transition("s5.14", [_braid(_digits("4234"), _digits("2343"))])
    builder.transition(
        "s5.15",
        [
            _rewrite("alpha_prime_to_sigma"),
            _cyclic(-1),
            _rewrite("two_chain_sigma"),
        ],
    )
    builder.transition("s5.16", [_braid(_digits("34234"), _digits("23423"))])
    builder.transition("s5.17", [_rewrite("abbreviate_W")])
    builder.transition(
        "s5.18",
        [
            _rewrite("W_commutes_2"),
            _rewrite("W_commutes_3"),
        ],
    )
    builder.transition(
        "s5.19", [_braid(_digits("44321134"), _digits("23433211"))]
    )
    builder.transition("s5.20", [_rewrite("abbreviate_W")])
    builder.transition(
        "s5.21",
        [
            _rewrite("W_commutes_3"),
            _rewrite("W_commutes_3"),
            _rewrite("W_commutes_2"),
            _rewrite("W_commutes_1"),
            _rewrite("W_commutes_1"),
            _rewrite("W_commutes_2"),
            _rewrite("W_commutes_3"),
        ],
    )
    builder.transition(
        "s5.22",
        [
            _rewrite("abbreviate_Wprime"),
            _rewrite("abbreviate_Wprime"),
        ],
    )
    builder.transition("s5.23", [_rewrite("baykur_korkmaz_terminal")])
    builder.transition("identity", [_four_chain()])
    certificate = builder.finish()
    verify_section5_certificate(certificate)
    return certificate


class _Section5Builder:
    def __init__(self, initial_state_id: str) -> None:
        self.state_id = initial_state_id
        self.state = STATES[initial_state_id]
        self.steps: list[dict[str, Any]] = []

    def transition(self, target_id: str, operations: Sequence[Mapping[str, Any]]) -> None:
        before_id = self.state_id
        before = self.state
        current = before
        applications: list[dict[str, Any]] = []
        for operation in operations:
            current, application = _apply_operation(current, operation)
            applications.append(application)
        expected = STATES[target_id]
        if current != expected:
            raise CertificateError(
                f"Section 5 construction {before_id}->{target_id} produced\n"
                f"{current!r}\ninstead of\n{expected!r}"
            )
        checker = GENUS_TWO if target_id == "identity" else RAW
        left = expand_tokens(before)
        right = expand_tokens(current)
        if not checker.equal(left, right):
            raise CertificateError(
                f"independent equality failed for {before_id}->{target_id}"
            )
        independent = _independent_check(checker, left, right)
        self.steps.append(
            {
                "from": before_id,
                "to": target_id,
                "previous_word": DISPLAY[before_id],
                "resulting_word": DISPLAY[target_id],
                "before_tokens": list(before),
                "after_tokens": list(current),
                "applications": applications,
                "independent_check": independent,
            }
        )
        self.state_id = target_id
        self.state = current

    def finish(self) -> dict[str, Any]:
        return {
            "schema": SCHEMA,
            "relation_registry": {
                "schema": RELATION_REGISTRY_SCHEMA,
                "fixed_relations": sorted(FIXED_REWRITES),
                "structural_relations": [
                    "braid_and_commutation",
                    "cyclic_rotation_of_central_identity_word",
                    "capped_4_chain_(1234)^10=I",
                ],
            },
            "source": {
                "paper": "Evan Huang, Equivalent genus-2 factorizations of type (4, 3)",
                "arxiv": "2602.20451v1",
                "section": 5,
                "pdf_pages": [5, 6, 7],
            },
            "conventions": {
                "factor_order": "left-to-right",
                "action_order": "rightmost-first",
                "indices": "zero-based token offsets; end offsets exclusive",
                "independent_model": "faithful Artin action of B_5, except capped 4-chain quotient",
            },
            "initial_state": "hamada",
            "initial_tokens": list(STATES["hamada"]),
            "steps": self.steps,
            "final_state": self.state_id,
            "final_tokens": list(self.state),
        }


def verify_section5_certificate(data: Mapping[str, Any]) -> None:
    if not isinstance(data, Mapping) or data.get("schema") != SCHEMA:
        raise CertificateError("unsupported Section 5 certificate schema")
    expected_registry = {
        "schema": RELATION_REGISTRY_SCHEMA,
        "fixed_relations": sorted(FIXED_REWRITES),
        "structural_relations": [
            "braid_and_commutation",
            "cyclic_rotation_of_central_identity_word",
            "capped_4_chain_(1234)^10=I",
        ],
    }
    if data.get("relation_registry") != expected_registry:
        raise CertificateError("unsupported or incomplete Section 5 relation registry")
    if data.get("initial_state") != "hamada":
        raise CertificateError("Section 5 certificate must start at Hamada's word")
    current_id = "hamada"
    current = STATES[current_id]
    if data.get("initial_tokens") != list(current):
        raise CertificateError("incorrect initial Section 5 tokens")
    steps = data.get("steps")
    if not isinstance(steps, list):
        raise CertificateError("Section 5 steps must be a list")
    for step_number, step in enumerate(steps):
        if not isinstance(step, Mapping):
            raise CertificateError(f"Section 5 step {step_number} is not an object")
        target_id = step.get("to")
        if step.get("from") != current_id or target_id not in STATES:
            raise CertificateError(f"Section 5 step {step_number} has bad state ids")
        if step.get("previous_word") != DISPLAY[current_id]:
            raise CertificateError(f"Section 5 step {step_number} has bad previous display")
        if step.get("resulting_word") != DISPLAY[target_id]:
            raise CertificateError(f"Section 5 step {step_number} has bad resulting display")
        if step.get("before_tokens") != list(current):
            raise CertificateError(f"Section 5 step {step_number} before-state mismatch")
        applications = step.get("applications")
        if not isinstance(applications, list) or not applications:
            raise CertificateError(f"Section 5 step {step_number} has no justification")
        before = current
        for application_number, recorded in enumerate(applications):
            try:
                current, expected_record = _replay_application(current, recorded)
            except (TypeError, ValueError, IndexError) as error:
                if isinstance(error, CertificateError):
                    raise
                raise CertificateError(
                    f"Section 5 step {step_number}, application "
                    f"{application_number} failed: {error}"
                ) from error
            if recorded != expected_record:
                raise CertificateError(
                    f"Section 5 step {step_number}, application "
                    f"{application_number} metadata mismatch"
                )
        if current != STATES[target_id] or step.get("after_tokens") != list(current):
            raise CertificateError(f"Section 5 step {step_number} result mismatch")
        checker = GENUS_TWO if target_id == "identity" else RAW
        left = expand_tokens(before)
        right = expand_tokens(current)
        expected_check = _independent_check(checker, left, right)
        if step.get("independent_check") != expected_check or not checker.equal(left, right):
            raise CertificateError(
                f"Section 5 step {step_number} independent equality failed"
            )
        current_id = str(target_id)
    if data.get("final_state") != current_id or data.get("final_tokens") != list(current):
        raise CertificateError("Section 5 final state mismatch")
    if current_id != "identity" or current:
        raise CertificateError("Section 5 certificate does not end at the identity")


def render_section5_markdown(data: Mapping[str, Any]) -> str:
    verify_section5_certificate(data)
    lines = [
        "# Huang Section 5 replay",
        "",
        "Every offset below is zero-based and its end is exclusive. Each line is",
        "independently compared using the faithful Artin action of `B_5`; only the",
        "last capped 4-chain step uses `B_5/<(Delta^2)^2>`.",
        "",
    ]
    for index, step in enumerate(data["steps"], start=1):
        lines.extend(
            [
                f"## {index}. {step['from']} -> {step['to']}",
                "",
                f"Previous: `${step['previous_word']}`",
                "",
            ]
        )
        for application in step["applications"]:
            start, end = application["position"]
            lines.append(
                f"- `{application['relation']}` at tokens `[{start}:{end}]`: "
                f"`{_format_tokens(application['matched'])}` -> "
                f"`{_format_tokens(application['replacement'])}`"
            )
            for micro in application.get("witness", []):
                lines.append(
                    f"  - `{micro['relation']}` at local token "
                    f"`{micro['position']}`"
                )
        check = step["independent_check"]
        lines.extend(
            [
                "",
                f"Result: `${step['resulting_word']}`",
                "",
                f"Independent equality: `{check['equal']}` in "
                f"`{check['model']}` (digest `{check['left_digest']}`).",
                "",
            ]
        )
    return "\n".join(lines)


def render_section5_latex(data: Mapping[str, Any]) -> str:
    verify_section5_certificate(data)
    lines = ["\\section*{Huang Section 5 replay}", "\\begin{enumerate}"]
    for step in data["steps"]:
        relations = ", ".join(
            f"{application['relation']}@[{application['position'][0]}:{application['position'][1]}]"
            for application in step["applications"]
        )
        lines.append(
            "  \\item \\texttt{" + _latex_escape(step["previous_word"]) + "}"
            + " $\\longrightarrow$ \\texttt{" + _latex_escape(step["resulting_word"]) + "}; "
            + "\\textit{" + _latex_escape(relations) + "}."
        )
    lines.extend(["\\end{enumerate}", ""])
    return "\n".join(lines)


def section5_json(data: Mapping[str, Any]) -> str:
    return certificate_json(data)


def _rewrite(name: str, *, occurrence: int = 0) -> Mapping[str, Any]:
    return {"kind": "rewrite", "relation": name, "occurrence": occurrence}


def _braid(before: Tokens, after: Tokens, *, occurrence: int = 0) -> Mapping[str, Any]:
    return {
        "kind": "braid_commutation",
        "before": list(before),
        "after": list(after),
        "occurrence": occurrence,
    }


def _cyclic(amount: int) -> Mapping[str, Any]:
    return {"kind": "cyclic_identity_rotation", "amount": amount}


def _four_chain() -> Mapping[str, Any]:
    return {"kind": "four_chain"}


def _apply_operation(
    state: Tokens, operation: Mapping[str, Any]
) -> tuple[Tokens, dict[str, Any]]:
    kind = operation.get("kind")
    if kind == "rewrite":
        relation = operation.get("relation")
        if relation not in FIXED_REWRITES:
            raise CertificateError(f"unknown Section 5 relation {relation!r}")
        before, after, basis = FIXED_REWRITES[str(relation)]
        start = _find_subsequence(state, before, int(operation.get("occurrence", 0)))
        return _replace_at(state, start, before, after, str(relation), basis)
    if kind == "braid_commutation":
        before = tuple(operation.get("before", []))
        after = tuple(operation.get("after", []))
        if not before or not after or any(token not in {"1", "2", "3", "4"} for token in before + after):
            raise CertificateError("braid/commutation rewrites require positive digit words")
        witness = positive_braid_witness(before, after)
        start = _find_subsequence(state, before, int(operation.get("occurrence", 0)))
        return _replace_at(
            state,
            start,
            before,
            after,
            "braid_and_commutation",
            "explicit positive braid/commutation micro-witness",
            witness=witness,
        )
    if kind == "cyclic_identity_rotation":
        amount = operation.get("amount")
        if not isinstance(amount, int) or isinstance(amount, bool):
            raise CertificateError("cyclic rotation amount must be an integer")
        normalized = 0 if not state else amount % len(state)
        after = state[normalized:] + state[:normalized]
        if not RAW.equal(expand_tokens(state), expand_tokens(after)):
            raise CertificateError(
                "cyclic Section 5 rotation is not equal in the independent raw B_5 check"
            )
        application = {
            "kind": kind,
            "relation": "cyclic_rotation_of_central_identity_word",
            "position": [0, len(state)],
            "amount": amount,
            "normalized_amount": normalized,
            "matched": list(state),
            "replacement": list(after),
            "basis": "cyclic rotation; the expanded word is the central four-chain square",
            "independent_equal": True,
        }
        return after, application
    if kind == "four_chain":
        before = _power("1234", 10)
        if state != before:
            raise CertificateError("4-chain relation applied to the wrong word")
        after: Tokens = ()
        if not GENUS_TWO.equal(expand_tokens(state), GENUS_TWO.identity()):
            raise CertificateError("capped 4-chain quotient check failed")
        return after, {
            "kind": kind,
            "relation": "capped_4_chain_(1234)^10=I",
            "position": [0, len(state)],
            "matched": list(state),
            "replacement": [],
            "basis": "4-chain relation on the capped genus-2 surface",
            "independent_equal": True,
        }
    raise CertificateError(f"unknown Section 5 operation {kind!r}")


def _replace_at(
    state: Tokens,
    start: int,
    before: Tokens,
    after: Tokens,
    relation: str,
    basis: str,
    *,
    witness: Sequence[Mapping[str, Any]] = (),
) -> tuple[Tokens, dict[str, Any]]:
    end = start + len(before)
    if state[start:end] != before:
        raise CertificateError(f"relation {relation!r} does not match its position")
    if not RAW.equal(expand_tokens(before), expand_tokens(after)):
        raise CertificateError(f"relation {relation!r} failed the raw Artin check")
    result = state[:start] + after + state[end:]
    application = {
        "kind": "rewrite",
        "relation": relation,
        "position": [start, end],
        "matched": list(before),
        "replacement": list(after),
        "basis": basis,
        "independent_equal": True,
    }
    if witness:
        application["witness"] = [dict(item) for item in witness]
    return result, application


def _replay_application(
    state: Tokens, recorded: Mapping[str, Any]
) -> tuple[Tokens, dict[str, Any]]:
    if not isinstance(recorded, Mapping):
        raise CertificateError("Section 5 application must be an object")
    kind = recorded.get("kind")
    position = recorded.get("position")
    if (
        not isinstance(position, list)
        or len(position) != 2
        or any(not isinstance(value, int) or isinstance(value, bool) for value in position)
    ):
        raise CertificateError("invalid Section 5 application position")
    start, end = position
    if start < 0 or end < start or end > len(state):
        raise CertificateError("Section 5 application position is out of range")
    if kind == "rewrite":
        relation = recorded.get("relation")
        matched = tuple(recorded.get("matched", []))
        replacement = tuple(recorded.get("replacement", []))
        if state[start:end] != matched:
            raise CertificateError("recorded rewrite does not match current tokens")
        if relation == "braid_and_commutation":
            witness = positive_braid_witness(matched, replacement)
            return _replace_at(
                state,
                start,
                matched,
                replacement,
                "braid_and_commutation",
                "explicit positive braid/commutation micro-witness",
                witness=witness,
            )
        if relation not in FIXED_REWRITES:
            raise CertificateError(f"unregistered relation {relation!r}")
        expected_before, expected_after, basis = FIXED_REWRITES[str(relation)]
        if matched != expected_before or replacement != expected_after:
            raise CertificateError(f"bad instantiation of relation {relation!r}")
        return _replace_at(
            state,
            start,
            expected_before,
            expected_after,
            str(relation),
            basis,
        )
    if kind == "cyclic_identity_rotation":
        return _apply_operation(
            state,
            {"kind": kind, "amount": recorded.get("amount")},
        )
    if kind == "four_chain":
        return _apply_operation(state, {"kind": "four_chain"})
    raise CertificateError(f"unsupported recorded application {kind!r}")


@lru_cache(maxsize=None)
def positive_braid_witness(start: Tokens, target: Tokens) -> tuple[dict[str, Any], ...]:
    """Find a deterministic positive braid/commutation rewrite path."""

    if start == target:
        return ()
    if len(start) != len(target):
        raise CertificateError("positive braid rewrites preserve word length")
    if any(token not in {"1", "2", "3", "4"} for token in start + target):
        raise CertificateError("positive braid witness only accepts digits 1 through 4")
    queue: deque[Tokens] = deque([start])
    predecessor: dict[Tokens, tuple[Tokens, dict[str, Any]] | None] = {start: None}
    max_states = 250_000
    while queue:
        current = queue.popleft()
        for neighbor, edge in _positive_braid_neighbors(current):
            if neighbor in predecessor:
                continue
            predecessor[neighbor] = (current, edge)
            if neighbor == target:
                path: list[dict[str, Any]] = []
                cursor = target
                while predecessor[cursor] is not None:
                    parent, parent_edge = predecessor[cursor]
                    path.append(parent_edge)
                    cursor = parent
                path.reverse()
                return tuple(path)
            if len(predecessor) >= max_states:
                raise CertificateError(
                    f"positive braid witness exceeded {max_states} states"
                )
            queue.append(neighbor)
    raise CertificateError(
        f"no positive braid/commutation witness from {_format_tokens(start)} "
        f"to {_format_tokens(target)}"
    )


def _positive_braid_neighbors(word: Tokens) -> Iterable[tuple[Tokens, dict[str, Any]]]:
    for position in range(len(word) - 1):
        left = int(word[position])
        right = int(word[position + 1])
        if abs(left - right) >= 2:
            replacement = (word[position + 1], word[position])
            yield (
                word[:position] + replacement + word[position + 2 :],
                {
                    "relation": f"commutation_{left}_{right}",
                    "position": position,
                    "before": [str(left), str(right)],
                    "after": [str(right), str(left)],
                },
            )
    for position in range(len(word) - 2):
        first = int(word[position])
        middle = int(word[position + 1])
        third = int(word[position + 2])
        if first == third and abs(first - middle) == 1:
            replacement = (word[position + 1], word[position], word[position + 1])
            yield (
                word[:position] + replacement + word[position + 3 :],
                {
                    "relation": f"braid_{first}_{middle}_{first}",
                    "position": position,
                    "before": [str(first), str(middle), str(first)],
                    "after": [str(middle), str(first), str(middle)],
                },
            )


def _find_subsequence(state: Tokens, pattern: Tokens, occurrence: int) -> int:
    matches = [
        index
        for index in range(len(state) - len(pattern) + 1)
        if state[index : index + len(pattern)] == pattern
    ]
    if not matches:
        raise CertificateError(
            f"could not find {_format_tokens(pattern)} in {_format_tokens(state)}"
        )
    try:
        return matches[occurrence]
    except IndexError as error:
        raise CertificateError(
            f"occurrence {occurrence} is unavailable; found positions {matches}"
        ) from error


def _independent_check(model, left: BraidWord, right: BraidWord) -> dict[str, Any]:
    left_digest = _key_digest(model.canonical_key(left))
    right_digest = _key_digest(model.canonical_key(right))
    return {
        "model": model.descriptor()["quotient_name"]
        if "quotient_name" in model.descriptor()
        else "faithful Artin action of B_5 on F_5",
        "equal": bool(model.equal(left, right)),
        "left_digest": left_digest,
        "right_digest": right_digest,
    }


def _key_digest(key: Any) -> str:
    encoded = json.dumps(key, separators=(",", ":"), ensure_ascii=True)
    return hashlib.sha256(encoded.encode("ascii")).hexdigest()


def _format_tokens(tokens: Sequence[Token]) -> str:
    return " ".join(tokens) if tokens else "I"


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
        "'": r"\textquotesingle{}",
    }
    return "".join(replacements.get(character, character) for character in text)
