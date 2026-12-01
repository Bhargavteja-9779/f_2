# Amendment A2 data QC (off-dilution-series MIC values)

- input: data/frozen/mic_long_v1.parquet, 419,410 isolate-drug records
- removed: 1,515 records (0.36%) whose MIC is not within 0.15 log2 units of a doubling dilution
- output: data/frozen/mic_long_v2.parquet, 417,895 records, 30,444 isolates; sha256 1ea6451cb49e0c3b02ca555fefbda0f1dc6c8476b402d6945bd520078d0db20d

## Removed records by submitter (top 10)

- WRAIR-MRSN: 655
- radboudumc: 236
- brigham and womens hospital: 220
- universidad de buenos aires: 207
- friedrichloefflerinstitut: 73
- senasica: 37
- thammasat university: 23
- chalmers university of technology: 17
- broad institute: 10
- university of galway: 7

## Most frequent removed values (mg/L)

- 25: 383
- 12: 234
- 0.025: 177
- 5: 84
- 304: 63
- 9.5: 62
- 0.4: 57
- 19: 42
- 24: 40
- 1.5: 36
- 6: 35
- 3: 33
