# Leading half coefficient and uniform cotangent families

The results below are independently audited local mathematical progress. The original Lobachevsky/Milnor rational-independence conjecture remains open.

## Accepted statements and their boundaries

1. **Full restored leading coefficient.** For every fixed admissible M, rational direction q and admitted d≥3, the coefficient of t^(5/2) vanishes on every reachable branch of the actual target. Thus its local form improves to A(t)+t^(7/2)C(t), without a claim that C(0) is nonzero. For d=2, the explicit coefficient is proved on the original normalized source approach; the manuscript separately gives a source-coordinate formula for other branches.
2. **Exact cyclotomic criterion.** For each specified admissible M,q, vanishing of that original-approach d=2 coefficient is equivalent to a rational polynomial remainder modulo Φ_(2M) being zero. This is a decision criterion, not an all-M injectivity theorem.
3. **Uniform injectivity in proved families.** The d=2 coefficient is nonzero for every nonzero admitted rational q when M is an odd prime power, twice an odd prime power, or a power of two at least four. The prime-power proof uses classical Dirichlet L(1,χ) nonvanishing through primitive cotangent independence.
4. **Complete distribution kernel for every modulus.** For N≥3, every rational odd cotangent relation is characterized exactly by π_U R_N f=0, where R_N=∏_(p|N)(I−P_p/p)^−1. This gives an exact corrected rational operator for every M, including unresolved mixed moduli. It does not prove that the operator is always injective.
5. **Two invalid mixed-prime extensions.** A cotangent relation at N=45 disproves the naive prime-power fiber extension. A Laurent identity proves that the uncorrected principal-unit block is singular at every odd multiple of 105. These are counterexamples to intermediate generalizations; neither is a counterexample to the actual sin⁴-weighted coefficient. Separate weaker-stencil counterexamples are also recorded in the prime-power note.

All-M injectivity, the first nonzero later half coefficient for d≥3, cross-saddle connection coefficients, global good sheets, the original conjecture and a positive CDT arithmetic margin are not established here.

## Proofs and independent audits

- [Leading coefficient, full restoration and cyclotomic criterion](lobachevsky-actual-half-coefficient-20261002/ACTUAL_LEADING_HALF_COEFFICIENT.md)
- [Independent leading-coefficient audit](lobachevsky-leading-half-independent-audit-20261002/INDEPENDENT_LEADING_HALF_AUDIT.md)
- [Uniform odd-prime-power theorem](lobachevsky-cotangent-primepower-20261002/proof.md)
- [Cotangent reduction, dyadic theorem and doubling](lobachevsky-cotangent-uniform-families-20261002/UNIFORM_FAMILIES_AND_OBSTRUCTION.md)
- [All-modulus distribution kernel and mixed-prime counterexamples](lobachevsky-cotangent-uniform-families-20261002/FULL_DISTRIBUTION_KERNEL.md)
- [Independent cotangent audit](lobachevsky-cotangent-primepower-independent-audit-20261002/AUDIT.md)

The [source provenance](SOURCE_PROVENANCE.json) identifies the existing repository inputs and distinguishes reviewed snapshots from current files. Older input bodies remain at their established paths. Package-specific provenance files contain current repository-relative hashes. This directory contains no copies of the cited external papers.

## Reproduce

Requires Python 3 and SymPy. From this directory:

```sh
python lobachevsky-actual-half-coefficient-20261002/check_actual_half_coefficient.py
python lobachevsky-actual-half-coefficient-20261002/check_actual_half_coefficient.py --M 15 --q '1:1,2:-3/2'
python lobachevsky-leading-half-independent-audit-20261002/check_leading_half_independent.py
python lobachevsky-leading-half-independent-audit-20261002/check_cyclotomic_criterion_independent.py
python lobachevsky-cotangent-primepower-20261002/check_exact.py
python lobachevsky-cotangent-uniform-families-20261002/check_uniform_family_identities.py
python lobachevsky-cotangent-uniform-families-20261002/check_distribution_kernel.py
python lobachevsky-cotangent-uniform-families-20261002/check_mixed_obstructions.py
python lobachevsky-cotangent-primepower-independent-audit-20261002/independent_checks.py
python lobachevsky-cotangent-primepower-independent-audit-20261002/check_all_modulus_map.py
python lobachevsky-cotangent-primepower-independent-audit-20261002/check_mixed_limits.py
```

All eleven invocations passed on the included implementations and reproduced their recorded mathematical results. The coefficient and its independent audit have 579 and 1,032 checks, with 35 additional cyclotomic checks. The uniform-family identity, distribution-row-space and mixed-obstruction checkers have 69, 24 and 4 checks. The independent cotangent suite additionally verifies exact Bloch determinants, original sine-product ranks, all 69 distribution-map identities and both mixed-modulus obstructions. These are exact regression checks. Uniform theorems rest on the written proofs rather than extrapolation from finite tests.
