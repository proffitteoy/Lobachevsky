"""Optional exact cyclic-vector scalar ODE derivation (requires SymPy)."""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
from sympy.polys.fields import field
from sympy import QQ
import json,time
K,t=field('t',QQ)
Z=K.zero

def solve(A,b):
    A=[r[:]+[v] for r,v in zip(A,b)]
    for j in range(len(b)):
        k=next(i for i in range(j,len(b)) if A[i][j])
        A[j],A[k]=A[k],A[j]
        p=A[j][j];A[j]=[a/p for a in A[j]]
        for i in range(len(b)):
            if i!=j:
                p=A[i][j]
                A[i]=[a-p*c for a,c in zip(A[i],A[j])]
    return [r[-1] for r in A]

def derive(which):
    st=time.time()
    if which==1:X=12*(t**3-t);AA,BB,CC,DD=7,2,3,1
    else:X=27*t**3*(t**2+2*t-1);AA,BB,CC,DD=81,27,51,16
    delta=(1/t-t)/2;mu=1-4*t+t*t
    A=(AA+CC*delta);B=(BB+DD*delta)
    xi=t*X.diff(t)/X
    Mat=[[Z,xi,Z,Z],[Z,Z,xi,Z],[xi*12/(108-X),xi*(-78)/(108-X),xi*162/(108-X),xi*X/(108-X)],[Z,Z,Z,Z]]
    rows=[[-B/mu,A/mu,Z,Z]]
    for k in range(4):
        r=rows[-1]
        rows.append([t*r[j].diff(t)+sum((r[i]*Mat[i][j] for i in range(4)),Z) for j in range(4)])
        print(which,'row',k+1,'seconds',time.time()-st,flush=True)
    cs=solve([[rows[i][j] for i in range(4)] for j in range(4)],[-x for x in rows[4]])+[K.one]
    for j in range(4):assert sum((cs[i]*rows[i][j] for i in range(5)),Z)==0
    den=cs[0].denom
    for c in cs[1:]:den=den.lcm(c.denom)
    ps=[c.numer*den.exquo(c.denom) for c in cs]
    g=ps[0]
    for p in ps[1:]:g=g.gcd(p)
    ps=[p.exquo(g) for p in ps]
    # Rational polynomial coefficients normalized to primitive integer content.
    from math import lcm,gcd
    dd=lcm(*(int(v.denominator) for p in ps for v in p.values()))
    nums=[{int(mon[0]):int(v*dd) for mon,v in p.items()} for p in ps]
    gg=gcd(*(abs(v) for p in nums for v in p.values()))
    nums=[{k:v//gg for k,v in p.items()} for p in nums]
    if nums[-1][max(nums[-1])]<0:nums=[{k:-v for k,v in p.items()} for p in nums]
    out={'which':which,'operator':'sum_j p_j(t) theta_t^j','p':nums,'coefficient_lag':max(max(p) for p in nums),'seconds':time.time()-st,'verified_rational_cyclic_identity':True}
    (ROOT/'results').mkdir(exist_ok=True)
    with (ROOT/'results'/f'scalar_ode_f{which}.json').open('w') as f:json.dump(out,f,indent=2)
    print('DONE',which,'lag',out['coefficient_lag'],'seconds',time.time()-st,flush=True)

if __name__=='__main__':
    import sys
    import argparse
    p=argparse.ArgumentParser();p.add_argument("which",type=int,choices=(1,2));a=p.parse_args()
    derive(a.which)
