#!/usr/bin/env python3
"""Bounded exact example: alternate tail state, same actual boundary source.
This is NOT an alternative value of the original finite tail.
"""
from pathlib import Path
from math import comb,prod,gcd
import json,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parent
inp=ROOT/'inputs/telescoper_e0.json';j=json.loads(inp.read_text());x=s.symbols('m')
P=[s.Poly(s.sympify(v),x) for v in j['P']]
Q=[s.Poly(s.sympify(v),x) for v in j['Q']]
def coeffs(m,a,mod):
 ps=[int(v.eval(m))%mod for v in P];q=sum(int(v.eval(m))*a**i for i,v in enumerate(Q))%mod
 den=prod(4*m-a+i for i in range(1,9))%mod
 assert gcd(den*ps[2],mod)==1
 R=(a-m)*a*q*pow(den,-1,mod)%mod
 return ps,R
def term(m,a):return comb(3*m,a-m)*comb(3*m+a,3*m)
def tail(m,a):return sum(comb(3*m,k-m)*comb(3*m+k,3*m) for k in range(max(a,m),4*m+1))
p=193;mod=p*p;a=64;start=19
actual={m:tail(m,a)%mod for m in range(start,start+6)}
y={start:0,start+1:1};checks=0;rows=[]
for m in range(start,start+4):
 ps,R=coeffs(m,a,mod);t=term(m,a)%mod
 assert t%p and ps[0]%p and ps[2]%p and R%p
 rhs=(-R*t)%mod
 assert sum(ps[i]*actual[m+i] for i in range(3))%mod==rhs;checks+=1
 y[m+2]=(rhs-ps[0]*y[m]-ps[1]*y[m+1])*pow(ps[2],-1,mod)%mod
 assert sum(ps[i]*y[m+i] for i in range(3))%mod==rhs;checks+=1
 assert sum(ps[i]*(y[m+i]-actual[m+i]) for i in range(3))%mod==0;checks+=1
 rows.append({'m':m,'P_mod_p2':ps,'R_mod_p2':R,'actual_boundary_term_mod_p2':t,'common_inhomogeneous_rhs':rhs,'actual_tail_mod_p2':actual[m],'prescribed_tail_mod_p2':y[m]})
assert actual[19]==818 and actual[19]%p==46 and y[19]==0;checks+=1
out={'status':'PASS','source_sha256':hashlib.sha256(inp.read_bytes()).hexdigest(),'parameters':{'M':18,'first_active_index':3,'m':start,'p':p,'a':a,'modulus':mod},'assertions':checks,'rows':rows,'actual_tail_sequence':[actual[m] for m in sorted(actual)],'prescribed_tail_sequence':[y[m] for m in sorted(y)],'scope':'A different recurrence solution with the exact same original boundary source. It does not satisfy the defining terminal/finite-sum normalization and is not an actual anomaly claim.'}
(ROOT/'prescribed-source-zero-result.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
