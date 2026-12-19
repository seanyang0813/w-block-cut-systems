# Section-marked lifting: the certified obstruction and its limit

Date: 2026-10-22. Status: `exact_external` for the prescribed-map dual
certificate; further construction failures are diagnostics only.

The [mod-three theorem](MATSUMOTO_MOD3_SECTION_COMPARISON.md) stands.
Its particular matrix A has NO equivariant, native-boundary-fixed, paired,
full-section-marked lift modulo nine. Other residue maps are not excluded.

The actual lifted module has sixteen generators, a surjective 125-by-144
orbit matrix with a unit 125-column minor, and nineteen kernel relations.
A lift is specified by sixteen images y_i+3z_i: 2,000 F3 corrections.
The presentation is complete. Reconstruction is unique once all relation
equations hold. Actual higher-precision operators, form, boundary and
section data are used; all residual divisions by three are checked.
Pairing constraints are affine linear because quadratic corrections vanish
modulo nine. There is no replacement of lifted operators by residue ones.

The order is nineteen 125-row relation blocks, twenty-one 125-row boundary
blocks, sixteen nine-row section blocks, then sixteen 144-row pairing
blocks. A contradiction occurs after the third pairing block: 5,576 rows.
A dual of support 250 has zero correction gradient and right side one.

```bash
uv run python reports/diagnostics/matsumoto_section_digit_lift.py
uv run python reports/diagnostics/matsumoto_section_mod9_obstruction_replay.py
```

The independent checker imports no lifting solver. Earlier exact Fox/cell
primitives are shared explicitly. Direct unit Gaussian inversion replaces
the producer's Hensel updates; a weighted gradient replaces elimination.
Twelve invalid witnesses fail and a different valid dual passes. Producer
and replay regenerate saved JSON byte-identically. Solver rank is not
independently recomputed or needed to verify the contradiction.

Witness SHA-256:
`ff845697ec6dff2cdca8d7ebbe2f09d9c362be04b0ddd1c1d138dd9bd16fbcf8`.
Replay-log SHA-256:
`23a8b1e61b096ba57918133a25738470644292e84b5253565574a98c2b4daea7`.

Allowing the residue core to change gives an invertible marked LINEAR
mod-nine map, but its selected adjoint repair fails. A joint quotient-skew,
section and extension solve fails for its selected residue quotient
(1,768 unknowns; diagnostic unit/divided ranks 284/864). Neither is an
independently certified all-residue obstruction. Original 3-adic/integral
section comparison and geometric disk matching remain open.

Two hazards were caught in the NEW diagnostics: unit pivots over Z/9 need
not be triangular, requiring normalization of the entire unit minor; and
signed coefficients must be reduced BEFORE unsigned-byte conversion.
Direct final equations rejected the erroneous joint candidate. After
correction, 72 sampled signed systems passed exhaustive assignment checks
within each (at most 729 assignments). This is not enumeration of all
small systems or a universal proof of the solver.

Earlier unmarked relative-homotopy/TOP/stabilized-DIFF arguments do not
require the canonical section map. These failures do not retract them.
The separate old all-parameter smooth-constancy proof remains withdrawn
for its fixed-proper-disk error. See the
[scope audit](MATSUMOTO_CURRENT_SCOPE_AUDIT.md).
