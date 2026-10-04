#!/usr/bin/env python3
"""Exact structural test of the N=12 saturated continuous Schur construction.

This checks polynomial identities, containment degree, all 1-D factors of
Hilbert normalization, and the actual border moments. It does NOT compute
or estimate the full 364-by-364 determinant, its actual denominator, or
an infinite winning subsequence.
"""
from __future__ import annotations
from pathlib import Path
from fractions import Fraction as F
from math import comb, lcm, prod, log
import json
import sympy as sp
from fusion_check import Quad, U12


def coeffs(p:sp.Poly)->list[Quad]:
    out=[]
    for j in range(p.degree()+1):
        z=sp.expand(p.nth(j))
        a=z.coeff(sp.sqrt(3),0);b=z.coeff(sp.sqrt(3),1)
        out.append(Quad(F(int(a.p),int(a.q)),F(int(b.p),int(b.q))))
    return out

def moment(cs:list[Quad],i:int,j:int)->Quad:
    ans=Quad()
    for a,w in enumerate(cs):ans=ans+w.scale(F(1,(a+i+1)*(a+j+1)))
    return ans

def main()->dict:
    t=sp.symbols('t');K=sp.QQ.algebraic_field(sp.sqrt(3));P=lambda x:sp.Poly(x,t,domain=K)
    R=P(-1+3*sp.sqrt(3)*t-t*t);D=P(t**4-t*t+1)
    S0=P(2+3*sp.sqrt(3)*t-t*t-3*sp.sqrt(3)*t**3)
    S=S0+3*D;lam=24
    assert (R*S-P(lam)).rem(D).is_zero
    Z=R*S;W=D*S;J=(R*R*S-lam*R).exquo(D)
    oldP=(P(t**12-1)*R).exquo(D)
    oldW=(P(t**12-1)**2*R*R*S).exquo(D)
    assert oldW==oldP*oldP*W
    assert all(c.a.denominator==c.b.denominator==1 for p in [R,D,S,Z,W,J] for c in coeffs(p))
    M=12;k=1;boundary=[(0,0),(M,0),(0,M)];s=len(boundary)
    n=M*k+Z.degree()+1;w=W.degree()
    assert n==19 and w==8
    # Isometric image of the old interior is oldP(xy)*x^(Mi)y^(Mj).
    assert oldP.degree()+M*(k-1)<n
    assert Z.degree()+M*k<n
    H=sp.Matrix(n,n,lambda i,j:sp.Rational(1,i+j+1));Hinv=H.inv()
    ell=comb(2*n,n)*prod(2*(2*n+2*a-1)for a in range(1,w))
    entry_checks=0;head_checks=0
    for a in range(w+1):
        C=sp.Matrix(n,n,lambda i,j:sp.Rational(1,i+j+a+1));T=Hinv*C
        for i in range(n):
            for j in range(n):
                z=T[i,j]*(ell if j>=n-w else 1)
                assert z.q==1;entry_checks+=1
                if j+a<n:
                    assert T[i,j]==int(i==j+a);head_checks+=1
    # This proves tensor normalization of the entire internal polynomial W.
    cutoff=2*n-1;aa=lcm(*range(1,cutoff+1))**2
    cross_checks=0
    for u,v in boundary:
        for i in range(n):
            for j in range(n):
                c=moment(coeffs(Z),i+u,j+v).scale(aa)
                assert c.a.denominator==c.b.denominator==1;cross_checks+=1
    q=(1,-2);p1=[Quad()];p2=[Quad()]
    for j in range(1,2*M*k+1):
        u=U12[j%12].scale(q[0])+U12[(5*j)%12].scale(q[1])
        p1.append(p1[-1]+u.scale(F(1,j)));p2.append(p2[-1]+u.scale(F(1,j*j)))
    border=[]
    for u,v in boundary:
        row=[]
        for x,y in boundary:
            A=u+x;B=v+y
            fin=p2[A].scale(-1) if A==B else (p1[B]-p1[A]).scale(F(1,B-A))
            c=fin.scale(lam)+moment(coeffs(J),A,B)
            ca=c.scale(aa);assert ca.a.denominator==ca.b.denominator==1
            row.append(c.data())
        border.append(row)
    # Proof of positivity uses 3/4 <= D <= 1, and
    # 3*sqrt(3)*t*(1-t^2) <= 2 on [0,1]. Hence 5/4 <= S_sigma <= 7.
    r=2;Bmax=7
    leading=8*r*M+4*r*w*M*M*log(2)+M*M*r*log(Bmax)
    out={'status':'PASS','scope':'factorized integrality and actual border check, not a determinant evaluation',
         'M':M,'q':q,'old_boundary_order':k,'boundary_dimension':s,'continuous_degree_cutoff':n,
         'internal_dimension':n*n,'full_dimension':n*n+s,
         'R':str(R.as_expr()),'D':str(D.as_expr()),'S':str(S.as_expr()),'lambda':lam,
         'old_internal_polynomial_degree':oldW.degree(),'saturated_weight_degree':w,
         'old_internal_multiplier_degree':oldP.degree(),
         'one_variable_normalization_entries_checked':entry_checks,
         'untruncated_projection_entries_checked':head_checks,
         'actual_cross_entries_cleared':cross_checks,'actual_border_entries_cleared':s*s,
         'ell':str(ell),'border_clearer':str(aa),'border':border,
         'upper_bound_S_all_embeddings':['5/4','7'],
         'crude_complete_denominator_n2_coefficient':leading,
         'inherited_analytic_n2_coefficient':7.4375631867,
         'passes_asymptotic_budget':False,
         'no_claim_that_upper_bound_is_actual_denominator_growth':True}
    Path(__file__).with_name('saturated_schur_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items()if k not in ['border','ell','border_clearer']},ensure_ascii=False,indent=2))
    return out

if __name__=='__main__':main()
