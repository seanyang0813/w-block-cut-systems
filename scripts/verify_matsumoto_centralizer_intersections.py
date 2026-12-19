#!/usr/bin/env python3
"""Stdlib source controls, not a formal proof of subsurface/CRS geometry.

This fixed audit is independently recomputed from literal chain words.
It is NOT an elementary-Hurwitz certificate or a bounded-search result.
"""
import argparse
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import runpy

ROOT = Path(__file__).resolve().parents[1]
E = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_elliptic_factor_centralizer.py"))
K = runpy.run_path(str(ROOT / "scripts/verify_matsumoto_peripheral.py"))
red, inv, conj, equal = (E[k] for k in ("reduce", "inverse", "conj", "raw_equal"))
cap = K["pointed_images"]  # Full based Aut(F4), NOT its outer quotient.
ID4 = tuple((i,) for i in range(1, 5))
PDF = "papers/margalit_2002_lantern_lemma.pdf"
PDF_SHA = "d0974366460b80274644a2ebe03488d075762b797a8ccef13c14dd494372eb75"
ARTIFACT = ROOT / "search/matsumoto_centralizer_intersections.json"


def power(w, n):
    if type(n) is not int:
        raise ValueError("power must be an exact integer")
    return red((w if n >= 0 else inv(w)) * abs(n))


def add(a, b):
    return tuple((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
                 for i in range(max(len(a), len(b))))


def mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return tuple(out)


def slope_polynomial():
    # Coefficients in ascending powers of n; right/left convention may
    # simultaneously change both off-diagonal signs, but not trace/det.
    A = (((1,), (0, 2)), ((0,), (1,)))
    B = (((1,), (0,)), ((0, 2), (1,)))
    M = tuple(tuple(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j]))
                    for j in range(2)) for i in range(2))
    determinant = add(mul(M[0][0], M[1][1]), tuple(-x for x in mul(M[0][1], M[1][0])))
    trace = add(M[0][0], M[1][1])
    if determinant != (1, 0, 0) or trace != (2, 0, 4):
        raise ValueError("all-integer slope polynomial identity failed")
    return M, determinant, trace


@lru_cache(maxsize=1)
def _baseline():
    if (ROOT / PDF).exists() and sha256((ROOT / PDF).read_bytes()).hexdigest() != PDF_SHA:
        raise ValueError("lantern primary source hash changed")
    a, b, c, j, p, q, _ = E["V"]["sources"]()
    b1 = conj((1, 1, 2, 3), (4,))
    z = (1, 2, 3, 4, 5) * 6
    m = (2, 3, 4) * 4
    gamma = (2, 3, 4, 5) * 10
    mirror = conj(j, a)
    h = red(z + inv(gamma))
    rows = []

    def record(operation, before, after):
        rows.append({"position": len(rows), "operation": operation,
                     "input": before, "output": after, "checker": True})

    if not equal(a + mirror + gamma, m + z) or equal(mirror + a + gamma, m + z):
        raise ValueError("ordered raw lantern or negative control failed")
    if not all(equal(conj(a, (i,)), (i,)) for i in (2, 3, 4)):
        raise ValueError("middle-chain support control failed")
    loop = E["closed_difference"](m, a + a)
    record("ordered-raw-lantern-and-middle-chain", {
        "a": list(a), "a_prime": list(mirror), "gamma": list(gamma)}, {
        "m": list(m), "z": list(z), "aa_prime_gamma_equals_mz": True,
        "reversed_order_equals_mz": False, "a_commutes_middle_chain": True,
        "m_closed_a_squared_even_inner_loop": list(loop)})

    palindrome = (1, 2, 3, 4, 5, 5, 4, 3, 2, 1)
    if not equal(h, palindrome * 2 + inv(z)) or not equal(a + mirror, m + h):
        raise ValueError("exact pants-kernel correction failed")
    if cap(h) != ID4 or cap(z) == ID4 or equal(h, ()) or equal(conj(j, h), h):
        raise ValueError("framed cap-one or noncentral negative control failed")
    if cap(a + mirror) != cap(m) or equal(a + mirror, m):
        raise ValueError("raw versus framed capping distinction failed")
    record("exact-noncentral-kernel-and-framed-cap", {"h": list(h)}, {
        "palindrome": list(palindrome), "h_equals_palindrome_squared_z_inverse": True,
        "cap_one_images": [list(x) for x in cap(h)], "z_cap_one_nonidentity": True,
        "h_raw_nonidentity": True, "h_commutes_j": False,
        "aa_prime_equals_m_before_cap": False, "aa_prime_equals_m_after_framed_cap": True})

    u = red(c + conj(j, c))
    v = red(p + p + (-3,))
    va = conj(inv(p) + inv(q), v)
    h1 = red(va + inv(u))
    h3 = conj((p + q) * 3, va)
    k = red(h1 + h3)
    if not equal(k, m + inv(z)) or not equal(conj(j, m), m):
        raise ValueError("old symmetric witness is not the odd-chain multitwist")
    # Exact quotient of k: closed target is a^2, not an H-membership guess.
    quotient = E["q_even"](E["closed_difference"](k, a + a))
    if quotient != (-1,):
        raise ValueError("odd-chain witness unexpectedly in raw factor group")
    record("symmetric-witness-is-odd-chain", {"h1": list(h1), "h3": list(h3)}, {
        "k_equals_m_z_inverse": True, "m_commutes_j": True,
        "raw_stabilizer_quotient_word": list(quotient)})

    if not equal(conj(p, a), b1) or not equal(conj(q, b1), b):
        raise ValueError("source nonseparating transports failed")
    record("nonseparating-normalizer-transports", {"p": list(p), "q": list(q)}, {
        "p_a_p_inverse": list(b1), "q_B1_q_inverse": list(b),
        "both_commute_j": equal(conj(p, j), j) and equal(conj(q, j), j)})
    if rows[-1]["output"]["both_commute_j"] is not True:
        raise ValueError("transport does not preserve elliptic involution")

    for name, x in (("a", a), ("c", c)):
        xp = conj(j, x)
        paired = red(x + xp)
        raw_commutes = equal(conj(j, paired), paired)
        if raw_commutes != (name == "c") or cap(conj(j, paired)) != cap(paired):
            raise ValueError("paired product capping distinction failed")
        for n in (-2, -1, 1, 2):
            r = red(power(x, n) + power(xp, -n))
            jn = conj(power(x, n), j)
            if not equal(jn + inv(j), r) or not equal(conj(j, r), inv(r)) or equal(r, ()):
                raise ValueError("source power commutator/inversion failed")
            witness = u if name == "c" else m
            raw_shared = equal(conj(witness, r), r)
            if not raw_shared or cap(conj(witness, r)) != cap(r):
                raise ValueError("common-centralizer witness distinction failed")
            record("nonzero-power-source-control", {"factor": name, "n": n, "r": list(r)}, {
                "jn_j_inverse_equals_r": True, "j_inverts_r": True, "r_raw_nonidentity": True,
                "paired_product_raw_commutes_j": raw_commutes,
                "paired_product_framed_cap_commutes_j": True,
                "witness": list(witness), "witness_raw_commutes_r": raw_shared,
                "witness_in_raw_factor_group": name == "c",
                "witness_framed_cap_commutes_r": True})
    matrix, determinant, trace = slope_polynomial()
    record("all-integer-slope-polynomial", {"coefficient_order": "ascending powers of n"}, {
        "matrix": matrix, "determinant": determinant, "trace": trace,
        "surface": "four-holed-sphere curve slopes, not genus-two homology"})
    return {"schema": "huang-hurwitz/centralizer-intersection-audit/v1",
            "relation_registry": "centralizer-intersection-controls/v1",
            "external_source": {"path": PDF, "sha256": PDF_SHA},
            "scope": {"finite_source_controls": True, "all_n_polynomial_identity": True,
                      "subsurface_and_CRS_geometry_formalized": False,
                      "whole_marked_factor_presentation": False,
                      "new_elementary_Hurwitz_certificate": False}, "steps": rows}


def canonical(value):
    return json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n"


def expected():
    return json.loads(canonical(_baseline()))


def verify(data):
    if canonical(data) != canonical(_baseline()):
        raise ValueError("centralizer-intersection source audit mismatch")
    return len(data["steps"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.write:
        ARTIFACT.write_text(canonical(expected()))
    count = verify(json.loads(ARTIFACT.read_text()))
    print(f"PASS independent centralizer-intersection controls: {count} operations")
    print("Scope: raw/framed source identities and slope polynomial; the support and intersection theorem remain ordinary proofs.")


if __name__ == "__main__":
    main()
