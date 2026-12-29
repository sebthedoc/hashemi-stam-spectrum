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

Consequently, Corollaries 4.4, 4.5, and 4.8 of arXiv:2604.11922v2 hold unconditionally for all n >= 2.

## Contents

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
