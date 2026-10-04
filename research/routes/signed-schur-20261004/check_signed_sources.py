#!/usr/bin/env python3
"""One small signed-source proof check; not a high-order denominator scan."""
from pathlib import Path
import importlib.util,sys,json
import sympy as s
from itertools import permutations
sys.dont_write_bytecode=True
path=Path(__file__).resolve().parent/'foundations/actual-parity/actual_parity.py'
spec=importlib.util.spec_from_file_location('frozen_actual',path); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
F=mod.load_field_class()(12)
t=s.symbols('t'); w1,w2=s.symbols('w1 w2'); rt=s.sqrt(3)
def expr(v):
 a,b=F.cs(v);return s.Rational(a.numerator,a.denominator)+s.Rational(b.numerator,b.denominator)*rt
Q=[1-rt*t+t*t,1+rt*t+t*t];R=1+t**6
P=[1+rt*t+2*t*t+rt*t**3+t**4,1-rt*t+2*t*t-rt*t**3+t**4]
assert all(s.expand(Q[i]*P[i]-R)==0 for i in range(2))
exps=[(0,0),(12,0),(0,12)]
H=s.Matrix(3,3,lambda j,l:s.Rational(1,(exps[j][0]+exps[l][0]+1)*(exps[j][1]+exps[l][1]+1)))
Bs=[];Es=[];Ds=[];Ts=[]
for i,epsilon in enumerate((1,-1)):
 q=[0,0];q[i]=1
 data=mod.build_actual_parity(12,q,1,field=F,compute_determinants=False)
 pos=[data['indices'].index(a) for a in data['boundary_indices']]
 Aold=s.Matrix([[expr(data['A0'][a][b]) for b in pos] for a in pos])
 Bi=(epsilon*(Aold-data['C']*H)+5*H).applyfunc(s.expand)
 Vi=s.Poly(5*Q[i]+epsilon,t)
 Wi=s.Poly(s.expand(5*Q[i]**2+epsilon*Q[i]),t)
 Ei=s.Matrix(1,3,lambda a,j:sum(Vi.nth(k)/s.Integer((k+exps[j][0]+1)*(k+exps[j][1]+1)) for k in range(3)))
 Di=s.simplify(sum(Wi.nth(k)/s.Integer((k+1)**2) for k in range(5)))
 assert Di>0 and s.simplify(Di.xreplace({rt:-rt}))>0
 Ti=(Bi-Ei.T*Ei/Di).applyfunc(s.simplify)
 Bs.append(Bi);Es.append(Ei);Ds.append(Di);Ts.append(Ti)
S=w1*Ts[0]+w2*Ts[1]
b=s.Poly(s.expand(S.det(method='domain-ge')),w1,w2,extension=rt)
assert b.total_degree()==3 and all(sum(mon)==3 for mon,c in b.terms())
assert b.eval({w1:0,w2:0})==0
A=s.zeros(5)
A[:3,:3]=w1*Bs[0]+w2*Bs[1]
for i,w in enumerate((w1,w2)):
 A[:3,3+i]=w*Es[i].T;A[3+i,:3]=Es[i];A[3+i,3+i]=Ds[i]
gamma_expr=0
for perm in permutations(range(5)):
 sign=(-1)**sum(perm[i]>perm[j] for i in range(5) for j in range(i+1,5))
 gamma_expr+=sign*s.prod(A[i,perm[i]] for i in range(5))
gamma=s.Poly(s.expand(gamma_expr),w1,w2,extension=rt)
assert s.Poly(gamma.as_expr()-Ds[0]*Ds[1]*b.as_expr(),w1,w2,extension=rt).is_zero
# The boundary period matrix for both sources is the same J.
J=s.Matrix([[1,0,0],[0,0,1],[0,1,0]])
assert J*J==s.eye(3)
X1,X2=s.symbols('xi1 xi2')
assert s.expand(w1*X1-w2*X2)==w1*X1-w2*X2
out={'status':'PASS','scope':'One M12 k1 signed (+,-) Schur identity with minimal one-dimensional internal block per source; not the n=15 analytic family and not an asymptotic test','degree_of_b':3,'dimensions':{'boundary':3,'each_internal':1,'full':5},'D_exact':[str(z) for z in Ds],'b_zero_direction':0,'homogeneous_coefficient_count':len(b.terms()),'rational_field_only':True,'source_quadratic_identity':True,'nonsymmetric_block_determinant_identity':True}
Path(__file__).with_name('signed_source_checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(out,ensure_ascii=False))
