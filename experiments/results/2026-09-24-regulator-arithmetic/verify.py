#!/usr/bin/env python3
"""Re-read certificates using direct products and determinants.

No conclusion about the rational independence of real periods is tested here.
The arithmetic checks use integers / rationals only; asymptotic diagnostics are separate.
"""
from __future__ import annotations
import json
import math
import platform
from pathlib import Path
import sympy as sp

ROOT=Path(__file__).resolve().parent

def require(value: bool, message: str) -> None:
    if not value:
        raise AssertionError(message)

def load(name: str):
    return json.loads((ROOT/name).read_text(encoding='utf-8'))

def D(x: int, eta: int, p: int, ell: int) -> int:
    result=1
    for k in range(1,p):
        result=result*pow((1-x*pow(eta,k,ell))%ell,k,ell)%ell
    return result

def main() -> None:
    certs=load('FINITE_PRIME_CERTIFICATES.json')
    counters=load('ODD_MODULE_COUNTERMODELS.json')
    rows_count=0; values_count=0; cov_count=0
    for case in certs:
        N,p=case['N'],case['p']
        I=[a for a in range(1,N) if 2*a<N and math.gcd(a,N)==1]
        require(sp.isprime(p) and p%N==1,'bad p')
        rows=[]
        for row in case['rows']:
            ell,g=row['ell'],row['primitive_root']
            require(sp.isprime(ell) and (ell-1)%(N*p)==0,'bad splitting prime')
            for prime in sp.factorint(ell-1):
                require(pow(g,(ell-1)//prime,ell)!=1,'generator does not have full order')
            xi=pow(g,(ell-1)//N,ell); eta=pow(g,(ell-1)//p,ell)
            exponent=(ell-1)//p
            for j,a in enumerate(I):
                x=pow(xi,a*row['b'],ell); invx=pow(x,-1,ell)
                plus,minus=D(x,eta,p,ell),D(invx,eta,p,ell)
                u=plus*pow(minus,-1,ell)%ell
                b=(1-x)*(1-invx)%ell
                v=pow(u,2*N,ell)*pow(pow(b,(N-2*a)*p,ell),-1,ell)%ell
                stored=row['residues'][j]
                require(stored=={'a':a,'D_plus':plus,'D_minus':minus,'U':u,'V':v},'residue mismatch')
                require(pow(u,exponent,ell)==pow(eta,row['odd'][j],ell),'odd symbol mismatch')
                require(pow(v,exponent,ell)==pow(eta,row['corrected'][j],ell),'corrected symbol mismatch')
                require((row['corrected'][j]-2*N*row['odd'][j])%p==0,'normalization not a pth power')
                even=plus*minus%ell
                root=pow((-invx)%ell,(p-1)//2,ell)
                require(pow(root,p,ell)==even,'even pth root identity failed')
                require(pow(even,exponent,ell)==1 and row['even'][j]==0,'nontrivial even symbol')
                # Independently test the inverse-character covariance in two automorphisms.
                for c in [2,p-1]:
                    eta_c=pow(eta,c,ell)
                    u_c=D(x,eta_c,p,ell)*pow(D(invx,eta_c,p,ell),-1,ell)%ell
                    require(pow(u_c,exponent,ell)==pow(pow(u,exponent,ell),pow(c,-1,p),ell),
                            'inverse-character covariance failed')
                    cov_count+=1
                values_count+=1
            rows.append(row['odd']); rows_count+=1
        determinant=int(sp.Matrix(rows).det())%p
        require(determinant!=0 and determinant==case['det_mod_p'],'not full rank')
        require(case['rank']==len(I),'rank label mismatch')
    for case in counters:
        N=case['N']; I=[a for a in range(1,N) if 2*a<N and math.gcd(a,N)==1]
        r=len(I); c=sp.Matrix(case['c']); q=sp.Matrix(case['rational_kernel_vector'])
        M=sp.Matrix(case['matrix'])
        require(c.T*q==sp.zeros(1,1) and any(q),'missing rational relation')
        require(M.det()==case['det'] and M.det()!=0,'degenerate total evaluation')
        for j,b in enumerate(I):
            for k,a in enumerate(I):
                residue=(a*b)%N; sign=1
                if 2*residue>N:residue=N-residue; sign=-1
                require(M[j,k]==sign*c[I.index(residue)],'not the odd signed action')
        require(list(map(int,M*q))==case['all_evaluations'],'orbit mismatch')
    # Exact cotangent independence checks, using i*cot=(1+z)/(1-z) in Q(zeta_N).
    T=sp.Symbol('T'); cot_checks=[]
    for N in [5,8,12,15,16]:
        I=[a for a in range(1,N) if 2*a<N and math.gcd(a,N)==1]
        phi=sp.Poly(sp.cyclotomic_poly(N,T),T,domain=sp.QQ)
        coeffs=[]
        for a in I:
            num=sp.rem((1+T**a)*sp.invert(1-T**a,phi.as_expr(),T),phi.as_expr(),T)
            require(sp.rem((1-T**a)*num-(1+T**a),phi.as_expr(),T)==0,'cotangent expression mismatch')
            po=sp.Poly(num,T,domain=sp.QQ)
            coeffs.append([str(po.nth(k)) for k in range(phi.degree())])
        C=sp.Matrix([[sp.Rational(coeffs[j][k]) for j in range(len(I))] for k in range(phi.degree())])
        require(C.rank()==len(I),'cotangent rank mismatch')
        cot_checks.append({'N':N,'indices':I,'Phi_N':str(phi.as_expr()),'rank':C.rank(),'columns':coeffs})
    (ROOT/'COTANGENT_EXACT_CHECKS.json').write_text(json.dumps(cot_checks,indent=2)+'\n',encoding='utf-8')
    result={'status':'ALL EXACT CHECKS PASSED','python':platform.python_version(),'sympy':sp.__version__,
            'finite_prime_cases':len(certs),'splitting_prime_rows':rows_count,'unit_coordinate_residues':values_count,
            'inverse_character_tests':cov_count,'odd_countermodels':len(counters),'cotangent_rank_checks':len(cot_checks),
            'not_tested':'A finite residue class test is not a test of vanishing of a real regulator.',
            'diagnostics':'ASYMPTOTIC_DIAGNOSTICS.json contains 85-digit numerical evidence, not proof or interval certificates.'}
    (ROOT/'INDEPENDENT_VERIFICATION.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':
    main()
