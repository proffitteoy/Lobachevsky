#!/usr/bin/env python3
"""Full determinant shift and rational Jacobi reference bounds, exact only."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,prod
import json
import sympy as s
from check_mellin_m0_cauchy import Field,make_mellin,coefficients,cost,fl
ROOT=Path(__file__).resolve().parent

def reference(M,n):
    d=n+1;C=s.Matrix(d,d,lambda i,j:s.Rational(1,1+M*(i+j)));HI=s.kronecker_product(C.inv(),C.inv())
    inds=[(i,j)for i in range(d)for j in range(d)]
    U=s.Matrix(d*d,2*n+1,lambda a,b:int(inds[a][0]-inds[a][1]==b-n));T=U.T*HI*U
    Hdet=C.det()**(2*d);detT=T.det()
    Csmall=C[:n,:n]
    J=s.Matrix(n,n,lambda i,j:s.Rational(1,1+M*(i+j))-s.Rational(2,1+M*(i+j+1))+s.Rational(1,1+M*(i+j+2)))
    alpha=s.Rational(1,M)
    R=s.Rational(factorial(n)*factorial(n+1),1)/prod(alpha+n+j for j in range(n))/prod(alpha+n+1+j for j in range(n))
    assert J.det()==Csmall.det()*R
    lower=J.det()**(2*n)/Hdet;upper=Csmall.det()**(2*n)/Hdet
    assert lower<=detT<=upper
    return T,F(detT),F(lower),F(upper)

def main():
    rows=[]
    for M,n in [(8,1),(8,2),(8,3),(12,1),(12,2)]:
        C=Field(M);q=[1,-2];obj=make_mellin(C,q,n,0);g=C.det(obj['H']);delta=C.det(obj['interior']);b=g/delta
        Nd=cost(C,g,delta)*abs(F(C.mulmat(delta).det()));assert Nd.denominator==1
        Z=C.polybound(coefficients(C,obj['regularizer']['Z']));A=Z*F(M**3*sum(map(abs,q)),64)
        c0=F(obj['period_coefficient']*C.h*sum(map(abs,q)));s0=2*n+1
        T,detT,lower,upper=reference(M,n);theta=F(s.trace(T))
        B=A**s0/detT
        shifted=s.eye(s0)*s.Rational(A.numerator,A.denominator)+T*s.Rational(c0.numerator,c0.denominator)
        sharp=F(shifted.det())/detT
        cheap=(A+c0)*prod(c0+A/F(2*M*j+1)for j in range(1,n+1))**2
        trace=(A+c0*theta)**s0/detT
        assert sharp<=cheap and sharp<=trace
        a,bc=C.cs(b);summ=-int(C.psi.nth(1));conj=C.rat(a+bc*summ)-C.rat(bc)*C.t
        for z in [b,conj]:
            assert C.sign(C.rat(sharp)-z)>=0 and C.sign(C.rat(sharp)+z)>=0
        cert=Nd*B*sharp**(C.r-1);old=Nd*B*trace**(C.r-1)
        rows.append({'M':M,'q':q,'n':n,'m':0,'true_quotient_denominator_norm':str(Nd),'relation_bound':str(B),
                     'sharp_all_embedding_bound':str(sharp),'cheap_all_embedding_bound':str(cheap),
                     'reference_T_determinant':str(detT),'jacobi_T_lower':str(lower),'hilbert_T_upper':str(upper),
                     'log_trace_quotient_certificate':fl(old),'log_sharp_certificate':fl(cert),'log_improvement':fl(cert/old),'passes':cert<1})
        print(M,n,'trace/sharp log',fl(old),fl(cert),'improvement',fl(cert/old),flush=True)
    (ROOT/'mellin-schur-determinant-results.json').write_text(json.dumps({'status':'PASS','scope':'Five original-object exact cases; full quotient denominators retained; reference Jacobi determinant formulas and both real embedding bounds verified; no claimed winning order','rows':rows},indent=2)+'\n')

if __name__=='__main__':main()
