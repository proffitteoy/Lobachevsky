#!/usr/bin/env python3
"""Re-read finite certificates, verify algebraic identities, and run diagnostics.
mpmath checks are explicitly non-rigorous cross-checks; proofs of inequalities
are in GLOBAL_CYCLOTOMIC_RESULTS_ZH.md and the stored rational bounds.
"""
from pathlib import Path
from fractions import Fraction as F
import json, math, platform
import sympy as sp
import numpy as np
import mpmath as mp
from sympy.polys.polyclasses import ANP
from sympy.polys.domains import QQ
from global_cyclotomic import RealCyclotomic, beta_tail, fraction

BASE=Path(__file__).resolve().parent
mp.mp.dps=90

def read_anp(field,co):
    return ANP([QQ(F(x).numerator,F(x).denominator) for x in co],field.mod,QQ)

def coeff_vector(field,a):
    vv=[F(0)]*(field.r-len(a.to_list()))+[fraction(c) for c in a.to_list()]
    return list(reversed(vv))

def as_mp(q):
    q=F(q)
    return mp.mpf(q.numerator)/q.denominator

def formal_module_check(N):
    d=(N-1)//2
    def symbol(a):
        a%=N; out=[0]*d
        if a==0 or 2*a==N:return out
        sign=1 if 2*a<N else -1
        k=a if sign==1 else N-a
        out[k-1]=sign
        return out
    rows=[]
    for prime in sp.factorint(N):
        for b in range(N//prime):
            row=symbol(prime*b)
            for j in range(prime):
                v=symbol(b+j*(N//prime))
                row=[x-prime*y for x,y in zip(row,v)]
            rows.append(row)
    R=sp.Matrix(rows) if rows else sp.zeros(0,d)
    I=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
    rank=R.rank()
    assert d-rank==len(I)
    assert R.col_join(sp.Matrix([symbol(a) for a in I])).rank()==d
    return {'odd_symbols':d,'prime_relation_rank':rank,'quotient_dimension':d-rank,'primitive_symbols_generate':True}

checks=[]; cache={}; structural=[]
for file in sorted((BASE/'results').glob('N*_n*_m*.json')):
    data=json.loads(file.read_text()); N=data['N']
    if 'model' not in data: continue
    field=cache.setdefault(N,RealCyclotomic(N)); r=field.r; Z=field.zero
    model=data['model']; n=model['n']; m=model['m']; M=model['M']
    p0s=[[read_anp(field,a) for a in p] for p in model['P0']]
    pas=[[[read_anp(field,a) for a in p] for p in ps] for ps in model['P']]
    for j in range(r):
        assert sum(p0s[j],Z)==Z
        rem=[Z]*M
        for a,p in enumerate(pas[j]):
            assert sum(p,Z)==(field.one if a==j else Z)
            h=[field.coeff(field.I[a],k) for k in range(M)]
            rem=[x+y for x,y in zip(rem,field.conv(p,h,M))]
        for k in range(M): assert rem[k]+(p0s[j][k] if k<=n else Z)==Z
    cert=data['certificate']; Q=sp.Matrix(cert['rows']); assert Q.det()!=0
    # Check the positive rational tail factor by an independent integral evaluation.
    beta=beta_tail(M-n,m)
    integral=mp.quad(lambda t: t**(M-n-1)*(1-t*t)**m*(-mp.log(t)),[0,1])
    assert abs(integral-as_mp(beta))<mp.mpf('1e-75')
    worst=mp.mpf(0)
    for b,bs in zip(field.I,cert['embeddingwise_bounds_rational']):
        lambdas=[mp.im(mp.polylog(2,mp.e**(2j*mp.pi*((a*b)%N)/N)))/2 for a in field.I]
        for q,B in zip(cert['rows'],bs):
            actual=abs(sum(x*y for x,y in zip(q,lambdas)))
            assert actual<as_mp(B)+mp.mpf('1e-70')
            worst=max(worst,actual/as_mp(B))
    checks.append({'file':file.name,'exact_endpoint_and_Taylor_checks':True,
                   'det_Q_nonzero':True,'high_precision_all_embedding_sanity_check':True,
                   'largest_observed_actual_to_bound_ratio':str(worst)})
for N in [5,8,12,15,16]:
    field=cache[N]; r=field.r; J=N*int(sp.totient(N))+1
    T=[sum((field.coeff(a,k) for k in range(1,J+1)),field.zero) for a in field.I]
    B=sp.Matrix.hstack(*[sp.Matrix([sp.Rational(v.numerator,v.denominator) for v in coeff_vector(field,a)]) for a in T])
    det=B.det(); assert det!=0
    lam=lambda a: mp.im(mp.polylog(2,mp.exp(2j*mp.pi*(a%N)/N)))/2
    M=mp.matrix([[lam(a*b) for a in field.I] for b in field.I])
    eig=mp.eigsy(M,eigvals_only=True)
    smin=min(abs(e) for e in eig)
    assert smin>mp.mpf(1)/(4*N)
    p=mp.findroot(lambda p:p-(1-p)**r,(mp.mpf('.1'),mp.mpf('.5')))
    eta=-mp.log(p)/2
    structural.append({'N':N,'r':r,'formal_module_exact_check':formal_module_check(N),'norm_Kplus_of_2_minus_T':str(field.psi.eval(2)),
                       'truncation_order':J,'exact_truncation_Q_rank':B.rank(),
                       'exact_truncation_determinant':str(det),
                       'period_matrix_min_singular_value_diagnostic':str(smin),
                       'proven_uniform_lower_bound':str(F(1,4*N)),
                       'max_beta_decay_exponent_diagnostic':str(eta),
                       'optimal_rho_diagnostic':str(r*p/(2*(1+(r-1)*p)))})
lll_checks=[]
lll_file=BASE/'LLL_CERTIFICATES.json'
if lll_file.exists():
    from lattice_refinement import certify
    from global_cyclotomic import construct
    for item in json.loads(lll_file.read_text()):
        field=cache[item['N']]; model=construct(field,item['n'],item['m'])
        cert,score=certify(field,model,item['certificate']['rows'])
        assert cert==item['certificate']
        ll= [mp.im(mp.polylog(2,mp.exp(2j*mp.pi*a/field.N)))/2 for a in field.I]
        for q,bound in zip(cert['rows'],cert['row_bounds_rational']):
            assert abs(sum(x*y for x,y in zip(q,ll)))<=as_mp(bound)+mp.mpf('1e-70')
        lll_checks.append({'N':field.N,'n':item['n'],'m':item['m'],'exact_bound_recalculation':True,'diagnostic_endpoint_check':True})
report={'environment':{'python':platform.python_version(),'sympy':sp.__version__,'numpy':np.__version__,'mpmath':mp.__version__,
                       'mpmath_dps':mp.mp.dps,'rational_isolation_width':'<=1e-65','sqrt_floor_digits':35},
        'finite_certificate_count':len(checks),'checks':checks,'lattice_refinement_checks':lll_checks,'structural_checks':structural,
        'claims_not_made':['Milnor B proved','infinite sequence certified','all-order auxiliary normality','numerical evidence proves irrationality']}
(BASE/'VERIFICATION.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps({'finite_certificate_count':len(checks),'all_passed':True,
                  'structural':[{k:x[k] for k in ['N','r','truncation_order','exact_truncation_Q_rank','norm_Kplus_of_2_minus_T']} for x in structural]},indent=2))
