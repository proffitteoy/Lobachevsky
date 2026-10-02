# Full restored half-branch coefficient

Research package, 2026-10-02.

## Main result

For the actual restored ray, with t=1−16z and the accepted form a_d=A+t^(5/2)B_d:

- Every fixed admitted d≥3 has B_d(0)=0 on every reachable branch; hence a_d=A+t^(7/2)C
- On the original source approach, d=2 has

  B_2(0) = 8√2 M⁴/(3π⁴) Σ_(r=1)^(M−1)c(r)sin⁴(πr/M)cos(πr/M)

- A polynomial remainder modulo Φ_(2M) gives an exact vanishing criterion for any specified M,q

The ordinary inverse and Pearson restoration have been included. The π^−5 terms cancel against the weighted derivative source. The d≥3 cancellation is an identity on the full leading source space, not a numerical accident or a special relation on q.

## Files

- `ACTUAL_LEADING_HALF_COEFFICIENT.md`: all-fixed-parameter theorem, proof and exact cyclotomic criterion
- `check_actual_half_coefficient.py`: exact symbolic regressions and specified-q vanishing checker
- `exact-check-results.json`: 579 successful exact checks
- `example-M15-q.json`: sample exact test with M=15, q_1=1, q_2=−3/2
- `PROVENANCE.json`: input and deliverable hashes

The separate independent audit is in `../lobachevsky-leading-half-independent-audit-20261002/`. It accepts the written coefficient theorem and exact cyclotomic criterion, and supplies a fresh checker with 1,032 successful exact checks, plus 35 supplemental exact cyclotomic checks.

## Reproduce

Requires Python 3 and SymPy.

    python check_actual_half_coefficient.py > exact-check-results.json
    python check_actual_half_coefficient.py --M 15 --q '1:1,2:-3/2'

The q-specific result returns the exact integer residue after clearing q's rational denominator. The result `B_2_zero` is true precisely when this residue vanishes. The admissible angle indices satisfy 1≤a<M/2 and gcd(a,M)=1.

As an additional finite finding, the exact cyclotomic matrices have full column rank modulo 1000000007 for every M=3,…,80. Each finite-field full-rank result certifies full rational column rank for that particular M, so the original-approach d=2 coefficient is nonzero for every nonzero rational q at each of those M. These checks do not prove a theorem for all M. No primitive-root normal-basis assertion is used.

## Limits

For d≥3 this package computes the zero coefficient at order 5/2 and improves the lower bound to 7/2; it does not identify the first nonzero later half coefficient. Uniform rational injectivity of the d=2 cyclotomic map remains unproved here. Cross-saddle transport, global good-sheet conditions, the original conjecture and a positive CDT margin remain unresolved. All original parameter restrictions and fixed-q-dependent d costs remain.
