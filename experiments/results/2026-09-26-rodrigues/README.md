# Complete-sum Rodrigues construction

Read `REPORT_ZH.md` for the complete mathematical argument and its remaining gap.
**This is not a proof of Milnor B.** It supplies a signed, every-order regular
Jacobi/Rodrigues family with a proved error exponent `log(8)` per kernel degree.
The exact denominator-ideal norm test has not been proved to tend to zero.

Files:
- `whole_sum.py`: exact real-cyclotomic arithmetic, complete transforms, rational error bound, full Smith norm test.
- `verify_exact.py`: exact identity checks.
- `check_numerics.py`: high-precision embedding checks and full denominator-ideal calculations.
- `probe_asymptotics.py`: additional leading-term diagnostics.
- `exact_verification.json`, `numerical_checks.json`, `asymptotics.json`: actual saved outputs.

```bash
python -m pip install -r requirements.txt
python verify_exact.py
python check_numerics.py
python probe_asymptotics.py
```

All scripts work locally, do not access the network, and do not modify any repository.
Exact finite checks are separate from the all-order proofs in the report.
