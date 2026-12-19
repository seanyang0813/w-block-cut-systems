"""Finite closed equalities and plane arithmetic used by the word theorem."""

from pathlib import Path
import hashlib

from .matsumoto_graph import source_generators
from .neighbors import CLOSED_GENUS_TWO_MODEL as CLOSED, MATSUMOTO_BRAID_MODEL as BRAID


def _conj(g,x):
    return g.multiply(x).multiply(g.inverse())


def _vector(matrix,v):
    return tuple(sum(matrix[i][k]*v[k] for k in range(4)) for i in range(4))


def _plucker(plane):
    x,y = plane
    return tuple(x[i]*y[j]-x[j]*y[i] for i in range(4) for j in range(i+1,4))


def normalizer_audit(root: Path):
    a,b,c,d,j = source_generators()
    s,p0 = BRAID.word(3),BRAID.word(1,5)
    iota = BRAID.word(1,2,3,4,5,5,4,3,2,1)
    z = b.multiply(c)
    identities = [("s_fixes_a",_conj(s,a),a),
                  ("s_on_b",_conj(s,b),_conj(z.inverse(),b)),
                  ("s_on_c",_conj(s,c),_conj(z.inverse(),c)),
                  ("s_fixes_d",_conj(s,d),d),
                  ("s_fixes_j",_conj(s,j),j),
                  ("s_kernel_relation",s.multiply(p0.power(-2)),z.inverse()),
                  ("p0_fixes_b",_conj(p0,b),b),
                  ("p0_fixes_c",_conj(p0,c),c)]
    relations = []
    for name,left,right in identities:
        if not CLOSED.equal(left,right):
            raise AssertionError(f"normalizer source relation failed: {name}")
        relations.append({"name": name,"left": list(left.letters),"right": list(right.letters),
                          "closed_equal": True})
    plane = ((-1,0,1,0),(0,0,0,1))
    rows = []
    for k in range(-5,6):
        m = CLOSED.homology_matrix(p0.power(k))
        selected = tuple(_vector(m,v) for v in plane)
        even = k % 2 == 0
        witness = None
        if even:
            n = CLOSED.homology_matrix(b.power(k//2))
            witness = tuple(_vector(n,v) for v in plane)
            if _plucker(selected) != _plucker(witness):
                raise AssertionError("even orbit witness failed")
        rows.append({"k": k,"plane_basis": [list(v) for v in selected],
                     "required_L_second_column_from_proof": [k,1],
                     "orbit_parity_from_ordinary_proof": even,
                     "B_witness_exponent": k//2 if even else None,
                     "B_witness_plane": [list(v) for v in witness] if even else None})
    cert = root/"certificates/matsumoto_stabilizer_t3.json"
    return {"schema": "huang-hurwitz/matsumoto-word-normalizer/v1",
            "action_registry": {"version": "matsumoto-closed-action/v1","relations": relations},
            "source_words": {"s": list(s.letters),"p0": list(p0.letters),"iota": list(iota.letters)},
            "plane_rows": rows,
            "source_C_certificate": {"path": "certificates/matsumoto_stabilizer_t3.json",
                                     "sha256": hashlib.sha256(cert.read_bytes()).hexdigest(),
                                     "inverse_positions": [6,2,2,6]},
            "claim_levels": {"finite_equalities_and_planes": "exact_external",
                             "all_word_normalizer_gate": "exact_external"},
            "proof_reference": "reports/MATSUMOTO_WORD_CLASSIFICATION_AUDIT.md",
            "not_checked": ["H=ker(lambda) and the full closed pure-Hurwitz stabilizer theorem",
                            "all-word tensor support recognition", "exclusion of every ambient conjugator by enumeration"],
            "scope": "Exact closed source equalities and finite plane witnesses; odd nonmembership uses the separate all-integer proof."}
