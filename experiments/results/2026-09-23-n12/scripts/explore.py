"""Exact arithmetic in Q(sqrt(3)) and raw-denominator verification.

Pairs represent a+b*sqrt(3); all number-theoretic tests use Fraction/int.
Set N12_OUTPUT_DIR to preserve the bundled reference results.
"""
from fractions import Fraction as Q
from math import comb,gcd,lcm,log
import json,csv,time
from pathlib import Path
import os
O=Path(os.environ.get('N12_OUTPUT_DIR', Path(__file__).resolve().parents[1] / 'results'))
O.mkdir(parents=True, exist_ok=True)

def add(a,b):return (a[0]+b[0],a[1]+b[1])
def mul(a,b):return (a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def div(a,b):
    nm=b[0]*b[0]-3*b[1]*b[1]
    if not nm:raise ZeroDivisionError()
    c=mul(a,(b[0],-b[1]));return (c[0]/nm,c[1]/nm)
def scale(a,q):return(a[0]*q,a[1]*q)
def denom(a):return lcm(Q(a[0]).denominator,Q(a[1]).denominator)
def bden(k):return k**3*comb(2*k,k)**2*comb(3*k,k)
def vp(k,p):
    v=0
    while k and k%p==0:v+=1;k//=p
    return v

def primes(m):
    good=bytearray(b'\x01')*(m+1);good[0:2]=b'\x00\x00'
    for i in range(2,int(m**.5)+1):
        if good[i]:good[i*i:m+1:i]=b'\x00'*((m-i*i)//i+1)
    return [i for i in range(2,m+1) if good[i]]

def valuations_formula(k,p):
    ret=3*vp(k,p);pw=p
    while pw<=3*k:
        ret+=2*k//pw+3*k//pw-5*(k//pw);pw*=p
    return ret

CASES=[((288,-168),(7,3),(2,1)),((14310,-8262),(81,51),(27,16))]

def raw(nmax=300):
    rows=[]; full=[]
    for i,(x,A,B) in enumerate(CASES,1):
        pw=(1,0);s=(Q(0),Q(0));u=(Q(0),Q(0));dt=du=1
        ps=primes(3*nmax)
        for n in range(1,nmax+1):
            pw=mul(pw,x);term=scale(pw,Q(1,bden(n)))
            w=add(scale(A,n),scale(B,-1));tw=mul(w,term)
            s=add(s,tw);u=add(u,term)
            dt=lcm(dt,denom(tw));du=lcm(du,denom(term))
            d=denom(s);d0=denom(u)
            rows.append(dict(case=i,n=n,log_D_sum_over_n=log(d)/n,log_D_terms_over_n=log(dt)/n,log_D_F_over_n=log(d0)/n,log_D_F_terms_over_n=log(du)/n,D_sum=str(d),D_terms=str(dt)))
            if n in [10,25,50,100,150,200,300]:
                print(i,n,*[round(log(k)/n,9) for k in (d,dt,d0,du)])
                full.append(dict(case=i,n=n,D_sum_vp={str(p):vp(d,p) for p in ps if d%p==0},D_terms_vp={str(p):vp(dt,p) for p in ps if dt%p==0}))
        for k in range(1,nmax+1):
            for p in ps:
                assert valuations_formula(k,p)==vp(bden(k),p),(k,p)
    with (O/'raw_denominators.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    (O/'raw_valuations.json').write_text(json.dumps(full,indent=2))
    return rows
if __name__=='__main__':raw()
