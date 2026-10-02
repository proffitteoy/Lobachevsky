#!/usr/bin/env python3
from pathlib import Path
from fractions import Fraction
import json, hashlib, time
from source_closure import *
checks={}
def check(key,condition):
    assert condition,key
    checks[key]=checks.get(key,0)+1

t0=time.time()
INPUT=ROOT.parents[1]/'pearson-fixed-system/check_pearson_system_independent.py'
source=INPUT.read_text(); env={}
exec(source.split('# Meromorphic rational identity in x=-iy')[0],env)
Jold,Nold=env['step_J'],env['step_N']
# Independent source-column regression against the original complete five-moment code.
for M in (3,4,5,7):
  for K in (1,2,4):
    for r in (1,M-1):
      for d in (2,9):
        T=ray(s.Integer(K),s.Rational(r,M),d)
        for col in range(5):
          Y=[Fraction(0)]*(2*M+3)
          if col<3:Y[2+col]=Fraction((M*K)**(4+2*col))
          elif col==3:Y[4+r]=Fraction(1)
          else:Y[M+3+r]=Fraction(1,M)
          Y=Jold(M,K,2*K,Y);Y=Jold(M,K,2*K+1,Y);Y=Nold(M,K,2*K+2,Y)
          gr=Fraction(gamma_ratio(s.Integer(K),d))/M**8
          observed=[gr*Y[e]/(M*(K+1))**(2*e) for e in (2,3,4)]
          observed += [gr*Y[4+r],M*gr*Y[M+3+r]]
          for row in range(5):check('original_five_moment_columns_all_M',observed[row]==T[row,col])
        tt=tau(s.Integer(K),xi,d)
        check('source_value_transfer',clean(T[3,3]-tt.subs(xi,s.Rational(r,M)))==0)
        check('source_derivative_transfer',clean(T[4,3]-s.diff(tt,xi).subs(xi,s.Rational(r,M)))==0)
        check('source_derivative_diagonal',T[4,4]==T[3,3])
print('original source regressions done',time.time()-t0,flush=True)
# Symbolic k witness, not interpolation.
T=ray(k,s.Rational(1,3),2)
old=json.loads((ROOT.parent/'lobachevsky-actual-saddle-transport-20261002'/'exact_transfer.json').read_text())
A0=s.Matrix([[s.sympify(v,locals={'k':k}) for v in row] for row in old['A0']])
for value in T[:3,:3]-((k+1)/(k+2))**4*A0:check('symbolic_homogeneous_block',clean(value)==0)
B=T[:3,3:]
for value in B:
    num,den=s.fraction(value)
    check('symbolic_source_decay_order',s.degree(num,k)-s.degree(den,k)<=-4)
    fac=s.factor_list(den,k)[1]
    for f,m in fac:
        check('source_denominator_splits_rationally',s.degree(f,k)==1)
        alpha=s.solve(f,k)[0]
        check('source_denominator_root_nonpositive',alpha<=0)
Q=safe_clearer(3,2)
for value in T:check('explicit_all_M_safe_clearer_witness',s.Poly(s.cancel(Q*value),k) is not None)
check('safe_clearer_degree',s.degree(Q,k)==2*2+8*3+32)
(ROOT/'symbolic-ray-d2-xi-one-third.json').write_text(json.dumps({'xi':'1/3','d':2,'entries':[[str(s.factor(v)) for v in T.row(i)]for i in range(5)]},indent=2))
# Symbolic source ODE and parameter derivative, with unreduced order retained.
z=s.Symbol('z'); th=s.Symbol('th'); L=s.Symbol('L')
chi=L**3-385277200*L**2+707092545536*L-17592186044416
check('source_point_not_saddle',chi.subs(L,16)!=0)
for d in (2,3,8,9,21):
    q,p=source_polys(d); n=2*d+16
    check('source_orders',q.degree()==p.degree()==n)
    check('source_leading_coefficients',q.LC()==16 and p.LC()==256)
    check('source_parameter_derivative_strictly_lower',s.degree(s.diff(q.as_expr(),xi),k)<=n-2 and s.degree(s.diff(p.as_expr(),xi),k)<=n-2)
    check('source_zero_boundary',q.eval(-1)==0 and s.diff(q.eval(-1),xi)==0)
    check('source_ratio_identity',clean(p.as_expr()-q.as_expr()*tau(k,xi,d))==0)
    for loc in (s.Rational(1,3),s.Rational(2,5)):
      cc=s.Integer(1)
      for K in range(4):
        nn=s.Integer(K+1)
        C=s.factorial(4*K+1)/(s.factorial(K)**12*(K+1)**(2*d))
        R=s.Integer(1)*s.prod((j*j-xi*xi)**6 for j in range(1,K+1))/s.prod(j*j-xi*xi for j in range(1,2*K+1))
        f=C*R
        Cn=s.factorial(4*nn+1)/(s.factorial(nn)**12*(nn+1)**(2*d))
        Rn=s.prod((j*j-xi*xi)**6 for j in range(1,int(nn)+1))/s.prod(j*j-xi*xi for j in range(1,2*int(nn)+1))
        fn=Cn*Rn
        residual=q.eval(K)*fn-p.eval(K)*f
        check('actual_source_coefficient_equation',residual.subs(xi,loc)==0 or clean(residual.subs(xi,loc))==0)
        check('actual_parameter_derivative_equation',clean(s.diff(residual,xi).subs(xi,loc))==0)
# Safe denominator proof ingredients symbolically checked before specializing xi.
for offset in (0,1):
    a=2*k+offset+1;b=k+1
    J=J_step(k,2*k+offset,xi)
    delta=2*a*(a-b)**6*(a*a-xi*xi)**2
    for val in J:
        check('J_block_explicit_denominator',s.denom(s.cancel(delta*val))==1)
# Verify common denominator includes the audited minimal one for varied all-M,d.
for M in (3,4,7):
  for d in (2,8,9,21):
    Q=safe_clearer(M,d)
    Qd=k*k*(k+1)**max(16-2*d,0)*(k+2)**(2*d+1)*(4*k+7)*(4*k+9)/16
    check('safe_Q_multiple_of_audited_Q',s.denom(s.cancel(Q/Qd))==1)
    H=2*d+8*M+32
    check('safe_Q_degree_formula',s.degree(Q,k)==H)
    check('safe_Q_negative_exceptional_exponent',2*d+3-H<0)
    check('safe_Q_retains_zero_boundary',Q.subs(k,0)==0)
result={'status':'passed','counts':checks,'total_checks':sum(checks.values()),
'input_helper_sha256':hashlib.sha256(source.encode()).hexdigest(),
'chi_at_16':str(chi.subs(L,16)),
'scope':'Author exact construction/regression and symbolic identities; all-parameter proofs are in ACTUAL_FULL_SOURCE_CLOSURE.md. No global pairing is evaluated.'}
(ROOT/'exact-check-results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
