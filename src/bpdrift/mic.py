"""MIC intervals on the doubling-dilution scale.
Convention: an observed MIC step k (= log2 MIC) means the latent continuous MIC T lies in (2^(k-1), 2^k].
'<=x' -> (0, x]; '>x' -> (x, inf) ; '>=x' -> (x/2, inf); '<x' -> (0, x/2]."""
from __future__ import annotations
import math
import numpy as np

def to_bounds(lo: float, hi: float) -> tuple[float, float]:
    """Map parsed MIC interval [lo, hi] (mg/L; from interpret.parse_mic) to latent-T bounds (l, u) in mg/L."""
    if lo == hi:                       # exact reading x: T in (x/2, x]
        return (lo / 2.0, hi)
    if lo <= 0 and math.isfinite(hi):  # <= hi : T in (0, hi]
        return (0.0, hi)
    if not math.isfinite(hi):          # >= lo : T in (lo/2, inf)
        return (lo / 2.0, math.inf)
    return (lo / 2.0, hi)

def step_interval(lo: float, hi: float) -> tuple[float, float]:
    """Inclusive interval of integer dilution steps compatible with the observation (−inf/+inf when censored)."""
    a = -math.inf if lo <= 0 else round(math.log2(lo))
    b = math.inf if not math.isfinite(hi) else round(math.log2(hi))
    return a, b

def step_of(x_mgl: float) -> int:
    """Dilution step for an exact MIC value (rounds 0.12 -> -3 etc.)."""
    return int(round(math.log2(x_mgl)))
