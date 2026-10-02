#!/usr/bin/env python3
"""Exact rational Newton basis and generic cubic-field residue verification."""
import json,sys,hashlib,time
from pathlib import Path
import sympy as s
HERE=Path(__file__).resolve().parent
SRC=HERE.parent/'lobachevsky-actual-saddle-transport-20261002'
sys.path.insert(0,str(SRC))
from build_connection import exact_transfer,Ainf,k
from saddle_frobenius import K,la,c,ident,madd,mscale,mmul,mv,dot,one,zero
start=time.time();dat=json.loads((HERE/'newton_d8.json').read_text())
a=[s.Rational(x)for x in dat['roots']];PN=[s.Matrix([[s.Rational(x)for x in row]for row in mat])for mat in dat['Pnew']]
Q,P,H=exact_transfer(8)
pol=[s.Integer(1)]
for r in a:pol.append(s.expand(pol[-1]*(k-r)))
assert s.expand(pol[-1]-Q.subs(k,k-1))==0
assert (sum((PN[j]*pol[j]for j in range(H+1)),s.zeros(3))-P).applyfunc(s.expand)==s.zeros(3)
T=s.Matrix([[s.Poly(pol[i],k).nth(j)for j in range(H)]for i in range(H)])
assert T.det()==1
for j in range(H):assert s.expand(k*pol[j]-pol[j+1]-a[j]*pol[j])==0
z=s.Symbol('z');L=s.Symbol('L');chi=L**3-385277200*L**2+707092545536*L-17592186044416
lead=s.eye(3)-z*Ainf;det=s.expand(lead.det());adj=lead.adjugate();assert (lead*adj-det*s.eye(3)).applyfunc(s.expand)==s.zeros(3)
# In Q[L]/chi, evaluate the residue of lead^{-1} at z=1/L.
def fpoly(poly,value,var):
 ans=zero
 for coeff in s.Poly(poly,var).all_coeffs():ans=ans*value+c(coeff)
 return ans
res=[[fpoly(adj[i,j],one/la,z)/fpoly(s.diff(det,z),one/la,z)for j in range(3)]for i in range(3)]
A=[[c(Ainf[i,j])for j in range(3)]for i in range(3)];I=ident();AA=mmul(A,A)
Pi=mscale(madd(madd(AA,mscale(A,la-c(385277200))),mscale(I,la**2-c(385277200)*la+c(707092545536))),one/(3*la**2-c(770554400)*la+c(707092545536)))
assert res==mscale(Pi,-one/la)
assert mmul(Pi,Pi)==Pi
assert mmul(A,Pi)==mscale(Pi,la)
for j in range(H):
 pmat=[[c(PN[j][i,k])for k in range(3)]for i in range(3)]
 assert mmul(res,pmat)==mscale(mmul(Pi,pmat),-one/la)
g=la**2-c(383142096)*la+c(726017245184)
v=[one,(c(8588832)*la-c(62226694144))/g,(c(34547984)*la+c(4496293888))/g]
w=[g/(3*la**2-c(770554400)*la+c(707092545536)),(c(26151808)*la+c(320126058496))/(3*la**2-c(770554400)*la+c(707092545536)),(c(17177664)*la-c(124453388288))/(3*la**2-c(770554400)*la+c(707092545536))]
assert mv(A,v)==[la*x for x in v]
assert dot(w,v)==one
assert Pi==[[v[i]*w[j]for j in range(3)]for i in range(3)]
assert s.det(Ainf)!=0
assert s.discriminant(chi,L)!=0
# Strict properness plus matching simple residues certifies the full partial fraction identity.
assert max(s.degree(x,z)for x in adj)<s.degree(det,z)
result={'all_exact_checks_passed':True,'order':H,'dimension':3*H,'newton_basis_determinant':str(T.det()),'leading_determinant':str(det),'cubic_discriminant':str(s.discriminant(chi,L)),'checks':['Exact d=8 Q(theta-1) factorization','Exact reconstruction P(theta)=sum Pnew_j N_j(theta)','Newton recurrence theta N_j=N_(j+1)+a_j N_j','Exact adjugate identity','All 21 lower-block residues in Q[L]/chi equal -Pi(L) Pnew_j/L','Resolvent strictly proper with only three simple poles; residue matching proves complete rational partial-fraction identity','Exact modal eigenvector, dual row, and projector identities']}
(HERE/'exact-basis-checks.json').write_text(json.dumps(result,indent=2));print(json.dumps(result,indent=2))
