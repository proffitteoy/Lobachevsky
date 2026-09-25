"""Exact even-modulus-split N=12 approximants; no unproved period relations used."""
from fractions import Fraction as F
from math import log
from pathlib import Path
import json
from cheb_probe import weights, ideal_data

def small_approximant(M: int, n: int) -> tuple[F, F, int]:
    if M not in (4, 6):
        raise ValueError('This exact rational implementation supports M=4 or 6.')
    h=M//2
    u = [0,1,0,-1] if M==4 else [0,1,1,0,-1,-1]
    w=weights(n); A=sum(w)
    total=F(0); numerator=F(0); j=0
    for k in range(1,h*n+2):
        total += F(u[k%M],k*k)
        if (k-1)%h==0:
            numerator += w[j]*total
            j += 1
    assert j==n+1
    J=sum((F((-1)**j*w[j],(2+h*j)**2) for j in range(n+1)),F(0))
    assert J>0 and numerator>0
    delta=J/A if M==4 else F(4,3)*J/A
    return numerator/A,delta,A

def split12(n: int) -> tuple[F, F, F, int]:
    b4,e4,A=small_approximant(4,n)
    b6,e6,A6=small_approximant(6,n)
    assert A==A6
    x,y=F(4,3)*b4,F(1,4)*b6
    # sqrt(3)<7/4, so this is a rational rigorous error bound per coordinate.
    delta=F(4,3)*e4+F(7,16)*e6
    return x,y,delta,A

def main():
    records=[]
    for p in [3,5,7,11,17,31,61,127,251,509]:
        x,y,delta,A=split12(p)
        for q1,q5 in [(1,0),(1,1),(1,-1),(1,2),(2,1)]:
            ax,ay=(q1+q5)*x,(q1-q5)*y
            D,ni,g=ideal_data(ax,ay)
            records.append({'rational_coordinate':str(ax),'sqrt3_coordinate':str(ay),'degree':p,'q':[q1,q5],'A':str(A),'D':str(D),
                'denominator_ideal_norm':str(ni),'norm_cancellation_gcd':str(g),
                'delta_numerator':str(delta.numerator),'delta_denominator':str(delta.denominator),
                'logD_over_degree':log(D)/p,'Hfin_over_degree':log(ni)/p})
        print(p, records[-5]['logD_over_degree'],records[-5]['Hfin_over_degree'],flush=True)
    Path(__file__).with_name('split_exact_results.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
if __name__=='__main__':main()
