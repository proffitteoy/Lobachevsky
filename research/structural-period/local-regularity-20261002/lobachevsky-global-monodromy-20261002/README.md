# Actual full-extension monodromy at 1/16

2026-10-02. The exact three-moment quotient and full local monodromy conclusion pass the scoped independent audit in the companion directory. The later regularity refinement strengthens the meromorphic quadratic-cover conclusion to holomorphicity.

For the original fixed-q ray and any admitted fixed d≥2, the exact Pearson system closes on u₂,u₃,u₄ plus all sources. Its homogeneous generating operator is ordinary at 1/16. This removes the previously unresolved source-to-moment logarithmic extension at that point: every actual a_d branch becomes meromorphic under double ramification; every b_d branch is holomorphic there.

- Proof: `EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`
- Reproducible exact regression checks: `check_three_moment_quotient.py`
- Result: `exact-checks.json` (9278 assertions; public audit helpers explicitly reused)
- Pinned existing repository inputs: `../PUBLIC_INPUTS.json`
- Source pins and hashes: `PROVENANCE.json`

The original conjecture, the good-sheet orbit condition at the three saddle values, and a winning CDT margin remain open. Monodromy at zero and infinity is retained. No all-conjugate period-zero assumption or common-for-all-q certificate is introduced. Clearing 1/16 alone does not remove the previously chosen two-saddle capacity barrier.
