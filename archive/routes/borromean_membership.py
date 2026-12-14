"""Exact membership in the Borromean matrix group in the m2/m7 marking.

With no arguments, check the finite character and the Schreier certificate.
With eight integers, read the real and imaginary parts of a,b,c,d in row
order. The input must already have determinant one over the Gaussian integers.
Exit codes: 0 for a member, 1 for a nonmember, 2 for invalid input.
"""

import argparse
from collections import Counter, deque
from itertools import product as cartesian_product

Gaussian = tuple[int, int]
Matrix = tuple[Gaussian, Gaussian, Gaussian, Gaussian]
ZERO, ONE = (0, 0), (1, 0)
IDENTITY = (ONE, ZERO, ZERO, ONE)

# A--E generate Gamma_0(2). The values are elements of F_2^2, added by XOR.
GENERATORS = {
    "A": ((0, -1), (0, 1), ZERO, (0, 1)),
    "B": ((0, -1), (-1, 0), ZERO, (0, 1)),
    "C": ((0, -1), (-1, 1), ZERO, (0, 1)),
    "D": ((-1, 0), (0, 1), (0, 2), ONE),
    "E": (ONE, (-1, 0), (2, 0), (-1, 0)),
}
VALUES = {"A": 1, "B": 2, "C": 1, "D": 1, "E": 3}
HOLONOMY = {
    "a": ((1, -2), (0, 1), (0, -4), (1, 2)),
    "b": ((3, 0), (-2, 0), (2, 0), (-1, 0)),
    "c": ((-2, -1), (0, 1), (-2, 0), (0, 1)),
}


def product(z: Gaussian, w: Gaussian) -> Gaussian:
    x, y = z
    u, v = w
    return x * u - y * v, x * v + y * u


def dot(a: Gaussian, b: Gaussian, c: Gaussian, d: Gaussian) -> Gaussian:
    x, y = product(a, c)
    u, v = product(b, d)
    return x + u, y + v


def multiply(left: Matrix, right: Matrix) -> Matrix:
    a, b, c, d = left
    e, f, g, h = right
    return dot(a, b, e, g), dot(a, b, f, h), dot(c, d, e, g), dot(c, d, f, h)


def determinant(matrix: Matrix) -> Gaussian:
    a, b, c, d = matrix
    x, y = product(a, d)
    u, v = product(b, c)
    return x - u, y - v


def inverse(matrix: Matrix) -> Matrix:
    """Adjugate of a determinant-one matrix."""
    a, (br, bi), (cr, ci), d = matrix
    return d, (-br, -bi), (-cr, -ci), a


def projective_key(matrix: Matrix, modulus: int = 0) -> Matrix:
    opposite = tuple((-x, -y) for x, y in matrix)
    if not modulus:
        return min(matrix, opposite)

    def reduce(entries):
        return tuple((x % modulus, y % modulus) for x, y in entries)

    return min(reduce(matrix), reduce(opposite))


def character_table() -> dict[Matrix, int]:
    """Close the mod-4 Cayley graph and check all five edges from every state."""
    start = projective_key(IDENTITY, 4)
    table = {start: 0}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        for letter, generator in GENERATORS.items():
            next_state = projective_key(multiply(state, generator), 4)
            value = table[state] ^ VALUES[letter]
            if next_state not in table:
                table[next_state] = value
                queue.append(next_state)
            elif table[next_state] != value:
                raise ArithmeticError(f"inconsistent mod-4 character at {next_state}")
    if Counter(table.values()) != {0: 64, 1: 64, 2: 64, 3: 64}:
        raise ArithmeticError("unexpected mod-4 character fibers")
    return table


def is_member(matrix: Matrix) -> bool:
    """Test every Gaussian determinant-one input in the specified marking."""
    if determinant(matrix) != ONE:
        raise ValueError("expected an integral matrix of determinant one")
    if any(coordinate % 2 for coordinate in matrix[2]):
        return False
    return kernel_parities_agree(matrix)


def kernel_parities_agree(matrix: Matrix) -> bool:
    """Evaluate the mod-4 formula after the determinant and level-two checks."""
    (ar, ai), (br, bi), (cr, ci), _ = matrix
    epsilon = ai % 2
    u = (ar * br + ai * bi) % 2        # Re(conj(a) b)
    v = (ar * (ci // 2) + ai * (cr // 2)) % 2  # Im(a c/2)
    return epsilon == u == v


def evaluate(word: str, letters: dict[str, Matrix]) -> Matrix:
    result = IDENTITY
    for letter in word:
        result = multiply(result, letters[letter])
    return result


def self_check() -> None:
    def check(condition, label):
        if not condition:
            raise AssertionError(label)

    table = character_table()
    residues = list(cartesian_product(range(4), repeat=2))
    even = [z for z in residues if z[0] % 2 == z[1] % 2 == 0]
    all_states = set()
    for m in cartesian_product(residues, residues, even, residues):
        real, imag = determinant(m)
        if (real % 4, imag % 4) == ONE:
            all_states.add(projective_key(m, 4))
    check(all_states == table.keys(), "coverage of all admissible residues")
    check(all(kernel_parities_agree(m) == (value == 0) for m, value in table.items()),
          "closed parity formula on every admissible residue")
    check(all(determinant(m) == ONE for m in (*GENERATORS.values(), *HOLONOMY.values())),
          "generator determinants")
    letters = dict(HOLONOMY)
    letters.update({s.upper(): inverse(m) for s, m in HOLONOMY.items()})
    for s, word in zip("abc", ("ECAE", "CBE", "CD")):
        outside_word = evaluate(word, GENERATORS)
        check(projective_key(HOLONOMY[s]) == projective_key(outside_word), word)
        check(is_member(HOLONOMY[s]), s)

    # Entry (i,j) expresses r_i v_j r_(i XOR chi(v_j))^-1 in a,b,c.
    representatives = (IDENTITY, GENERATORS["A"], GENERATORS["B"], GENERATORS["E"])
    witnesses = (
        ("",     "",   "baB", "CbaB", ""),
        ("",     "bA", "bAB", "bABc", "ACBc"),
        ("Cbca", "",   "Cbc", "Cb",   "Cbca"),
        ("ACBc", "aB", "CBc", "Bc",   ""),
    )
    for i, row in enumerate(witnesses):
        for s, word in zip("ABCDE", row):
            next_rep = representatives[i ^ VALUES[s]]
            schreier = multiply(multiply(representatives[i], GENERATORS[s]), inverse(next_rep))
            check(projective_key(schreier) == projective_key(evaluate(word, letters)), (i, s))

    for word in ("aBAcabABCb", "aCBcbABCbc"):
        check(evaluate(word, letters) == IDENTITY, word)
    mislabels = {
        "aBAbcABCBb": ((11, -34), (-28, 25), (6, -52), (-33, 44)),
        "aCBcbABCBbc": (ONE, ZERO, (2, 0), ONE),
    }
    for word, expected in mislabels.items():
        check(evaluate(word, letters) == expected, word)
    # Every A--E generator has Frobenius norm < 3. A word of length <= 20
    # cannot realize the last translation, though it is a power of T_2.
    for shift, expected in [((1, 0), False), ((0, 1), True), ((2, 0), True),
                            ((2 * 3**20, 0), True)]:
        check(is_member((ONE, shift, ZERO, ONE)) == expected, shift)
    check(not is_member((ZERO, (-1, 0), ONE, ZERO)), "outside Gamma_0(2)")
    print(f"OK: {len(table)} projective mod-4 states, 1280 edges, four fibers of size 64")
    print("OK: 20 Schreier generators, both relators, both mislabels and cusp translations")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("entries", type=int, nargs="*", metavar="INT")
    args = parser.parse_args()
    if not args.entries:
        self_check()
        return 0
    if len(args.entries) != 8:
        parser.error("supply eight integers in row order, re and im for each entry")
    matrix = tuple(zip(args.entries[::2], args.entries[1::2]))
    try:
        member = is_member(matrix)
    except ValueError as error:
        parser.error(str(error))
    print("MEMBER" if member else "NONMEMBER")
    return 0 if member else 1


if __name__ == "__main__":
    raise SystemExit(main())
