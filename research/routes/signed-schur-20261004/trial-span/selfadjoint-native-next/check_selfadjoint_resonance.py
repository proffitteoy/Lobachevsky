#!/usr/bin/env python3
"""One fixed fixture k=3,r=2,p=61. No search, rank, or determinant scans."""
import json,time
import sympy as s
from pathlib import Path
st=time.time(); X,Y,v,t,u=s.symbols('X Y v t u'); alpha=s.Rational(1,6)
k=3; N=6; r=2; n=10; p=61; DD=3

def P(M,j):
    ang=s.Poly(s.legendre(2*j,v),v)
    angular=sum(c*v**a[0]*(1-t)**(2*j-a[0]) for a,c in ang.terms())
    return s.Poly(s.expand(angular*s.jacobi(M-2*j,4*j+1,alpha-1,2*t-1)),v,t)
def L(f):
    return ((1-t-v*v)*s.diff(f,v,2)-2*v*t*s.diff(f,v,t)+t*(1-t)*s.diff(f,t,2)
            -(alpha+2)*v*s.diff(f,v)+(alpha-(alpha+2)*t)*s.diff(f,t))
def vp(q):
    q=s.Rational(q); a,b=int(q.p),int(q.q)
    if not a:return 999
    z=0
    while a%p==0:a//=p;z+=1
    while b%p==0:b//=p;z-=1
    return z

def mod(q):
    q=s.Rational(q);return int(q.p)%p*pow(int(q.q)%p,-1,p)%p

def pv(f):return min((vp(c) for c in s.Poly(f,X,Y).coeffs()),default=999)

def boundary(f):
    q={}
    for (a,b),c in s.Poly(f,X,Y).terms():
        a0,b0=a,b;c*=(-1)**min(a,b);a=max(a0-b0,0);b=max(b0-a0,0)
        q[a,b]=q.get((a,b),0)+c
    return s.Poly.from_dict(q,(X,Y)).as_expr()

ps=[P(N,j) for j in range(k+1)]; checks={}
for j,q in enumerate(ps):
    assert s.Poly(L(q.as_expr())+N*(N+alpha+1)*q.as_expr(),v,t).is_zero
    assert s.expand(q.as_expr().subs({v:X,t:0})-(-1)**(N-2*j)*s.rf(alpha,N-2*j)/s.factorial(N-2*j)*s.legendre(2*j,X))==0
checks['PDE_and_Y0_all_four_columns']=True
for j in (0,1):
    m=N-2*j;mp=DD-2*j;cc=s.binomial(n,m)/s.binomial(n,mp)
    diff=s.Poly(ps[j].as_expr()-cc*P(DD,j).as_expr(),v,t)
    assert all(vp(c)>=1 for c in diff.coeffs())
checks['full_degree_reflection_two_low_columns']=True
raw=[s.Poly(q.as_expr().subs({v:X-Y,t:X*Y}),X,Y).as_expr() for q in ps]
g=[s.expand(boundary(q)-q) for q in raw]
quot=[]
for h in g:
    a,b=s.div(s.Poly(h,X,Y),s.Poly(1+X*Y,X,Y));assert b.is_zero;quot.append(a.as_expr())
for j in (0,1):
    for a in range(r+1):
        strip=s.Poly(quot[j],X).coeff_monomial(X**(N-1-a))
        assert all(vp(c)>=1 for c in s.Poly(strip,Y).coeffs())
checks['actual_quotient_three_top_strips_p_divisible']=True
# Full original two-source density q=(1,-2), with unshifted weight1 and shifted weight2.
z=s.sqrt(3);Rp=s.div(1+u**6,1-z*u+u*u,u);Rm=s.div(1+u**6,1+z*u+u*u,u)
assert Rp[1]==0 and Rm[1]==0
W1=s.Poly(s.expand(Rp[0]+2*u**6*Rm[0]),u)
W2=s.Poly(s.expand((1+u**6)*W1.as_expr()),u)

def integ_poly(poly,W):
    out=0
    for (a,b),c in s.Poly(poly,X,Y).terms():
        for (vv,),ww in W.terms():out+=c*ww/((6*a+vv+1)*(6*b+vv+1))
    return s.expand(out)
def vpk(q):
    q=s.expand(q);a=q.coeff(z,0);b=q.coeff(z,1)
    assert s.expand(q-a-b*z)==0
    return min(vp(a),vp(b))
Dvals=[]
for i in (0,1):
    for j in range(i,k+1):
        value=integ_poly(s.expand(quot[i]*quot[j]),W2)
        val=vpk(value);bound=0 if j<2 else -1
        assert val>=bound,(i,j,val)
        Dvals.append({'i':i,'j':j,'v_p':val,'proved_lower_bound':bound})
Evals=[]
for i in (0,1):
    for j in range(k+1):
        val=vpk(integ_poly(s.expand(X**(2*j)*quot[i]),W1));assert val>=0
        Evals.append({'i':i,'boundary_degree':2*j,'v_p':val})
checks['actual_D_low_low_integral_and_low_high_at_most_simple_pole']=Dvals
checks['all_actual_E_low_integral']=Evals
# Correct plus recovery operator identity, fixed generic boundary coefficients.
b=s.symbols('b0:4'); B=b[0]+sum(b[j]*(X**(2*j)+Y**(2*j)) for j in range(1,4))
def A(f,M):
    return X*(1-X*X)*s.diff(f,X,2)+(alpha-(alpha+2)*X*X)*s.diff(f,X)+Y*(1-Y*Y)*s.diff(f,Y,2)+(alpha-(alpha+2)*Y*Y)*s.diff(f,Y)+M*(M+alpha+1)*(X+Y)*f
assert s.expand(s.diff(A(B,N),Y).subs(Y,0)-N*(N+alpha+1)*(b[0]+sum(b[j]*X**(2*j) for j in range(1,4)))-2*(1+alpha)*b[1])==0
checks['plus_actual_boundary_recovery_identity']=True
c=s.symbols('c0:3');H=sum(c[j]*sum(X**(2*(j-l))*Y**(2*l) for l in range(j+1)) for j in range(3));h=H.subs(Y,0);M=N-2
assert s.expand(s.diff(A(H,M),Y).subs(Y,0)-M*(M+alpha+1)*h-2*(1+alpha)*(h-h.subs(X,0))/X**2)==0
checks['minus_actual_boundary_recovery_identity']=True
out={'fixture':{'k':k,'r':r,'p':p},'checks':checks,'no_rank_or_determinant_or_prime_scan':True,'elapsed_seconds':time.time()-st}
Path(__file__).with_name('SELFADJOINT_RESONANCE_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
