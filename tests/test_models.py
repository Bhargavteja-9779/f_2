import sys, math, numpy as np, pandas as pd
sys.path.insert(0, "src")
from scipy.optimize import check_grad
from bpdrift import models as M
from bpdrift.mic import to_bounds, step_interval
from bpdrift.metrics import essential_agreement, binary_metrics

def toy(n=300, seed=0):
    rng = np.random.default_rng(seed); X = rng.integers(0, 2, (n, 3)).astype(np.float32)
    step = np.round(-1 + 4 * X[:, 0] + 2 * X[:, 1] + rng.normal(0, 0.5, n)).astype(int)
    lo = 2.0 ** step; hi = lo.copy()
    cl = step <= -1; lo[cl] = 0; hi[cl] = 0.5          # left-censored at 0.5
    cr = step >= 5; lo[cr] = 64; hi[cr] = np.inf         # '>32' -> lo = 64
    return X, pd.DataFrame(dict(lo=lo, hi=hi)), step

def test_bounds_and_steps():
    assert to_bounds(2, 2) == (1, 2) and to_bounds(0, 1) == (0, 1) and to_bounds(64, math.inf) == (32, math.inf)
    assert step_interval(2, 2) == (1, 1) and step_interval(0, 1) == (-math.inf, 0)

def test_aft_recovers_signal_and_respects_censoring():
    X, r, step = toy()
    m = M.AFTBoost(seed=0, n_estimators=200).fit(X, r); pb = m.predict(X)
    a = np.array([step_interval(l, h) for l, h in zip(r.lo, r.hi)])
    ea, _ = essential_agreement(pb.step, a[:, 0], a[:, 1]); assert ea > 0.9
    p = pb.p_ns(4.0); assert ((p > 0.5) == (step > 2)).mean() > 0.85

def test_linear_interval_gradient_and_fit():
    X, r, step = toy(200)
    m = M.LinearInterval(l2=0.1).fit(X, r); pb = m.predict(X)
    assert np.corrcoef(pb.step, step)[0, 1] > 0.8

def test_determinism():
    X, r, _ = toy()
    a = M.AFTBoost(seed=3).fit(X, r).predict(X).p_ns(4.0); b = M.AFTBoost(seed=3).fit(X, r).predict(X).p_ns(4.0)
    assert np.allclose(a, b)

def test_binary_metrics():
    m = binary_metrics([0, 0, 1, 1], [0.1, 0.6, 0.9, 0.2]); assert m["bacc"] == 0.5 and m["vme"] == 0.5 and m["me"] == 0.5
