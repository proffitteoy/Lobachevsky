#!/usr/bin/env python3
"""Exact local proof checks; no parameter search and no period relation assumed."""
import json
from pathlib import Path
from math import comb,lcm,prod
import sympy as s
x,y=s.symbols('x y')
t=x*y
# M=4, h=2, K=Q; one source G=1/(1+t^2), C=2.
# Boundary k=0 is sufficient to test the block identities cheaply.
n,d,m,C=3,4,2,2
H=s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+1))
HH=s.kronecker_product(H,H)
Hb=s.kronecker_product(HH,s.eye(m))
R=1+t*t
W=s.Matrix([[C*R*R,R],[R,C*R*R]])
V=s.Matrix([[C*R,1],[1,C*R]])
inds=[(i,j,c) for i in range(n) for j in range(n) for c in range(m)]
def moment(p):
    return sum(cc/s.Integer((a+1)*(b+1)) for (a,b),cc in s.Poly(s.expand(p),x,y).terms())
D=s.Matrix(len(inds),len(inds),lambda a,b:moment(x**(inds[a][0]+inds[b][0])*y**(inds[a][1]+inds[b][1])*W[inds[a][2],inds[b][2]]))
Q=Hb.inv()*D
# Here n<d, use a direct one-column projection certificate rather than
# the asymptotic d-tail formula, whose stated range is n>=d.
clear=[]
for j in range(n):
    clear.append(lcm(*[comb(2*(j+a),j+a) for a in range(d+1) if j+a>=n]))
Tb=s.diag(*[clear[i]*clear[j] for i,j,c in inds])
RR=Q*Tb
assert all(z.q==1 for z in RR)
U=RR.det(method='domain-ge')
a=s.Integer(lcm(*range(1,2*n)))**2
records=[]
for q in (1,-3):
    v=s.Matrix([1,q])
    cross=s.Matrix([moment(x**i*y**j*(V*v)[c]) for i,j,c in inds])
    beta=Hb.inv()*cross
    assert all(z.q==1 for z in beta)
    AB=s.Matrix([[C*(1+q*q)]])
    full=AB.row_join(cross.T).col_join(cross.row_join(D))
    gamma=full.det(method='domain-ge'); delta=D.det(method='domain-ge')
    b=s.cancel(gamma/delta)
    normal=AB.row_join(cross.T).col_join(beta.row_join(Q))
    fullint=s.diag(a,*([1]*len(inds)))*normal*s.diag(1,*list(Tb.diagonal()))
    assert all(z.q==1 for z in fullint)
    Z=fullint.det(method='domain-ge')
    assert s.cancel(b-Z/(a*U))==0
    assert s.denom(b) and s.Integer(a*U)%s.denom(b)==0
    records.append({'q':q,'b':str(b),'degree_bound':2,'quotient_identity':True,'fixed_clearer_divisibility':True})
# v^T rho v verifies exact period coefficient 2q without a numerical period.
g,q=s.symbols('g q')
v=s.Matrix([1,q]); rho=s.Matrix([[C,g],[g,C]])
assert s.expand((v.T*rho*v)[0]-C*(1+q*q)-2*q*g)==0
out={'status':'PASS','scope':'Fixed M4 k0 algebraic block identities only; no relation or asymptotic budget asserted','dimension':len(inds)+1,'fixed_clearer':str(a*U),'cases':records}
Path(__file__).with_name('vector_density_lift_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out))
