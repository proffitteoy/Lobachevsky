#!/usr/bin/env python3
"""Exact local checks plus labelled numerical diagnostics for new N=12 grafts.
No assertion of irrationality or all-order height decay is made.
Run: python scripts/graft_experiments.py
Requires mpmath for diagnostics; all residue checks use Fraction/integer arithmetic.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import comb, gcd, lcm
from pathlib import Path
import json, sys, time
import mpmath as mp

K=tuple[F,F]
Z=(F(0),F(0)); ONE=(F(1),F(0))
def k(a=0,b=0):return F(a),F(b)
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(x,y):return x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def smul(x,a):return x[0]*a,x[1]*a
def norm(x):return x[0]*x[0]-3*x[1]*x[1]
def conj(x):return x[0],-x[1]
def div(x,y):return smul(mul(x,conj(y)),F(1)/norm(y))
def powk(x,n):
    if n<0:return powk(div(ONE,x),-n)
    out=ONE
    while n:
        if n&1:out=mul(out,x)
        x=mul(x,x);n//=2
    return out

def vp(x,p=3):
    x=F(x)
    if not x:return None
    a,b=abs(x.numerator),x.denominator;e=0
    while a%p==0:a//=p;e+=1
    while b%p==0:b//=p;e-=1
    return e

def mod3(x):
    x=F(x)
    assert x.denominator%3
    return (x.numerator*pow(x.denominator,-1,3))%3

def coords_json(x):return [str(x[0]),str(x[1])]
def local_tag(r1,r2):
    coords=(r1[0]/3,r1[1],r2[0]/27,r2[1]/9)
    vals=[mod3(x) if x.denominator%3 else None for x in coords]
    rho=div(r1,r2)
    return {'four_residues':vals,'passes_C_tag':vals==[2,2,0,1],
            'ratio_sqrt3_valuation':vp(rho[1]),
            'delta_valuation':vp(r1[0]*r2[1]-r1[1]*r2[0])}

def nearest_frac(a):return (2*a.numerator+a.denominator)//(2*a.denominator)
def gcd_o(x,y):
    x=tuple(map(int,x));y=tuple(map(int,y))
    while y!=(0,0):
        z=div(x,y);q=tuple(nearest_frac(c) for c in z)
        r=sub(x,mul(q,y));r=tuple(map(int,r))
        assert abs(norm(r))*4<=3*abs(norm(y))
        x,y=y,r
    return x

def primitive_scale(rs):
    D=lcm(*(c.denominator for r in rs for c in r))
    v=[tuple(int(c*D) for c in r) for r in rs]
    g=gcd_o(*v)
    w=[div(x,g) for x in v]
    assert all(c.denominator==1 for x in w for c in x)
    w=[tuple(int(c) for c in x) for x in w]
    H=div(k(D),g)
    assert abs(norm(gcd_o(*w)))==1
    delta=w[0][0]*w[1][1]-w[0][1]*w[1][0]
    return D,g,w,H,delta

def mpf(x):x=F(x);return mp.mpf(x.numerator)/x.denominator

def embed(x,prime=False):
    if prime:x=conj(x)
    a,b=x
    if a*b<0:
        return mpf(norm(x))/(mpf(a)-mpf(b)*mp.sqrt(3))
    return mpf(a)+mpf(b)*mp.sqrt(3)

X=(k(288,-168),k(14310,-8262));A=(k(7,3),k(81,51));B=(k(2,1),k(27,16))
def h(n):return n**3*comb(2*n,n)**2*comb(3*n,n)
def coefficients(N):return [F(0)]+[F(1,h(j)) for j in range(1,N+1)]

def taylor(i,n):
    xpow=ONE;ans=Z
    for j in range(1,n+1):
        xpow=mul(xpow,X[i]);ans=add(ans,smul(mul(sub(smul(A[i],j),B[i]),xpow),F(1,h(j))))
    return ans

def poly_eval(p,x):
    ans=Z
    for c in reversed(p):ans=add(mul(ans,x),k(c))
    return ans

def derivative(p):return [j*p[j] for j in range(1,len(p))]

def linear_solve(M,y):
    """Exact Gaussian elimination. Raises for a singular/defective Pade index."""
    n=len(y);a=[list(map(F,r))+[F(b)] for r,b in zip(M,y)]
    for j in range(n):
        pivot=next((i for i in range(j,n) if a[i][j]),None)
        if pivot is None:raise ValueError('singular Pade system')
        a[j],a[pivot]=a[pivot],a[j]
        u=a[j][j];a[j]=[v/u for v in a[j]]
        for i in range(n):
            if i==j:continue
            u=a[i][j]
            if u:a[i]=[v-u*w for v,w in zip(a[i],a[j])]
    return [r[-1] for r in a]

def pade(n):
    a=coefficients(2*n)
    q=[F(1)]+linear_solve([[a[r-j] for j in range(1,n+1)] for r in range(n+1,2*n+1)],[-a[r] for r in range(n+1,2*n+1)])
    p=[sum((q[j]*a[r-j] for j in range(min(r,n)+1)),F(0)) for r in range(n+1)]
    assert all(sum((q[j]*a[r-j] for j in range(n+1)),F(0))==0 for r in range(n+1,2*n+1))
    return p,q

def pade_value(i,p,q):
    x=X[i];pv=poly_eval(p,x);qv=poly_eval(q,x)
    theta=div(mul(x,sub(mul(poly_eval(derivative(p),x),qv),mul(pv,poly_eval(derivative(q),x)))),mul(qv,qv))
    return sub(mul(A[i],theta),mul(B[i],div(pv,qv)))

def constants(dps):
    out=[]
    for i in range(2):
        x,a,b=embed(X[i]),embed(A[i]),embed(B[i]);term=x/12;total=mp.mpf(0)
        for j in range(1,100000):
            v=(a*j-b)*term;total+=v
            if abs(v)<mp.power(10,-dps-20):break
            term*=x*j**3/(6*(2*j+1)*(3*j+1)*(3*j+2))
        else:raise RuntimeError('series failed to converge')
        out.append(total)
    return out

def row_for(family,n1,n2,rs):
    start=time.monotonic();D,g,w,H,delta=primitive_scale(rs)
    tag=local_tag(*rs)
    # Number of digits used includes the coordinate cancellation in both embeddings.
    nd=max(len(str(abs(c.numerator)))+len(str(c.denominator)) for r in rs for c in r)
    dps=max(160,nd+100)
    with mp.workdps(dps+40):
        ss=constants(dps);rr=[embed(r) for r in rs];rp=[embed(r,True) for r in rs]
        eps=sum(abs(s-r) for s,r in zip(ss,rr));C=sum(abs(r) for r in rp)
        budget=abs(mpf(norm(H)))*eps*C
        eta=2+mp.sqrt(3)
        t=mp.log(abs(embed(H,True))*C/(abs(embed(H))*eps))/(2*mp.log(eta))
        shift=int(mp.floor(t))
        rows=[];actual=[]
        for j in (shift,shift+1):
            v=[mul(powk(k(2,1),j),wi) for wi in w]
            assert all(c.denominator==1 for x in v for c in x)
            target=(int(v[1][1]),-int(v[0][1]));rows.append(target)
            actual.append(abs(target[0]*ss[0]+target[1]*ss[1]))
        target_det=rows[0][0]*rows[1][1]-rows[0][1]*rows[1][0]
        assert target_det==-delta
        return {'family':family,'n1':n1,'n2':n2,**tag,
            'primitive_delta_valuation':vp(delta),'primitive_delta':str(delta),
            'exact_R':[coords_json(r) for r in rs],'rational_denominator':str(D),
            'gcd_O':coords_json(g),'primitive_pair':[coords_json(x) for x in w],
            'H':coords_json(H),'norm_H':str(norm(H)),
            'balanced_unit_exponent':shift,'integer_targets':[[str(x) for x in r] for r in rows],
            'diagnostic_dps':dps,
            'log_budget_over_n1':float(mp.log(budget)/n1),
            'log_max_actual_over_n1':float(mp.log(max(actual))/n1),
            'log_error_over_n1':float(mp.log(eps)/n1),
            'log_normH_over_n1':float(mp.log(abs(mpf(norm(H))))/n1),
            'log_conjugate_over_n1':float(mp.log(C)/n1),
            'seconds':round(time.monotonic()-start,3)}

def fake_sequence(n):
    u=powk(k(2,-1),6*n)
    r1=add(k(6),mul(k(0,2),u));r2=add(k(81),mul(k(0,9),u))
    tag=local_tag(r1,r2)
    cross=sub(smul(r1,27),smul(r2,2))
    assert cross==mul(k(0,36),u)
    assert norm(cross)==-3888
    assert tag['passes_C_tag'] and tag['ratio_sqrt3_valuation']==-2
    return {'n':n,**tag,'R1':coords_json(r1),'R2':coords_json(r2),'cross':coords_json(cross),'cross_norm':str(norm(cross))}

def main():
    sys.set_int_max_str_digits(0)
    out=Path(__file__).resolve().parents[1]/'results';out.mkdir(exist_ok=True)
    rows=[]
    for n1,n2 in [(4,4),(8,8),(16,16),(32,32),(64,64),(7,4),(14,8),(28,16),(56,32),(112,64)]:
        row=row_for('direct_taylor',n1,n2,[taylor(0,n1),taylor(1,n2)])
        assert row['passes_C_tag'] and row['primitive_delta_valuation']==2
        rows.append(row);print({k:row[k] for k in ('family','n1','n2','log_budget_over_n1','log_max_actual_over_n1','passes_C_tag')},flush=True)
        (out/'structured_families.json').write_text(json.dumps(rows,indent=2))
    for n in (2,3,4,6,8,10,12):
        p,q=pade(n);row=row_for('scalar_pade_derivative',n,n,[pade_value(i,p,q) for i in range(2)])
        rows.append(row);print({k:row[k] for k in ('family','n1','n2','log_budget_over_n1','log_max_actual_over_n1','passes_C_tag')},flush=True)
        (out/'structured_families.json').write_text(json.dumps(rows,indent=2))
    fake=[fake_sequence(n) for n in (1,2,3,9,27,81)]
    (out/'same_C_tag_rational_limit.json').write_text(json.dumps(fake,indent=2))
    print('Exact congruence and determinant checks completed. Real-size columns are numerical diagnostics.',flush=True)

if __name__=='__main__':main()
