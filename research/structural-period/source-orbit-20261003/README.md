# Actual source T0-orbit theorem

2026-10-03. New derivation from published revision `a6de667a7dd06689197857a694dc3715f52d077e`.

Read `ACTUAL_SOURCE_T0_ORBIT_THEOREM_ZH.md`, then the independent audit. The actual scalar source reflected at 1/16 has a nonzero tenth origin variation with exact coefficient 8192 sin(pi xi)^12. Its origin-cyclic space has dimension at least 13 for every 0<xi<1, and exactly 15 for d=2,...,5 outside xi=1/3,1/2,2/3. The tenth logarithmic coefficient is explicit. The lower bounds and infinite-order origin action transfer to every original fixed d>=2.

This does not compute c_B, prove a scalar moment is nonfillable, certify a cancellation word, or settle the original Milnor conjecture. Compatible based loops and actual nonzero source projection are required.

Run the new exact checker with Python 3.12 and SymPy 1.14:

```
python check_source_orbit_exact.py
```

Its 779 exact assertions pass. Separately, the pinned published source-closure and full-Fuchsian scripts were actually replayed, passing 1665 and 2565 assertions. Result JSON files are included. `SOURCE_PROVENANCE.json` pins every relevant input by published path, Git blob SHA-1 and SHA-256.
