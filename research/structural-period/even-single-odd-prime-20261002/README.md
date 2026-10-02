# Local coefficient injectivity with at most one odd prime divisor

The independently audited theorem proves rational injectivity of the original-approach d=2 leading coefficient for every M=2^e p^k, where e,k≥1 and p is an odd prime. Together with the earlier odd-prime-power and dyadic theorems, the established family is every M≥3 with at most one distinct odd prime divisor.

The new cases include 4p^k, 8p^k and all higher dyadic multiples. Moduli with two or more distinct odd prime divisors remain unresolved by these arguments. The original Milnor/Lobachevsky independence conjecture, global connection coefficients and CDT arithmetic costs are not proved here.

## Proof and independent audit

- [Uniform theorem and proof](lobachevsky-even-primepower-part-20261002/EVEN_SINGLE_ODD_PRIME_THEOREM.md)
- [Independent PASS audit](lobachevsky-even-primepower-independent-audit-20261002/AUDIT.md)
- [Source provenance and exact-check summary](SOURCE_PROVENANCE.json)
- [Previously established coefficient and cotangent results](../leading-coefficient-cotangent-20261002/README.md)

The proof keeps the full corrected cotangent distribution condition. It uses a two-channel rectangular uniqueness lemma, prime-power descent, a Chinese-remainder argument for p≥5, and a separate nonsingular Bloch block for p=3. The rational independence assertion concerns the actual scalar coefficient over Q; the broader complex rectangular lemma is not a claim of complex-linear independence of multiple scalar values.

All previously published source files remain at their existing repository paths. Current fingerprints and reviewed-snapshot fingerprints are distinguished in the provenance. No external paper is reproduced here.

## Reproduce

Requires Python 3 and SymPy. From this directory:

```sh
python lobachevsky-even-primepower-part-20261002/check_even_single_prime.py
python lobachevsky-even-primepower-independent-audit-20261002/independent_checks.py
```

The author's checker passes 52 exact checks. The independent checker passes 54 reported exact regression groups, including independent original-product ranks, polynomial-inverse cotangent normalization, rational distribution-matrix inversion and the exceptional p=3 determinant. All mathematical results reproduce the reviewed records. The independent checker pins the current theorem and author-checker bytes; its only implementation difference from the reviewed snapshot is the theorem's metadata/navigation fingerprint.

The infinite-family conclusion rests on the uniform written proof. Finite exact tests verify transcription and normalization rather than supply an extrapolation argument.
