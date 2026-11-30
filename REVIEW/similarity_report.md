# Text originality report (I.2c)
Run: `python scripts/similarity_check.py manuscript/rendered/manuscript.md` against 386 abstracts of cited/collected works (literature/pool.json + meta_cache.json), 8-gram overlap.

Flagged sentences: 2, both are the full official names of standards bodies and unavoidable:
- "the European Committee on Antimicrobial Susceptibility Testing (EUCAST)" — organisation name.
- "the Clinical and Laboratory Standards Institute (CLSI) and ..." — organisation name.

No sentence shares a long non-trivial word sequence with any source abstract. Re-run after every manuscript revision.
