"""Exact adjacent-window volumes and two divisors of the reduced denominator.

Run in the python-flint environment of wide_window.py:
    py -3.12 adjacent_denominators.py 1 30 60 120 180
    py -3.12 adjacent_denominators.py --scan-to 450
With --full, print the integers as well as their decimal digit counts.
"""

import argparse
from collections import Counter
from itertools import pairwise
import json
from math import gcd

from wide_window import moment_rows


def planar_det(a, b):
    return a[1] * b[2] - a[2] * b[1]


def report(n, first, second, full):
    a, b = first
    d = tuple(x - y for x, y in zip(second[0], a))
    e = tuple(x - y for x, y in zip(second[1], b))
    delta = planar_det(a, d)
    h = planar_det(d, e)
    k = planar_det(b, d)
    r_h = b[0] * h
    p_det = e[0] * delta
    q_det = r_h + e[0] * k
    if not p_det:
        return {"n": n, "finite_ratio": False}
    ratio = (12 * p_det - 9 * q_det) / (2 * p_det)

    # Clearing the four denominators in e[0]*delta and r_h + e[0]*k
    # makes both numerator sources explicit. Their retained parts multiply
    # to a divisor even if a prime occurs in both sources.
    source = abs(e[0].numerator)
    common = gcd(source, 9 * abs(r_h.numerator) * k.denominator * delta.denominator)
    protected = source // common
    second_source = abs(delta.numerator)
    cross_sum = (e[0].denominator * r_h.numerator * k.denominator
                 + e[0].numerator * k.numerator * r_h.denominator)
    second_common = gcd(second_source, 9 * abs(cross_sum))
    second_protected = second_source // second_common
    product = protected * second_protected
    assert ratio.denominator % product == 0
    integers = {
        "reduced_num": ratio.numerator,
        "reduced_den": ratio.denominator,
        "increment_num": source,
        "gcd_gate": common,
        "protected_divisor": protected,
        "planar_num": second_source,
        "planar_gcd": second_common,
        "planar_divisor": second_protected,
        "joint_divisor": product,
    }
    row = {"n": n, "digits": {name: len(str(abs(v))) for name, v in integers.items()}}
    if full:
        row["integers"] = integers
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("orders", type=int, nargs="*")
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--scan-to", type=int, metavar="N",
                        help="check every order through N and summarize the first gcd")
    args = parser.parse_args()
    orders = set(args.orders)
    if not orders and args.scan_to is None:
        parser.error("Specify orders or --scan-to N.")
    if any(n < 1 for n in orders) or (args.scan_to is not None and args.scan_to < 1):
        parser.error("All orders must be positive.")
    end = max(orders | {args.scan_to or 0}) + 1
    rows = zip(moment_rows(2, end), moment_rows(3, end))
    counts = Counter()
    undefined = []
    for n, (first, second) in enumerate(pairwise(rows)):
        scanned = 1 <= n <= (args.scan_to or 0)
        if n not in orders and not scanned:
            continue
        row = report(n, first, second, args.full or scanned)
        if scanned:
            if "integers" in row:
                counts[row["integers"]["gcd_gate"]] += 1
            else:
                undefined.append(n)
        if n in orders:
            if not args.full:
                row.pop("integers", None)
            print(json.dumps(row))
    if args.scan_to is not None:
        print(json.dumps({"scan_to": args.scan_to, "undefined_orders": undefined,
                          "first_gcd_counts": dict(sorted(counts.items()))}))


if __name__ == "__main__":
    main()
