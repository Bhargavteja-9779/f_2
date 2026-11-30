import pandas as pd
def test_no_isolate_overlap_and_within_species_submitter_disjoint():
    s = pd.read_csv("data/splits/isolate_splits.csv")
    assert s.biosample.is_unique
    for sp, g in s.groupby("species"):
        tr = set(g[g.split == "train"].submitter); te = set(g[g.split == "locked_test"].submitter)
        assert not (tr & te), sp
def test_task_rule():
    t = pd.read_csv("data/splits/task_selection.csv"); sel = t[t.selected]
    assert (sel.n_train >= 500).all() and (sel.n_locked_test >= 100).all() and (sel.train_submitters >= 3).all() and (sel.minority_share_train >= 0.05).all()
