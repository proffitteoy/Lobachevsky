# Two-prime rectangular uniqueness and a distribution-coupling obstruction

Two independently audited results are established here:

1. For every positive integer m with at most two distinct odd prime divisors, the two-channel rectangular stencil restricted to its respective unit output positions has exactly the constants as its kernel. The proof applies to complex functions, with arbitrary dyadic part and prime exponents.
2. An explicit admitted rational direction at M=30 satisfies a free periodic-plus-nonunit decomposition, but its full corrected distribution residual at unit 1 is −1081/40. Its original sine-product polynomial has a nonzero cyclotomic remainder with constant coefficient 428. Thus that weaker decomposition is insufficient to infer actual coefficient vanishing.

The M=30 direction has a nonzero actual coefficient. It is not a counterexample to actual coefficient injectivity. This package does not prove actual injectivity at all two-odd-prime moduli, the original Milnor/Lobachevsky conjecture, global connection claims or CDT bounds.

## Proof, audit and context

- [Uniform rectangular lemma and exact M=30 example](lobachevsky-multiple-odd-prime-research-20261002/TWO_PRIME_RECTANGULAR_LEMMA_AND_COUPLING_OBSTRUCTION.md)
- [Independent PASS audit](lobachevsky-two-prime-rectangular-independent-audit-20261002/AUDIT.md)
- [Source provenance and exact-check summary](SOURCE_PROVENANCE.json)
- [Previously proved actual injectivity with at most one odd prime divisor](../even-single-odd-prime-20261002/README.md)
- [Complete rational cotangent distribution kernel](../leading-coefficient-cotangent-20261002/lobachevsky-cotangent-uniform-families-20261002/FULL_DISTRIBUTION_KERNEL.md)

The new lemma strengthens an auxiliary uniqueness statement. Extending the actual coefficient theorem still requires the coupled corrected distribution equations. Existing source bodies remain at their repository paths and are not duplicated here. The audit retains its two nonblocking wording clarifications; neither changes the theorem or the displayed example.

## Reproduce

Requires Python 3 and SymPy. From this directory:

```sh
python lobachevsky-multiple-odd-prime-research-20261002/check_two_prime_obstruction.py
python lobachevsky-two-prime-rectangular-independent-audit-20261002/independent_checks.py
```

The author's 24 exact checks and the independent checker's 22 reported exact groups pass. Independent checks include direct channel/convolution identities, exact rectangular ranks, zero propagation for all 385 eligible moduli through 400, every decomposition coefficient, the full distribution inverse equation, and the original-product remainder with a separate cotangent cross-check.

All mathematical results reproduce the reviewed records. The independent checker's sole implementation change is its input fingerprint for the theorem's updated review-status header. The infinite-family lemma rests on the uniform graph proof, rather than extrapolation from the finite checks.
