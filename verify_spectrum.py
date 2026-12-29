#!/usr/bin/env python3
"""Standalone exact and high-precision verification of Conjecture 4.1 and Remark 4.2
in Baran Hashemi, "Spectral Structure in Finite Free Information Inequalities and
p-Stam Phase Transitions" (arXiv:2604.11922v2).

Tests n = 2..7 directly from Hashemi's equations (4) and (15):
  1. Exact rational polynomial identities (using fractions.Fraction):
       (f \\boxplus_n He_n)(x) = (exp(-D^2 / 2) f)(x)  for all monomials x^d (0 <= d <= n),
       (He_m \\boxplus_n He_n)(x) = 2^{m/2} He_m(x / sqrt(2))  (checked on squared coefficients
       in exact rational arithmetic for even/odd parity terms).
  2. High-precision (100-digit mpmath) matrix verification with variance-1 normalized
     Hermite roots h^{(n)}:
       - Constructs E_n directly from equation (4) and implicit differentiation (15).
       - Constructs the orthonormal eigenbasis Q = [e_0, ..., e_{n-1}].
       - Checks max|Q^T Q - I| < 1e-70, max|E_n - E_n^T| < 1e-70,
         max|Q^T E_n Q - diag(2^{-k/2})| < 1e-70, and
         max|e_0 - (1 / sqrt(n)) * 1| < 1e-70.

Dependencies: Python 3 standard library (fractions, math) and mpmath.
"""
from fractions import Fraction
import math
import mpmath as mp

mp.mp.dps = 100


def hermite_coeffs_exact(n):
    """Return coefficients [c_0, c_1, ..., c_n] of monic probabilists' He_n(x) = sum c_k x^k."""
    coeffs = [Fraction(0)] * (n + 1)
    for s in range(n // 2 + 1):
        coeff = Fraction(math.factorial(n), math.factorial(s) * math.factorial(n - 2 * s)) * (
            Fraction(-1, 2) ** s
        )
        coeffs[n - 2 * s] = coeff
    return coeffs


def free_add_exact(p_coeffs, q_coeffs, n):
    """Finite free additive convolution (eq. 4) on polynomials of degree <= n.

    Inputs p_coeffs, q_coeffs are [c_0, ..., c_n] for sum c_k x^k.
    """
    a = [((-1) ** i) * p_coeffs[n - i] for i in range(n + 1)]
    b = [((-1) ** j) * q_coeffs[n - j] for j in range(n + 1)]
    out = [Fraction(0)] * (n + 1)
    nfact = math.factorial(n)
    for k in range(n + 1):
        ck = Fraction(0)
        for i in range(k + 1):
            j = k - i
            weight = Fraction(
                math.factorial(n - i) * math.factorial(n - j),
                nfact * math.factorial(n - k),
            )
            ck += weight * a[i] * b[j]
        out[n - k] = ((-1) ** k) * ck
    return out


def exp_neg_half_d2_exact(p_coeffs, n):
    """Apply truncated exp(-D^2 / 2) to polynomial sum c_k x^k."""
    out = [Fraction(0)] * (n + 1)
    cur = list(p_coeffs)
    for s in range(n // 2 + 1):
        factor = (Fraction(-1, 2) ** s) / Fraction(math.factorial(s))
        for k in range(n + 1):
            out[k] += factor * cur[k]
        # Differentiate twice
        for _ in range(2):
            nxt = [Fraction(0)] * (n + 1)
            for k in range(1, n + 1):
                nxt[k - 1] = cur[k] * k
            cur = nxt
    return out


def check_exact_identities(n):
    he_n = hermite_coeffs_exact(n)
    for d in range(n + 1):
        mono = [Fraction(0)] * (n + 1)
        mono[d] = Fraction(1)
        lhs = free_add_exact(mono, he_n, n)
        rhs = exp_neg_half_d2_exact(mono, n)
        assert lhs == rhs, f"Operator identity failed for n={n}, d={d}"

    # Check He_m \boxplus_n He_n = 2^{m/2} He_m(x / sqrt(2))
    # For He_m(x) = sum_s coeff_{m-2s} x^{m-2s}, scaling gives 2^s coeff_{m-2s} x^{m-2s}.
    for m in range(n + 1):
        he_m = hermite_coeffs_exact(m) + [Fraction(0)] * (n - m)
        lhs = free_add_exact(he_m, he_n, n)
        rhs = [Fraction(0)] * (n + 1)
        for s in range(m // 2 + 1):
            deg = m - 2 * s
            rhs[deg] = he_m[deg] * (Fraction(2) ** s)
        assert lhs == rhs, f"Hermite scaling identity failed for n={n}, m={m}"


def poly_eval_mp(coeffs, x):
    """Evaluate sum_k coeffs[k] * x^k using Horner's method."""
    acc = mp.mpf(0)
    for c in reversed(coeffs):
        acc = acc * x + c
    return acc


def poly_deriv_mp(coeffs):
    return [coeffs[k] * k for k in range(1, len(coeffs))]


def poly_from_roots_mp(roots):
    """Return coefficients [c_0, ..., c_n] of prod (x - r_j)."""
    coeffs = [mp.mpf(1)]
    for r in roots:
        nxt = [mp.mpf(0)] * (len(coeffs) + 1)
        for i, c in enumerate(coeffs):
            nxt[i] -= c * r
            nxt[i + 1] += c
        coeffs = nxt
    return coeffs


def free_add_mp(p_coeffs, q_coeffs, n):
    """Finite free additive convolution (eq. 4) in mpmath."""
    a = [((-1) ** i) * p_coeffs[n - i] for i in range(n + 1)]
    b = [((-1) ** j) * q_coeffs[n - j] for j in range(n + 1)]
    out = [mp.mpf(0)] * (n + 1)
    nfact = mp.factorial(n)
    for k in range(n + 1):
        ck = mp.mpf(0)
        for i in range(k + 1):
            j = k - i
            weight = mp.factorial(n - i) * mp.factorial(n - j) / (nfact * mp.factorial(n - k))
            ck += weight * a[i] * b[j]
        out[n - k] = ((-1) ** k) * ck
    return out


def hermite_coeffs_mp(n):
    return [mp.mpf(c.numerator) / mp.mpf(c.denominator) for c in hermite_coeffs_exact(n)]


def check_matrix_identities(n, tol=mp.mpf("1e-70")):
    he_n = hermite_coeffs_mp(n)
    # High-precision roots of He_n in descending coefficient order for polyroots
    roots_raw = mp.polyroots(list(reversed(he_n)), maxsteps=200, extraprec=50)
    roots_raw = sorted(mp.re(r) for r in roots_raw)

    # Normalize to mean 0 and empirical variance 1 (Hashemi Section 2.2)
    mean_r = sum(roots_raw) / n
    var_r = sum((r - mean_r) ** 2 for r in roots_raw) / n
    scale = mp.sqrt(var_r)
    h = [(r - mean_r) / scale for r in roots_raw]

    f_h = poly_from_roots_mp(h)
    P = free_add_mp(f_h, f_h, n)
    P_prime = poly_deriv_mp(P)
    gammas = sorted(mp.re(r) for r in mp.polyroots(list(reversed(P)), maxsteps=200, extraprec=50))

    # Construct E_n directly from equation (4) and implicit differentiation (15):
    #   (E_n)_{ij} = - (D_{alpha_j} (f_alpha \boxplus_n f_h)(gamma_i)) / P'(gamma_i).
    E = mp.zeros(n, n)
    for j in range(n):
        others = [h[l] for l in range(n) if l != j]
        df_dj = [-c for c in poly_from_roots_mp(others)] + [mp.mpf(0)]
        dF_dj = free_add_mp(df_dj, f_h, n)
        for i in range(n):
            E[i, j] = -poly_eval_mp(dF_dj, gammas[i]) / poly_eval_mp(P_prime, gammas[i])

    # Build orthonormal eigenbasis Q = [e_0, ..., e_{n-1}] in unnormalized Hermite coordinates
    he_n_prime = poly_deriv_mp(he_n)
    Q = mp.zeros(n, n)
    for k in range(n):
        m = n - 1 - k
        he_m = hermite_coeffs_mp(m)
        norm_factor = mp.sqrt(mp.factorial(n) / mp.factorial(m))
        for i in range(n):
            Q[i, k] = norm_factor * poly_eval_mp(he_m, roots_raw[i]) / poly_eval_mp(he_n_prime, roots_raw[i])

    I_n = mp.eye(n)
    err_orth = max(abs((Q.T * Q - I_n)[i, j]) for i in range(n) for j in range(n))
    err_sym = max(abs((E - E.T)[i, j]) for i in range(n) for j in range(n))
    D_mat = Q.T * E * Q
    target = mp.diag([mp.power(2, -mp.mpf(k) / 2) for k in range(n)])
    err_diag = max(abs((D_mat - target)[i, j]) for i in range(n) for j in range(n))
    inv_sqrt_n = 1 / mp.sqrt(n)
    err_e0 = max(abs(Q[i, 0] - inv_sqrt_n) for i in range(n))

    assert err_orth < tol, f"n={n}: err_orth={err_orth}"
    assert err_sym < tol, f"n={n}: err_sym={err_sym}"
    assert err_diag < tol, f"n={n}: err_diag={err_diag}"
    assert err_e0 < tol, f"n={n}: err_e0={err_e0}"
    return err_orth, err_sym, err_diag, err_e0


def main():
    max_orth = mp.mpf(0)
    max_sym = mp.mpf(0)
    max_diag = mp.mpf(0)
    max_e0 = mp.mpf(0)

    for n in range(2, 8):
        check_exact_identities(n)
        eo, es, ed, ee = check_matrix_identities(n)
        max_orth = max(max_orth, eo)
        max_sym = max(max_sym, es)
        max_diag = max(max_diag, ed)
        max_e0 = max(max_e0, ee)
        print(
            f"n={n}: exact identities PASS | "
            f"orth={mp.nstr(eo, 3)} sym={mp.nstr(es, 3)} "
            f"diag={mp.nstr(ed, 3)} e0={mp.nstr(ee, 3)}"
        )

    print(
        f"ALL PASS (n=2..7, tol=1e-70): "
        f"max_orth={mp.nstr(max_orth, 3)} max_sym={mp.nstr(max_sym, 3)} "
        f"max_diag={mp.nstr(max_diag, 3)} max_e0={mp.nstr(max_e0, 3)}"
    )


if __name__ == "__main__":
    main()
