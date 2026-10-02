# Actual full source closure

Read `ACTUAL_FULL_SOURCE_CLOSURE.md`. Its explicit rational circuit is implemented in `source_closure.py`; run `python check_source_closure.py` for exact comparisons with the original full Pearson source transfer and symbolic identities.

This closes the source finite-closure and saddle-ordinariness inputs for the full-core local rank-one theorem, accepted by the independent audit in `../lobachevsky-full-source-closure-independent-audit-20261002/AUDIT.md`. It does not evaluate global connection data or prove the original conjecture.

The exact source checker passes 1,665 assertions. `full-companion-M3-d2.json` is an explicit 188-dimensional unchanged-H full-core matrix. Its 855 nonzero entries pass 2,565 finite-pole, squarefreeness, and infinity checks in `export-fuchsian-checks.json`. The complete source/Euler subsystem has no moment feedback.

Reproduce the matrix with `python export_full_companion.py --M 3 --d 2`, and validate its pole structure with `python check_export_fuchsian.py`. Source constants and every Euler kernel direction are retained. The generic complex-parameter two-position extension and exact universal normalization are in §8.1 of the proof.
