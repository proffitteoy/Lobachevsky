#!/usr/bin/env python3
from pathlib import Path
from fractions import Fraction
import hashlib,json,sympy as s
from build_connection import ROOT,k,exact_transfer,Ainf,A1zero
INPUT=ROOT.parent.parent/'pearson-fixed-system/check_pearson_system_independent.py'
source=INPUT.read_text();env={};exec(source.split('# Meromorphic rational identity in x=-iy')[0],env)
stepJ,stepN=env['step_J'],env['step_N'];checks={}
def check(key,x):
    assert x,key
    checks[key]=checks.get(key,0)+1
for d in (2,3,5,8,9,13,21):
    Q,P,H=exact_transfer(d);A=P/Q
    expected=k**2*(k+1)**max(16-2*d,0)*(k+2)**(2*d+1)*(4*k+7)*(4*k+9)/16
    check('exact_denominator',s.expand(Q-expected)==0)
    check('order_and_dimension',H==max(21,2*d+5))
    check('no_homogeneous_boundary_polynomial',Q.subs(k,0)==0)
    Q2,P2,H2=exact_transfer(2);n=2*d-4;eta=min(n,12)
    check('base2_Ore_constant_part',s.expand(Q2.subs(k,k-1)*(k+1)**n-k**eta*Q.subs(k,k-1))==0)
    check('base2_Ore_z_part',all(s.expand(e)==0 for e in (P2*(k+1)**n-(k+1)**eta*P)))
    # All finite-parameter source-free columns checked against the original five-moment implementation.
    for M in (3,5,7):
      for K in (1,2,4):
        dim=2*M+3
        for col in range(3):
          Y=[Fraction(0)]*dim;Y[2+col]=Fraction((M*K)**(4+2*col))
          Y=stepJ(M,K,2*K,Y);Y=stepJ(M,K,2*K+1,Y);Y=stepN(M,K,2*K+2,Y)
          gamma=Fraction(s.prod(4*K+i for i in range(2,6)), M**8*(K+1)**12)*Fraction(K+1,K+2)**(2*d)
          for row,e in enumerate((2,3,4)):
            actual=gamma*Y[e]/(M*(K+1))**(2*e)
            expected=s.cancel(A[row,col]).subs(k,K)
            check('original_Pearson_free_state_column',actual==expected)
for j in range(3):check('asymptotic_exponent_trace_identity',s.trace(Ainf**j*(A1zero+3*Ainf))==0)
l=s.Symbol('L');chi=(l*s.eye(3)-Ainf).det();check('cubic_irreducible',s.Poly(chi,l).is_irreducible)
adj=(l*s.eye(3)-Ainf).adjugate();v=adj[:,0]/adj[0,0]
check('eigenvector_moment_shape',s.rem(s.together(v[2]-v[1]**2).as_numer_denom()[0],chi,l)==0)
u=v[1];f=2*u**3-5*u**2-12*u-1
check('Pearson_cubic_for_moment_root',s.rem(s.together(f).as_numer_denom()[0],chi,l)==0)
check('moment_root_never_zero',s.gcd(s.together(u).as_numer_denom()[0],chi)==1)
check('all_saddles_simple',s.gcd(chi,s.diff(chi,l))==1)
check('ordinary_at_16',(s.eye(3)-Ainf/16).det()==-1556966864)
result={'status':'passed','counts':checks,'total_checks':sum(checks.values()),'input_helper_sha256':hashlib.sha256(source.encode()).hexdigest(),
 'scope':'Exact finite parameter regression plus exact polynomial identities; not a numerical transport certificate or independent audit.'}
(ROOT/'exact-checks.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
