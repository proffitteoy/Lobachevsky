"""Certify the asymptotic determinant for the reduced cone-volume approximants.

Run with Python 3.12 and python-flint 0.9.0. Coefficients are real balls.
The two rows of output correspond to even and odd n. See
research/routes/turks-head-reduced-denominators.md for the determinant argument.
"""
from math import factorial

from flint import acb, arb, arb_mat, arb_series, ctx


X_DEGREE = 5
VALUE_DEGREE = 3
SIZE = (X_DEGREE + 1) * (VALUE_DEGREE + 1)
ORDER = SIZE - 1


def series(coefficients):
    return arb_series(coefficients, prec=ctx.cap)


def laplace_coefficients(z):
    """Normalized coefficients of the growing constant Laurent mode."""
    exp_z = z.exp()
    exp_neg = (-z).exp()
    cosh_b = (3 * (exp_z + exp_neg) - arb(5).sqrt() * (exp_z - exp_neg)) / 4
    cos_phi = cosh_b - arb(1) / 2
    sin_sq = 1 - cos_phi * cos_phi
    # (1-cos(phi)^2)/z; the removed constant is exactly zero.
    root = series([sin_sq[j + 1] for j in range(ORDER + 2)]).sqrt()
    f = (4 * cosh_b - 1) / root
    weight = arb(1)
    coefficients = []
    for j in range(ORDER + 1):
        coefficients.append(weight * f[j] / f[0])
        weight *= arb(2 * j + 1) / 2
    return series(coefficients)


def endpoint_derivative(z, cosine, sine):
    """Taylor expansion of H'(b+z) from cosine and sine at b."""
    c = cosine * z.cos() - sine * z.sin()
    return (4 * c - 1) / ((1 + 2 * c) * (3 - 2 * c)).sqrt()


def effective_moments(k, z, laplace):
    """Return the two parity expansions after eliminating the growing mode."""
    nxt = z / (1 + z)
    prev = z / (1 - z)
    rho = (3 + arb(5).sqrt()) / 2
    ratio = ((1 + z).sqrt() ** 3 * laplace(z / k)
             / (rho ** k * laplace(nxt / k)))
    u = series([])
    for j in range(ORDER + 1):
        rhs = ratio * (1 + u(prev))
        u = series([u[i] for i in range(j)] + [rhs[j] / (1 - ratio[0])])

    sqrt3 = arb(3).sqrt()
    right = endpoint_derivative(z, 0, 1) if k == 2 else endpoint_derivative(
        z, arb(1) / 2, sqrt3 / 2)
    left = endpoint_derivative(z, 1, 0)
    dc = [arb(0) for _ in range(ORDER + 2)]
    da = dc.copy()
    for j in range(2, ORDER + 2, 2):
        factor = arb(2 * (-1) ** (j // 2 - 1) * factorial(j - 2)) / k ** j
        dc[j] = -factor * left[j - 2]
        da[j] = factor * right[j - 2]
    dc_next = series(dc)(nxt)
    da_next = series(da)(nxt)
    base = series([])
    for j in range(1, ORDER + 1):
        known = (base(nxt) - base)[j + 1]
        base = series([base[i] for i in range(j)] + [(known - dc_next[j + 1]) / j])
    alt = series([])
    for j in range(ORDER + 1):
        known = alt(nxt)[j]
        alt = series([alt[i] for i in range(j)] + [(da_next[j] - known) / 2])
    return {parity: base + parity * alt - u * (dc_next - parity * da_next)
            for parity in (1, -1)}


def main():
    ctx.prec = 4096
    ctx.cap = ORDER + 4
    z = series([0, 1])
    laplace = laplace_coefficients(z)
    moments2 = effective_moments(2, z, laplace)
    moments3 = effective_moments(3, z, laplace)
    sqrt3 = arb(3).sqrt()
    v3 = acb(arb(1) / 2, sqrt3 / 2).polylog(2).imag
    v8 = 4 * arb.const_catalan()
    c2, c3 = 3 * v3 / 2, 2 * v3 - v8 / 3
    expected = -sqrt3 * (4 - v8 / v3) / (3 * v3)
    for parity in (1, -1):
        x = 6 - arb(9) / 2 * (c3 - moments3[parity]) / (c2 - moments2[parity])
        assert (x[1] - expected).contains(0)
        # Translation by the exact constant x(0) acts unipotently on columns.
        centered = series([0] + [x[j] for j in range(1, ORDER + 1)])
        powers = [centered ** j for j in range(VALUE_DEGREE + 1)]
        columns = [(i, j) for i in range(X_DEGREE + 1) for j in range(VALUE_DEGREE + 1)]
        matrix = arb_mat([[powers[j][h-i] if h >= i else 0 for i, j in columns]
                          for h in range(SIZE)])
        determinant = matrix.det()
        assert not determinant.contains(0), "Increase precision or check the formal system"
        print(f"parity {parity:+}, size {SIZE}, determinant {determinant.str(16)}")


if __name__ == "__main__":
    main()
