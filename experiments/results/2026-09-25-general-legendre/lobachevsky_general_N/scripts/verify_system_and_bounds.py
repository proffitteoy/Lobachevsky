#!/usr/bin/env python3
"""Exact checks for the all-N Legendre system, moment and ideal formulas.
These checks accompany proofs; none asserts a real-period independence result.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import comb, lcm, gcd, log, sqrt
from itertools import product
from pathlib import Path
import json
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ
from verify_general import Field, approx, weights, dot, denominator_norm

OUT=Path(__file__).resolve().parents[1]/'results'
MS=(6,8,10,14,16,18,20,22,24,26,28,30,32)

def mul_dual(a,b):return (a[0]*b[0],a[0]*b[1]+a[1]*b[0])
def moment_dual(d,s):
    p=(F(1),F(0));q=(s,F(1))
    for j in range(1,d+1):
        p=mul_dual(p,(j-s,F(-1)))
        q=mul_dual(q,(j+s,F(1)))
    return p[0]/q[0],(p[1]*q[0]-p[0]*q[1])/(q[0]*q[0])

def kernel_moment(M,d,v):
    h=M//2;ws=weights('legendre',d)
    direct=sum((F((-1)**j*w,(h*j+v)**2) for j,w in enumerate(ws)),F(0))
    _,dv=moment_dual(d,F(v,h))
    closed=F(1,2*v*v)-dv/F(2*h*h)
    assert direct==closed and direct>0
    A=sum(ws);delta=F(M*M,16)*closed/A
    return direct,delta

def ode_checks():
    # Verify the central-binomial differential system as coefficient identities.
    out=[];D=12
    for M in MS:
        K=Field(M);h=K.h;r=K.r
        ss=list(range(r+1,r+h+1))
        for s in ss:
            fs=[F((-1)**n*comb(2*n,n),(h*n+s)**2) for n in range(D+1)]
            gs=[F((-1)**n*comb(2*n,n),h*n+s) for n in range(D+1)]
            ys=[F((-1)**n*comb(2*n,n)) for n in range(D+1)]
            for n in range(D+1):
                assert (h*n+s)*fs[n]==gs[n]
                assert (h*n+s)*gs[n]==ys[n]
                assert n*ys[n]+(4*n-2)*ys[n-1]==0 if n else ys[0]==1
        # H_a coefficients and their inhomogeneous first-order ODE.
        for a in K.I:
            ps=[];val=[F(0)]*r
            for k in range(1,h*D+r+1):
                for i,u in enumerate(K.u(a*k)):val[i]+=F(u,k*k)
                if k>=r and (k-r)%h==0:ps.append(tuple(val))
            hs=[tuple(comb(2*n,n)*t for t in v) for n,v in enumerate(ps)]
            for n in range(1,D+1):
                lhs=tuple(n*hs[n][i]-(4*n-2)*hs[n-1][i] for i in range(r))
                # RHS = 2x sum c_s [(2/h) G_s +(1-2s/h)F_s].
                rhs=[F(0)]*r
                j=n-1
                for s in ss:
                    f=F((-1)**j*comb(2*j,j),(h*j+s)**2)
                    g=F((-1)**j*comb(2*j,j),h*j+s)
                    term=2*(F(2,h)*g+(1-F(2*s,h))*f)
                    for i,u in enumerate(K.u(a*s)):rhs[i]+=u*term
                assert lhs==tuple(rhs)
        out.append({'M':M,'r':r,'through_degree':D,'all_F_G_Y_and_H_equations':True})
    # Rational pullback identities for the z-system; all are universal in M.
    z,h,s=sp.symbols('z h s', nonzero=True)
    x=z/(1-z)**2
    assert sp.simplify(sp.diff(x,z)/x-(1+z)/(z*(1-z)))==0
    assert sp.simplify(1+4*x-(1+z)**2/(1-z)**2)==0
    assert sp.simplify((1-4*x)-(1-6*z+z*z)/(1-z)**2)==0
    out.append({'universal_rational_pullback_identities':True})
    return out

def norm_bruteforce():
    out=[]
    for M,D in [(6,7),(8,7),(10,5),(14,4),(16,4),(20,3),(22,3),(32,2)]:
        K=Field(M)
        for vi in range(3):
            v=tuple((i+1)*(-1)**(i+vi)+(2 if i==vi%K.r else 0) for i in range(K.r))
            if not any(v):continue
            T=K.mul_matrix(v)
            imgs=set()
            for w in product(range(D),repeat=K.r):
                imgs.add(tuple(sum(int(T[i,j])*w[j] for j in range(K.r))%D for i in range(K.r)))
            nd,_,_=denominator_norm(K,tuple(F(a,D) for a in v))
            assert nd==len(imgs)
            out.append({'M':M,'r':K.r,'D':D,'v':v,'image_size':len(imgs),'Smith_denominator_norm':str(nd),'exact':True})
    return out

def bounds_checks():
    out=[]
    for M in MS:
        K=Field(M)
        for d in (3,5,11,23,47):
            J,delta=kernel_moment(M,d,K.r+1)
            b,A=approx(K,'legendre',d)
            L=lcm(*range(1,K.h*d+K.r+1))
            assert all((c*A*L*L).denominator==1 for row in b for c in row)
            out.append({'M':M,'r':K.r,'d':d,'v':K.r+1,'moment':str(J),
                'certified_coordinate_error_bound':str(delta),'normalizer':str(A),
                'coefficient_denominator_certificate':True,'closed_moment_identity':True})
    return out

def holonomy_checks():
    # Exact identities for the degree-two Blaschke covering (a=c^2).
    z,c=sp.symbols('z c',real=True,nonzero=True)
    a=c*c
    B=(z-sp.I*c)/(1+sp.I*c*z)
    f=sp.cancel((B**2+a)/(1+a*B**2))
    assert sp.simplify(f.subs(z,0))==0
    assert sp.simplify(sp.diff(f,z).subs(z,0)+2*sp.I*c/(1+c*c))==0
    # f-a=(1-a^2) B^2/(1+a B^2): its branch value is a, with multiplicity 2.
    assert sp.simplify(f-a-(1-a*a)*B**2/(1+a*B**2))==0
    w,u=sp.symbols('w u')
    k=lambda z:4*z/(1+z)**2
    assert sp.simplify(k(u*z)-k(u*w)-4*u*(z-w)*(1-u*u*z*w)/((1+u*z)**2*(1+u*w)**2))==0
    rho_log=log(3+2*sqrt(2));rows=[]
    for M in MS:
        K=Field(M);h=K.h;r=K.r
        C=log(4)-(r-1)*rho_log/(2*r)
        tau_optimistic=F(4*h-1,2*h) # m<=2h, one row (h,h), all others hypothetically free
        assert float(tau_optimistic)>log(4)>=C
        rows.append({'M':M,'h':h,'r':r,'cyclic_system_rank_upper_bound':2*h,
                     'Archimedean_budget_limit':C,'optimistic_cost_with_standard_heavy_row':str(tau_optimistic),
                     'difference_upper_bound':C-float(tau_optimistic)})
    return {'universal_map_identities':True,'explicit_maps_budget':rows,
            'scope':'Failure of the stated standard denominator certificate with the stated maps; not an intrinsic lower bound on optimal arithmetic costs.'}

if __name__=='__main__':
    vals={'ode_checks':ode_checks(),'denominator_norm_bruteforce':norm_bruteforce(),
          'legendre_error_certificates':bounds_checks(),'holonomy_map_checks':holonomy_checks()}
    for name,value in vals.items():
        (OUT/(name+'.json')).write_text(json.dumps(value,ensure_ascii=False,indent=2))
        print(name, len(value), 'PASS')
    print('ALL CHECKS PASS. No real-period relation was assumed or proved.')
