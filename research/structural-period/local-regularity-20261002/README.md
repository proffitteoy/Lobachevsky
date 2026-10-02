# Reviewed local regularity at 1/16

2026-10-02. This package records partial progress on the original fixed-direction Lobachevsky/Milnor problem. It does not prove the original rational-independence conjecture.

## Accepted results and scope

For each fixed admitted M≥3, original direction q, and fixed admitted integer d≥2, every reachable branch of the actual target near t=1−16z=0 has

    a_d(z)=A(t)+t^(5/2)B(t),

where A and B are holomorphic at zero. The half-integer part has order at least 5/2; its leading coefficient may vanish. Consequently

    a_d((1−u²)/16)=A(u²)+u⁵B(u²)

is genuinely holomorphic at u=0. Every reachable b_d branch is holomorphic in t already. No vanishing period relation is used in this local theorem. The statement is for each fixed parameter choice, not a uniform-in-q or uniform-in-d estimate.

The earlier exact high-three-moment quotient, full sourced order-at-most-two local monodromy, and meromorphic quadratic lifting are included with their independent audit. The stronger regularity result accounts for the full source block and every fixed-d/Euler restoration.

The review of the refinement manuscript accepts Sections 1–5. A separately scoped supplement accepts only the local source-normalization formulas (10)–(11) in Section 6, including the original c(r) and M⁻¹ factors and the stated branch normalization. Sections 7–8 remain unreviewed discussion. Local source constants do not compute cross-saddle transport.

## Reading order

1. [Exact three-moment quotient and full local monodromy](lobachevsky-global-monodromy-20261002/EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md), with the [full-extension audit](lobachevsky-full-extension-audit-20261002/INDEPENDENT_FULL_EXTENSION_AUDIT.md)
2. [Stronger regularity and source normalization](lobachevsky-actual-connection-refinement-20261002/REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md), with the [independent regularity audit and separate normalization supplement](lobachevsky-quadratic-regularity-audit-20261002/INDEPENDENT_QUADRATIC_COVER_REGULARITY_AUDIT.md)
3. [Conditional commutator identities](lobachevsky-global-monodromy-20261002/ACTUAL_SADDLE_COMMUTATOR_WORDS_ZH.md), accepted only under the explicitly retained saddle hypotheses
4. [Publication provenance](PUBLICATION_PROVENANCE.json), distinguishing reviewed-version fingerprints, cosmetic publication revisions, source pins, and reproduced checks

## Reproduce

Use Python 3.12 and SymPy 1.14 on a platform with Python's resource module. From this directory, run sequentially:

```sh
python lobachevsky-global-monodromy-20261002/check_three_moment_quotient.py
python lobachevsky-full-extension-audit-20261002/check_full_extension_independent.py
python lobachevsky-actual-connection-refinement-20261002/check_order_smoothing.py
python lobachevsky-quadratic-regularity-audit-20261002/check_quadratic_regularity_independent.py
```

The suites respectively report 9,278, 84, 2,539, and 453 exact checks. The last total comprises 411 regularity checks and 42 supplemental local-normalization checks. The author three-moment regression explicitly reuses the pinned Pearson helper; the two independent audit checkers do not import author/helper implementations. All checks are exact algebraic/synthetic regression tests, not numerical evidence for period vanishing or a replacement for the general analytic proofs.

The six old source files remain at their existing repository paths, resolved through `PUBLIC_INPUTS.json`; historical `inputs/` references in reviewed manuscripts denote those pinned source snapshots. Original recorded outputs and publication reruns are distinguished in provenance when cosmetic publication revisions change input fingerprints. To verify the new package against the appended repository manifest, run from research/structural-period:

```sh
grep '  local-regularity-20261002/' MANIFEST.sha256 | sha256sum --check
```

## Still open

Actual saddle connection equalities, a permitted global good-sheet word, a useful common pullback, trace independence/separation, and a positive complete CDT margin remain unproved. All fixed-q/d and all-place arithmetic costs remain. Only the original designated relation Ξ_id(q)=0 may be used in later contradiction arguments; no conjugate numerical zero is assumed. Clearing the local 1/16 issue alone does not remove the previously specified two-saddle capacity obstruction.
