"""Exact witness preventing the full termwise absolute Cauchy bound from closing."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform


def run():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    log2_lower=sum((2*F(1,3)**(2*k+1)/(2*k+1) for k in range(24)),F(0))
    assert log2_lower>F(6931,10000)
    sqrt_lower=F(433,250)
    assert sqrt_lower**2<3
    H6=sum((F(1,k) for k in range(1,7)),F(0))
    assert -H6-F(1,12)==-F(38,15)
    moment={k:F(6,6+k)**2 for k in range(1,5)}
    assert (moment[1]-moment[3])/2==F(64,441)
    assert (moment[2]+moment[4])/4==F(369,1600)
    lower=-F(83,15)+F(6931,5000)+F(64,441)*sqrt_lower+F(369,1600)
    assert lower==-F(64653287,17640000)>-F(11,3)>-F(48,13)
    assert lower+F(11,3)==F(26713,17640000)
    assert F(48,13)-F(11,3)==F(1,39)
    here=Path(__file__).parent
    return {
      'claim':'full termwise pointwise absolute Cauchy bound cannot close the natural determinant certificate',
      'witness':'single positive-real color; both probability densities 6*x**5',
      'scope_exclusion':'no conclusion about phase cancellations in the actual determinant',
      'python':platform.python_version(),
      'decision_arithmetic':'fractions.Fraction only',
      'all_checks_passed':True,
      'energy_lower_exact':str(lower),
      'gap_above_negative_11_3':str(lower+F(11,3)),
      'certificate_log_liminf_lower':str(F(1,39)),
      'proof_sha256':sha256((here/'METHOD_LIMIT_ZH.md').read_bytes()).hexdigest(),
      'check_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__=='__main__':
    ap=ArgumentParser()
    ap.add_argument('--output',required=True)
    out=Path(ap.parse_args().output)
    if out.exists():
        raise SystemExit('Refusing to overwrite existing evidence: '+str(out))
    result=run()
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
