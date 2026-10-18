"""Exact rational audit of the mixed-kernel analytic rate; no floating decisions."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform


def log_bounds(z, terms=24):
    assert 0 < z < 1 and terms > 0
    low = sum((2 * z ** (2*k+1) / (2*k+1) for k in range(terms)), F(0))
    tail = 2 * z ** (2*terms+1) / ((2*terms+1) * (1-z*z))
    return low, low + tail


def run():
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    l2, h2 = log_bounds(F(1, 3))
    la, ha = log_bounds(F(1, 5))  # log(3/2)
    lr, hr = log_bounds(F(3, 29))  # log(16/13)
    ln, hn = log_bounds(F(27, 47))  # log(37/10)
    assert 3 > F(17, 10)**2
    assert ln > F(13, 10)
    assert F(4, 3)*l2 > F(9, 10)
    assert F(3, 4) > F(6, 7)**2
    cc_low = (208*l2 - 169*hr - 156*ha)/24
    cc_high = (208*h2 - 169*lr - 156*la)/24
    l12, h12 = 3*l2+la, 3*h2+ha
    A_low, A_high = l2+l12/4, h2+h12/4
    B_low, B_high = 2*l2+l12/4, 2*h2+h12/4
    K_low = F(5, 4)*cc_low+l2
    assert A_low > 0 and B_low > F(94, 315)
    R1 = K_low-(B_high-F(94, 315))**2/(4*A_low)
    R2 = K_low+F(4, 25)-(B_high+F(32, 315))**2/(4*A_low)
    target = F(239, 100)
    assert R1 > target and R2 > target > F(92, 39)
    h, c, r = F(1,5), F(9,10), F(6,7)
    assert 2*h*r-h*h/c == F(94,315)
    assert h-h*h == F(4,25)
    assert 2*h*(r-1)-h*h/c == -F(32,315)
    assert F(13,20)-2*h == F(1,4)
    report = Path(__file__).with_name('REPORT_ZH.md')
    def interval(low, high):
        return {'lower_exact': str(low), 'upper_exact': str(high), 'display': float((low+high)/2)}
    return {
        'claim': 'same natural determinant analytic rate >= 239/100; not an arithmetic closure',
        'python': platform.python_version(),
        'terms': 24,
        'decision_arithmetic': 'fractions.Fraction only; displays are non-certifying',
        'cauchy_rate': interval(cc_low, cc_high),
        'quadratic_bound_1_lower': str(R1),
        'quadratic_bound_2_lower': str(R2),
        'quadratic_bound_displays': [float(R1), float(R2)],
        'certified_rate': str(target),
        'certified_gap_over_92_39': str(target-F(92,39)),
        'all_comparisons_passed': True,
        'report_sha256': sha256(report.read_bytes()).hexdigest(),
        'check_sha256': sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == '__main__':
    ap = ArgumentParser()
    ap.add_argument('--output', required=True)
    args = ap.parse_args()
    out = Path(args.output)
    if out.exists():
        raise SystemExit('Refusing to overwrite existing evidence: '+str(out))
    result = run()
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({k: result[k] for k in ('certified_rate','certified_gap_over_92_39','quadratic_bound_displays','all_comparisons_passed')}, ensure_ascii=False))
