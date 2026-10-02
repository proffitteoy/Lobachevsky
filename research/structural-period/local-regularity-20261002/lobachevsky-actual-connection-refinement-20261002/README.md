# Actual connection refinement: 1/16 regularity and source normalization

Research dated 2026-10-02. Sections 1–5, the core all-branch regularity strengthening, have been accepted by the scoped independent audit with 411 supporting exact checks. A separate 42-check supplement accepts only the local source-normalization formulas (10)–(11) in Section 6. Sections 7–8 remain unreviewed discussion. Saddle transport and a global good-sheet word remain uncomputed.

- `REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`: all-parameter fixed-q/fixed-d proof, explicit source half-branch constant, and a precise remaining connection problem
- `check_order_smoothing.py`: independent-of-prior-helpers exact regression checker, capped at 1 GiB
- `exact-order-checks.json`: 2,539 passing exact checks; finite regression is not the general proof
- `PROVENANCE.json`: pinned sources and artifact hashes

New theorem, conditional only on the stated exact Pearson/ray identities and reviewed source/ordinary-point facts: for every fixed admitted d≥2, all actual a_d branches near t=1−16z=0 have the form A(t)+t^(5/2)B(t), with A,B analytic. Hence the quadratic cover is holomorphic, including its center. All b_d branches are analytic in t. This improves the previous meromorphic-cover conclusion by charging the full source block and every Euler restoration.

Still unproved: actual saddle connection equalities, any winning global word, a common useful CDT pullback and energy margin, and the original Milnor rational-independence conjecture. Only the original physical Xi_id(q)=0 may be assumed; no conjugate numerical zero is introduced. All q/d-dependent and all-place arithmetic costs remain.

Run locally with Python and SymPy:

    python check_order_smoothing.py
