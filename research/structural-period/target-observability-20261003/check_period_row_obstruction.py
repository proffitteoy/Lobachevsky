#!/usr/bin/env python3
"""Exact algebraic checks of the stated row-annihilator and integer-word gaps.
The small representation is a formal countermodel, not a Lobachevsky example.
"""
from pathlib import Path
import hashlib,json,sympy as s
checks=0
def check(x):
 global checks
 assert x
 checks+=1

# Arbitrary invertible matrices preserving H have this block pattern.
a,b,c,d,p,q,r,A,B,C,D,P,Q,R=s.symbols('a b c d p q r A B C D P Q R')
G=s.Matrix([[a,b,p],[c,d,q],[0,0,r]])
F=s.Matrix([[A,B,P],[C,D,Q],[0,0,R]])
E=s.diag(0,0,1)
check((F*E*G)[:,:2]==s.zeros(3,2))
check((F*G)[2,:2]==s.zeros(1,2))

t,n,tau=s.symbols('t n tau')
bb=s.Matrix([1,0,0]);h=s.Matrix([0,1,0]);ee=s.Matrix([0,0,1])
ellB=s.Matrix([[1,0,1]]);ell1=s.Matrix([[0,1,tau]])
T=s.eye(3)-2*E;TB=s.eye(3)+h*ellB;T1=s.eye(3)+bb*ell1
T0=s.Matrix([[1,1,0],[0,1,0],[0,0,1]])
v=ee-bb
check(E*E==E);check(T*T==s.eye(3))
for g in [T,TB,T1,T0,TB.inv(),T1.inv(),T0.inv()]:
 check(g[2,:2]==s.zeros(1,2))
 check(E*g*bb==s.zeros(3,1))
check((ellB*v)[0]==0)
check((ellB*E*v)[0]==1)
check(-(ellB*(v+t*bb))[0]==-t)
K=T*TB*T*TB.inv()
check(K==s.eye(3)-2*h*ellB*E)
check((K-s.eye(3))**2==s.zeros(3))
Kn=s.eye(3)+n*(K-s.eye(3))
check((ellB*Kn*v)[0]==0)
check((ell1*Kn*v)[0]==tau-2*n)
check(s.solve((ell1*Kn*v)[0].subs(tau,1),n)==[s.Rational(1,2)])
check(s.solve((ell1*Kn*v)[0].subs(tau,2),n)==[s.Integer(1)])
# Scalar restoration sign after T16 under zero initial B row.
M,U,CB=s.symbols('M U CB',nonzero=True)
check(s.simplify((-M*U/2)*(-2*CB)/(2*s.pi*s.I)-M*U*CB/(2*s.pi*s.I))==0)
out={'status':'PASS','exact_assertions':checks,'scope':'Block-pattern all-word proof QA, formal integer-word countermodel and scalar sign; no original-period counterexample.',
 'sympy':s.__version__,'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
Path(__file__).with_name('period-row-exact-checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
