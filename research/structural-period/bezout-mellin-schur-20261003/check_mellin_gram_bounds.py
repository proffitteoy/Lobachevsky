#!/usr/bin/env python3
"""Exact positive-reference Gram certificate for the original m=0 family."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,prod
import json
import sympy as s
from check_mellin_m0_cauchy import Field,make_mellin,coefficients,cost,fl
ROOT=Path(__file__).resolve().parent

def reference(M,n):
    d=n+1;C=s.Matrix(d,d,lambda i,j:s.Rational(1,1+M*(i+j)))
    det=M**(d*(d-1))*prod(factorial(i)for i in range(d))**2
    det=s.Rational(det,prod(1+M*(i+j)for i in range(d)for j in range(d)))
    assert C.det()==det
    inverse=C.inv()
    for i in range(d):
        for j in range(d):
            a=prod(1+M*(i+k)for k in range(d))*prod(1+M*(j+k)for k in range(d))
            b=(1+M*(i+j))*M**(2*n)*factorial(i)*factorial(n-i)*factorial(j)*factorial(n-j)
            assert inverse[i,j]==s.Rational((-1)**(i+j)*a,b)
    H=s.kronecker_product(C,C);HI=s.kronecker_product(inverse,inverse)
    inds=[(i,j)for i in range(d)for j in range(d)]
    U=s.Matrix(d*d,2*n+1,lambda a,b:int(inds[a][0]-inds[a][1]==b-n))
    J=s.Matrix(2*n+1,2*n+1,lambda a,b:int(a+b==2*n))
    E=s.Matrix(d*d,d*d,lambda a,b:int(inds[a][0]+inds[b][0]==inds[a][1]+inds[b][1]))
    assert U*J*U.T==E and J*J==s.eye(2*n+1)
    Theta=s.trace(U.T*HI*U)
    assert Theta>0
    return F(det**(2*d)),F(Theta)

def main():
    out=[]
    for M,n in [(8,1),(8,2),(8,3),(12,1),(12,2)]:
        q=[1,-2];C=Field(M);obj=make_mellin(C,q,n,0)
        gamma=C.det(obj['H']);delta=C.det(obj['interior']);J=cost(C,gamma,delta)
        Zstar=C.polybound(coefficients(C,obj['regularizer']['Z']));lam=obj['period_coefficient'];Q=sum(map(abs,q))
        N=(n+1)**2;s0=2*n+1
        density=F(M**3*Q,64)*Zstar
        DH,Theta=reference(M,n)
        B=DH*density**N
        Cbound=DH*density**(N-s0)*(density+lam*C.h*Q*Theta)**s0
        # All embeddings of the algebraic determinant, without assuming a period relation.
        a,b=C.cs(gamma);root_sum=-int(C.psi.nth(1));conjugate=C.rat(a+b*root_sum)-C.rat(b)*C.t
        for v in [gamma,conjugate]:
            assert C.sign(C.rat(Cbound)-v)>=0
            assert C.sign(C.rat(Cbound)+v)>=0
        new=J*B*Cbound**(C.r-1);old=J*obj['aid']*obj['other']**(C.r-1)
        row={'M':M,'q':q,'n':n,'m':0,'reference_determinant':str(DH),'Theta':str(Theta),'density_upper':str(density),
             'new_relation_bound':str(B),'new_all_embedding_bound':str(Cbound),
             'log_old_certificate':fl(old),'log_new_certificate':fl(new),'log_ratio':fl(new/old),
             'improved_finite_case':new<old,'new_passes':new<1}
        out.append(row);print(M,n,'old/new log',fl(old),fl(new),'ratio log',fl(new/old),flush=True)
    (ROOT/'mellin-gram-bound-results.json').write_text(json.dumps({'status':'PASS','scope':'Five bounded exact comparisons; relation bound is conditional on the original single relation; all-embedding bound checked exactly in both real embeddings; no winning asymptotic claimed','rows':out},indent=2)+'\n')

if __name__=='__main__':main()
