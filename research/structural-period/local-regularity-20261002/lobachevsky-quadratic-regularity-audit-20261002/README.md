# Independent quadratic-cover regularity audit

The audit accepts the all-reachable-branch local form A(t)+t^(5/2)B(t), with analytic A,B, and hence holomorphic quadratic lifting at t=1−16z=0. A separately marked supplement checks only the local source normalization and parameter-derivative formulas. Global saddle transport, trace claims, arithmetic/CDT improvements and the original conjecture are not certified.

Reviewed manuscript SHA256:

    9fa0b5b16a1d336502ec91d071424ee25a25ec6b5e335e4312cfa5fcb1e7a699

## Files

- `INDEPENDENT_QUADRATIC_COVER_REGULARITY_AUDIT.md`: complete proof audit and narrowly scoped source-normalization supplement
- `check_quadratic_regularity_independent.py`: independent exact symbolic checker; no author or earlier-auditor code imports
- `independent-check-results.json`: 453 passing checks and source-byte hashes
- `PROVENANCE.json`: frozen package hashes and review boundary

## Reproduce

Requires Python 3 and SymPy. With the original directory basenames as siblings:

    python check_quadratic_regularity_independent.py

For a different checkout layout:

    python check_quadratic_regularity_independent.py \
      --author-dir PATH_TO_THREE_MOMENT_PACKAGE \
      --full-audit-dir PATH_TO_FULL_EXTENSION_AUDIT \
      --refinement-dir PATH_TO_CURRENT_REFINEMENT_PACKAGE

The first directory must contain `EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`; the second must contain `INDEPENDENT_FULL_EXTENSION_AUDIT.md`; the third must contain `REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`. The existing Pearson input is resolved from `../PUBLIC_INPUTS.json` relative to the repository root; `--repository-root PATH` overrides that root. Paths are used only for byte-provenance records. All mathematical checks are implemented independently in this checker.

The written general degree, valuation and continuation arguments establish the all-parameter theorem. Finite exact tests check implementation and examples; they are not substituted for the proof.
