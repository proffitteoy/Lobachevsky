#!/usr/bin/env python3
"""Small exact identity checks only. All assertions have symbolic proofs in note."""
import json
from math import comb, prod
from pathlib import Path
import sympy as s
x=s.symbols('x')
out=[]
for m in range(7):
    P=[s.legendre(l,2*x-1).expand() for l in range(m+1)]
    rhs=sum((comb(2*m,m-l)-(comb(2*m,m-l-1) if m-l-1>=0 else 0))*P[l] for l in range(m+1))/comb(2*m,m)
    assert s.expand(rhs-x**m)==0
out.append({'test':'Legendre expansion identity','m':'0..6','status':'PASS'})
n,d=3,2
H=s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+1))
Cs=[s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+a+1)) for a in range(d+1)]
Ss=[H.inv()*C for C in Cs]
L=comb(2*n,n)*prod(2*(2*n+2*t-1) for t in range(1,d))
B=s.diag(*[L**int(j>=n-d) for j in range(n)])
for a,S in enumerate(Ss):
    assert all(z.q==1 for z in S*B)
    for j in range(n-d):
        assert S[:,j]==s.eye(n)[:,j+a]
w=[2,1,3]
D=sum((w[a]*s.kronecker_product(Cs[a],Cs[a]) for a in range(d+1)),s.zeros(n*n))
Q=sum((w[a]*s.kronecker_product(Ss[a],Ss[a]) for a in range(d+1)),s.zeros(n*n))
R=Q*s.kronecker_product(B,B)
assert all(z.q==1 for z in R)
assert D==s.kronecker_product(H,H)*Q
E=L**(2*d*n)
assert R.det()==Q.det()*E
assert D.det()==H.det()**(2*n)*Q.det()
out.append({'test':'Continuous W Kronecker and end-column certificate','n':n,'d':d,'weight':w,'L':str(L),'E':str(E),'Qdet':str(Q.det()),'status':'PASS'})

# Fixed 2x2 matrix-valued polynomial weight, no extra scalar clearing.
nv,dv,ell=2,1,2
Hv=s.Matrix(nv,nv,lambda i,j:s.Rational(1,i+j+1))
CV=[s.Matrix(nv,nv,lambda i,j:s.Rational(1,i+j+a+1)) for a in range(dv+1)]
SV=[Hv.inv()*C for C in CV]
WV=[s.Matrix([[3,1],[1,3]]),s.Matrix([[1,1],[1,2]])]
Lv=comb(2*nv,nv)
Bv=s.diag(1,Lv)
Qv=sum((s.kronecker_product(WV[a],SV[a],SV[a]) for a in range(dv+1)),s.zeros(ell*nv*nv))
Dv=sum((s.kronecker_product(WV[a],CV[a],CV[a]) for a in range(dv+1)),s.zeros(ell*nv*nv))
Rv=Qv*s.kronecker_product(s.eye(ell),Bv,Bv)
assert all(z.q==1 for z in Rv)
assert Dv==s.kronecker_product(s.eye(ell),Hv,Hv)*Qv
assert Rv.det()==Qv.det()*Lv**(2*ell*dv*nv)
out.append({'test':'Matrix weight small-column certificate','n':nv,'d':dv,'components':ell,'status':'PASS'})

# The finite cross-block pattern n=Lmax-h+1 with h=2,Lmax=6,n=5.
h,Lmax,n=2,6,5
Dmax=2*h
L=comb(2*n,n)*prod(2*(2*n+2*t-1) for t in range(1,Dmax))
H=s.Matrix(n,n,lambda i,j:s.Rational(1,i+j+1)); Hinv=H.inv()
for b in [0,4,6]:
    for a in range(h+1):
        ux=Hinv*s.Matrix([s.Rational(1,i+b+a+1) for i in range(n)])
        uy=Hinv*s.Matrix([s.Rational(1,i+a+1) for i in range(n)])
        assert all(z.q==1 for z in L*s.kronecker_product(ux,uy))
out.append({'test':'Sparse boundary cross projection single L clearing','h':h,'n':n,'Lmax':Lmax,'status':'PASS'})
res={'status':'PASS','scope':'small exact proof checks, no asymptotic scan','checks':out}
p=Path(__file__).with_name('small_column_certificate_checks.json');p.write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps(res,indent=2))
