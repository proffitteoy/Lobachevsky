# A proved average bound for actual upper-half Jacobi tails

Independent review passes Theorems A-B in `AVERAGED_UPPER_HALF_THEOREM.md` for every fixed even M>=6:

    sum_{m<=X} sum_{T_m/2<p<=T_m}
      (1_{p|f_0(m,p)}+1_{p|f_1(m,p)}) log p = O_M(X^(7/4)).

For each sufficiently large fixed prime p, the actual swapped m interval also has only O_M(p/log p) zeros of either tail. These are rigorous bounds, proved from exact polynomial certificates and a uniform short-gap argument; they are not extrapolations of finite scans or a heuristic 1/p law.

## Scope and unresolved costs

The average bound controls the upper-half actual denominator difference, with valuations truncated at two and every conjugate branch included. It retains the exact +r cutoff, log-p weights, boundary source, finite coefficient-prime exceptions, and normalizer exceptions.

The lower moving-prime bands and the normalizer numerator factor G_1/G_0 remain unbounded. The full all-conjugate analytic budget and the signed -log m row-comparison threshold remain unpaid. No favorable sign, winning order, infinite winning subsequence, or original conjecture is proved. Density-one sublinear upper-half contribution does not exclude rare exceptional winning subsequences.

M=4 is outside the reviewed theorem; no unreviewed extension is included in this publication package.

## Files and reproduction

- `AVERAGED_UPPER_HALF_THEOREM.md`: full proof, exact interval, primary-source citations and retained costs
- `telescoper_e0.json`, `telescoper_e1.json`: full integer polynomial certificates
- `derive_telescoper.py`: regenerate either certificate from its polynomial linear system
- `check_telescoper.py`: exact polynomial identity, tail recurrence, boundary-ratio and source-limit checks
- `check_modular_states.py`: actual interval, unit source, transfer-state, determinant and truncated-p² checks
- `telescoper-checks.json`, `modular-state-checks.json`: passed producer summaries
- `PROVENANCE.json`: input and primary-source manifest
- `independent_audit/`: separate authored review, checker, exact results and provenance

From this directory, with Python 3 and SymPy:

    python check_telescoper.py
    python check_modular_states.py
    python independent_audit/independent_check.py

To regenerate a certificate:

    python derive_telescoper.py 0
    python derive_telescoper.py 1

Finite replays verify implementations and examples. The all-order arithmetic and average counting proof is in Sections 2-6 of the main document and is independently audited. Only authored mathematics/code/results and links to primary sources are included; no third-party article body is republished.
