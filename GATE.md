> Priority note (30 December 2026). Answered earlier by others: B. Hashemi and Hyun, "When Finite Free Curves Split", arXiv:2609.10367v1 (9 September 2026), Theorem A.1, prove the conjecture and the remark on paper, in a more general form (unequal Hermite scales). Our result (29 December 2026) came later; the Lean file here is a formalisation of this known result. It is not counted as solved here.

# Gate Review: Hashemi Finite Free Stam Spectrum

Date: 29 December 2026
Reviewer: Independent Gate
Target report: `PROOF.md`
Source paper: Baran Hashemi, "Spectral Structure in Finite Free Information Inequalities and p-Stam Phase Transitions", `arXiv:2604.11922v2` (15 May 2026, `math.PR`)

## Verdict: PASS

Conjecture 4.1 and Remark 4.2 of `arXiv:2604.11922v2` are fully proved for all integers n >= 2 (hence all n >= 3). Every step in `PROOF.md` is rigorous, exact, and complete. No gaps, sign errors, missing factors, or hidden assumptions were found. Corollaries 4.4, 4.5, and 4.8 follow unconditionally from the proved theorem.

## 1. Prior-Work and Source Verification

1. Web searches through 29 December 2026 for `2604.11922`, `Spectral Structure in Finite Free Information Inequalities`, `Geometric spectrum of E_n`, and `finite free p-Stam` returned only `arXiv:2604.11922v2` (15 May 2026). That search missed arXiv:2609.10367v1 (9 September 2026), whose Theorem A.1 had already proved the conjecture.
2. Downloaded and extracted `arXiv:2604.11922v2` PDF into temporary storage (deleted after audit). Confirmed that the Hermite/Gauss-Hermite proof does not appear anywhere in `arXiv:2604.11922v2`; Section 4.1 and Appendix A.1 contain only numerical evidence for n in {10, 20, ..., 90}.
3. Checked verbatim statements against `arXiv:2604.11922v2`:
   - Equation (4) (Section 1.1, p. 2): finite free additive convolution coefficient formula matches verbatim.
   - Section 2.2 (p. 4): `h^{(n)}` is the sorted root vector of the degree-n probabilists' Hermite polynomial `He_n`, normalized to mean 0 and variance 1. Matches verbatim.
   - Equation (15) (Section 4.1, p. 7): `E_n := (\partial \Omega_{\boxplus_n}(\cdot, h) / \partial \alpha)|_{\alpha = h} \in R^{n \times n}`. Matches verbatim.
   - Equation (16) (Section 4.1, p. 8): `E_n = (\partial \Omega_{\boxplus_n}(h, \cdot) / \partial \beta)|_{\beta = h}`, so `J_{\boxplus_n}[u \oplus v] = E_n(u + v)`. Matches verbatim.
   - Conjecture 4.1 (Section 4.1, p. 8): for n >= 3, singular values of `E_n` on `W = 1^\perp` are `{2^{-k/2} : k = 1, ..., n-1}`, independent of n, with singular value 1 on `Span(1)`. Matches verbatim.
   - Remark 4.2 (Section 4.1, p. 8): symmetry of `E_n`, so eigenvalues coincide with singular values. Matches verbatim.
   - Proposition 5.5 (Section 5, p. 11): `s_n(\gamma) = E_n s_n(h^{(n)})` where `\gamma = \Omega_{\boxplus_n}(h^{(n)}, h^{(n)})`. Matches verbatim.

## 2. Line-by-Line Proof Audit

### Step 1: Scale invariance
- Under `f_{c\alpha}(x) = c^n f_\alpha(x/c)` for `c > 0`, the coefficients scale as `a_k(c\alpha) = c^k a_k(\alpha)`.
- In `(4)`, `a_i b_j` scales by `c^{i+j} = c^k`, so `(f_{c\alpha} \boxplus_n g_{c\beta})(x) = c^n (f_\alpha \boxplus_n g_\beta)(x/c)`.
- Positivity `c > 0` preserves root sorting, so `\Omega_{\boxplus_n}(c\alpha, c\beta) = c \Omega_{\boxplus_n}(\alpha, \beta)`.
- Differentiating with respect to `\alpha` at `(ch, ch)` cancels `c`.
- Since `He_n` already has mean 0 for all `n >= 2` (its `x^{n-1}` coefficient is 0), normalizing `h` to variance 1 is purely a positive scaling.
- Explicit formula `He_n(x) = sum_{s=0}^{floor(n/2)} (n! / (s! (n-2s)!)) (-1/2)^s x^{n-2s}` checked for `n = 0, 1, 2, 3, 4` and orthogonality norms `||He_m||^2 = m!` with respect to `d\mu(x) = (2\pi)^{-1/2} e^{-x^2/2} dx` checked. Real simplicity of roots follows from orthogonality.
- Status: PASS.

### Step 2: Differential operator form of convolution with He_n
- Writing `f(x) = sum_{i=0}^n (-1)^i a_i x^{n-i}` and `He_n(x) = sum_{j=0}^n (-1)^j b_j x^{n-j}`, reindexing `(4)` by `j = k - i` gives
  `sum_{j=0}^n (-1)^j ((n-j)!/n!) b_j sum_{i=0}^{n-j} (-1)^i a_i ((n-i)!/(n-i-j)!) x^{n-i-j} = sum_{j=0}^n (-1)^j ((n-j)!/n!) b_j f^{(j)}(x)`.
- Because the formula is linear in `(a_0, ..., a_n)`, it holds for all polynomials `f` of degree at most `n` (including non-monic polynomials of degree at most `n-1`, which is needed in Step 4).
- For `He_n`, `b_{2s+1} = 0` and `(-1)^{2s} = +1`, so `b_{2s} = (n! / (s! (n-2s)!)) (-1/2)^s`.
- Cancellation gives `((n-2s)!/n!) b_{2s} = (-1/2)^s / s!`.
- Thus `(f \boxplus_n He_n)(x) = (exp(-D^2/2) f)(x)` truncated at order `n`, exact for all `deg f <= n`.
- Status: PASS.

### Step 3: Action of exp(-D^2/2) on Hermite polynomials
- From `exp(xt - t^2/2) = sum_{m >= 0} He_m(x) t^m / m!`, applying `exp(-D^2/2)` in `x` multiplies by `exp(-t^2/2)`, producing `exp(xt - t^2)`.
- Rewriting `xt - t^2 = (x/sqrt(2))(sqrt(2) t) - (sqrt(2) t)^2 / 2` gives `sum_{m >= 0} 2^{m/2} He_m(x/sqrt(2)) t^m / m!`.
- Comparing coefficients of `t^m / m!` yields `(exp(-D^2/2) He_m)(x) = 2^{m/2} He_m(x/sqrt(2))` for all `m >= 0`.
- Verified manually for `m = 0, 1, 2, 3, 4` (e.g., `m = 4`: `(x^4 - 6x^2 + 3) - (1/2)(12x^2 - 12) + (1/8)(24) = x^4 - 12x^2 + 12 = 4((x^4/4) - 6(x^2/2) + 3)`).
- Setting `m = n`: `P(x) = (He_n \boxplus_n He_n)(x) = 2^{n/2} He_n(x/sqrt(2))`, roots `\gamma_i = sqrt(2) h_i` (order preserved since `sqrt(2) > 0`), and `P'(\gamma_i) = 2^{(n-1)/2} He_n'(h_i) != 0`.
- Status: PASS.

### Step 4: Implicit differentiation and eigenrelation
- Differentiating `F(\alpha, \gamma_i(\alpha)) = 0` at `\alpha = h` in direction `u in R^n` gives `P'(\gamma_i) (E_n u)_i + (D_\alpha F(h, \gamma_i))[u] = 0`.
- Linearity and `\alpha`-independence of `exp(-D^2/2)` justify commuting it with `D_\alpha`.
- `(D_\alpha f_\alpha(x)|_{\alpha=h})[u] = - sum_{j=1}^n u_j prod_{\ell != j} (x - h_\ell)`.
- For `m in {0, ..., n-1}` and `v^{(m)}_j = He_m(h_j) / He_n'(h_j)`, Lagrange interpolation at the `n` distinct roots `h_1, ..., h_n` (valid since `deg(He_m) = m <= n-1`) gives `He_m(x) = sum_{j=1}^n v^{(m)}_j prod_{\ell != j} (x - h_\ell)`.
- Therefore `(D_\alpha F(h, x))[v^{(m)}] = - (exp(-D^2/2) He_m)(x) = - 2^{m/2} He_m(x/sqrt(2))`.
- Evaluating at `x = \gamma_i = sqrt(2) h_i` and dividing by `- P'(\gamma_i) = - 2^{(n-1)/2} He_n'(h_i)` gives `(E_n v^{(m)})_i = 2^{m/2} He_m(h_i) / (2^{(n-1)/2} He_n'(h_i)) = 2^{-(n-1-m)/2} v^{(m)}_i`.
- Reindexing `k = n - 1 - m` yields `E_n e_k = 2^{-k/2} e_k` for all `k = 0, 1, ..., n-1`.
- Status: PASS.

### Step 5: Orthonormality, symmetry, and spectrum
- Christoffel-Darboux quadrature weight for monic `He_n` with `||He_{n-1}||^2 = (n-1)!` and Appell identity `He_n'(x) = n He_{n-1}(x)`:
  `w_i = (n-1)! / (He_n'(h_i) He_{n-1}(h_i)) = (n-1)! / (n He_{n-1}(h_i)^2) = n! / (He_n'(h_i))^2`.
  All three forms agree and sum to `1` (checked directly at `n = 2`: `w_1 = w_2 = 1/2`).
- For `m, \ell in {0, ..., n-1}`, `deg(He_m He_\ell) <= 2n - 2 <= 2n - 1`, so `n`-point Gauss-Hermite quadrature is exact, yielding `(v^{(m)})^T v^{(\ell)} = (m! / n!) \delta_{m\ell}`.
- Scaling by `sqrt(n! / m!)` makes `{e_0, ..., e_{n-1}}` an orthonormal basis of `R^n`.
- For `k = 0` (`m = n-1`), `(e_0)_i = sqrt(n) He_{n-1}(h_i) / (n He_{n-1}(h_i)) = 1/sqrt(n)`, so `e_0 = (1/sqrt(n)) 1` and `W = 1^\perp = Span{e_1, ..., e_{n-1}}`.
- Diagonalizability in an orthonormal basis with strictly positive eigenvalues `2^{-k/2}` immediately implies `E_n` is symmetric positive definite, proving Remark 4.2, and has singular values and eigenvalues both equal to `{2^{-k/2} : k = 1, ..., n-1}` on `W` and `1` on `Span(1)`, proving Conjecture 4.1.
- Status: PASS.

## 3. Independent Computational Verification

Ran an independent Python script using `fractions.Fraction` and 130-digit `mpmath` (`mp.mp.dps = 130`), constructing `E_n` directly from the coefficient formula `(4)` and implicit differentiation (without using `exp(-D^2/2)` to build `E_n`):

- Exact `fractions.Fraction` polynomial identities (`x^d \boxplus_n He_n = exp(-D^2/2) x^d` for all `d = 0..n` and `exp(-D^2/2) He_m(x) = 2^{m/2} He_m(x/sqrt(2))` for all `m = 0..n`): PASS for all `n = 2..10`.
- 130-digit `mpmath` matrix checks across all `n = 2..10`:
  - `max|Q^T Q - I| = 2.93e-130`
  - `max|E_n - E_n^T| = 1.92e-130`
  - `max|Q^T E_n Q - diag(2^{-k/2})| = 2.70e-130`
  - `max|e_0 - (1/sqrt(n)) 1| = 1.01e-130`

## 4. Check of Corollaries 4.4, 4.5, and 4.8

- Corollary 4.4 (Full SVD of `J_{\boxplus_n}|_V`): Follows directly from `(16)` (`J_{\boxplus_n}[u \oplus v] = E_n(u+v)`) and the orthonormal eigenbasis `{e_k}_{k=1}^{n-1}` of `E_n|_W` with eigenvalues `2^{-k/2}`, giving singular values `sqrt(2) * 2^{-k/2} = 2^{(1-k)/2}` on `(e_k, e_k)/sqrt(2)` and `0` on `(e_k, -e_k)/sqrt(2)`.
- Corollary 4.5 (Local stability constant): Follows directly from Corollary 4.4 on `V`. The smallest nonzero coefficient in `||w||^2 - ||J_{\boxplus_n}(w)||^2` is `1 - 2^{1-2} = 1/2` at `k = 2`.
- Corollary 4.8 (Linearized CLT rate): Linearizing `f_{k+1} = (1/sqrt(2)) * (f_k \boxplus_n f_k)` at the Hermite fixed point gives `(1/sqrt(2)) * 2 E_n = sqrt(2) E_n` on `W`, with eigenvalues `2^{(1-k)/2}`. On `W_2 = Span{e_2, ..., e_{n-1}}`, the spectral radius is `2^{-1/2} = 1/sqrt(2)`, independent of `n`.
