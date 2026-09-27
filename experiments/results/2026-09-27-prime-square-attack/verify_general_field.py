"""Exact checks of the moving-prime lemma in maximal real cyclotomic fields.
Uses Z[2*cos(2*pi/M)] and integer multiplication matrices, no floating algebra.
"""
from __future__ import annotations
import json, math, time
from pathlib import Path
import sympy as S
from sympy.matrices.normalforms import hermite_normal_form
from verify_prime_square import weights,tails,valuation


def minpoly(M: int) -> list[int]:
    z,x=S.symbols('z x')
    res=S.resultant(S.cyclotomic_poly(M,z),z*z-x*z+1,z)
    f=S.Poly(res,x).sqf_part().monic()
    return [int(f.nth(i)) for i in range(f.degree())]


def red(v: list[int],f: list[int]) -> list[int]:
    r=len(f); v=v.copy()
    for i in range(len(v)-1,r-1,-1):
        c=v[i]
        for k in range(r): v[i-r+k]-=c*f[k]
    return (v+[0]*r)[:r]


def mul(a: list[int],b: list[int],f: list[int]) -> list[int]:
    v=[0]*(len(a)+len(b)-1)
    for i,aa in enumerate(a):
        for j,bb in enumerate(b): v[i+j]+=aa*bb
    return red(v,f)


def matrix(a: list[int],f: list[int]) -> S.Matrix:
    r=len(f)
    columns=[red([0]*j+a,f) for j in range(r)]
    return S.Matrix.hstack(*(S.Matrix(c) for c in columns))


def main() -> None:
    start=time.time(); cases=[]; local=norm_checks=0
    for M in [4,6,8,10,12,14,16,18,20,24,30,32]:
        h=M//2; I=[a for a in range(1,h) if math.gcd(a,M)==1]
        f=minpoly(M); r=len(f); assert len(I)==r
        u=[[0]*r,[1]+[0]*(r-1)]
        for k in range(1,M):
            xx=red([0]+u[k],f)
            u.append([xx[j]-u[k-1][j] for j in range(r)])
        assert u[M]==[0]*r
        qlist=[[1]+[0]*(r-1)]
        if r>1:
            qlist.extend([[0,1]+[0]*(r-2),[1,-1]+[0]*(r-2),[1]*r])
        for q in qlist:
            U=[[sum(q[j]*u[(I[j]*k)%M][c] for j in range(r)) for c in range(r)] for k in range(M)]
            k0=next(k for k in range(1,r+1) if any(U[k]))
            NU=abs(int(matrix(U[k0],f).det())); assert NU!=0
            for m in [1,2,3]:
                T=4*h*m+r; w=tails(weights(m)); A=w[0]
                ell=math.lcm(*range(1,T+1)); D=A*ell*ell
                X=[0]*r
                for k in range(1,T+1):
                    J=max(0,(k-r+h-1)//h-m)
                    b=w[J]*(ell//k)**2
                    for c in range(r): X[c]+=b*U[k%M][c]
                MX=matrix(X,f)
                H=hermite_normal_form(S.Matrix.hstack(D*S.eye(r),MX))
                den_norm=D**r//abs(int(H.det()))
                eligible=[]
                for p in S.primerange(T//(k0+1)+1,T//k0+1):
                    p=int(p)
                    if p*p<=T or (M*k0*NU)%p==0: continue
                    J=max(0,(k0*p-r+h-1)//h-m)
                    v=valuation(w[J],p)
                    fct=(ell//p)**2*pow(k0,-2,p*p)*w[J]
                    assert all((X[c]-fct*U[(k0*p)%M][c])%(p*p)==0 for c in range(r))
                    local+=1
                    assert valuation(den_norm,p)>=r*(2-min(v,2))
                    if v<2: assert valuation(den_norm,p)==r*(2+valuation(A,p)-v)
                    norm_checks+=1
                    eligible.append([p,J,v])
                cases.append({'M':M,'m':m,'q':q,'k0':k0,'norm_U':NU,'eligible':eligible})
    out={'cases':len(cases),'local_congruences':local,'ideal_norm_checks':norm_checks,
         'field_moduli':[4,6,8,10,12,14,16,18,20,24,30,32],
         'm_values':[1,2,3],'records':cases,'seconds':time.time()-start,
         'limits':'Finite checks of a separately stated all-order lemma, not proof of its asymptotic application.'}
    Path(__file__).with_name('general_field_results.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(json.dumps({k:v for k,v in out.items() if k!='records'},indent=2))

if __name__=='__main__': main()
