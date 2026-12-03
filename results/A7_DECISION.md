# Amendment A7 decision (2026-12-03)

Bug (reviewer R33-1, verified): CLSI binary label treated censored readings spanning I and R as indeterminate. Affected 325 train / 378 locked-test / 31 external records (CLSI 2026), concentrated in E. coli ampicillin, E. coli and K. pneumoniae amoxicillin-clavulanic acid; no label flips.

Correction: truth_ns (src/bpdrift/experiment.py) and the same derivation in extra_analyses.py, a3_rescore.py, a4_rescore.py; unit test tests/test_a7_labels.py.
Re-analysis: 45 classifier units refitted with registered hyperparameters (results/runs_a7, 450 seeds, logged); 13,310 runs_v2 + 530 runs_a4 stored seed units re-scored (scripts/a7_rescore.py; --check reproduces stored pre-A7 metrics exactly; metrics_pre_a7.json kept); make analysis, A3/A4 re-scoring + statistics, A5 rerun.

Outcome: registered headline differences changed by at most 0.0011 (discard penalty +0.1874 -> +0.1879 locked, +0.1777 -> +0.1773 external); no registered verdict changed. Of 430 A3/A4/A5 contrasts, 1 verdict flipped (a3 E4 external t05 aft_hier vs binary_harmonised_hier: supported -> inconclusive; not cited in the manuscript). A5 unchanged in substance (9 straddling cells, all excluded; H2 equivalent; H3 n.s.). Supplementary Table S9 compares pre-A7 and corrected values. Pre-A7 state: git 572d464.
