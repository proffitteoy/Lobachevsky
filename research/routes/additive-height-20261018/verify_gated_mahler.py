"""Numerical normalization checks for route9_gated_mahler_note.md.

These are diagnostics of formulas and constants, not a proof of Milnor B.
Requires scipy.  The theorem for all N is proved in the companion note.
"""

import cmath
import json
import math
from pathlib import Path

from scipy.integrate import quad
from scipy.optimize import brentq


N = 5
N_VECTOR = {1: 5, 2: -3, 3: 3, 4: -5}
ETA_ANGLE = 2 * math.pi / (4 * N)
ZERO_ANGLE = 2 * math.pi / N


def gate_log(t, eta_angle=ETA_ANGLE):
    return math.log(abs(math.sin((t + eta_angle) / 2))) - math.log(
        abs(math.sin((t - eta_angle) / 2))
    )


def source_log(t, automorphism=1):
    return sum(
        multiplicity
        * math.log(
            2 * abs(math.sin((t - 2 * math.pi * (a * automorphism % N) / N) / 2))
        )
        for a, multiplicity in N_VECTOR.items()
    )


def check_asymptotic():
    alpha = cmath.exp(1j * ZERO_ANGLE)
    local_coefficient = 1 + 0j
    for a, multiplicity in N_VECTOR.items():
        if a != 1:
            local_coefficient *= (
                alpha - cmath.exp(2j * math.pi * a / N)
            ) ** multiplicity
    c_abs = abs(local_coefficient)
    rho = math.exp(-gate_log(ZERO_ANGLE) / 5)
    rows = []
    for k in [20, 40, 60, 80]:
        epsilon = c_abs ** (-1 / 5) * rho**k

        def integrand_before_positive_part(s):
            return k * gate_log(ZERO_ANGLE + s) + source_log(ZERO_ANGLE + s)

        def endpoint(side):
            left, right = epsilon / 4, epsilon * 4
            while integrand_before_positive_part(side * left) > 0:
                left /= 2
            while integrand_before_positive_part(side * right) < 0:
                right *= 2
            return side * brentq(
                lambda v: integrand_before_positive_part(side * v),
                left,
                right,
                xtol=1e-15,
            )

        negative_end, positive_end = endpoint(-1), endpoint(1)
        negative_integral = quad(
            lambda v: -integrand_before_positive_part(negative_end * v)
            * (-negative_end),
            0,
            1,
            epsabs=1e-13,
            limit=200,
        )[0]
        positive_integral = quad(
            lambda v: -integrand_before_positive_part(positive_end * v)
            * positive_end,
            0,
            1,
            epsabs=1e-13,
            limit=200,
        )[0]
        actual = (negative_integral + positive_integral) / math.pi
        leading = 10 * epsilon / math.pi
        rows.append(
            {
                "k": k,
                "defect": actual,
                "leading_term": leading,
                "ratio": actual / leading,
            }
        )
    assert abs(rows[-1]["ratio"] - 1) < 5e-5
    return {"rho": rho, "local_coefficient_abs": c_abs, "rows": rows}


def check_height_plateau():
    rows = []
    for p in [11, 31, 101]:
        records = []
        largest_pairing_residual = 0.0
        for s in range(1, 4 * N):
            if math.gcd(s, 4 * N) != 1:
                continue
            eta_angle = 2 * math.pi * s / (4 * N)
            sign = 1 if math.sin(eta_angle) > 0 else -1
            paired_s = ((1 + 2 * N) * s) % (4 * N)
            paired_sign = (
                1 if math.sin(2 * math.pi * paired_s / (4 * N)) > 0 else -1
            )
            assert paired_s % N == s % N
            assert paired_sign == -sign
            for j in range(1, (p + 1) // 2):
                t = 2 * math.pi * j / p
                positive_gate = sign * gate_log(t, eta_angle)
                signed_source = sign * source_log(t, s)
                assert positive_gate > 0
                records.append((positive_gate, signed_source))
                largest_pairing_residual = max(
                    largest_pairing_residual,
                    abs(signed_source + paired_sign * source_log(t, paired_s)),
                )
        threshold = max(0, max(-h / f for f, h in records))
        k = math.ceil(threshold) + 1
        raw_defect = sum(max(-k * f - h, 0) for f, h in records)
        assert raw_defect == 0
        assert largest_pairing_residual < 1e-10
        rows.append(
            {
                "p": p,
                "sample_threshold": threshold,
                "k": k,
                "raw_height_defect": raw_defect,
                "paired_sample_count": len(records),
                "largest_period_pairing_residual": largest_pairing_residual,
            }
        )
    return rows


if __name__ == "__main__":
    result = {
        "status": "normalization diagnostics passed; no conjecture proof inferred",
        "N": N,
        "original_q_on_I_N": [1, -1],
        "odd_integer_n_vector": N_VECTOR,
        "asymptotic_check": check_asymptotic(),
        "height_plateau_check": check_height_plateau(),
    }
    destination = Path(__file__).with_name("gated_mahler_verification.json")
    destination.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
