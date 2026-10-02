# Uniform local injectivity: proved families, not all moduli

- `UNIFORM_FAMILIES_AND_OBSTRUCTION.md`: exact cotangent reduction, uniform prime and dyadic theorems, odd-modulus doubling, and the remaining composite distribution-kernel obstruction
- `check_uniform_family_identities.py`: independently checks formal/cyclotomic identities, including half-grid removal and doubling
- `identity-check-results.json`: 69 exact checks passed
- `FULL_DISTRIBUTION_KERNEL.md`: proved all-modulus rational cotangent-kernel formula, plus exact obstructions to two naive mixed-prime extensions
- `check_distribution_kernel.py`: 24 exact row-space checks passed
- `check_mixed_obstructions.py`: four exact checks passed, including a uniform principal-block counterexample for every odd multiple of 105
- Companion uniform odd-prime-power proof: `../lobachevsky-cotangent-primepower-20261002/proof.md`

Together the proofs cover M=p^e and M=2p^e for every odd prime p, and all M=2^e>=4. They leave arbitrary mixed-prime moduli unresolved. No finite-rank extension is presented as evidence for an all-M theorem.

The companion note also gives exact failures of the generic “invertible additive stencil implies primitive independence” inference: the lower-band base family has a relation already at M=15, and the sin²-weight family has one at M=9. These are not counterexamples to the actual sin⁴-weighted coefficient. The full-distribution note additionally shows that the prime-power fiber lemma fails at N=45 and the principal-unit-block invertibility lemma fails for every odd M divisible by 105; both are exact failures of attempted intermediate generalizations.

This is only local d=2 leading-coefficient nonvanishing. No original physical relation is used, transported, or strengthened. No global connection or arithmetic-cost claim follows automatically.
