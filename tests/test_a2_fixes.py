"""Regression tests for the amendment A2 corrections."""
import sys, zlib
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E, models as M
from bpdrift.breakpoints import lookup
from bpdrift.rules import token_subclass

ROWS = pd.DataFrame(dict(lo=[0.0, 4.0, 8.0, 2.0], hi=[1.0, 4.0, np.inf, np.inf]))  # <=1, =4, >4 (stored lo=8), >=2

def test_exactify_codes_gt_as_2x():
    r = E.exactify(ROWS)
    assert r.lo.tolist() == [1.0, 4.0, 8.0, 2.0] and r.hi.tolist() == [1.0, 4.0, 8.0, 2.0]

def test_regexact_target_gt_as_2x():
    a, b = M._steps(ROWS)
    assert np.where(np.isfinite(a), a, b).tolist() == [0, 2, 3, 1]

def test_eucast_systemic_rows_used():
    assert lookup("Klebsiella pneumoniae", "meropenem", "EUCAST 2026") is not None
    assert lookup("Escherichia coli", "ciprofloxacin", "EUCAST 2026") is not None

def test_eucast_I_is_susceptible_side():
    bp = lookup("Escherichia coli", "ciprofloxacin", "EUCAST 2026")   # S 0.25 / R 0.5
    rows = pd.DataFrame(dict(lo=[0.25, 0.5, 1.0], hi=[0.25, 0.5, 1.0]))
    y, _ = E.truth_ns(rows, "Escherichia coli", "ciprofloxacin", "EUCAST 2026")
    assert y.tolist() == [0.0, 0.0, 1.0] and bp["R"] == 0.5

def test_intrinsic_genes_not_counted():
    assert token_subclass("blaEC-5") == "INTRINSIC" and token_subclass("blaOXA-66") == "INTRINSIC"
    assert token_subclass("blaOXA-23") == "CARBAPENEM"

def test_tuning_seed_deterministic():
    s = zlib.crc32(b"aft_xgb|Escherichia coli|ampicillin") % 2**31
    assert E.sample_configs(E.SPACE, 3, s) == E.sample_configs(E.SPACE, 3, s)
