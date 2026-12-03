| Family, test set   | AFT vs comparator            |   Pre-A7 mean difference |   Corrected mean difference |   Corrected Holm p |
|:-------------------|:-----------------------------|-------------------------:|----------------------------:|-------------------:|
| RQ2 locked         | censored-as-exact regression |                   0.0194 |                      0.0196 |             0.1724 |
| RQ2 locked         | AFT on collapsed values      |                   0.0119 |                      0.0121 |             0.2110 |
| RQ2 locked         | AFT without censored records |                   0.1874 |                      0.1879 |             0.0000 |
| RQ2 external       | censored-as-exact regression |                   0.0075 |                      0.0075 |             0.6362 |
| RQ2 external       | AFT on collapsed values      |                   0.0182 |                      0.0183 |             0.0311 |
| RQ2 external       | AFT without censored records |                   0.1777 |                      0.1773 |             0.0000 |
| RQ4 locked         | multiclass MIC model         |                   0.0274 |                      0.0277 |             0.0159 |
| RQ4 locked         | linear interval regression   |                   0.0079 |                      0.0081 |             0.3516 |
| RQ4 locked         | classifier, deposited labels |                   0.0203 |                      0.0206 |             0.0221 |
| RQ4 locked         | classifier, CLSI 2026 labels |                   0.0154 |                      0.0155 |             0.2321 |
| RQ4 locked         | AMRFinderPlus rule           |                  -0.0154 |                     -0.0150 |             0.3516 |
| RQ4 locked         | majority class               |                   0.3740 |                      0.3752 |             0.0000 |
| RQ4 external       | multiclass MIC model         |                   0.0149 |                      0.0151 |             0.1629 |
| RQ4 external       | linear interval regression   |                  -0.0083 |                     -0.0080 |             0.2063 |
| RQ4 external       | classifier, deposited labels |                   0.0097 |                      0.0095 |             1.0000 |
| RQ4 external       | classifier, CLSI 2026 labels |                   0.0043 |                      0.0043 |             1.0000 |
| RQ4 external       | AMRFinderPlus rule           |                  -0.0034 |                     -0.0034 |             1.0000 |
| RQ4 external       | majority class               |                   0.3339 |                      0.3345 |             0.0000 |
