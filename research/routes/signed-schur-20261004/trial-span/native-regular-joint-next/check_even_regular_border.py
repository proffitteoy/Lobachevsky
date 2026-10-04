#!/usr/bin/env python3
"""Single deliberate even-D/inert-place fixture, not a parameter or rank scan."""
import os,time,json
from pathlib import Path
import sympy as s
start=time.time()
X,Y,v,t,u=s.symbols('X Y v t u');z=s.sqrt(3);p=43;alpha=s.Rational(1,6);D=2

def P(M,j):
    ang=sum(c*v**ij[0]*(1-t)**(2*j-ij[0]) for ij,c in s.Poly(s.legendre(2*j,v),v).terms())
    vt=s.expand(ang*s.jacobi(M-2*j,4*j+1,alpha-1,2*t-1))
    return s.expand(vt.subs({v:X-Y,t:X*Y}))
def boundary(f):return s.expand(sum(c*(-1)**min(i,j)*X**(i-min(i,j))*Y**(j-min(i,j)) for (i,j),c in s.Poly(f,X,Y).terms()))
def quotient(f):
    qq,rem=s.div(s.Poly(boundary(f)-f,X,Y),s.Poly(1+X*Y,X,Y));assert rem.is_zero
    return qq.as_expr()
def rm(c):
    c=s.expand(c);a=c.coeff(z,0);b=c.coeff(z,1);assert s.expand(c-a-b*z)==0
    def md(a):
        a=s.Rational(a);assert int(a.q)%p
        return int(a.p)%p*pow(int(a.q)%p,-1,p)%p
    return (md(a),md(b))
def add(a,b):return ((a[0]+b[0])%p,(a[1]+b[1])%p)
def neg(a):return ((-a[0])%p,(-a[1])%p)
def mul(a,b):return ((a[0]*b[0]+3*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
def inv(a):
    norm=(a[0]*a[0]-3*a[1]*a[1])%p;assert norm
    ni=pow(norm,-1,p);return (a[0]*ni%p,-a[1]*ni%p)
def sumring(aa):
    q=(0,0)
    for a in aa:q=add(q,a)
    return q
def mm(A,B):return [[sumring(mul(A[i][k],B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def tr(A):return list(map(list,zip(*A)))
def inverse2(A):
    d=add(mul(A[0][0],A[1][1]),neg(mul(A[0][1],A[1][0])));di=inv(d)
    I=[[mul(di,A[1][1]),mul(di,neg(A[0][1]))],[mul(di,neg(A[1][0])),mul(di,A[0][0])]]
    assert mm(A,I)==[[(1,0),(0,0)],[(0,0),(1,0)]]
    assert mm(I,A)==[[(1,0),(0,0)],[(0,0),(1,0)]]
    return I
Rp=s.div(1+u**6,1-z*u+u*u,u,extension=z);Rm=s.div(1+u**6,1+z*u+u*u,u,extension=z);assert Rp[1]==Rm[1]==0
W1=s.Poly(s.expand(Rp[0]+2*u**6*Rm[0]),u);W2=s.Poly(s.expand((1+u**6)*W1.as_expr()),u)
def moment(F,W):return s.expand(sum(c*w/s.Integer(6*i+r+1)/s.Integer(6*j+r+1) for (i,j),c in s.Poly(F,X,Y).terms() for (r,),w in W.terms()))
def al(j,zz):
    a,b=s.Integer(0),s.Integer(1)
    for _ in range(j):a,b=b,s.expand(zz*b-a)
    return a
def harmonic(n,e,zz):return s.expand(sum(al(j,zz)/s.Integer(j)**e for j in range(1,n+1)))
def finite(a,b,shift,zz):
    eps=1 if shift==0 else -1
    return -eps*harmonic(a+shift,2,zz) if a==b else eps*(harmonic(b+shift,1,zz)-harmonic(a+shift,1,zz))/(b-a)
def base(F):return s.expand(sum(c*(finite(6*i,6*j,0,z)+2*finite(6*i,6*j,6,-z)) for (i,j),c in s.Poly(F,X,Y).terms()))
bs=[s.Integer(1),X**2+Y**2];qs=[quotient(P(2,j)) for j in range(2)]
B=[[rm(base(s.expand(a*b))) for b in bs] for a in bs]
E=[[rm(moment(s.expand(q*b),W1)) for b in bs] for q in qs]
G=[[rm(moment(s.expand(q*r),W2)) for r in qs] for q in qs]
Gi=inverse2(G);feedback=mm(mm(tr(E),Gi),E)
S=[[add(B[i][j],neg(feedback[i][j])) for j in range(2)] for i in range(2)];Si=inverse2(S)
assert pow(3,(p-1)//2,p)==p-1
# Verify the factorization of the complete border from its small blocks.
Z=[[(0,0)]*2 for _ in range(2)];I=[[(1,0),(0,0)],[(0,0),(1,0)]]
def block(A,B,C,D):return [a+b for a,b in zip(A,B)]+[c+d for c,d in zip(C,D)]
L=block(I,mm(tr(E),Gi),Z,I);diag=block(S,Z,Z,G);Rt=block(I,Z,mm(Gi,E),I)
assert mm(mm(L,diag),Rt)==block(B,tr(E),E,G)
# The single true active boundary and original high column.
qhigh=quotient(P(4,2));H0=rm(s.Poly(s.expand((1+X*Y)*(1+2*X*Y)*qhigh*qhigh),X,Y).coeff_monomial(X**7*Y**7));H0i=inv(H0);assert mul(H0,H0i)==(1,0)
Ractive=rm(p*base(s.expand((X**4+Y**4)**2)));Ractivei=inv(Ractive);assert mul(Ractive,Ractivei)==(1,0)
out={'fixture':{'k':2,'r':1,'p':43,'D':2,'source_q':[1,-2],'place':'inert; F_43[sqrt(3)]'},'basis':'1,sqrt(3)','B':B,'E':E,'G':G,'G_inverse':Gi,'boundary_Schur':S,'boundary_Schur_inverse':Si,'active_boundary_R':Ractive,'active_boundary_R_inverse':Ractivei,'high_H0':H0,'high_H0_inverse':H0i,'full_border_factorization_verified':True,'conclusion':'The true even-D regular border is a unit at the inert place. No parity/inert-place automatic next plus layer. No positive-density assertion.','largest_inverse_size':2,'no_prime_rank_or_determinant_scan':True,'core_affinity':sorted(os.sched_getaffinity(0)),'seconds':time.time()-start}
Path(__file__).with_name('EVEN_REGULAR_BORDER_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
