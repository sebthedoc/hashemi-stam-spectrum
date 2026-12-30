> Priority note (30 December 2026). Answered earlier by others: B. Hashemi and Hyun, "When Finite Free Curves Split", arXiv:2609.10367v1 (9 September 2026), Theorem A.1, prove the conjecture and the remark on paper, in a more general form (unequal Hermite scales). Our result (29 December 2026) came later; the Lean file here is a formalisation of this known result. It is not counted as solved here.

# Proof of Conjecture 4.1 and Remark 4.2 in Hashemi (arXiv:2604.11922v2)

This repository contains an elementary, exact proof of Conjecture 4.1 (geometric spectrum of E_n) and Remark 4.2 (symmetry of E_n) from Baran Hashemi, "Spectral Structure in Finite Free Information Inequalities and p-Stam Phase Transitions" (arXiv:2604.11922v2).

## Main Result

Both Conjecture 4.1 and Remark 4.2 hold for all integers n >= 2 (in particular all n >= 3). Let h_1 < ... < h_n be the simple real roots of the monic probabilists' Hermite polynomial He_n(x), and let E_n be the diagonal Jacobian of the finite free additive convolution root map defined in equation (15) of arXiv:2604.11922v2. Define, for k = 0, 1, ..., n-1 and m = n - 1 - k,

    (e_k)_i = sqrt(n! / m!) * He_m(h_i) / He_n'(h_i),    i = 1, ..., n.

Then:

1. {e_0, e_1, ..., e_{n-1}} is an orthonormal basis of R^n, with e_0 = (1 / sqrt(n)) 1.
2. E_n e_k = 2^{-k/2} e_k for every k = 0, 1, ..., n-1.
3. E_n is symmetric positive definite with the exact spectral decomposition stated in PROOF.md.
4. On W = 1^perp, both the eigenvalues and the singular values of E_n|_W are {2^{-k/2} : k = 1, ..., n-1}, independent of n.

Consequently, Corollaries 4.4, 4.5, and 4.8 of arXiv:2604.11922v2 hold unconditionally for all n >= 2 (paper argument; see Lean 4 status below).

## Lean 4 Formalisation

Conjecture 4.1 and Remark 4.2 (symmetry of E_n) of arXiv:2604.11922v2 are formally proved in Lean 4 / Mathlib v4.36.0 for every n >= 2, with the convolution defined by the coefficient formula (4) and E_n by equation (15); the proof uses only the axioms propext, Classical.choice and Quot.sound.

- File: `Hashemi.lean` (headline theorem `Hashemi.hashemi_conj41_rem42`; sha256 `92adefefb1bb1ca2d2bce80b1a3a03ec7212800273163755b12fcf45374225eb`).
- Statement mapping and scope: `STATEMENT.md`.
- Not formalised in Lean: definition (3) and its equivalence with (4), nonnegativity of the entries of E_n, the trace limit sqrt(2) + 1 after Remark 4.2, Remarks 4.3, 4.6, 4.9, equation (16), Corollaries 4.4, 4.5, and 4.8 (these rest on the paper argument), and anything in Sections 5 and 6.
- Independent gate verdict: PASS with repairs to `STATEMENT.md` wording only (30 December 2026); `Hashemi.lean` accepted unchanged. No person has checked anything.

## Contents

- Hashemi.lean: Lean 4 / Mathlib v4.36.0 formalisation of Conjecture 4.1 and Remark 4.2 (`Hashemi.hashemi_conj41_rem42`).
- STATEMENT.md: verbatim Lean definitions, headline theorem, mapping to the paper, and what is not formalised.
- PROOF.md: full self-contained proof (scale invariance, differential operator form, Hermite generating function action, implicit differentiation with Lagrange interpolation, and Gauss-Hermite quadrature orthonormality).
- GATE.md: independent line-by-line audit against arXiv:2604.11922v2 and summary of independent exact-rational and 130-digit mpmath checks (verdict: PASS).
- verify_spectrum.py: standalone exact-rational and 100-digit mpmath verification script testing n = 2..7 directly against Hashemi equations (4) and (15).
- CITATION.cff: citation metadata.
- .zenodo.json: Zenodo archive metadata.
- LICENSE: Apache License, Version 2.0.
- SHA256SUMS.txt: SHA-256 checksums for repository files.

## Verification

Run the standalone verifier (requires mpmath):

    python3 verify_spectrum.py

Verify file integrity:

    shasum -a 256 -c SHA256SUMS.txt

## Source Paper

Baran Hashemi, "Spectral Structure in Finite Free Information Inequalities and p-Stam Phase Transitions", arXiv:2604.11922v2 (math.PR, submitted 13 April 2026, updated 15 May 2026).

## Author and License

Author: Sebastian Sonntag, Tampere University.
License: Apache-2.0. See LICENSE for full terms.
