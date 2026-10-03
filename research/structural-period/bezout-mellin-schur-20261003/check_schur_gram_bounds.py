#!/usr/bin/env python3
"""Exact quotient certificates, including all normalizer primes."""
from pathlib import Path
from fractions import Fraction as F
import json
import sympy as s
from check_mellin_m0_cauchy import Field,make_mellin,coefficients,cost,fl
ROOT=Path(__file__).resolve().parent

def ref(M,n):
    d=n+1;C=s.Matrix(d,d,lambda i,j:s.Rational(1,1+M*(i+j)));CI=C.inv()
    inds=[(i,j)for i in range(d)for j in range(d)]
    U=s.Matrix(d*d,2*n+1,lambda a,b:int(inds[a][0]-inds[a][1]==b-n))
    T=U.T*s.kronecker_product(CI,CI)*U
    detT=T.det();theta=s.trace(T);detH=C.det()**(2*d)
    ii=[(i,j)for i in range(n)for j in range(n)]
    D=s.Matrix(n*n,n*n,lambda a,b:sum(s.Rational(w,(1+M*(ii[a][0]+ii[b][0]+k))*(1+M*(ii[a][1]+ii[b][1]+k)))for k,w in [(0,1),(1,-2),(2,1)]))
    assert D.det()==detH*detT
    return F(detT),F(theta),F(detH),F(D.det())

def main():
    out=[]
    for M,n in [(8,1),(8,2),(8,3),(12,1),(12,2)]:
        q=[1,-2];C=Field(M);obj=make_mellin(C,q,n,0)
        g=C.det(obj['H']);delta=C.det(obj['interior']);b=g/delta
        J=cost(C,g,delta);norm_delta=abs(F(C.mulmat(delta).det()));Nd=J*norm_delta
        assert Nd.denominator==1
        assert int(C.denominator(b)['ideal_denominator_norm'])==Nd
        Zstar=C.polybound(coefficients(C,obj['regularizer']['Z']));lam=obj['period_coefficient'];Q=sum(map(abs,q))
        A=Zstar*F(M**3*Q,64);N=(n+1)**2;s0=2*n+1;t0=n*n
        detT,theta,detH,detD=ref(M,n)
        B=A**s0/detT;Cbound=(A+lam*C.h*Q*theta)**s0/detT
        cert=Nd*B*Cbound**(C.r-1)
        fullB=detH*A**N;fullC=detH*A**(N-s0)*(A+lam*C.h*Q*theta)**s0
        full=J*fullB*fullC**(C.r-1)
        ratio=norm_delta/(A**(C.r*t0)*detD**C.r)
        assert cert/full==ratio and ratio<=1
        for a,bcoef,target in [(C.cs(b)[0],C.cs(b)[1],Cbound),(C.cs(delta)[0],C.cs(delta)[1],A**t0*detD)]:
            root_sum=-int(C.psi.nth(1));z=C.rat(a)+C.rat(bcoef)*C.t;other=C.rat(a+bcoef*root_sum)-C.rat(bcoef)*C.t
            for v in [z,other]:
                assert C.sign(C.rat(target)-v)>=0
                assert C.sign(C.rat(target)+v)>=0
        row={'M':M,'q':q,'n':n,'m':0,'true_quotient_denominator_norm':str(Nd),'reference_boundary_inverse_determinant':str(detT),
             'reference_internal_determinant':str(detD),'relation_quotient_bound':str(B),'all_embedding_quotient_bound':str(Cbound),
             'exact_ratio_to_full_gram':str(ratio),'log_full_gram_certificate':fl(full),'log_quotient_certificate':fl(cert),
             'log_improvement':fl(ratio),'passes':cert<1}
        out.append(row);print(M,n,'full/quotient log',fl(full),fl(cert),'improvement',fl(ratio),flush=True)
    (ROOT/'mellin-schur-bound-results.json').write_text(json.dumps({'status':'PASS','scope':'Five exact original-object checks, actual quotient ideal includes every numerator/normalizer prime; no asymptotic winning bound asserted','rows':out},indent=2)+'\n')

if __name__=='__main__':main()
