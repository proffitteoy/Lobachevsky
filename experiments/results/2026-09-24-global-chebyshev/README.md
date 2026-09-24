# General cyclotomic positive-filter research package

2026-09-24. **This package does not prove Milnor conjecture B or its N=12 case.**

Read `GLOBAL_FILTER_RESULTS_ZH.md` for the complete Chinese proofs, scope, and retained integer-frame gap. The report gives all-denominator rational reduction, an exact all-degree Type-I factorization, optimal positive Chebyshev filtering, explicit algebraic approximations, and a natural even-parity control which has a rational relation despite the same generic analytic features.

## Verification

Python 3.11+ is recommended. Actual run: Python 3.13.5, SymPy 1.14.0, mpmath 1.3.0.

```bash
python -m pip install -r requirements.txt
python verify.py
python verify_control.py
```

`verify.py` independently reconstructs every stored approximation by a different prefix-sum order, then rechecks exact filters, moments, odd-denominator rational maps, root isolation, integer minors, and certified bounds. All 57 stored target models pass. It additionally checks the full auxiliary coefficient factorization for 35 models of degree at most 31; the all-degree assertion rests on the proof in the report.

`verify_control.py` independently re-reads all 7 even-parity controls. Those targets are NOT the Milnor-B odd targets. Their relation follows from an exact Bernoulli identity.

mpmath calculations are diagnostics only. Exact rational interval bounds determine the certificates. No PSLQ is used. LLL is candidate selection, not an asymptotic proof or an optimality certificate.

## Regeneration

The following commands overwrite matching local model files, not any remote repository:

```bash
python general_filter.py --N 5 8 12 15 16 --d 255
python control_even_parity.py
```

`general_filter.py --help` lists options. The default parameter set need not match the exact 57-model stored set; `verify.py` reads whichever JSON target models are present in `models/`.

## Files and provenance

- `GLOBAL_FILTER_RESULTS_ZH.md`: proofs and limitations.
- `general_filter.py`: exact model construction and certified integer frames.
- `verify.py`: independent reconstruction and validation of stored target certificates.
- `control_even_parity.py`, `verify_control.py`: the even Li2 control and its independent checks.
- `models/`: 57 target models with all exact fractions, root intervals, and integer matrices.
- `VERIFICATION.json`, `CONTROL_VERIFICATION.json`: recorded validation output.
- `RESULTS_SUMMARY.json`: selected finite results; no extrapolation to infinite degree.
- `reference/global_cyclotomic.py`: inherited finite real-cyclotomic arithmetic helper.
- `reference/INPUT_ERROR_SLOPE_RESULTS_ZH.md`: prior report used for context.
- `MANIFEST_SHA256.json`: hashes of package files, excluding the manifest itself.

No remote repository was modified. No fonts or unrelated binaries are included.
