# Even moduli with a single odd prime divisor

The new proof establishes actual local d=2 coefficient injectivity for M=2^e p^k, with e>=1, k>=1 and p odd prime, accepted by the independent audit in `../lobachevsky-even-primepower-independent-audit-20261002/AUDIT.md`. Together with the previously audited odd-prime-power and dyadic results, the covered moduli are exactly the stated family of M>=3 with at most one odd prime divisor. This is not an assertion that no other moduli work.

- `EVEN_SINGLE_ODD_PRIME_THEOREM.md`: uniform proof using the corrected cotangent distribution condition, two-channel stencil, rectangular uniqueness, prime-power descent, and separate p>=5 and p=3 base cases
- `check_even_single_prime.py`: standalone exact checker, requiring Python 3 and SymPy
- `exact-check-results.json`: all 52 exact checks passed
- `PROVENANCE.json`: read-only inputs and current output fingerprints

Run `python check_even_single_prime.py` from any working directory. It uses exact rational DomainMatrix rank; no floating-point rank decisions occur.

The novelty is the dyadic multiples M=4p^k,8p^k,... beyond the previously covered twice-odd-prime-power family. Moduli with at least two distinct odd prime factors remain unresolved by these arguments. The proof does not transport physical Xi relations or prove the original Milnor/Lobachevsky conjecture, global connection claims, or CDT costs.
