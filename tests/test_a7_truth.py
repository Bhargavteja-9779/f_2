import os, numpy as np, pandas as pd, importlib
import sys; sys.path.insert(0, "src")
from bpdrift import experiment as E

def rows(lo, hi, meas=None):
    d = pd.DataFrame(dict(lo=lo, hi=hi))
    if meas is not None: d["measurement"] = meas
    return d

def test_span_I_R_is_ns():
    # E. coli ampicillin CLSI 2026: S <= 8, R >= 32; '>8' (lo=16) spans I and R -> certainly NS
    y, bp = E.truth_ns(rows([16.0, 0.0, 8.0], [np.inf, 8.0, np.inf]), "Escherichia coli", "ampicillin", "CLSI 2026")
    assert bp["S"] == 8
    assert y[0] == 1.0 and y[1] == 0.0 and np.isnan(y[2])

def test_fixed_clavulanate_excluded_clsi_only():
    r = rows([16.0, 16.0], [16.0, 16.0], ["16/2", "16/8"])
    y, _ = E.truth_ns(r, "Escherichia coli", "amoxicillin-clavulanic acid", "CLSI 2026")
    assert np.isnan(y[0]) and y[1] == 1.0
    ye, _ = E.truth_ns(r, "Escherichia coli", "amoxicillin-clavulanic acid", "EUCAST 2026")
    assert not np.isnan(ye[0])

def test_sxt_ratio():
    r = rows([1.0, 1.0], [1.0, 1.0], ["1/19", "1/1"])
    m = E.qc_exclude(r, "trimethoprim-sulfamethoxazole", "CLSI")
    assert list(m) == [False, True]
