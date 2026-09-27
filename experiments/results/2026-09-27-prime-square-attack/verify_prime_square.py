"""Exact large-prime verification; logarithms are display-only diagnostics.
Run: python verify_prime_square.py --max-m 1024
"""
from __future__ import annotations
import argparse, json, math, platform, time
from pathlib import Path
from sympy import primerange, Matrix
from sympy.matrices.normalforms import hermite_normal_form


def weights(m: int) -> list[int]:
    a=[math.comb(4*m,3*m)]
    for j in range(3*m):
        b,r=divmod(a[-1]*(3*m-j)*(4*m+j+1),(j+1)*(m+j+1))
        assert r==0
        a.append(b)
    return a


def tails(a: list[int]) -> list[int]:
    w=[0]*(len(a)+1)
    for j in range(len(a)-1,-1,-1): w[j]=w[j+1]+a[j]
    return w


def valuation(n: int,p: int) -> int:
    if n==0: raise ValueError('zero has no finite valuation')
    v=0
    while n%p==0: n//=p; v+=1
    return v


def coords(m: int,w: list[int]) -> tuple[int,int,int,int]:
    T=16*m+2; ell=1
    for k in range(2,T+1): ell=math.lcm(ell,k)
    P=Q=0
    for k in range(1,T+1):
        j=max(0,(k+1)//4-m); z=w[j]*(ell//k)**2
        if k%2: P+=z*(1 if k%8 in (1,3) else -1)
        elif k%4==2: Q+=z*(1 if (k//2)%4==1 else -1)
    return P,Q,w[0]*ell**2,ell


def main() -> None:
    pa=argparse.ArgumentParser()
    pa.add_argument('--max-m',type=int,default=1024)
    pa.add_argument('--output',type=Path,default=Path(__file__).with_name('prime_square_results.json'))
    ar=pa.parse_args()
    if ar.max_m<1: pa.error('--max-m must be positive')
    start=time.time(); primes=list(primerange(2,16*ar.max_m+3))
    exceptional=[]; diagnostics=[]; pairs=simple=double=0
    checks={'binomial_coefficients':0,'whole_coordinate_congruences':0,'ideal_norm_checks':0,'exact_positive_budget_certificates':0}
    selected={1,2,3,4,5,8,16,32,64,128,256,512,1024}
    direct={1,2,3,4,5,8,16,32,64,128}
    qlist=[(1,0),(2,1),(1,2),(2,-1),(1,-2)]
    for m in range(1,ar.max_m+1):
        a=weights(m)
        if m<=32 or m in selected:
            assert a==[math.comb(3*m,j)*math.comb(4*m+j,3*m) for j in range(3*m+1)]
            checks['binomial_coefficients']+=len(a)
        w=tails(a); theta=E1=E2=0.; this=[]; denominator_lower=1
        for p in primes:
            if p<=8*m+1: continue
            if p>16*m+2: break
            j=(p+1)//4-m; t=valuation(w[j],p)
            pairs+=1; theta+=math.log(p)
            denominator_lower*=p**(2*(2-min(t,2)))
            if t:
                simple+=1; E1+=math.log(p)
                exceptional.append({'m':m,'p':p,'J':j,'d':3*m-j,'valuation':t,
                                    'A_mod_p':w[0]%p,'tail_mod_p2':w[j]%(p*p)})
            if t>=2: double+=1; E2+=math.log(p)
            this.append((p,j,t))
        vp=math.prod(4*j-3 for j in range(1,3*m+1))
        vq=math.prod(4*m+3+4*j for j in range(3*m+1))
        cert_num=8*denominator_lower*vp
        cert_den=w[0]*vq
        assert cert_num>cert_den
        checks['exact_positive_budget_certificates']+=1
        if m in selected:
            diagnostics.append({'m':m,'pairs':len(this),'theta_over_m':theta/m,
                 'E1_over_m':E1/m,'E2_over_m':E2/m,
                 'H_lower_over_m':(4*theta-2*E1-2*E2)/m,
                 'exponent_diagnostic':(4*theta-2*E1-2*E2)/m-math.log(4096),
                 'log_exact_budget_lower_over_m':(math.log(cert_num)-math.log(cert_den))/m})
        if m in direct:
            P,Q,D,ell=coords(m,w)
            for p,j,t in this:
                assert P%(p*p)==((1 if p%8 in (1,3) else -1)*(ell//p)**2*w[j])%(p*p)
                assert Q%(p*p)==0
                checks['whole_coordinate_congruences']+=2
            for q1,q3 in qlist:
                s,e=q1+q3,q1-q3; aa,bb=s*P,e*Q
                g=math.gcd(D*D,D*aa,D*bb,aa*aa-2*bb*bb); Nd=D*D//g
                H=hermite_normal_form(Matrix([[D,0,aa,2*bb],[0,D,bb,aa]]))
                assert abs(int(H.det()))==g
                checks['ideal_norm_checks']+=1
                prod=1
                for p,j,t in this:
                    if s%p==0: continue
                    prod*=p**(2*(2-min(t,2)))
                    assert valuation(Nd,p)>=2*(2-min(t,2))
                    if t<2: assert valuation(Nd,p)==2*(2+valuation(w[0],p)-t)
                    checks['ideal_norm_checks']+=1
                assert Nd%prod==0
    re={'scope':{'M':8,'max_m':ar.max_m,'prime_interval':'8m+1 < p <= 16m+2'},
        'pairs':pairs,'p_divides_tail':simple,'p_squared_divides_tail':double,'checks':checks,
        'diagnostics':diagnostics,'exceptional_pairs':exceptional,
        'constants':{'log4096':math.log(4096),'square_mass_threshold_per_m':8-6*math.log(2),
                     'square_mass_fraction_threshold':1-.75*math.log(2)},
        'python':platform.python_version(),'seconds':time.time()-start,
        'limits':'Finite exact verification; no infinite-subsequence sparsity claim. Exact budget certificate applies when no prime in the interval divides s=q1+q3 (e.g. q=(2,1), or 0<abs(s)<=8m+1).' }
    ar.output.write_text(json.dumps(re,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in re.items() if k!='exceptional_pairs'},indent=2),flush=True)

if __name__=='__main__': main()
