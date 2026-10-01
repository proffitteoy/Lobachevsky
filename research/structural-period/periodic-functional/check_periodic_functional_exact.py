#!/usr/bin/env python3
"""Original standard-library-only exact QA; no period numerics or external code."""
from fractions import Fraction as F
from math import comb, factorial, lcm
from pathlib import Path
import json

def bernoulli(n):
    out=[F(1)]
    for j in range(1,n+1):
        out.append(-sum(F(comb(j+1,k))*out[k] for k in range(j))/F(j+1))
    return out
B=bernoulli(12)
def bp(n,x):
    return sum(F(comb(n,k))*B[k]*x**(n-k) for k in range(n+1))
def mu(c,j):
    m=len(c)
    return -F(m**j,j+1)*sum(c[h % m]*bp(j+1,F(h,m)) for h in range(1,m+1))
def lam(c,poly):
    return sum(a*mu(c,j) for j,a in enumerate(poly))
def H(c,r):
    if r>=0:return sum((c[k%len(c)]/F(k*k) for k in range(1,r+1)),F(0))
    return -sum((c[k%len(c)]/F(k*k) for k in range(r+1,0)),F(0))
def C(c,p,r):
    if r>=0:return sum((c[k%len(c)]/F(k*k) for k in range(1,p*r+1) if k%p),F(0))
    return -sum((c[k%len(c)]/F(k*k) for k in range(p*r+1,0) if k%p),F(0))
def T(c,s):return tuple(c[(k+s)%len(c)] for k in range(len(c)))
def P(c,p):return tuple(c[(p*k)%len(c)] for k in range(len(c)))
def aff_add(a,b):return (a[0]+b[0],tuple(x+y for x,y in zip(a[1],b[1])))
def aff_scale(s,a):return (s*a[0],tuple(s*x for x in a[1]))
def scalar(v,m):return (v,(F(0),)*m)
def tau(c,poly,poles):
    aug=sum(poles.values(),F(0))
    return (lam(c,poly)+sum((a*H(c,r) for r,a in poles.items()),F(0)),tuple(-aug*x for x in c))
def trans_poly(poly):
    return tuple(sum((poly[j]*comb(j,k) for j in range(k,len(poly))),F(0)) for k in range(len(poly)))
counts={"translation_tail":0,"prime_tail":0,"tag_semigroup":0,"polynomial_translation":0,"full_translation":0,"full_prime":0,"denominator":0}
for m in (3,12):
    for h in range(m):
        c=tuple(F(int(k==h)) for k in range(m))
        for r in range(-9,10):
            rhs=F(0) if r==0 else -c[r%m]/F(r*r)
            assert H(c,r-1)-H(c,r)==rhs
            counts['translation_tail']+=1
            for p in (2,3,5,7):
                assert H(c,p*r)==H(P(c,p),r)/F(p*p)+C(c,p,r)
                counts['prime_tail']+=1
        for p in (2,3,5,7):
            for s in range(m):
                assert T(P(c,p),s)==P(T(c,p*s),p)
                counts['tag_semigroup']+=1
        for d in range(9):
            lhs=sum(F(comb(d,j))*mu(c,j) for j in range(d+1))
            rhs=mu(T(c,-1),d)-c[0]+sum(c)/F(m*(d+1))
            assert lhs==rhs
            counts['polynomial_translation']+=1
            L=1
            for k in range(1,d+2):L=lcm(L,k)
            den=m*L*factorial(d+2)
            assert (den*mu(c,d)).denominator==1
            counts['denominator']+=1
        poly=(F(3,2),F(-2),F(1,3),F(5,7))
        poles={-3:F(2,5),0:F(-7,3),1:F(11,2),4:F(-1,9)}
        shifted={r-1:a for r,a in poles.items()}
        lhs=tau(c,trans_poly(poly),shifted)
        dc=-sum((a*c[r%m]/F(r*r) for r,a in poles.items() if r),F(0))
        corr=dc+lam(T(c,-1),poly)-lam(c,poly)-c[0]*sum(poly)+sum(c)/F(m)*sum(a/F(j+1) for j,a in enumerate(poly))
        assert lhs==aff_add(tau(c,poly,poles),scalar(corr,m))
        counts['full_translation']+=1
        aug=sum(poles.values(),F(0))
        for p in (2,3,5,7):
            pc=P(c,p)
            poly_p=tuple(a/F(p**(j+1)) for j,a in enumerate(poly))
            lhs=tau(c,poly_p,{p*r:a for r,a in poles.items()})
            rhs=aff_scale(F(1,p*p),tau(pc,poly,poles))
            corr=sum((a*C(c,p,r) for r,a in poles.items()),F(0))+lam(c,poly_p)-lam(pc,poly)/F(p*p)
            rhs=aff_add(rhs,scalar(corr,m))
            z=(F(0),tuple(c[k]-pc[k]/F(p*p) for k in range(m)))
            rhs=aff_add(rhs,aff_scale(-aug,z))
            assert lhs==rhs
            counts['full_prime']+=1
# Q(sqrt(3)) arithmetic represented by its two rational coordinates.
a=(0,-1,0,-2,0,-1,0,1,0,2,0,1)
b=(0,0,3,0,3,0,0,0,-3,0,-3,0)
h5=(H(tuple(map(F,a)),5),H(tuple(map(F,b)),5))
c5=(C(tuple(map(F,a)),5,1),C(tuple(map(F,b)),5,1))
assert h5==(F(-284,225),F(15,16))
assert c5==(F(-11,9),F(15,16))
q=(F(1),F(-2));qp=(F(-2),F(1))
near_label=tuple(-x/F(25) for x in qp)
far_label=tuple(-q[i]+qp[i]/F(25) for i in range(2))
assert tuple(near_label[i]+far_label[i] for i in range(2))==tuple(-x for x in q)
assert F(-1,25)+c5[0]==h5[0]
result={
 'status':'passed',
 'scope':'finite exact implementation QA; universal claims are proved in report; no period numerics',
 'arithmetic':'Python standard-library fractions only',
 'checks':counts,
 'total_general_assertions':sum(counts.values()),
 'M12_single_pole':{'H5_rational':str(h5[0]),'H5_sqrt3':str(h5[1]),'C5_rational':str(c5[0]),'C5_sqrt3':str(c5[1]),'near_period_coefficients':list(map(str,near_label)),'far_period_coefficients':list(map(str,far_label)),'sum_period_coefficients':list(map(str,tuple(-x for x in q)))},
 'not_tested':['period values','positivity','nonzero growing determinants','decay','all-prime net budget']
}
print(json.dumps(result,ensure_ascii=False,indent=2))
