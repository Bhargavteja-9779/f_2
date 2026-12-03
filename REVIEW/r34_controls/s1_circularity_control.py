#!/usr/bin/env python3
"""R34 control for the A4/S1 and A6/T1 determinant-shift simulations.

Claim under scrutiny (Sec 3.4, Abstract): "collapsing censored MICs understated
determinant shifts by about two dilutions ... the interval likelihood recovered the
shifts without bias (mean error +0.01, MAE 0.32)".

Two design features make that result near-tautological rather than evidence that an
interval likelihood is *needed*:

  (A) GENERATOR = ESTIMATOR FAMILY. S1/T1 generate latent log2 MIC from an
      interval-Gaussian linear model (ridge interval fit to the real data + normal/
      logistic/t residuals). The weak-penalty interval estimator is then the correctly
      specified MLE of that same family, so near-zero bias is guaranteed by
      construction. T1 only perturbs the residual *tails*; it never misspecifies the
      mean structure, the link, or the interval-Gaussian core.

  (B) POSITIVITY CLIP. true shifts are clipped to [0, 8] dilutions (BETA_CLIP in
      a4_e9_sim.py), so every true effect is >= 0. Collapsing ">x" -> "2x" throws away
      the right tail, which can only pull a POSITIVE effect toward zero. "Collapse
      understates" is therefore the only arithmetically possible direction.

This script is self-contained (no project data, no test-set access). It reproduces the
collapse-bias arithmetic for a single determinant and shows that:
  1. With a correctly specified interval-Gaussian generator, the interval MLE is
     unbiased and collapse is biased down -- for ANY positive effect, mechanically.
  2. If the true effect is NEGATIVE, collapse is biased UP (overstates), so the
     "collapse shrinks effects toward zero" story is an artifact of the positivity clip.
  3. The size of the collapse bias is driven purely by the right-censoring share of
     carriers, not by anything the interval likelihood "knows".
Run: python3 -I REVIEW/r34_controls/s1_circularity_control.py
"""
import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm

RNG = np.random.default_rng(34)
GRID_LO, GRID_HI = -6, 9  # dilution step range of a typical panel


def simulate(true_shift, panel_upper, n=4000, sigma=1.0, resid="normal", frac_carrier=0.5):
    """One carrier indicator x; latent log2 MIC = base + shift*x + resid; censor at panel_upper (>) ."""
    x = (RNG.random(n) < frac_carrier).astype(float)
    base = 0.0
    if resid == "normal":
        e = RNG.normal(0, sigma, n)
    elif resid == "t3":
        e = RNG.standard_t(3, n) * sigma / np.sqrt(3.0)
    else:
        raise ValueError
    T = base + true_shift * x + e
    k = np.ceil(T)  # dilution step (as in the paper)
    lo = np.where(k > panel_upper, 2.0 ** (panel_upper + 1), 2.0 ** k)
    hi = np.where(k > panel_upper, np.inf, 2.0 ** k)
    return x, lo, hi, k


def interval_fit(x, lo, hi):
    """Interval-Gaussian MLE of the shift on log2 scale (the S1 'interval' estimator, weak penalty)."""
    L = np.where(lo > 0, np.log2(np.maximum(lo, 1e-12)), -np.inf)
    U = np.log2(hi)
    X = np.column_stack([np.ones_like(x), x])

    def nll(w):
        beta, ls = w[:2], w[2]
        s = np.exp(ls)
        m = X @ beta
        zu = np.where(np.isfinite(U), (U - m) / s, np.inf)
        zl = np.where(np.isfinite(L), (L - m) / s, -np.inf)
        Pr = np.clip(norm.cdf(zu) - norm.cdf(zl), 1e-12, 1)
        return -np.log(Pr).sum() + 1e-3 * (beta @ beta)

    r = minimize(nll, np.array([0.0, 0.0, 0.0]), method="Nelder-Mead",
                 options=dict(maxiter=4000, xatol=1e-4, fatol=1e-4))
    return r.x[1]


def collapse_fit(x, lo, hi):
    """Collapse '>x'->2x, exact x->x, then OLS of log2 MIC on carrier (the S1 'collapse' estimator)."""
    val = np.where(np.isfinite(hi), hi, lo)  # '>2^U' stored lo=2^(U+1) -> value 2^(U+1)
    y = np.log2(val)
    X = np.column_stack([np.ones_like(x), x])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    return beta[1]


def row(label, x, lo, hi, true_shift):
    rc = float((~np.isfinite(hi[x == 1])).mean())
    bi = interval_fit(x, lo, hi) - true_shift
    bc = collapse_fit(x, lo, hi) - true_shift
    print(f"{label:38s} true={true_shift:+.2f}  carrier_rc={rc:4.2f} | "
          f"interval_bias={bi:+.3f}  collapse_bias={bc:+.3f}")
    return bi, bc


print("=" * 92)
print("Generator = interval-Gaussian normal (EXACTLY the S1 estimator family). n=4000, sigma=1.")
print("=" * 92)
for shift, pu in [(4.0, 1), (4.0, 3), (6.0, 2), (2.0, 0)]:
    x, lo, hi, k = simulate(shift, pu, resid="normal")
    row(f"positive shift={shift}, panel_U={pu}", x, lo, hi, shift)

print()
print("Same generator, but TRUE EFFECT IS NEGATIVE (forbidden by the paper's BETA_CLIP=[0,8]):")
for shift, pu in [(-4.0, 1), (-2.0, 0)]:
    # negative shift: censor on the LEFT tail (carriers are low-MIC) to mirror the setup
    x = (RNG.random(4000) < 0.5).astype(float)
    T = shift * x + RNG.normal(0, 1.0, 4000)
    k = np.ceil(T)
    L = pu  # left panel limit
    lo = np.where(k <= L, 0.0, 2.0 ** k)
    hi = np.where(k <= L, 2.0 ** L, 2.0 ** k)
    row(f"NEGATIVE shift={shift}, panel_L={L}", x, lo, hi, shift)

print()
print("T1 check: generator misspecified ONLY in residual tails (t3), mean/link unchanged:")
for shift, pu in [(4.0, 1), (6.0, 2)]:
    x, lo, hi, k = simulate(shift, pu, resid="t3")
    row(f"t3 residuals shift={shift}, panel_U={pu}", x, lo, hi, shift)

print()
print("Interpretation:")
print("- interval bias ~0 whenever the generator is the interval family (A); T1's t3 tweak")
print("  barely moves it because the mean structure is still correct.")
print("- collapse bias tracks the carrier right-censoring share and is NEGATIVE only because")
print("  true effects are clipped positive (B): with a negative effect collapse OVERstates.")
print("- Neither shows the interval likelihood is needed on REAL data; the only real-MIC test")
print("  (A6/T2) returns an INCONCLUSIVE interval advantage (CI crosses 0).")
