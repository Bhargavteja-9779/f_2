| scenario                | eval_set          | comparator                 |   tasks |   AFT_mean |   comparator_mean |   median_diff | ci95             | wins_losses   |   p_holm |
|:------------------------|:------------------|:---------------------------|--------:|-----------:|------------------:|--------------:|:-----------------|:--------------|---------:|
| CLSI 2020 → CLSI 2026   | locked_test       | Binary, CLSI 2020 labels   |      11 |      0.860 |             0.826 |         0.010 | [-0.008, +0.097] | 7/3           |    0.260 |
| CLSI 2020 → CLSI 2026   | locked_test       | Binary, CLSI 2026 labels   |      11 |      0.860 |             0.852 |        -0.000 | [-0.014, +0.030] | 5/6           |    0.700 |
| CLSI 2020 → CLSI 2026   | external_temporal | Binary, CLSI 2020 labels   |      11 |      0.830 |             0.805 |         0.005 | [+0.000, +0.072] | 8/2           |    0.320 |
| CLSI 2020 → CLSI 2026   | external_temporal | Binary, CLSI 2026 labels   |      11 |      0.830 |             0.809 |         0.006 | [-0.014, +0.035] | 6/4           |    0.430 |
| CLSI 2026 → EUCAST 2026 | locked_test       | Binary, CLSI 2026 labels   |      18 |      0.855 |             0.837 |         0.000 | [-0.016, +0.050] | 8/8           |    0.610 |
| CLSI 2026 → EUCAST 2026 | locked_test       | Binary, EUCAST 2026 labels |      18 |      0.855 |             0.787 |         0.005 | [-0.012, +0.094] | 9/7           |    0.180 |
| CLSI 2026 → EUCAST 2026 | external_temporal | Binary, CLSI 2026 labels   |      18 |      0.837 |             0.857 |        -0.007 | [-0.034, +0.000] | 4/11          |    0.610 |
| CLSI 2026 → EUCAST 2026 | external_temporal | Binary, EUCAST 2026 labels |      18 |      0.837 |             0.805 |         0.000 | [-0.014, +0.046] | 7/8           |    0.610 |
| EUCAST 2026 → CLSI 2026 | locked_test       | Binary, EUCAST 2026 labels |      18 |      0.862 |             0.786 |         0.012 | [-0.008, +0.129] | 10/6          |    0.039 |
| EUCAST 2026 → CLSI 2026 | external_temporal | Binary, EUCAST 2026 labels |      18 |      0.869 |             0.803 |         0.022 | [-0.001, +0.121] | 10/5          |    0.020 |
