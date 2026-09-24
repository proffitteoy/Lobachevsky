# Cyclotomic error-slope research package

Date: 2026-09-24. Read `ERROR_SLOPE_RESULTS_ZH.md` first.

The package does not prove Milnor B or its N=12 case.

Main mathematical results:
- A fixed-slack, pointwise-absolute-integral no-go theorem for the old local-factor model, for every N>=7. It applies to all full-rank integer target matrices, not only LLL outputs.
- A common-Phi_N factor replacement with exact all-order normality for N=2^k, s=1, and eventual normality for N=12, s=1.
- Explicit algebraic approximants and rational error bounds for N=2^k. Their continuous real slopes are known; the all-order integer-frame theorem remains open in this work.

## Reproduce

`python verify_slope_package.py`

Re-reads 19 exact models, 15 Bernstein certificates, and 10 power-of-two certificates. The finite-binomial formula for each algebraic approximant is checked independently of the auxiliary inverse. 110-digit evaluations are diagnostics only.

`python slope_profiles.py`

Re-runs 12 local-basis diagnostics and 75 exact integer-matrix examples. The no-go theorem is proved in the report, not established by numerical sampling.

To rebuild selected common-factor models:

`python shared_factor.py --bounds --max-m 4 --N 5 8 12 15 16`

To rebuild explicit power-of-two certificates:

`python power_two_certificate.py --N 8 16 --m 1 2 4 8 16`

The LLL selector is heuristic. All accepted rows have rationally recomputed error bounds. No PSLQ is used. Run commands from this directory or pass absolute script paths.

## Contents and provenance

`reference/` retains the previous reports and algebraic coefficient module. `cancellation_refinement.py` and `subdivision_bound.py` are retained helpers from the prior package; their historical main routines are not this package's entry points.

`shared_models/` contains exact algebraic coefficients. `SHARED_FACTOR_RESULTS.json` and `POWER_TWO_CERTIFICATES.json` contain certificates, including target rows and determinantal costs. `APPROXIMANT_DENOMINATORS.json` is a raw height diagnostic, not a no-go theorem for optimized arithmetic arguments.

Proofs are self-contained derivations pending external mathematical review. No remote repository was modified.
