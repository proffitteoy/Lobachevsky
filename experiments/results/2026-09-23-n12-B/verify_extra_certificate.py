#!/usr/bin/env python3
"""Reproduce the small modular certificate for v_67(D_1,374)=1."""
from pathlib import Path
import json
from verify_blocker_b import C, PARAMETERS, mul, vp_nonzero

n, p = 374, 67
modulus = p**3
x, A, B = PARAMETERS[0]
w, residue = (1, 0), (0, 0)
for k in range(1, n+1):
    h = k**3*C(k)
    e = vp_nonzero(h, p)
    assert e <= 3
    w = mul(w, x, modulus)
    z = mul((A[0]*k-B[0], A[1]*k-B[1]), w, modulus)
    coefficient = p**(3-e)*pow(h//p**e, -1, modulus) % modulus
    residue = tuple((residue[j]+coefficient*z[j]) % modulus for j in range(2))
assert residue == (143648, 202005)
assert tuple(v//p**2 for v in residue) == (32, 45)
result = {"i": 1, "n": n, "p": p, "modulus": modulus,
          "p_cubed_T_residue_coordinates": residue,
          "divided_by_p_squared_coordinates": (32, 45),
          "valuation_D": 1, "valuation_Delta": 3}
out = Path(__file__).parent/"results"/"extra_cancellation_certificate.json"
out.write_text(json.dumps(result, indent=2)+"\n", encoding="utf-8")
print("PASS", out)
