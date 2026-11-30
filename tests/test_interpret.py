import math, sys
sys.path.insert(0, "src")
from bpdrift.interpret import parse_mic, categorise, norm_pheno

def test_parse_exact_and_censored():
    assert parse_mic("2", "==") == (2.0, 2.0)
    assert parse_mic("0.5/9.5", "<=") == (0.0, 0.5)
    assert parse_mic("16", ">") == (32.0, math.inf)
    assert parse_mic("16", ">=") == (16.0, math.inf)
    assert parse_mic("1", "<") == (0.0, 0.5)
    assert parse_mic("abc", "==") is None

def test_categorise_clsi_vs_eucast():
    # CLSI: S<=0.25, R>=1 ; EUCAST: S<=0.25, R>0.5
    assert categorise(0.25, 0.25, 0.25, 1, "CLSI") == "S"
    assert categorise(0.5, 0.5, 0.25, 1, "CLSI") == "I"
    assert categorise(1, 1, 0.25, 1, "CLSI") == "R"
    assert categorise(0.5, 0.5, 0.25, 0.5, "EUCAST") == "I"
    assert categorise(1, 1, 0.25, 0.5, "EUCAST") == "R"

def test_censored_indeterminate():
    assert categorise(0.0, 1.0, 0.25, 1, "CLSI") == "indeterminate"   # <=1 spans S, I, R
    assert categorise(0.0, 0.12, 0.25, 1, "CLSI") == "S"
    assert categorise(32, math.inf, 0.25, 1, "CLSI") == "R"

def test_pheno():
    assert norm_pheno("Resistant") == "R" and norm_pheno(None) == "missing" and norm_pheno("weird") == "other"
