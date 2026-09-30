# Lobachevsky new-route audit, 2026-09-30

Start with `REPORT_ZH.md`. This is a local research bundle based on repository commit `f69af396ea53c66467f48f1902ad3dbff0cf91de`; it does not alter the repository or claim to prove the conjecture.

The bundle contains an explicit confluent Mellin construction, full finite denominator accounting, a general nonzero-shift lemma, Hankel/Schur identities, and a cyclotomic moment reduction. Exact finite tests comprise 30 Schur cases, 45 explicit Mellin cases (792 moment identities), and 10 directly solved compressed-moment cases. None of the 55 exact net certificates is below 1. Integral power bases are checked independently for all five test fields.

Install `requirements.txt`, then run `verify.py` and `mellin_filter.py` as described in the report. Numerical diagnostic fields are clearly distinguished from exact rational certificates.
