"""Check exact Dirichlet moment windows using Python 3.12 and python-flint 0.9.0.

Example: python wide_window.py 8:11 8:15 8:23 --vectors
The two rows for each order n correspond to J_(2,n), J_(3,n), in that order.
Each elementary coordinate is cleared with a single common denominator across
the window. The zero rows of the row-Hermite transform supply the saturated
integer kernel. The exact Gram-minor lower bounds are valid for every vector
with the specified projection, independently of which LLL-reduced basis is
returned. A witness is the best found among basis rows and signed row pairs.
The two target coordinates are the coefficients of 6 times the volume form.
"""
import argparse
from fractions import Fraction
from math import gcd, isqrt, lcm
import json

from flint import fmpz_mat


def moment_rows(k, end):
    """Three rational elementary coordinates of J_(k,n) for 0 <= n <= end."""
    total = [Fraction(0) for _ in range(3)]
    yield tuple(total)
    # Symmetric Laurent polynomials, storing coefficients of z^0, z^1, ...
    previous, current = [], [1]
    sine_third = (0, 1, 1, 0, -1, -1)  # sin(l*pi/3) in units of sqrt(3)/2
    for h in range(1, k * end + 1):
        padded = current + [0, 0]
        adjacent = [2 * padded[1]]
        adjacent.extend(padded[i - 1] + padded[i + 1] for i in range(1, h + 1))
        if h % k == 0:
            coeff = [padded[i] + 2 * adjacent[i] for i in range(h + 1)]
            total[2] -= Fraction(coeff[0], h * (6 if k == 3 else 3))
            for i in range(1, h + 1):
                end_sine = (0, 1, 0, -1)[i % 4] if k == 3 else 0
                end_sqrt = (0, 1, -1)[i % 3] if k == 2 else 0
                total[0] -= Fraction(2 * coeff[i] * end_sine, h * i)
                total[1] -= Fraction(coeff[i] * (end_sqrt - sine_third[i % 6]), h * i)
            yield tuple(total)
        old = previous + [0] * (h + 1 - len(previous))
        following = [padded[i] + adjacent[i] - old[i] for i in range(h + 1)]
        previous, current = current, following


def integer_rows(rows):
    scales = [lcm(*(x.denominator for x in col)) for col in zip(*rows)]
    return [[int(x * d) for x, d in zip(row, scales)] for row in rows]


def target(row):
    return sum(row[::2]), sum(row[1::2])


def shortest_image(rows):
    """Return an exact l1 minimizer of a rank-one or rank-two image lattice."""
    if len(rows) == 1:
        return rows[0]
    if len(rows) != 2:
        raise ValueError("Expected a nonzero image in two dimensions")
    u, v = (tuple(map(int, row)) for row in fmpz_mat(rows).lll().tolist())
    area = abs(u[0] * v[1] - u[1] * v[0])
    radius = sum(map(abs, u))
    # Determinants with u,v bound both coefficients whenever norm_1 <= radius.
    imax = radius * max(map(abs, v)) // area
    jmax = radius * max(map(abs, u)) // area
    best, score = u, radius
    for i in range(-imax, imax + 1):
        for j in range(-jmax, jmax + 1):
            x = (i * u[0] + j * v[0], i * u[1] + j * v[1])
            cost = sum(map(abs, x))
            if 0 < cost < score:
                best, score = x, cost
    return best


def gs_lower(basis, visible):
    """Certified l1 lower bound when a specified linear projection is nonzero."""
    zero = [row for row in basis if not visible(row)]
    active = [row for row in basis if visible(row)]
    if not active:
        raise ValueError("The specified projection vanishes on the full lattice")
    # A visible vector's last nonzero coefficient lies beyond the zero rows.
    # Consecutive Gram determinants give squared Gram-Schmidt lengths exactly.
    matrix = fmpz_mat(zero + active)
    gram = matrix * matrix.transpose()

    def principal_det(n):
        return int(fmpz_mat(n, n, [gram[i, j] for i in range(n) for j in range(n)]).det())

    leading = principal_det(len(zero)) if zero else 1
    squared = []
    for i in range(len(zero) + 1, len(basis) + 1):
        following = principal_det(i)
        squared.append(Fraction(following, leading))
        leading = following
    bound = min(squared)
    root = isqrt(bound.numerator // bound.denominator)
    return root + int(root * root < bound)


def describe(row, include_vector):
    a, b = target(row)
    p, q = 9 * a + 12 * b, -2 * b
    common = gcd(p, q)
    answer = dict(l1=sum(map(abs, row)), sums=[a, b], sum_gcd=gcd(a, b),
                  target_gcd=common, primitive_target=[p // common, q // common])
    if include_vector:
        answer["vector"] = row
    return answer


def window(start, end, moments, vectors):
    samples = [moments[k][n] for n in range(start, end + 1) for k in (2, 3)]
    coordinates = integer_rows(samples)
    rows = fmpz_mat(coordinates)
    hnf, transform = rows.hnf(transform=True)
    assert transform * rows == hnf and abs(transform.det()) == 1
    rank = rows.rank()
    null_rows = transform.tolist()[rank:]
    reduced, change = fmpz_mat(null_rows).lll(transform=True, gram="exact")
    assert abs(change.det()) == 1 and reduced == change * fmpz_mat(null_rows)
    assert (reduced * rows).is_zero()
    basis = [tuple(map(int, row)) for row in reduced.tolist()]
    candidates = [row for row in basis if target(row) != (0, 0)]
    for i, a in enumerate(basis):
        for b in basis[:i]:
            for sign in (-1, 1):
                row = tuple(x + sign * y for x, y in zip(a, b))
                if target(row) != (0, 0):
                    candidates.append(row)
    witness = min(candidates, key=lambda row: sum(map(abs, row)))
    mixed = [r for r in candidates if all(target(r))]
    image = fmpz_mat([target(row) for row in basis]).hnf()
    image_rows = [list(map(int, row)) for row in image.tolist() if any(row)]
    extended = fmpz_mat([row + [int(i % 2 == 0), i % 2] for i, row in enumerate(coordinates)])
    assert image_rows == [list(map(int, row[3:])) for row in extended.hnf().tolist()
                          if not any(row[:3]) and any(row[3:])]
    closest = shortest_image(image_rows)
    answer = dict(window=[start, end], rank=rank, image=image_rows,
                  image_min_l1=sum(map(abs, closest)),
                  gs_lower=gs_lower(basis, lambda r: target(r) != (0, 0)),
                  b_lower=gs_lower(basis, lambda r: target(r)[1] != 0),
                  witness=describe(witness, vectors))
    if mixed:
        mixed_witness = min(mixed, key=lambda row: sum(map(abs, row)))
        answer["mixed"] = describe(mixed_witness, vectors)
    return answer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("windows", nargs="+", metavar="N:M")
    parser.add_argument("--vectors", action="store_true")
    args = parser.parse_args()
    windows = [tuple(map(int, text.split(":"))) for text in args.windows]
    if any(len(pair) != 2 or pair[0] < 1 or pair[0] >= pair[1] for pair in windows):
        parser.error("Use inclusive windows N:M with 1 <= N < M")
    end = max(b for _, b in windows)
    moments = {k: list(moment_rows(k, end)) for k in (2, 3)}
    first = tuple(9 * x - 4 * y for x, y in zip(moments[3][1], moments[2][1]))
    assert first == (Fraction(-44), Fraction(55, 2), Fraction(-5, 3))
    for start, stop in windows:
        print(json.dumps(window(start, stop, moments, args.vectors)), flush=True)


if __name__ == "__main__":
    main()
