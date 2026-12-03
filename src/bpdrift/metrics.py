"""Evaluation metrics robust to censored MIC truth."""
from __future__ import annotations
import math
import numpy as np

def essential_agreement(pred_step, a, b, exact_only=False):
    """EA: predicted step within ±1 dilution of the truth. For censored truth [a, b] the prediction counts as agreeing
    if it lies within [a-1, b+1]; exact_only restricts to uncensored records."""
    pred_step, a, b = map(np.asarray, (pred_step, a, b))
    ok = (pred_step >= a - 1) & (pred_step <= b + 1)
    mask = (a == b) if exact_only else np.ones_like(ok, bool)
    mask = mask & ~(np.isnan(a.astype(float)) | np.isnan(b.astype(float)))   # A7/V1: QC-excluded readings
    return float(ok[mask].mean()) if mask.any() else float("nan"), int(mask.sum())

def binary_metrics(y_true_ns, p_ns, thr=0.5):
    """y_true_ns: 1 = non-susceptible (I/R), 0 = S. Returns balanced accuracy, VME-like (NS called S) and ME-like rates, Brier."""
    y = np.asarray(y_true_ns).astype(int); p = np.asarray(p_ns, float); yhat = (p >= thr).astype(int)
    tp = ((yhat == 1) & (y == 1)).sum(); tn = ((yhat == 0) & (y == 0)).sum()
    fn = ((yhat == 0) & (y == 1)).sum(); fp = ((yhat == 1) & (y == 0)).sum()
    sens = tp / (tp + fn) if tp + fn else float("nan"); spec = tn / (tn + fp) if tn + fp else float("nan")
    return dict(bacc=(sens + spec) / 2, sens=sens, spec=spec, vme=fn / (tp + fn) if tp + fn else float("nan"),
                me=fp / (tn + fp) if tn + fp else float("nan"), accuracy=(tp + tn) / len(y), brier=float(np.mean((p - y) ** 2)), n=len(y))

def ece(y, p, bins=10):
    y = np.asarray(y, float); p = np.asarray(p, float); e = 0.0
    edges = np.linspace(0, 1, bins + 1)
    for i in range(bins):
        m = (p >= edges[i]) & ((p < edges[i + 1]) if i < bins - 1 else (p <= edges[i + 1]))
        if m.any(): e += m.mean() * abs(y[m].mean() - p[m].mean())
    return float(e)
