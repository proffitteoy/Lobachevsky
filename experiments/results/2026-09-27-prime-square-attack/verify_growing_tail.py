"""Exact checks for a uniform, slowly growing tail-length exclusion bound."""
from fractions import Fraction
from pathlib import Path
import json, math


def constant(d: int, eps: int) -> Fraction:
    a,b,c=12*d-3*eps,16*d-4*eps,28*d-7*eps
    term=total=Fraction(1)
    for t in range(d):
        term*=Fraction((a-16*t)*(b-16*t),16*(t+1)*(c-16*t))
        total+=term
    return total


def main() -> None:
    records=[]
    for d in range(1,129):
        for eps in [-1,1]:
            C=constant(d,eps)
            c=28*d-7*eps
            L=16**d*math.factorial(d)*math.prod(c-16*t for t in range(d))
            Z=L*C
            H=(d+1)*(560*d*d)**d
            assert C>0 and Z.denominator==1 and 0<Z<=H
            assert Z.numerator%C.numerator==0
            records.append({'d':d,'epsilon':eps,'numerator':str(C.numerator),
                            'denominator':str(C.denominator),'integer_Z_bits':Z.numerator.bit_length(),
                            'bound_H_bits':H.bit_length()})
    out={'checks':len(records),'d_range':[1,128],
         'bound':'num(C_d,eps) <= (d+1)*(560*d^2)^d',
         'limits':'All-order proof is in REPORT_ZH.md; these are finite consistency checks.',
         'records':records}
    Path(__file__).with_name('growing_tail_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2))

if __name__=='__main__': main()
