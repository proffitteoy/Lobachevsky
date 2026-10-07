#!/usr/bin/env python3
"""Exact all-conductor radial-volume calculations. NOT a proof of Milnor's conjecture.
Dependencies: Python >=3.10, sympy, mpmath. Examples:
  python volume_general.py --rank-tests --max-N 160 --output ranks.json
  python volume_general.py --kernel-tests --output kernels.json
  python volume_general.py --N 35 --q 1,-2,0,0,0,0,0,0,0,0,0,0
Numerical dilogarithm checks are diagnostics, never rigorous nonvanishing certificates.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, comb
from pathlib import Path
import argparse, json, platform, time
import sympy as sp
X=sp.Symbol('x')
def trim(a):
    a=list(a)
    while len(a)>1 and a[-1]==0: a.pop()
    return a or [0]
def add(a,b):
    c=[0]*max(len(a),len(b))
    for i,x in enumerate(a): c[i]+=x
    for i,x in enumerate(b): c[i]+=x
    return trim(c)
def scale(a,s): return trim([s*x for x in a])
def rem(a,m):
    a=trim(a); assert m[-1]==1
    while len(a)>=len(m):
        v,k=a[-1],len(a)-len(m)
        if v:
            for j,x in enumerate(m): a[k+j]-=v*x
        a.pop()
    return trim(a)
def mul(a,b,m=None):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y: c[i+j]+=x*y
    return rem(c,m) if m else trim(c)
def power(a,n,m):
    out=[1]
    while n:
        if n&1: out=mul(out,a,m)
        a=mul(a,a,m); n>>=1
    return out
def compose(a,b,m):
    out=[0]
    for x in reversed(a): out=add(mul(out,b,m),[x])
    return out
def ev(a,t):
    out=0
    for x in reversed(a): out=out*t+x
    return out
@lru_cache(None)
def conductor(N):
    if N<3: raise ValueError('N must be >=3')
    phi=list(reversed([int(x) for x in sp.Poly(sp.cyclotomic_poly(N,X),X).all_coeffs()]))
    r=(len(phi)-1)//2; C=[[2],[0,1]]
    for k in range(2,r+1): C.append(add([0]+C[-1],scale(C[-2],-1)))
    psi=[phi[r]]
    for k in range(1,r+1): psi=add(psi,scale(C[k],phi[r+k]))
    I=tuple(a for a in range(1,(N+1)//2) if gcd(a,N)==1)
    assert len(I)==r and len(psi)==r+1 and psi[-1]==1
    check=[0]*(2*r+1)
    for k,c in enumerate(psi):
        for j in range(k+1): check[r+k-2*j]+=c*comb(k,j)
    assert trim(check)==phi and ev(psi,2)==sum(phi)>0
    return phi,psi,I
@lru_cache(None)
def ncot_column(N,a):
    """Integer coordinates of N*(1+zeta^a)/(1-zeta^a)."""
    phi,_,_=conductor(N); c=[0]*N; c[0]=-N
    for k in range(1,N): c[(a*k)%N]-=2*k
    c=rem(c,phi); za=power([0,1],a,phi)
    assert rem(add(mul(add([1],scale(za,-1)),c),scale(add([1],za),-N)),phi)==[0]
    return c

def rank_certificate(cols,p=1000000007):
    d,n=max(map(len,cols)),len(cols)
    A=[[(cols[j][i] if i<len(cols[j]) else 0)%p for j in range(n)] for i in range(d)]
    origin=list(range(d)); selected=[]; k=0
    for j in range(n):
        v=next((v for v in range(k,d) if A[v][j]),None)
        if v is None: continue
        A[k],A[v]=A[v],A[k]; origin[k],origin[v]=origin[v],origin[k]
        selected.append(origin[k]); inv=pow(A[k][j],p-2,p)
        for v in range(k+1,d):
            if A[v][j]:
                fac=A[v][j]*inv%p
                for t in range(j,n): A[v][t]=(A[v][t]-fac*A[k][t])%p
        k+=1
        if k==n: break
    det=None
    if k==n:
        B=[[(cols[j][i] if i<len(cols[j]) else 0)%p for j in range(n)] for i in selected]; det=1
        for j in range(n):
            v=next(v for v in range(j,n) if B[v][j])
            if v!=j: B[j],B[v]=B[v],B[j]; det=-det
            pv=B[j][j]; det=det*pv%p; inv=pow(pv,p-2,p)
            for v in range(j+1,n):
                fac=B[v][j]*inv%p
                for t in range(j,n): B[v][t]=(B[v][t]-fac*B[j][t])%p
        assert det
    return {'rank':k,'prime':p,'minor_rows':selected,'minor_determinant_mod_p':det}
@lru_cache(None)
def phases(N):
    _,psi,I=conductor(N); T=[[2],[0,1]]; U=[[1],[0,1]]
    for a in range(2,max(I)+1):
        T.append(rem(add([0]+T[-1],scale(T[-2],-1)),psi))
        U.append(rem(add([0]+U[-1],scale(U[-2],-1)),psi))
    return {a:(rem(T[a],psi),rem(U[a-1],psi)) for a in I}
def kernel(N,q):
    phi,psi,I=conductor(N); r=len(I)
    if len(q)!=r: raise ValueError(f'N={N} requires {r} coefficients indexed by {I}')
    if not any(q): raise ValueError('q must be nonzero')
    P=[[0] for _ in range(r)]
    for a,qa in zip(I,q):
        ta,ua=phases(N)[a]; Q=[[0] for _ in range(r)]; Q[-1]=[1]
        for j in range(r-1,0,-1): Q[j-1]=add([psi[j]],mul(ta,Q[j],psi))
        assert add([psi[0]],mul(ta,Q[0],psi))==[0]
        if qa:
            for j in range(r): P[j]=add(P[j],scale(mul(ua,Q[j],psi),qa))
    assert any(c!=[0] for c in P)
    P2=[0]
    for j,c in enumerate(P): P2=add(P2,scale(c,2**j))
    z=[0,1]; iz=power(z,N-1,phi); tt=add(z,iz)
    lhs=scale(mul(add(z,scale(iz,-1)),compose(P2,tt,phi),phi),N); rhs=[0]
    for a,qa in zip(I,q):
        if qa: rhs=add(rhs,scale(ncot_column(N,a),qa*ev(psi,2)))
    assert rem(add(lhs,scale(rhs,-1)),phi)==[0] and P2!=[0]
    return P,P2
@lru_cache(None)
def root_interval(N,bits=64):
    _,psi,_=conductor(N); poly=sp.Poly(sum(c*X**i for i,c in enumerate(psi)),X)
    (lo,hi),mult=poly.intervals(eps=sp.Rational(1,2**bits))[-1]; assert mult==1
    return F(int(sp.numer(lo)),int(sp.denom(lo))), F(int(sp.numer(hi)),int(sp.denom(hi)))
def interval_eval(p,ab):
    lo=hi=F(0)
    for c in reversed(p):
        x=[lo*ab[0],lo*ab[1],hi*ab[0],hi*ab[1]]; lo=min(x)+c; hi=max(x)+c
    return lo,hi
def fs(x): return str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}'
def sign_field(N,p):
    if trim(p)==[0]: return {'sign':0,'interval':['0','0']}
    for bits in (32,64,128,256,512,1024,2048):
        ab=root_interval(N,bits); lo,hi=interval_eval(p,ab)
        if lo>0 or hi<0:
            return {'sign':1 if lo>0 else -1,'interval':[fs(lo),fs(hi)],'root_interval':[fs(ab[0]),fs(ab[1])],'bits':bits}
    raise ArithmeticError('Algebraic sign not isolated; no certificate returned')
def certificate(N,q):
    _,psi,I=conductor(N); P,P2=kernel(N,q); r=len(I); shifted=[]
    for j in range(r):
        c=[0]
        for k in range(j,r): c=add(c,scale(P[k],comb(k,j)*2**(k-j)))
        shifted.append(c)
    signs=[sign_field(N,c) for c in shifted]; nonzero={x['sign'] for x in signs if x['sign']}
    sg=next(iter(nonzero)) if len(nonzero)==1 else None
    return {'N':N,'primitive_indices':list(I),'q':q,'Psi_coefficients':psi,'P_coefficients_in_t':P,
            'P_at_2_in_t':P2,'P_shifted_coefficients_in_t':shifted,'coefficient_sign_certificates':signs,
            'volume_sign_certified':sg,'status':'nonvanishing_certified' if sg is not None else 'inconclusive',
            'scope':'one direction only; not a proof of the general conjecture'}
def rank_tests(maxN):
    records=[]
    for N in range(3,maxN+1):
        _,_,I=conductor(N); cols=[ncot_column(N,a) for a in I]; rec=rank_certificate(cols)
        assert rec['rank']==len(I); records.append({'N':N,'expected_rank':len(I),**rec})
    return {'status':'finite_exact_checks_only','range':[3,maxN],'count':len(records),
            'exact_columns_checked':sum(x['expected_rank'] for x in records),'certificates':records}
def kernel_tests():
    identities=[]; good=[]; bad=[]
    for N in list(range(3,65))+[70,77,84,91,97,105,120,127,143,160]:
        _,_,I=conductor(N); q=[((3*a+1)%7)-3 for a in I]
        if not any(q): q[0]=1
        P,P2=kernel(N,q)
        identities.append({'N':N,'q':q,'degree':max(i for i,c in enumerate(P) if c!=[0]),'endpoint_identity':'exact','endpoint_nonzero':P2!=[0]})
    import mpmath as mp
    mp.mp.dps=80
    for N in (7,15,21,25,35,45,63,70,97,105):
        _,_,I=conductor(N); q=[0]*len(I); q[0]=N; q[-1]-=1
        c=certificate(N,q); assert c['volume_sign_certified']==1; good.append(c)
        a,b=I[0],I[-1]; sa,sb=mp.sin(2*mp.pi*a/N),mp.sin(2*mp.pi*b/N)
        ta,tb=2*mp.cos(2*mp.pi*a/N),2*mp.cos(2*mp.pi*b/N)
        low=sa/sb; high=low*(2-tb)/(2-ta); den=10**6; num=int(mp.nint((low+high)/2*den)); g=gcd(den,num)
        q=[0]*len(I); q[0]=den//g; q[-1]=-num//g
        c=certificate(N,q)
        assert c['volume_sign_certified'] is None
        assert c['coefficient_sign_certificates'][0]['sign']==1 and c['coefficient_sign_certificates'][-1]['sign']==-1
        bad.append(c)
    return {'status':'general_conjecture_NOT_proved','identity_count':len(identities),'identities':identities,
            'positive_count':len(good),'positive_certificates':good,'inconclusive_count':len(bad),'inconclusive_certificates':bad}
def numerical_tests():
    import mpmath as mp
    mp.mp.dps=80; tests=[]
    for N in (15,35,63,105):
        _,_,I=conductor(N); q=[((3*a+1)%7)-3 for a in I]
        def BW(z): return mp.im(mp.polylog(2,z))+mp.log(abs(z))*mp.arg(1-z)
        def fun(u): return mp.fsum(qa*BW(mp.exp(-u+2j*mp.pi*a/N)) for a,qa in zip(I,q))
        def deriv(u): return -u*mp.fsum(qa*mp.sin(2*mp.pi*a/N)/(2*mp.cosh(u)-2*mp.cos(2*mp.pi*a/N)) for a,qa in zip(I,q))
        u=mp.mpf('0.371'); h=mp.mpf('1e-18'); e1=abs((fun(u+h)-fun(u-h))/(2*h)-deriv(u))
        H=-mp.fsum(qa*mp.cot(mp.pi*a/N) for a,qa in zip(I,q))/2
        e2=abs((fun(h)+fun(-h)-2*fun(mp.mpf(0)))/(h*h)-H); e3=abs(fun(u)-fun(-u))
        assert max(e1,e2)<mp.mpf('1e-24') and e3<mp.mpf('1e-65')
        tests.append({'N':N,'derivative_error':mp.nstr(e1,10),'curvature_error':mp.nstr(e2,10),'evenness_error':mp.nstr(e3,10)})
    integrals=[]
    for N in (7,15,35,63):
        _,_,I=conductor(N); q=[((3*a+1)%7)-3 for a in I]
        val=mp.fsum(qa*mp.im(mp.polylog(2,mp.exp(2j*mp.pi*a/N))) for a,qa in zip(I,q))
        sc=[(qa*mp.sin(2*mp.pi*a/N),2*mp.cos(2*mp.pi*a/N)) for a,qa in zip(I,q)]
        integrand=lambda u: u*mp.fsum(s/(2*mp.cosh(u)-c) for s,c in sc)
        inte=mp.quad(integrand,[0,1,3,10,mp.inf]); err=abs(val-inte); assert err<mp.mpf('1e-65')
        integrals.append({'N':N,'quadrature_error':mp.nstr(err,10)})
    return {'scope':'numerical consistency, not rigorous error certification','precision_digits':80,'finite_difference_step':'1e-18','derivatives':tests,'integrals':integrals}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('--N',type=int); p.add_argument('--q')
    p.add_argument('--rank-tests',action='store_true'); p.add_argument('--kernel-tests',action='store_true'); p.add_argument('--numeric-tests',action='store_true')
    p.add_argument('--max-N',type=int,default=160); p.add_argument('--output'); a=p.parse_args(); start=time.perf_counter()
    if a.rank_tests: out=rank_tests(a.max_N)
    elif a.kernel_tests: out=kernel_tests()
    elif a.numeric_tests: out=numerical_tests()
    elif a.N is not None and a.q: out=certificate(a.N,[int(x.strip()) for x in a.q.split(',')])
    else: p.error('Select a test mode, or give --N and --q')
    out['environment']={'python':platform.python_version(),'sympy':sp.__version__}; out['runtime_seconds']=round(time.perf_counter()-start,3)
    s=json.dumps(out,ensure_ascii=False,indent=2)
    if a.output:
        Path(a.output).write_text(s,encoding='utf8'); print(json.dumps({k:v for k,v in out.items() if k in ('status','count','exact_columns_checked','identity_count','positive_count','inconclusive_count','runtime_seconds')},indent=2)); print(a.output)
    else: print(s)
if __name__=='__main__': main()
