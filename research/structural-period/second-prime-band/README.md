# Actual second-prime-band denominator differences

For fixed even M>=10 and fixed integer direction q, the independently reviewed proof establishes an O_(M,q)(X^(9/5)) log-weighted average of the actual all-branch absolute truncated denominator differences in T_m/3<p<=T_m/2. Exactly one nonzero circular weight improves the exponent to 7/4; two zero weights give zero difference. Coefficient-norm exceptional-prime costs are explicit.

The central new ingredient is a confluent short-gap determinant: the two source eigenvalues coincide at infinity, but distinct first-order exponents give a certified nonzero x^-1 coefficient. Its integer-cleared degree is O(H), and that coefficient has logarithmic height O(H). This leads to O(p/H+H^4) primewise zero bounds and the averaged exponent 9/5.

The numerator G_1/G_0, lower prime bands, all absolute analytic and conjugate costs, the original Milnor goal, and possible exceptional winning subsequences remain unresolved.

Files:
- ACTUAL_SECOND_BAND_THEOREM.md: complete conservative q-fixed theorem and proof
- confluent/confluent_short_gap_lemma.md: independent derivation of the confluent coefficient, including an explicit positive Schur formula
- check_second_band.py and second-band-checks.json: exact symbolic and finite arithmetic implementation checks
- confluent/verify_confluent_coefficient.py and verification_output.txt: independent exact coefficient check
- telescoper_e0.json and telescoper_e1.json: unchanged previously reviewed polynomial certificates
- independent_audit/: independent mathematical audit and separate checker
- PROVENANCE.json and SHA256SUMS: source record and file integrity

Run from any working directory:

    python check_second_band.py
    python confluent/verify_confluent_coefficient.py

The finite replays are not the asymptotic proof. No remote repository was changed in preparing this package.
