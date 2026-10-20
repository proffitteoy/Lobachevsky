"""Universal polynomial audit of the contiguous WZ certificate.

No integer values of m, M, or j are substituted.  The computation takes place
in Q[m, M, j] and proves the displayed cleared-denominator identity by exact
coefficient cancellation.  It is not a finite parameter scan.
"""

from fractions import Fraction
import json


class Poly:
    """A minimal exact polynomial ring Q[m, M, j]."""

    def __init__(self, value=0):
        if isinstance(value, Poly):
            self.terms = value.terms.copy()
        elif isinstance(value, dict):
            self.terms = {
                key: Fraction(coefficient)
                for key, coefficient in value.items()
                if coefficient
            }
        else:
            self.terms = {(0, 0, 0): Fraction(value)} if value else {}

    @classmethod
    def variable(cls, index):
        exponent = [0, 0, 0]
        exponent[index] = 1
        return cls({tuple(exponent): Fraction(1)})

    def __add__(self, other):
        result = self.terms.copy()
        for exponent, coefficient in Poly(other).terms.items():
            result[exponent] = result.get(exponent, Fraction(0)) + coefficient
        return Poly(result)

    __radd__ = __add__

    def __neg__(self):
        return Poly({key: -value for key, value in self.terms.items()})

    def __sub__(self, other):
        return self + (-Poly(other))

    def __rsub__(self, other):
        return Poly(other) - self

    def __mul__(self, other):
        result = {}
        for left, a in self.terms.items():
            for right, b in Poly(other).terms.items():
                exponent = tuple(x + y for x, y in zip(left, right))
                result[exponent] = result.get(exponent, Fraction(0)) + a * b
        return Poly(result)

    __rmul__ = __mul__


def audit():
    m, M, j = (Poly.variable(index) for index in range(3))
    half = Fraction(1, 2)
    k, u, A = m + 2 * j, m + j, m + M + half
    first = (M - j) * (k + M + half) * (k + M + 3 * half) * u
    second = j * (k - M - half) * (k - M + half) * (u + M + 1)
    third = A * (
        k * (k - M + half) * (u + M + 1)
        - (k + 1) * (k + M + half) * u
    )
    residual = first + second + third
    assert not residual.terms, residual.terms

    # The factor simplification used for the even-index coefficient in (11).
    even_residual = A * k + j * (k - M - half) - u * (k + M + half)
    assert not even_residual.terms, even_residual.terms
    return {
        "ring": "Q[m,M,j]",
        "parameter_substitutions": 0,
        "cleared_denominator_wz_identity": True,
        "even_coefficient_factor_identity": True,
        "residual_coefficients": 0,
    }


if __name__ == "__main__":
    print(json.dumps(audit(), ensure_ascii=False, indent=2))
