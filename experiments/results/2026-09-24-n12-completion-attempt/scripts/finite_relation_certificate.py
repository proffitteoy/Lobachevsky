"""Exact bounded-denominator exclusion. This is NOT an irrationality proof."""
from pathlib import Path
from fractions import Fraction as F
import sys,math,json
ROOT=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT/'input_scripts'))
from independent_coefficients import target_intervals

def farey_exclusion(lo:F,hi:F,Q:int):
    if not 0<lo<hi or Q<1:raise ValueError('Requires 0<lo<hi and Q>=1')
    n=lo.numerator//lo.denominator
    if hi>=n+1:raise ValueError('Interval contains integer boundary')
    a,b,c,d=n,1,n+1,1
    steps=0
    while b+d<=Q:
        med=F(a+c,b+d)
        if med<lo:
            x=(lo*b-a)/(c-lo*d);k=-(-x.numerator//x.denominator)-1
            assert k>=1
            a,b=a+k*c,b+k*d
        elif med>hi:
            x=(c-hi*d)/(hi*b-a);k=-(-x.numerator//x.denominator)-1
            assert k>=1
            c,d=c+k*a,d+k*b
        else:
            return {'excluded':False,'inside_fraction':[a+c,b+d]}
        steps+=1
        assert F(a,b)<lo<hi<F(c,d) and c*b-a*d==1
    return {'excluded':True,'lower_farey':[a,b],'upper_farey':[c,d],
            'determinant':c*b-a*d,'min_denominator_inside_open_farey_interval':b+d,
            'Q':Q,'steps':steps}

def main():
    Ss=target_intervals(N=80,digits=512)
    ratios=[x/y for x in Ss[0] for y in Ss[1]]
    lo,hi=min(ratios),max(ratios)
    result=farey_exclusion(lo,hi,10**60)
    assert result['excluded']
    result.update({'alpha_interval':[str(lo),str(hi)],'S_intervals':[[str(x) for x in pair] for pair in Ss],
    'truncations':[80,81],'sqrt3_decimal_enclosure_digits':512,'N12_proved':False,
    'meaning':'No rational p/q with 1<=q<=10^60 equals S1/S2. Finite-height result only.'})
    (ROOT/'results'/'finite_relation_certificate.json').write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k not in ('alpha_interval','S_intervals')},indent=2))
if __name__=='__main__':main()
