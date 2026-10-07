#!/usr/bin/env python3
"""Replay the exact data, including rational root isolation/sign certificates.
This is an arithmetic verifier, not a formal proof checker for the report.
"""
from pathlib import Path
from fractions import Fraction as F
import json
from math import comb
import sympy as sp
import volume_general as v
root=Path(__file__).resolve().parent
ranks=json.loads((root/'rank_certificates.json').read_text())
checked=0
for c in ranks['certificates']:
    N=c['N']; _,_,I=v.conductor(N)
    rec=v.rank_certificate([v.ncot_column(N,a) for a in I],c['prime'])
    assert sp.isprime(c['prime'])
    assert rec['rank']==c['expected_rank']==len(I)
    assert rec['minor_rows']==c['minor_rows'] and rec['minor_determinant_mod_p']==c['minor_determinant_mod_p']
    checked+=1
ks=json.loads((root/'kernel_certificates.json').read_text())
for c in ks['identities']:
    P,P2=v.kernel(c['N'],c['q'])
    assert P2!=[0] and max(i for i,x in enumerate(P) if x!=[0])==c['degree']
roots_verified=set(); signs=0
for c in ks['positive_certificates']+ks['inconclusive_certificates']:
    N=c['N']; P,P2=v.kernel(N,c['q']); assert P==c['P_coefficients_in_t'] and P2==c['P_at_2_in_t']
    _,psi,_=v.conductor(N)
    shifted=[]
    for j in range(len(P)):
        coeff=[0]
        for k in range(j,len(P)):
            coeff=v.add(coeff,v.scale(P[k],comb(k,j)*2**(k-j)))
        shifted.append(coeff)
    assert shifted==c['P_shifted_coefficients_in_t']
    assert len(shifted)==len(c['coefficient_sign_certificates'])
    poly=sp.Poly(sum(a*v.X**i for i,a in enumerate(psi)),v.X)
    for p,cert in zip(c['P_shifted_coefficients_in_t'],c['coefficient_sign_certificates']):
        sg=cert['sign']
        if sg==0: assert v.trim(p)==[0]; signs+=1; continue
        ab=tuple(F(x) for x in cert['root_interval']); key=(N,ab)
        if key not in roots_verified:
            a,b=[sp.Rational(x.numerator,x.denominator) for x in ab]
            if a==b: assert poly.eval(a)==0
            else: assert poly.count_roots(a,b)==1 and poly.eval(a)!=0 and poly.eval(b)!=0
            if b<2: assert poly.count_roots(b,2)==0
            roots_verified.add(key)
        lo,hi=v.interval_eval(p,ab)
        assert [v.fs(lo),v.fs(hi)]==cert['interval']
        assert (lo>0 if sg==1 else hi<0); signs+=1
    actual={z['sign'] for z in c['coefficient_sign_certificates'] if z['sign']}
    assert c['volume_sign_certified']==(next(iter(actual)) if len(actual)==1 else None)
    if c['status']=='inconclusive':
        assert c['coefficient_sign_certificates'][0]['sign']==1
        last=max(i for i,p in enumerate(shifted) if v.trim(p)!=[0])
        assert c['coefficient_sign_certificates'][last]['sign']==-1
print(json.dumps({'verified':'exact arithmetic evidence, NOT the general conjecture',
 'rank_certificates':checked,'kernel_identities':len(ks['identities']),
 'algebraic_coefficient_sign_certificates':signs,'isolating_intervals':len(roots_verified)},ensure_ascii=False,indent=2))
