"""Verify the eight-tetrahedron face table from the repository or its source ZIP.

Only exact-coordinates.txt and exact-pairings.txt are read. All geometry uses
Gaussian rationals and the independent m2/m7 membership test in this folder.
"""

import argparse
import ast
import re
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from zipfile import ZipFile

from borromean_membership import (
    GENERATORS, IDENTITY, ONE, ZERO, determinant, dot, evaluate, inverse,
    is_member, multiply, product, projective_key,
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(z, w):
    return z[0] + w[0], z[1] + w[1]


def sub(z, w):
    return z[0] - w[0], z[1] - w[1]


def divide(z, w):
    x, y = product(z, (w[0], -w[1]))
    norm = w[0] ** 2 + w[1] ** 2
    return Fraction(x, norm), Fraction(y, norm)


def read_expression(text):
    """The tables use lists, integers, I and the four rational operations."""
    operations = {ast.Add: add, ast.Sub: sub, ast.Mult: product, ast.Div: divide}

    def read(node):
        if isinstance(node, ast.List):
            return [read(item) for item in node.elts]
        if isinstance(node, ast.Constant) and type(node.value) is int:
            return node.value, 0
        if isinstance(node, ast.Name) and node.id == "I":
            return 0, 1
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return sub(ZERO, read(node.operand))
        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            return operations[type(node.op)](read(node.left), read(node.right))
        raise ValueError(f"unsupported expression in face tables: {text}")

    return read(ast.parse(text.strip(), mode="eval").body)


def normalized_matrix(text, declared_det):
    rows = read_expression(text)
    require(len(rows) == 2 and all(len(row) == 2 for row in rows), "expected 2x2 matrix")
    raw = tuple(entry for row in rows for entry in row)
    scalar = divide(add(raw[0], raw[3]), (2, 0))
    require(scalar != ZERO and product(scalar, scalar) == determinant(raw)
            == read_expression(declared_det), "incorrect trace or determinant")
    divided = [divide(entry, scalar) for entry in raw]
    require(all(x.denominator == 1 for pair in divided for x in pair),
            "trace normalization did not give Gaussian integers")
    matrix = tuple((int(x), int(y)) for x, y in divided)
    require(determinant(matrix) == ONE, "normalized determinant must be one")
    return matrix


def image(matrix, z):
    a, b, c, d = matrix
    return divide(dot(a, b, z, ONE), dot(c, d, z, ONE))


def cross(a, b, c, d):
    return divide(product(sub(a, c), sub(b, d)), product(sub(a, d), sub(b, c)))


def verify(archive=None):
    if archive is None:
        base = Path(__file__).resolve().parents[2] / "experiments/results/borromean-eight-tetrahedra"
        coordinates = (base / "exact-coordinates.txt").read_text(encoding="utf-8")
        pairings = (base / "exact-pairings.txt").read_text(encoding="utf-8")
    else:
        with ZipFile(archive) as bundle:
            coordinates = bundle.read("capping/04-tools/exact-coordinates.txt").decode("utf-8")
            pairings = bundle.read("capping/04-tools/exact-pairings.txt").decode("utf-8")

    points = {}
    for line in coordinates.splitlines():
        label, coords = line.split(":", 1)
        i = int(label)
        require(i not in points, f"duplicate tetrahedron {i}")
        points[i] = read_expression(coords)
    rows = pairings.splitlines()[3:]
    require(set(points) == set(range(8)) and all(len(p) == 4 for p in points.values()),
            "expected 8 labelled tetrahedra")
    shapes = Counter(cross(*p) for p in points.values())
    require(shapes == {(1, 1): 4, (Fraction(1, 2), Fraction(1, 2)): 4},
            f"unexpected shapes: {shapes}")

    # Determinant-one representative of f(z) = 1/(z+2+3i).
    f = (ZERO, (0, 1), (0, 1), (-3, 2))
    words = ("", "DC", "EBC", "AC", "CD", "ECB", "CA", "AECE", "CBE", "ECAE", "BCE")
    witnesses = {projective_key(evaluate(w, GENERATORS)): w for w in words}
    pattern = re.compile(r"(\d+) (\d+) (\d+) (\[[0-3, ]+\]) (\[\[.*\]\]) det=(.+) scale=\d+")
    faces, used = {}, set()
    raw_members = 0
    for line_number, line in enumerate(rows, 4):
        match = pattern.fullmatch(line)
        require(match is not None, f"invalid face record on line {line_number}")
        i, face, j = map(int, match.group(1, 2, 3))
        perm = ast.literal_eval(match[4])
        require(sorted(perm) == list(range(4)) and (i, face) not in faces and j in points,
                f"invalid face labels on line {line_number}")
        m = normalized_matrix(match[5], match[6])
        faces[i, face] = (j, perm, m)
        raw_members += is_member(m)
        corrected = multiply(multiply(inverse(f), m), f)
        key = projective_key(corrected)
        require(key in witnesses and is_member(corrected), f"membership on line {line_number}")
        used.add(witnesses[key])
    require(set(faces) == {(i, h) for i in points for h in range(4)}, "missing face")
    require(raw_members == 20 and used == set(words), "unexpected marking or word coverage")

    # Identify source vertices and edges while checking the geometric gluings.
    parents = {}

    def root(item):
        while item in parents:
            item = parents[item]
        return item

    def identify(left, right):
        left, right = root(left), root(right)
        if left != right:
            parents[left] = right

    for (i, h), (j, perm, m) in faces.items():
        back, rev, other = faces[j, perm[h]]
        require(back == i and all(rev[perm[v]] == v for v in range(4))
                and multiply(other, m) == IDENTITY, f"face inverse at {(i, h)}")
        vertices = [v for v in range(4) if v != h]
        triangle = [points[j][perm[v]] for v in vertices]
        require([image(m, points[i][v]) for v in vertices] == triangle, f"vertices at {(i, h)}")
        side_i = cross(*triangle, image(m, points[i][h]))[1]
        side_j = cross(*triangle, points[j][perm[h]])[1]
        require(side_i * side_j < 0, f"opposite sides at {(i, h)}")
        for v in vertices:
            identify((i, v), (j, perm[v]))
        for v, w in combinations(vertices, 2):
            identify((i, v, w), (j, *sorted((perm[v], perm[w]))))

    require(len({root((i, v)) for i in points for v in range(4)}) == 3, "cusp count")
    edge_angles = {}
    for i, tetra in points.items():
        for v, w in combinations(range(4), 2):
            x, y = [j for j in range(4) if j not in (v, w)]
            real, imag = cross(tetra[v], tetra[w], tetra[x], tetra[y])
            require(imag and (real == 0 or real == abs(imag)), "unexpected dihedral angle")
            edge_angles.setdefault(root((i, v, w)), []).append(2 if real == 0 else 1)
    require(Counter((len(a), sum(a)) for a in edge_angles.values()) == {(4, 8): 4, (8, 8): 4},
            "wrong valences or angle sums in units of pi/4")
    print("OK: 32 determinant-one Gaussian normalizations; membership 20/32 before and 32/32 after undoing f")
    print("OK: 11 exact word witnesses; all reverse faces, vertex maps and opposite sides agree")
    print("OK: 8 positive tetrahedra, 3 cusps, 4 four-valent and 4 eight-valent edges, each angle sum 2*pi")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", help="read the original capping-materials.zip instead of the repository tables")
    verify(parser.parse_args().archive)
