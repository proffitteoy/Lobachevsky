#!/usr/bin/env python3
"""独立验证完整饱和商：全部整数残差、真实分母及大素数部分。

默认读取随包提供的矩阵和解，重算到 *.recomputed.json，并与冻结结果比较。
模素数重构仅产生候选；此程序在 Z[sqrt(3)] 中精确验收每个原方程。
运行 python verify_saturated.py --write-frozen 可显式刷新冻结结果。
"""
from __future__ import annotations
import argparse
import json
import sys
from fractions import Fraction as F
from math import gcd, log
from pathlib import Path
from typing import Any

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'input/Lobachevsky_five_routes_20261005'))
from checks import Quad, ZERO


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def load(name: str) -> tuple:
    tokens = (ROOT / (name + '.matrix')).read_text().split()
    n, k = map(int, tokens[:2])
    L = int(tokens[2])
    require(n > 0 and k > 0 and L > 0, '无效矩阵维数或整数化参数')
    require(len(tokens) == 3 + 2 * (n*n + n*k + k*k), '矩阵条目数错误')
    it = iter(map(int, tokens[3:]))
    def take(rows: int, cols: int) -> list:
        return [[(next(it), next(it)) for _ in range(cols)] for _ in range(rows)]
    A, C, FF = take(n, n), take(n, k), take(k, k)
    st = (ROOT / (name + '.solution')).read_text().split()
    nn, kk, np, bits = map(int, st[:4])
    E = int(st[4])
    require((nn, kk) == (n, k) and E > 0, '解文件维数或分母错误')
    require(len(st) == 5 + 2*n*k, '解条目数错误')
    it = iter(map(int, st[5:]))
    Z = [[(next(it), next(it)) for _ in range(k)] for _ in range(n)]
    return n, k, L, A, C, FF, E, Z, np, bits


def block(name: str) -> tuple[Quad, dict]:
    n, k, L, A, C, FF, E, Z, np, bits = load(name)
    for i in range(n):
        for j in range(k):
            a = sum(A[i][l][0]*Z[l][j][0] + 3*A[i][l][1]*Z[l][j][1] for l in range(n))
            b = sum(A[i][l][0]*Z[l][j][1] + A[i][l][1]*Z[l][j][0] for l in range(n))
            require((a, b) == (C[i][j][0]*E, C[i][j][1]*E), f'残差不为零: {name}, {i}, {j}')
    SC = []
    for i in range(k):
        row = []
        for j in range(k):
            a = FF[i][j][0]*E - sum(C[l][i][0]*Z[l][j][0] + 3*C[l][i][1]*Z[l][j][1] for l in range(n))
            b = FF[i][j][1]*E - sum(C[l][i][0]*Z[l][j][1] + C[l][i][1]*Z[l][j][0] for l in range(n))
            row.append(Quad(F(a, L*E), F(b, L*E)))
        SC.append(row)
    require(all(SC[i][j] == SC[j][i] for i in range(k) for j in range(k)), 'Schur 矩阵非对称')
    require(k in (1, 2), '此验证器只处理实际的 1、2 维边界')
    val = SC[0][0] if k == 1 else SC[0][0]*SC[1][1] - SC[0][1]*SC[1][0]
    info = {'n_internal': n, 'boundary': k, 'primes_for_candidate_generation': np,
            'CRT_modulus_bits': bits, 'common_solution_denominator_bits': E.bit_length(),
            'exact_integer_residuals_checked': 2*n*k, 'exact_residual_passed': True,
            'schur': [[v.data() for v in row] for row in SC]}
    return val, info


def describe(z: Quad) -> dict:
    A, B, D = z.numerator()
    dn = z.den_norm()
    require(z != ZERO, '最终辅助数为零')
    require(gcd(gcd(abs(A), abs(B)), D) == 1, '表示非本原')
    require(dn == D*D // gcd(D, abs(A*A-3*B*B)), '两种分母理想公式不一致')
    integer_norm = F(dn)*abs(z.norm())
    require(integer_norm.denominator == 1 and integer_norm >= 1, '非零整数范数验收失败')
    rest = dn
    small = {}
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43)
    for p in primes:
        v = 0
        while rest % p == 0:
            rest //= p
            v += 1
        if v:
            small[str(p)] = v
    return {'primitive_A': str(A), 'primitive_B': str(B), 'primitive_d': str(D),
            'scalar_d_decimal_digits': len(str(D)), 'denominator_ideal_norm': str(dn),
            'denominator_norm_decimal_digits': len(str(dn)), 'log_denominator_norm': log(dn),
            'nonzero': True, 'log_exact_norm_integer': log(integer_norm.numerator),
            'norm_times_denominator_is_positive_integer': True,
            'small_prime_exponents_denominator_norm': small,
            'outside_45_denominator_norm': str(rest), 'log_outside_45': log(rest)}


def exact_payload(obj: Any) -> Any:
    """展示小数不参与冻结证据的精确相等比较。"""
    if isinstance(obj, dict):
        return {k: exact_payload(v) for k, v in obj.items() if not k.startswith('log_')}
    if isinstance(obj, list):
        return [exact_payload(v) for v in obj]
    return obj


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-frozen', action='store_true', help='显式覆盖冻结结果 JSON')
    args = parser.parse_args()
    bp, ip = block('plus')
    print('plus: 全部整数残差为零', flush=True)
    bm, im = block('minus')
    print('minus: 全部整数残差为零', flush=True)
    full = bp*bm/4
    desc = {name: describe(z) for name, z in [('symmetric_factor', bp), ('antisymmetric_factor', bm),
                                           ('full_original_saturated', full)]}
    Bn = F(29575)**3*F(2, 5)**66
    Cn = 433**3
    cert = F(full.den_norm())*Bn*Cn
    require(cert > 1, '固定阶证书的预期比较不一致')
    row = desc['full_original_saturated']
    row.update(certificate_B1=str(Bn), certificate_C1=str(Cn), certificate=str(cert),
               log_certificate=log(cert.numerator)-log(cert.denominator),
               certificate_is_strictly_above_one=True)
    high_plus = int(desc['symmetric_factor']['outside_45_denominator_norm'])
    high_minus = int(desc['antisymmetric_factor']['outside_45_denominator_norm'])
    high_full = int(desc['full_original_saturated']['outside_45_denominator_norm'])
    require(gcd(high_plus, high_minus) == 1, '两个大素数部分不互素')
    require(high_plus*high_minus == high_full, '大素数部分的乘积恒等式不成立')
    out = {'fixed_n': 1, 'd': 19, 'q': [1, -2], 'same_saturated_quotient': True,
           'factorization': 'b = b_plus * b_minus / 4', 'blocks': {'plus': ip, 'minus': im},
           'results': desc, 'all_assertions_passed': True, 'finite_computation_not_asymptotic': True,
           'large_support_gcd_plus_minus': 1, 'outside_45_product_exact': True}
    frozen = ROOT / 'saturated_exact_results.json'
    output = frozen if args.write_frozen else ROOT / 'saturated_exact_results.recomputed.json'
    output.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n')
    if not args.write_frozen and frozen.exists():
        recorded = json.loads(frozen.read_text())
        require(exact_payload(recorded) == exact_payload(out), '重算结果与冻结整数／有理数证据不一致')
        print('冻结证据：全部精确字段一致', flush=True)
    for name, info in desc.items():
        print(name, {k: v for k, v in info.items() if k in ['scalar_d_decimal_digits',
              'denominator_norm_decimal_digits', 'log_denominator_norm', 'log_certificate', 'log_outside_45']})
    print(f'证书严格大于 1；已写入 {output.name}', flush=True)


if __name__ == '__main__':
    main()
