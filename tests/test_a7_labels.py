import sys, math
sys.path.insert(0, "src")
import numpy as np, pandas as pd
from bpdrift import experiment as E


def _rows(iv):
    return pd.DataFrame(dict(lo=[a for a, b in iv], hi=[b for a, b in iv]))


def test_clsi_censored_spanning_I_and_R_is_ns():
    # E. coli ampicillin CLSI 2026: S <= 8, R >= 32
    bp = E.lookup("Escherichia coli", "ampicillin", "CLSI 2026")
    assert bp["S"] == 8 and bp["R"] == 32
    rows = _rows([(16.0, math.inf), (0.0, 8.0), (16.0, 16.0), (4.0, 16.0), (32.0, 32.0), (0.0, 2.0)])
    y, _ = E.truth_ns(rows, "Escherichia coli", "ampicillin", "CLSI 2026")
    assert y[0] == 1.0          # '> 8' -> NS (was indeterminate before A7)
    assert y[1] == 0.0          # '<= 8' -> S
    assert y[2] == 1.0          # 16 (I) -> NS
    assert np.isnan(y[3])       # (4, 16] straddles S -> indeterminate
    assert y[4] == 1.0 and y[5] == 0.0
