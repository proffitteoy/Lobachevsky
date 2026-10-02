# Actual transport, source closure and certified saddle pairing

## The original global problem remains open

These are independently reviewed mathematical results, not a proof of the original Milnor/Lobachevsky period-independence conjecture. The source pairings c_i(q) and simultaneous integer-word saddle cancellation remain unevaluated; the required global pullback/CDT conditions remain unproved. Only the original physical relation Xi_id(q)=0 may be hypothesized. The original q-dependent admitted d and every arithmetic cost are retained.

The [local-to-global gap analysis](lobachevsky-exact-coupling-20261002/LOCAL_TO_GLOBAL_GAP.md), with its [independent audit](lobachevsky-local-global-gap-independent-audit-20261002/INDEPENDENT_LOCAL_TO_GLOBAL_GAP_AUDIT.md), explains why local half-part injectivity does not imply the required physical period independence. The half projector is blind to the formal b-line; that observation is not a theorem excluding every possible global bridge.

## New global analytic ingredients

### Actual homogeneous transport

[The exact transport construction](lobachevsky-actual-saddle-transport-20261002/ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md) and its [independent audit](lobachevsky-actual-saddle-transport-independent-audit-20261002/AUDIT.md) establish the full 3H-dimensional homogeneous companion, forced rank-one saddle resonance, normalized Frobenius seeds, and matched-path d/M invariance. No state coordinates are silently discarded.

### Actual full-source closure

[The full-source theorem](lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md) and its [independent audit](lobachevsky-full-source-closure-independent-audit-20261002/AUDIT.md) supply the explicit sourced transfer, value/derivative source closure, truncated-source boundary and inverse-Euler states. The entire source subsystem is ordinary at the three saddles. The unchanged-H full realization is globally Fuchsian in the displayed gauge. The concrete M=3,d=2 realization has dimension 188; the independent audit reconstructs all 855 nonzero entries.

This discharges the explicitly retained source-closure/ordinariness dependency in the homogeneous transport, geometry/crosswalk and fixed-subgroup applications. Their historical conditional wording is preserved so the logical dependency remains visible. Parameter restrictions, matched paths and the other stated hypotheses remain in force. No actual c_B(q) or integer word is evaluated by this closure theorem.

### Certified nonzero homogeneous pairing

[The numerical certificate](lobachevsky-certified-saddle-pairing-20261002/CERTIFICATE.md) and its [independent audit](lobachevsky-certified-saddle-pairing-independent-audit-20261002/AUDIT.md) establish, on the specified upper path,

    Ahat_1B = i a,
    0.43379988950215456698453180252831 < a
      < 0.43379988950215456698453180252832.

The calculation retains the exact 63-dimensional d=8 analytic reference system and uses outward-rounded Arb arithmetic, explicit Frobenius tails and ordinary Taylor bounds. A fresh 4096-bit, degree-4096 rerun reproduces the numerical certificate. The homogeneous invariance theorem transfers the normalized pairing to other original fixed admitted d and M on matched stems; it does not replace the arithmetic construction's d by 8.

The saved human-readable final real ball is slightly widened by serialization. Recombining the saved raw midpoint and propagated error gives radius below 9.615e-474; both enclosures exclude zero and preserve the displayed bracket. No exact closed form is claimed. This is one homogeneous A_ij pairing, not a source c_i(q) pairing.

### Geometry and fixed-subgroup boundary

- [Universal Cauchy kernel and periodic pairing](lobachevsky-actual-connection-geometry-20261002/UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md)
- [Finite Fourier support](lobachevsky-actual-connection-geometry-20261002/FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md)
- [Scalar leading-log/core crosswalk](lobachevsky-actual-connection-geometry-20261002/SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md)
- [Geometry audit](lobachevsky-connection-geometry-independent-audit-20261002/AUDIT.md) and [addenda audit](lobachevsky-connection-geometry-independent-audit-20261002/ADDENDA_AUDIT.md)
- [Fixed saddle-subgroup boundary](lobachevsky-fixed-saddle-subgroup-20261002/FIXED_SADDLE_SUBGROUP_BOUNDARY.md) and [audit](lobachevsky-fixed-subgroup-independent-audit-20261002/AUDIT.md)

No actual Fourier cutoff or coefficients are evaluated. The subgroup boundary concerns a fixed simultaneous-row target; arbitrary independent changes of stems are outside that statement.

## Additional local results

1. [Full source half-vector injectivity](lobachevsky-exact-coupling-20261002/FULL_STATE_HALF_INJECTIVITY.md), [independently audited](lobachevsky-full-half-vector-independent-audit-20261002/INDEPENDENT_FULL_HALF_VECTOR_AUDIT.md), holds for every M≥3 and fixed d≥2. It does not determine the pairing of that nonzero vector with a saddle row.
2. [Corrected-resolvent contraction](lobachevsky-mixed-prime-contraction-20261002/LARGE_TWO_ODD_PRIME_THEOREM.md) and its [sharper factor-7 addendum](lobachevsky-mixed-prime-contraction-20261002/SHARP_CHANNEL_NORM_ADDENDUM.md) prove local d=2 injectivity for M=2^e p^a r^b, e,a,b≥1, distinct p,r≥5 satisfying (p−8)(r−8)>56, equivalently 7τ<1. This sufficient condition covers the stated larger all-odd input domain. It is not necessary, and failure is not a counterexample. Both [base](lobachevsky-mixed-prime-contraction-independent-audit-20261002/AUDIT.md) and [sharp](lobachevsky-sharp-channel-independent-audit-20261002/AUDIT.md) proofs have independent audits.
3. [The even-order squarefree theorem](lobachevsky-odd-pq-coupling-20261002/EVEN_ORDER_SQUAREFREE_THEOREM.md), with [independent audit](lobachevsky-odd-semiprime-independent-audit-20261002/AUDIT.md), proves local injectivity on the admitted primitive inputs for M=pr and 2pr when ord_p(r) or ord_r(p) is even. It does not assert a prime-power extension.

## Reproduction and source integrity

Python 3 and SymPy are required for the symbolic checks. The validated pairing uses python-flint 0.9.0 and FLINT 3.6.0 as declared in its certificate. Numerical-library outward rounding remains a trusted component; these are not proof-assistant artifacts.

The package-specific proofs and audit reports provide commands. [SOURCE_PROVENANCE.json](SOURCE_PROVENANCE.json) records reviewed/current scientific fingerprints, metadata/path-only transformations, and the staged verification summary. Existing source bodies stay at their repository paths; sibling transport inputs are referenced instead of duplicated. Dependency binaries, archived input copies, exploratory runs and internal coordination records are excluded.
