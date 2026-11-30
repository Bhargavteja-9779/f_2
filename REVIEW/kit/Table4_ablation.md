| eval_set                     | metric              | comparator                       |   tasks |   AFT |   comparator_value |   median_diff | ci95             | wins_losses   |   p_holm |
|:-----------------------------|:--------------------|:---------------------------------|--------:|------:|-------------------:|--------------:|:-----------------|:--------------|---------:|
| locked_test                  | balanced accuracy   | Regression, censored as exact    |      53 | 0.875 |              0.836 |         0.000 | [-0.001, +0.008] | 26/21         |    0.063 |
| locked_test                  | balanced accuracy   | AFT, censored collapsed to exact |      53 | 0.875 |              0.836 |         0.001 | [-0.000, +0.010] | 28/20         |    0.061 |
| locked_test                  | balanced accuracy   | AFT, censored records dropped    |      53 | 0.875 |              0.684 |         0.136 | [+0.072, +0.241] | 43/5          |    0.000 |
| locked_test                  | essential agreement | Regression, censored as exact    |      53 | 0.836 |              0.811 |         0.004 | [-0.002, +0.023] | 31/22         |    0.140 |
| locked_test                  | essential agreement | AFT, censored collapsed to exact |      53 | 0.836 |              0.812 |         0.004 | [-0.001, +0.025] | 32/21         |    0.140 |
| locked_test                  | essential agreement | AFT, censored records dropped    |      53 | 0.836 |              0.588 |         0.200 | [+0.141, +0.276] | 47/6          |    0.000 |
| locked_test                  | essential agreement | MIC multiclass                   |      53 | 0.836 |              0.815 |         0.015 | [-0.005, +0.027] | 32/21         |    0.140 |
| locked_test                  | essential agreement | Linear interval regression       |      53 | 0.836 |              0.844 |        -0.001 | [-0.008, +0.003] | 25/28         |    0.240 |
| locked_test                  | balanced accuracy   | AFT, genes only                  |      53 | 0.875 |              0.827 |         0.005 | [+0.000, +0.023] | 33/18         |    0.003 |
| external_temporal            | balanced accuracy   | Regression, censored as exact    |      50 | 0.834 |              0.797 |         0.003 | [+0.000, +0.018] | 27/13         |    0.019 |
| external_temporal            | balanced accuracy   | AFT, censored collapsed to exact |      50 | 0.834 |              0.789 |         0.002 | [+0.000, +0.023] | 28/12         |    0.014 |
| external_temporal            | balanced accuracy   | AFT, censored records dropped    |      50 | 0.834 |              0.642 |         0.175 | [+0.113, +0.292] | 43/2          |    0.000 |
| external_temporal            | essential agreement | Regression, censored as exact    |      51 | 0.751 |              0.707 |         0.026 | [+0.002, +0.051] | 33/14         |    0.022 |
| external_temporal            | essential agreement | AFT, censored collapsed to exact |      51 | 0.751 |              0.705 |         0.012 | [+0.000, +0.031] | 33/16         |    0.036 |
| external_temporal            | essential agreement | AFT, censored records dropped    |      51 | 0.751 |              0.439 |         0.251 | [+0.178, +0.440] | 44/4          |    0.000 |
| external_temporal            | essential agreement | MIC multiclass                   |      51 | 0.751 |              0.719 |        -0.000 | [-0.019, +0.019] | 23/26         |    1.000 |
| external_temporal            | essential agreement | Linear interval regression       |      51 | 0.751 |              0.754 |         0.002 | [-0.003, +0.022] | 27/21         |    1.000 |
| external_temporal            | balanced accuracy   | AFT, genes only                  |      50 | 0.834 |              0.809 |         0.000 | [-0.009, +0.004] | 25/21         |    0.490 |
| locked_test_cluster_disjoint | balanced accuracy   | Regression, censored as exact    |      53 | 0.871 |              0.833 |         0.000 | [-0.001, +0.005] | 23/24         |    0.150 |
| locked_test_cluster_disjoint | balanced accuracy   | AFT, censored collapsed to exact |      53 | 0.871 |              0.833 |         0.001 | [+0.000, +0.010] | 29/19         |    0.059 |
| locked_test_cluster_disjoint | balanced accuracy   | AFT, censored records dropped    |      53 | 0.871 |              0.683 |         0.150 | [+0.071, +0.237] | 44/4          |    0.000 |
| locked_test_cluster_disjoint | essential agreement | Regression, censored as exact    |      53 | 0.823 |              0.794 |         0.004 | [-0.002, +0.023] | 30/22         |    0.190 |
| locked_test_cluster_disjoint | essential agreement | AFT, censored collapsed to exact |      53 | 0.823 |              0.797 |         0.006 | [-0.002, +0.022] | 32/21         |    0.180 |
| locked_test_cluster_disjoint | essential agreement | AFT, censored records dropped    |      53 | 0.823 |              0.579 |         0.224 | [+0.140, +0.271] | 46/7          |    0.000 |
| locked_test_cluster_disjoint | essential agreement | MIC multiclass                   |      53 | 0.823 |              0.800 |         0.018 | [-0.001, +0.030] | 33/20         |    0.180 |
| locked_test_cluster_disjoint | essential agreement | Linear interval regression       |      53 | 0.823 |              0.834 |        -0.003 | [-0.007, +0.005] | 23/30         |    0.230 |
| locked_test_cluster_disjoint | balanced accuracy   | AFT, genes only                  |      53 | 0.871 |              0.822 |         0.006 | [+0.000, +0.015] | 31/19         |    0.005 |
