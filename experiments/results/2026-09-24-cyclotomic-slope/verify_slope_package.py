#!/usr/bin/env python3
"""Re-read exact models and recheck algebra, bounds and binomial approximants.
All mpmath checks are explicitly diagnostic; no proof uses PSLQ or residuals.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys,math
import mpmath as mp
import sympy as sp
import shared_factor as sf
import cancellation_refinement as cr
from subdivision_bound import subdivided
from power_two_certificate import moment,certificate_model
HERE=Path(__file__).resolve().parent

def mpval(x,T):
    ans=mp.mpf(0)
    for a in x.to_list():ans=ans*T+mp.mpf(int(a.numerator))/int(a.denominator)
    return ans

def main():
    cache={};checks=[]
    for path in sorted((HERE/'shared_models').glob('N*_m*_s1.json')):
        data=json.loads(path.read_text());N=data['N'];model=data['model'];r=data['r'];n=model['n'];M=model['M'];m=model['m']
        f=cache.setdefault(N,sf.RealCyclotomic(N));Z=f.zero
        phi=[f.rational(int(x)) for x in reversed(f.phi.all_coeffs())];C=f.ppow(phi,m);endpoint=sum(C,Z)
        hs=[[f.coeff(a,k) for k in range(M)] for a in f.I]
        cs=[f.conv(C,h,M) for h in hs]
        A=[[cs[a][n+l] for a in range(r)] for l in range(r)]
        RHS=[[-sum(cs[a][:n+l+1],Z)/endpoint for a in range(r)] for l in range(r)]
        U=[[cr.anp(f,x) for x in row] for row in model['U']]
        for l in range(r):
            for a in range(r):
                assert A[l][a]==cr.anp(f,model['A'][l][a])
                assert sum((A[l][j]*U[j][a] for j in range(r)),Z)==RHS[l][a]
        _,det,_=sf.solve_exact(A,RHS,f);assert det==cr.anp(f,model['determinant'])
        for ell in range(r):
            p0=[cr.anp(f,x) for x in model['P0'][ell]];assert sum(p0,Z)==Z
            vals=p0+[Z]*(M-len(p0))
            for ai in range(r):
                pa=[cr.anp(f,x) for x in model['P'][ell][ai]]
                assert sum(pa,Z)==(f.one if ai==ell else Z)
                _,rem=cr.pdiv(pa,C,f);assert not any(rem)
                cv=f.conv(pa,hs[ai],M)
                for j,x in enumerate(cv):vals[j]+=x
            assert all(not x for x in vals)
        checks.append({'file':path.name,'N':N,'m':m,'exact_solve_and_nonzero_determinant':True,
                       'common_factor':True,'integer_endpoints':True,'Taylor_vanishing_order':M})
    bern=[]
    for rec in json.loads((HERE/'SHARED_FACTOR_RESULTS.json').read_text()):
        if 'best_certificate' not in rec:continue
        data=json.loads((HERE/'shared_models'/rec['file']).read_text());f=cache[rec['N']]
        b=subdivided(f,data,3);new=cr.score(rec['best_certificate']['rows'],b)
        assert new['score']==rec['best_certificate']['score']
        bern.append({'N':rec['N'],'m':rec['m'],'rational_Bernstein_certificate_recomputed':True})
    power=[];mp.mp.dps=110
    for rec in json.loads((HERE/'POWER_TWO_CERTIFICATES.json').read_text()):
        N,m=rec['N'],rec['m'];f=cache[N];r=f.r;h=2*r
        data=json.loads((HERE/'shared_models'/f'N{N}_m{m}_s1.json').read_text())
        b=certificate_model(f,data);sin0=f.v[N//4-1]/f.rational(2);L=h*m+r
        beta=[]
        for a in f.I:
            # Independent finite-binomial formula, with no auxiliary inverse.
            val=Z=f.zero
            for j in range(m+1):
                partial=sum((f.coeff(a,k) for k in range(1,L-h*j+1)),Z)
                val+=f.rational(math.comb(m,j))*partial
            beta.append(sin0/f.rational(2**(m+1))*val)
        assert beta==b['beta']
        assert str(b['delta'])==rec['delta_exact']
        nc=cr.score(rec['best_certificate']['rows'],b);assert nc['score']==rec['best_certificate']['score']
        T=2*mp.cos(2*mp.pi/N);theta=[mp.im(mp.polylog(2,mp.exp(2j*mp.pi*a/N)))/2 for a in f.I]
        maxratio=mp.mpf(0)
        for i in range(r):
            error=abs(mpval(beta[i],T)-theta[i]);delta=mp.mpf(b['delta'].numerator)/b['delta'].denominator
            assert error<delta;maxratio=max(maxratio,error/delta)
        for q,up in zip(rec['best_certificate']['rows'],rec['best_certificate']['row_bounds']):
            v=abs(mp.fsum(x*y for x,y in zip(q,theta)));B=F(up)
            assert v<mp.mpf(B.numerator)/B.denominator
        power.append({'N':N,'m':m,'beta_equals_independent_finite_sum_exact':True,
                      'rational_certificate_recomputed':True,
                      'maximum_basis_error_to_bound_ratio_diagnostic':str(maxratio)})
    out={'status':'All listed exact checks passed; numerical checks are diagnostics only.',
         'main_conjecture_proved':False,'exact_models':checks,'Bernstein_bounds':bern,
         'power_of_two_certificates':power,'numerical_dps':110}
    (HERE/'VERIFICATION.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print(len(checks),'exact models;',len(bern),'Bernstein bounds;',len(power),'power-two certificates: PASS')
if __name__=='__main__':main()
