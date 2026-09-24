#!/usr/bin/env python3
"""Exact finite-prime tests for explicit odd cyclotomic quantum-dilog units.

The exact certificates concern p-th power classes, not vanishing real regulators.
Numerical asymptotics are diagnostics only; no numerical result proves independence.
"""
from __future__ import annotations
import json
import math
import platform
from pathlib import Path
import sympy as sp
import mpmath as mp

BASE = Path(__file__).resolve().parent
REF = '8360441f1ffcb57246ed3be1d27e77eb0335d445'

def indices(N: int) -> list[int]:
    if N < 3: raise ValueError('N must be at least 3')
    return [a for a in range(1, (N+1)//2) if math.gcd(a, N) == 1]

def rank_mod(rows: list[list[int]], p: int) -> int:
    if not rows: return 0
    a = [[int(x) % p for x in row] for row in rows]
    rank = 0
    for c in range(len(a[0])):
        pivot = next((j for j in range(rank, len(a)) if a[j][c]), None)
        if pivot is None: continue
        a[rank], a[pivot] = a[pivot], a[rank]
        inv = pow(a[rank][c], -1, p)
        a[rank] = [x*inv % p for x in a[rank]]
        for j in range(len(a)):
            if j == rank: continue
            mul = a[j][c]
            a[j] = [(x-mul*y) % p for x,y in zip(a[j], a[rank])]
        rank += 1
        if rank == len(a): break
    return rank

def first_primes(N: int, count: int = 3, lower: int = 3) -> list[int]:
    out=[]; k=max(1, (lower-1)//N)
    while len(out)<count:
        p=N*k+1
        if p>lower and sp.isprime(p): out.append(p)
        k+=1
    return out

def dproduct(x: int, eta: int, p: int, ell: int) -> int:
    acc=1; eta_k=1
    for k in range(1,p):
        eta_k=eta_k*eta % ell
        fac=(1-x*eta_k) % ell
        if fac==0: raise ArithmeticError('unexpected zero factor')
        acc=acc*pow(fac,k,ell) % ell
    return acc

def unit_data(N: int, p: int, ell: int, b: int = 1) -> dict:
    if not (sp.isprime(p) and p%N==1 and sp.isprime(ell) and (ell-1)%(N*p)==0):
        raise ValueError('need p=1 mod N, ell=1 mod Np, both prime')
    g=int(sp.primitive_root(ell)); xi=pow(g,(ell-1)//N,ell); eta=pow(g,(ell-1)//p,ell)
    rho=pow(g,(ell-1)//p,ell)
    dlog={pow(rho,j,ell): j for j in range(p)}
    odd=[]; even=[]; residues=[]; corrected=[]; root_checks=[]
    for a in indices(N):
        x=pow(xi,a*b,ell); ix=pow(x,-1,ell)
        dp=dproduct(x,eta,p,ell); dm=dproduct(ix,eta,p,ell)
        u=dp*pow(dm,-1,ell)%ell
        e=dp*dm%ell
        root=pow((-ix)%ell,(p-1)//2,ell)
        root_checks.append(pow(root,p,ell)==e)
        odd.append(dlog[pow(u,(ell-1)//p,ell)])
        even.append(dlog[pow(e,(ell-1)//p,ell)])
        B=(1-x)*(1-ix)%ell
        v=pow(u,2*N,ell)*pow(pow(B,(N-2*a)*p,ell),-1,ell)%ell
        corrected.append(dlog[pow(v,(ell-1)//p,ell)])
        residues.append({'a':a,'D_plus':dp,'D_minus':dm,'U':u,'V':v})
    assert all(root_checks) and not any(even)
    assert corrected==[(2*N*x)%p for x in odd]
    return {'ell':ell,'primitive_root':g,'b':b,'odd':odd,'even':even,'corrected':corrected,
            'residues':residues,'explicit_even_pth_root_check':True}

def detector(N: int,p: int,max_primes: int=100) -> dict:
    chosen=[]; allrows=[]; tested=0; k=1
    while tested<max_primes and len(chosen)<len(indices(N)):
        ell=N*p*k+1; k+=1
        if not sp.isprime(ell): continue
        tested+=1
        row=unit_data(N,p,ell)
        if rank_mod(allrows+[row['odd']],p)>len(allrows):
            chosen.append(row); allrows.append(row['odd'])
    r=rank_mod(allrows,p)
    det=int(sp.Matrix(allrows).det()) % p if r==len(indices(N)) else None
    return {'N':N,'p':p,'dimension':len(indices(N)),'rank':r,'det_mod_p':det,
            'tested_primes':tested,'rows':chosen}

def signed_action(N:int,b:int) -> sp.Matrix:
    I=indices(N); out=sp.zeros(len(I))
    for j,a in enumerate(I):
        z=(a*b)%N;sg=1
        if 2*z>N:z=N-z;sg=-1
        out[I.index(z),j]=sg
    return out

def odd_countermodel(N:int) -> dict:
    I=indices(N); r=len(I)
    c=sp.Matrix([r+1]+[1]*(r-1))
    acts=[signed_action(N,b) for b in I]
    M=sp.Matrix.vstack(*[(c.T*A) for A in acts])
    q=sp.Matrix([1,-(r+1)]+[0]*(r-2)) if r>=2 else sp.zeros(1,1)
    assert M.det()!=0 and (c.T*q)[0]==0
    assert signed_action(N,N-1)==-sp.eye(r)
    return {'N':N,'c':list(map(int,c)),'matrix':[list(map(int,M.row(i))) for i in range(r)],
            'det':int(M.det()),'rational_kernel_vector':list(map(int,q)),
            'all_evaluations':list(map(int,M*q)),'exact_checks':True}

def cyclic_log(N:int,a:int,p:int) -> mp.mpf:
    x=mp.mpf(a)/N
    # Exact root positions are nonzero; evaluation here is floating-point diagnosis.
    return 2*mp.fsum(k*mp.log(2*abs(mp.sin(mp.pi*(x+mp.mpf(k)/p)))) for k in range(1,p))

def asymptotic(N:int,a:int,p:int) -> dict:
    x=mp.mpf(a)/N
    L=mp.im(mp.polylog(2,mp.exp(2j*mp.pi*x)))/2
    logU=cyclic_log(N,a,p)
    main= -2*(p*p+1)*L/mp.pi + p*(1-2*x)*mp.log(2*mp.sin(mp.pi*x)) + mp.pi/6*mp.cot(mp.pi*x)
    # The next term predicted by Euler--Maclaurin is -f''' endpoint difference/(360 p^2).
    nextcoef= -(2*mp.pi**3*mp.csc(mp.pi*x)**2*mp.cot(mp.pi*x))/360
    err=logU-main
    return {'N':N,'a':a,'p':p,'Lambda':mp.nstr(L,55),
            'normalized_log':mp.nstr(logU/(p*p),55),
            'predicted_leading':mp.nstr(-2*L/mp.pi,55),
            'three_term_error':mp.nstr(err,55),
            'p2_error':mp.nstr(err*p*p,40),'predicted_p2_coefficient':mp.nstr(nextcoef,40),
            'p4_corrected_error':mp.nstr((err-nextcoef/(p*p))*p**4,40),
            'diagnostic_only':True}

def save(name:str,data:object) -> None:
    (BASE/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def run() -> None:
    certs=[]
    for N in [5,8,12,15,16]:
        for p in first_primes(N):
            z=detector(N,p);certs.append(z)
            print('detector',N,p,z['rank'],z['det_mod_p'],flush=True)
    save('FINITE_PRIME_CERTIFICATES.json',certs)
    models=[odd_countermodel(N) for N in range(5,41) if len(indices(N))>=2]
    save('ODD_MODULE_COUNTERMODELS.json',models)
    mp.mp.dps=85
    diags=[]
    for N in [5,8,12,15,16]:
        ps=first_primes(N,2,lower=100*N)
        for a in indices(N):
            for p in ps:diags.append(asymptotic(N,a,p))
    save('ASYMPTOTIC_DIAGNOSTICS.json',diags)
    checks={'repository_sha':REF,'python':platform.python_version(),'sympy':sp.__version__,
            'mpmath':mp.__version__,'diagnostic_digits':mp.mp.dps,
            'exact_detector_cases':len(certs),'full_rank_cases':sum(z['rank']==z['dimension'] for z in certs),
            'odd_module_countermodels':len(models),'asymptotic_diagnostics':len(diags),
            'does_not_prove_real_period_independence':True}
    save('VERIFICATION.json',checks)
    print(json.dumps(checks,indent=2))

if __name__=='__main__':
    run()
