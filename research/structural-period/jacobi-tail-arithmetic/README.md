# Moving Jacobi-tail research package

The main report is ACTUAL_JACOBI_TAILS.md. It proves exact classical, finite-field, and mod-p² representations of the actual moving tails, including the cutoff. It also proves why a matched complete 3F2 has an extra p-adic unit block, and exhibits an actual moving-cutoff counterexample to lifting the Greene formula unchanged from mod p to mod p².

No favorable zero-distribution theorem, infinite winning subsequence, or Milnor conjecture proof is claimed. The genuine normalizer ratio G_1/G_0 is retained.

Run both standard-library-only checkers:

    python check_tail_representations.py
    python check_finite_field_normalization.py

The deterministic results are saved in exact-checks.json and finite-field-checks.json. These are finite checks, not asymptotic proofs.

PROVENANCE.json identifies the frozen reviewed inputs and the precise primary-source statements checked. EARLY_FINDINGS.md is an explicitly superseded early checkpoint. The main report is authoritative.

Only local files were written. No remote repository was changed.


AUDIT.md independently checks the core identities in Sections 3–5. It finds no required correction; the wider literature survey was outside its scope.
