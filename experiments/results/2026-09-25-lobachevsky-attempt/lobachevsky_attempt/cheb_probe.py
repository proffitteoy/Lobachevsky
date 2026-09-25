"""Exact original N=12 approximants and quadratic denominator ideals."""
from fractions import Fraction as F
from math import comb, gcd, lcm, log
from pathlib import Path
import json
import sys
sys.set_int_max_str_digits(0)

def weights(n: int) -> list[int]:
    if not isinstance(n, int) or isinstance(n, bool) or n < 0:
        raise ValueError("The degree must be a nonnegative integer.")
    if n==0: return [1]
    out=[1]
    for j in range(1,n+1):
        numer=n*4**j*comb(n+j,2*j)
        assert numer % (2*(n+j))==0
        out.append(numer//(2*(n+j)))
    return out

def b12(n: int) -> tuple[F, F, int]:
    # u_k=sin(k*pi/6)/sin(pi/6), represented exactly as x+y*sqrt(3).
    u=[(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]
    c=weights(n); A=sum(c)
    x=y=F(0); bx=by=F(0); j=0
    for k in range(1,6*n+3):
        ux,uy=u[k%12]
        x+=F(ux,k*k); y+=F(uy,k*k)
        if k%6==2:
            bx+=c[j]*x; by+=c[j]*y; j+=1
    assert j==n+1
    return bx/A,by/A,A

def ideal_data(x: F, y: F) -> tuple[int, int, int]:
    D=lcm(x.denominator,y.denominator)
    a=int(x*D); b=int(y*D)
    assert gcd(gcd(abs(a),abs(b)),D)==1
    nm=a*a-3*b*b
    if nm==0: raise ValueError('zero element')
    g=gcd(D,abs(nm))
    norm=D*D//g
    return D,norm,g

def main():
    records=[]
    for p in [3,5,7,11,17,31,61,127,251,509]:
        x,y,A=b12(p)
        for q1,q5 in [(1,0),(1,1),(1,-1),(1,2),(2,1)]:
            ax,ay=(q1+q5)*x,(q1-q5)*y
            D,ni,g=ideal_data(ax,ay)
            records.append({'rational_coordinate':str(ax),'sqrt3_coordinate':str(ay),'p':p,'q':[q1,q5],'A':str(A),'D':str(D),'denominator_ideal_norm':str(ni),'norm_cancellation_gcd':str(g),'logD_over_p':log(D)/p,'Hfin_over_p':log(ni)/p,'threshold':log(3+2*2**0.5)})
        print(p, log(A)/p, records[-5]['logD_over_p'],records[-5]['Hfin_over_p'], flush=True)
    Path(__file__).with_name('chebyshev_exact_results.json').write_text(json.dumps(records,indent=2),encoding="utf-8")
if __name__=='__main__':main()
