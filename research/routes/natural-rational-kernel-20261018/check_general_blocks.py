"""Rational constants and period identities for the all-size local-block proof."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import platform


def run():
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    ua=[0,1,0,2,0,1,0,-1,0,-2,0,-1]
    ub=[0,0,1,0,1,0,0,0,-1,0,-1,0]
    for seq, bound in ((ua,4),(ub,2)):
        assert all(seq[k+6] == -seq[k] for k in range(6))
        assert all(seq[k] >= 0 for k in range(6))
        prefix=[sum(seq[:k]) for k in range(13)]
        assert min(prefix)==0 and max(prefix)==bound and sum(seq)==0
        assert sum(seq[k]*(F(1,k)-F(1,k+6)) for k in range(1,6)) > 0
    assert F(32,27)-F(5,9)>0
    assert F(9,32)-F(5,18)==F(1,288)
    S=F(1,196)+F(1,168)
    assert S==F(13,1176)
    assert 4*S < F(1,16)
    assert F(32,27)-4*S > 1
    assert F(4,3)+4*S+F(1,4) < F(5,3)
    assert 1-F(1,4)==F(3,4)
    assert F(9,32)-2*S > F(1,4)
    assert S < F(1,81)
    assert (F(4,81)/F(3,4))==F(16,243) < F(3,20)
    assert F(1,4)/F(5,3)==F(3,20)
    denominator_rate=F(48,13)
    gap=denominator_rate-F(239,100)
    assert gap==F(1693,1300)>0
    here=Path(__file__).parent
    return {
      'claim':'all fixed block sizes nonzero except v=0,m=1; v=1,m=1 requires a != 0',
      'proof_scope':'rational directions; possible relation directions have a != 0',
      'arithmetic':'fractions.Fraction, assertions enabled',
      'python':platform.python_version(),
      'all_checks_passed':True,
      'S14_bound':str(S),
      'positive_generalized_eigenvalue_upper':str(F(16,243)),
      'negative_generalized_eigenvalue_absolute_lower':str(F(3,20)),
      'liminf_denominator_rate':str(denominator_rate),
      'gap_over_fixed_analytic_certificate':str(gap),
      'proof_sha256':sha256((here/'GENERAL_BLOCKS_ZH.md').read_bytes()).hexdigest(),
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
