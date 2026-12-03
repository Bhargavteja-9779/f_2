"""Models for genome -> MIC / susceptibility prediction. All share fit(X, rows) / predict(X) -> PredBundle.
PredBundle gives, per record: predicted dilution step (or NaN), and a function p_ns(bS, bR, standard) returning
P(non-susceptible) under any breakpoint pair (MIC-level models) or a fixed probability (binary models)."""
from __future__ import annotations
import math
import numpy as np, pandas as pd
import xgboost as xgb
from scipy.stats import norm, logistic
from scipy.optimize import minimize
from .mic import to_bounds, step_interval
from .interpret import categorise

LN2 = math.log(2.0)
GRID = np.arange(-12, 14)  # dilution steps 2^-12 .. 2^13 mg/L

def _ns_threshold_T(bS):
    """Non-susceptible  <=>  observed step > log2(bS)  <=>  latent T > bS."""
    return bS

class PredBundle:
    def __init__(self, step=None, p_ns_fixed=None, dist=None):
        self.step = step; self.p_ns_fixed = p_ns_fixed; self.dist = dist  # dist: (mu_ln, sigma, family)
    def p_ns(self, bS, bR=None, standard="CLSI"):
        """Probability of the positive (non-susceptible) category. CLSI: MIC > S breakpoint (I and R).
        EUCAST (amendment A2): 'I' means susceptible, increased exposure, so the positive class is R only (MIC > R breakpoint)."""
        if self.dist is not None:
            mu, s, fam = self.dist
            F = norm.cdf if fam == "normal" else logistic.cdf
            thr = bR if (str(standard).upper().startswith("EUCAST") and bR is not None) else bS
            return 1.0 - F((math.log(thr) - mu) / s)
        return self.p_ns_fixed
    def step_probs(self):
        mu, s, fam = self.dist; F = norm.cdf if fam == "normal" else logistic.cdf
        edges = (GRID[None, :] * LN2 - mu[:, None]) / s       # P(T <= 2^k)
        cdf = F(edges); cdf = np.concatenate([np.zeros((len(mu), 1)), cdf], 1); cdf[:, -1] = 1.0
        return np.diff(cdf, axis=1)

def _bounds(rows):
    b = np.array([to_bounds(l, h) for l, h in zip(rows.lo, rows.hi)])
    return b[:, 0], b[:, 1]

def _steps(rows):
    s = np.array([step_interval(l, h) for l, h in zip(rows.lo, rows.hi)]); return s[:, 0], s[:, 1]

# ---------------- proposed: interval-censored AFT boosting ----------------
class AFTBoost:
    name = "aft_xgb"
    def __init__(self, seed=0, dist="normal", scale=1.0, max_depth=4, eta=0.1, n_estimators=300, min_child_weight=1.0, reg_lambda=1.0, subsample=0.8, colsample=0.8, drop_censored=False, monotone=None):
        self.p = locals(); self.p.pop("self")
    def fit(self, X, rows):
        lo, hi = _bounds(rows)
        if self.p["drop_censored"]:
            keep = (rows.lo.values == rows.hi.values); X, lo, hi = X[keep], lo[keep], hi[keep]
        d = xgb.DMatrix(X); d.set_float_info("label_lower_bound", lo); d.set_float_info("label_upper_bound", hi)
        prm = dict(objective="survival:aft", eval_metric="aft-nloglik", aft_loss_distribution=self.p["dist"],
                   aft_loss_distribution_scale=self.p["scale"], tree_method="hist", max_depth=self.p["max_depth"], eta=self.p["eta"],
                   min_child_weight=self.p["min_child_weight"], reg_lambda=self.p["reg_lambda"], subsample=self.p["subsample"],
                   colsample_bytree=self.p["colsample"], seed=self.p["seed"], nthread=1, verbosity=0)
        if self.p.get("monotone") is not None:
            prm["monotone_constraints"] = "(" + ",".join(str(int(v)) for v in self.p["monotone"]) + ")"
        self.m = xgb.train(prm, d, num_boost_round=self.p["n_estimators"]); return self
    def predict(self, X):
        mu = np.log(np.maximum(self.m.predict(xgb.DMatrix(X)), 1e-12))   # predicted median T -> ln scale location (A4: clipped)
        # XGBoost AFT: ln T = f(x) + scale*Z; location = ln(median) for symmetric dists
        b = PredBundle(dist=(mu, self.p["scale"], self.p["dist"]))
        b.step = GRID[np.argmax(b.step_probs(), 1)]; return b

# ---------------- baselines ----------------
class RegExact:
    """XGBoost regression on log2 MIC, censored values treated as exact (Nguyen et al.-style)."""
    name = "reg_exact_xgb"
    def __init__(self, seed=0, max_depth=4, eta=0.1, n_estimators=300, min_child_weight=1.0, reg_lambda=1.0, subsample=0.8, colsample=0.8):
        self.p = locals(); self.p.pop("self")
    def fit(self, X, rows):
        a, b = _steps(rows)
        # censored-as-exact (A2 fix): <=x -> x ; >x -> 2x (parse_mic already stores >x as lower bound 2x) ; >=x -> x
        y = np.where(np.isfinite(a), a, b)
        self.m = xgb.XGBRegressor(objective="reg:squarederror", tree_method="hist", nthread=1, verbosity=0, random_state=self.p["seed"],
                                  **{k: self.p[k] for k in ["max_depth", "n_estimators", "min_child_weight", "reg_lambda", "subsample"]},
                                  learning_rate=self.p["eta"], colsample_bytree=self.p["colsample"])
        self.m.fit(X, y); r = y - self.m.predict(X); self.sd = float(np.std(r)) + 1e-3; return self
    def predict(self, X):
        y = self.m.predict(X); b = PredBundle(dist=(y * LN2 - 0.5 * LN2, self.sd * LN2, "normal"))   # step k ~ T in (2^(k-1),2^k]
        b.step = np.round(y).astype(int); return b

class MultiClass:
    """XGBoost multiclass over observed MIC strings incl. censoring sign (Nguyen et al. 2018-style)."""
    name = "multiclass_xgb"
    def __init__(self, seed=0, max_depth=4, eta=0.1, n_estimators=200, min_child_weight=1.0, reg_lambda=1.0, subsample=0.8, colsample=0.8):
        self.p = locals(); self.p.pop("self")
    def fit(self, X, rows):
        a, b = _steps(rows); lab = [f"{x}|{y}" for x, y in zip(a, b)]
        self.classes = sorted(set(lab)); idx = {c: i for i, c in enumerate(self.classes)}
        self.ivals = np.array([[float(c.split("|")[0]), float(c.split("|")[1])] for c in self.classes])
        y = np.array([idx[c] for c in lab])
        if len(self.classes) == 1: self.const = 0; return self
        self.const = None
        self.m = xgb.XGBClassifier(objective="multi:softprob", tree_method="hist", nthread=1, verbosity=0, random_state=self.p["seed"],
                                   **{k: self.p[k] for k in ["max_depth", "n_estimators", "min_child_weight", "reg_lambda", "subsample"]},
                                   learning_rate=self.p["eta"], colsample_bytree=self.p["colsample"])
        self.m.fit(X, y); return self
    def predict(self, X):
        P = np.ones((len(X), 1)) if self.const is not None else self.m.predict_proba(X)
        self._P = P; k = P.argmax(1); iv = self.ivals[k]
        step = np.where(np.isfinite(iv[:, 0]) & np.isfinite(iv[:, 1]), iv[:, 0], np.where(np.isfinite(iv[:, 1]), iv[:, 1], iv[:, 0]))
        b = PredBundle(step=step); ivals = self.ivals
        def p_ns(bS, bR=None, standard="CLSI", P=P, ivals=ivals):
            # A4/S8: under EUCAST the positive class is R (MIC > R breakpoint), as for every other MIC model
            thr = bR if (str(standard).upper().startswith("EUCAST") and bR is not None) else bS
            kS = round(math.log2(thr))
            ns = (ivals[:, 0] > kS)                           # whole class interval above S breakpoint
            amb = ~ns & (ivals[:, 1] > kS)                    # straddles: count half
            return P @ (ns.astype(float) + 0.5 * amb.astype(float))
        b.p_ns = p_ns; return b

class LinearInterval:
    """Linear interval-censored Gaussian regression on log2 MIC with L2 penalty (Lancet Microbe 2025-style)."""
    name = "linear_interval"
    def __init__(self, seed=0, l2=1.0):
        self.p = locals(); self.p.pop("self")
    def fit(self, X, rows):
        lo, hi = _bounds(rows); L = np.where(lo > 0, np.log2(np.maximum(lo, 1e-12)), -np.inf); U = np.log2(hi)
        n, p = X.shape; l2 = self.p["l2"]
        def nll(w):
            beta, b0, ls = w[:p], w[p], w[p + 1]; s = math.exp(ls); m = X @ beta + b0
            zu = np.where(np.isfinite(U), (U - m) / s, np.inf); zl = np.where(np.isfinite(L), (L - m) / s, -np.inf)
            Pr = np.clip(norm.cdf(zu) - norm.cdf(zl), 1e-12, 1)
            fu = np.where(np.isfinite(zu), norm.pdf(np.where(np.isfinite(zu), zu, 0)), 0.0)
            fl = np.where(np.isfinite(zl), norm.pdf(np.where(np.isfinite(zl), zl, 0)), 0.0)
            zuf = np.where(np.isfinite(zu), zu, 0.0); zlf = np.where(np.isfinite(zl), zl, 0.0)
            gm = (fu - fl) / (s * Pr)                       # d(-log P)/dm
            gls = (fu * zuf - fl * zlf) / Pr                # d(-log P)/d log s
            f = -np.log(Pr).sum() + l2 * (beta @ beta)
            g = np.concatenate([X.T @ gm + 2 * l2 * beta, [gm.sum()], [gls.sum()]])
            return f, g
        w0 = np.zeros(p + 2); w0[p] = np.nanmedian(np.where(np.isfinite(U), U, L + 1)); r = minimize(nll, w0, jac=True, method="L-BFGS-B", options=dict(maxiter=500))
        self.w = r.x; self.p_ = p; return self
    def predict(self, X):
        p = self.p_; m = X @ self.w[:p] + self.w[p]; s = math.exp(self.w[p + 1])
        b = PredBundle(dist=(m * LN2, s * LN2, "normal")); b.step = GRID[np.argmax(b.step_probs(), 1)]; return b

class BinaryXGB:
    """XGBoost classifier for non-susceptible (I/R) vs S. label_source: 'deposited' or a breakpoint edition string."""
    name = "binary_xgb"
    def __init__(self, seed=0, label_source="deposited", max_depth=4, eta=0.1, n_estimators=300, min_child_weight=1.0, reg_lambda=1.0, subsample=0.8, colsample=0.8):
        self.p = locals(); self.p.pop("self")
    def fit(self, X, rows, y=None):
        keep = ~np.isnan(y); X, y = X[keep], y[keep]
        if len(np.unique(y)) < 2: self.const = float(y.mean()); return self
        self.const = None
        self.m = xgb.XGBClassifier(objective="binary:logistic", tree_method="hist", nthread=1, verbosity=0, random_state=self.p["seed"],
                                   **{k: self.p[k] for k in ["max_depth", "n_estimators", "min_child_weight", "reg_lambda", "subsample"]},
                                   learning_rate=self.p["eta"], colsample_bytree=self.p["colsample"])
        self.m.fit(X, y); return self
    def predict(self, X):
        p = np.full(len(X), self.const) if self.const is not None else self.m.predict_proba(X)[:, 1]
        return PredBundle(step=np.full(len(X), np.nan), p_ns_fixed=p)

class LogisticL2:
    """L2-penalised logistic regression for non-susceptible vs S (amendment A2 control with hierarchical features)."""
    name = "logistic"
    def __init__(self, seed=0, label_source="CLSI 2026", l2=1.0):
        self.p = locals(); self.p.pop("self")
    def fit(self, X, rows, y=None):
        from sklearn.linear_model import LogisticRegression
        keep = ~np.isnan(y); X, y = X[keep], y[keep]
        if len(np.unique(y)) < 2: self.const = float(y.mean()); return self
        self.const = None
        self.m = LogisticRegression(C=1.0 / self.p["l2"], max_iter=2000, random_state=self.p["seed"]).fit(X, y); return self
    def predict(self, X):
        p = np.full(len(X), self.const) if self.const is not None else self.m.predict_proba(X)[:, 1]
        return PredBundle(step=np.full(len(X), np.nan), p_ns_fixed=p)

class MajorityStep:
    """Trivial baseline: training-mode dilution step (exact records), Gaussian spread from training steps."""
    name = "majority"
    def __init__(self, seed=0): self.p = dict(seed=seed)
    def fit(self, X, rows):
        a, b = _steps(rows); ex = a[np.isfinite(a) & (a == b)]
        self.mode = float(pd.Series(ex).mode().iloc[0]) if len(ex) else 0.0
        fin = np.where(np.isfinite(a) & np.isfinite(b), a, np.where(np.isfinite(b), b, a + 1)); self.sd = float(np.std(fin)) + 0.5; return self
    def predict(self, X):
        n = len(X); b = PredBundle(dist=(np.full(n, self.mode * LN2 - 0.5 * LN2), self.sd * LN2, "normal")); b.step = np.full(n, self.mode); return b
