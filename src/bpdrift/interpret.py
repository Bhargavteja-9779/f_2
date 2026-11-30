"""Interpretation of MIC values under versioned clinical breakpoints.

Conventions (as in the AMR R package `clinical_breakpoints` table):
  CLSI:   S if MIC <= breakpoint_S ; R if MIC >= breakpoint_R ; otherwise I (or SDD).
  EUCAST: S if MIC <= breakpoint_S ; R if MIC >  breakpoint_R ; otherwise I ("susceptible, increased exposure").
Censored MICs are represented by an interval [lo, hi] on the doubling-dilution scale and are interpreted only
when the whole interval falls into one category; otherwise the call is 'indeterminate'.
"""
from __future__ import annotations
import math, re
from dataclasses import dataclass
import numpy as np
import pandas as pd

SIGNS = {"==": "eq", "=": "eq", "": "eq", None: "eq", "<=": "le", "<": "lt", ">=": "ge", ">": "gt"}

def parse_mic(value, sign) -> tuple[float, float] | None:
    """Return (lo, hi) bounds of the true MIC in mg/L, or None if unparseable.
    Combination agents written as 'a/b' are reduced to the first (reporting) component, as done by CLSI/EUCAST."""
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return None
    s = str(value).strip().replace(",", ".")
    s = s.split("/")[0].strip()
    m = re.match(r"^(<=|>=|<|>|==|=)?\s*([0-9]*\.?[0-9]+(?:[eE]-?[0-9]+)?)$", s)
    if not m:
        return None
    inner_sign, num = m.group(1), float(m.group(2))
    sg = SIGNS.get(sign if sign not in (None, "") or inner_sign is None else inner_sign, None)
    if sg is None:
        sg = SIGNS.get(inner_sign, "eq")
    if num <= 0:
        return None
    if sg == "eq":
        return (num, num)
    if sg == "le":
        return (0.0, num)
    if sg == "lt":
        return (0.0, num / 2.0)
    if sg == "ge":
        return (num, math.inf)
    if sg == "gt":
        return (num * 2.0, math.inf)
    return None

def categorise(lo: float, hi: float, bS: float, bR: float, standard: str) -> str:
    """Interpret an MIC interval. Returns 'S', 'I', 'R' or 'indeterminate' (or 'no_breakpoint')."""
    if bS is None or bR is None or (isinstance(bS, float) and math.isnan(bS)) or (isinstance(bR, float) and math.isnan(bR)):
        return "no_breakpoint"
    std = standard.upper()
    def cat(x):
        if x <= bS + 1e-12:
            return "S"
        if std.startswith("CLSI"):
            return "R" if x >= bR - 1e-12 else "I"
        return "R" if x > bR + 1e-12 else "I"
    c_lo = cat(lo if lo > 0 else 1e-9)
    c_hi = cat(hi if math.isfinite(hi) else 1e9)
    return c_lo if c_lo == c_hi else "indeterminate"

NCBI_PHENO = {
    "susceptible": "S", "intermediate": "I", "resistant": "R", "nonsusceptible": "NS", "non-susceptible": "NS",
    "susceptible-dose dependent": "SDD", "susceptible dose dependent": "SDD", "not defined": "ND",
    "susceptible, increased exposure": "I",
}

def norm_pheno(x) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "missing"
    return NCBI_PHENO.get(str(x).strip().lower(), "other")
