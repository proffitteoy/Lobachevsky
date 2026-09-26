from __future__ import annotations
from whole_sum import *
import json, sys
from pathlib import Path
count=0

def check(x,msg):
    global count
    if not x: raise AssertionError(msg)
    count+=1

# Rational Mellin identities, including integer parameters with zero V.
for n in range(0,13):
    for L in range(0,5):
        c=jacobi_coefficients(n,L)
        for s in [F(1,8),F(1,4),F(1,3),F(1,2),F(2,3),F(3,4),F(1),F(5,4),F(3,2),F(2)]:
            v,d=mellin_dual(n,L,s)
            vv=sum((F(a)/(L+j+s) for j,a in enumerate(c)),F(0))
            dd=-sum((F(a)/(L+j+s)**2 for j,a in enumerate(c)),F(0))
            check(v==vv,('Mellin',n,L,s))
            check(d==dd,('Mellin derivative',n,L,s))

# Symbolic polynomial identity for the whole numerator and the recurrence.
u=sp.symbols('u')
for n in range(0,13):
    for L in range(0,5):
        cc=jacobi_coefficients(n,L)
        R=sum(c*u**(L+j) for j,c in enumerate(cc))
        exact=sp.diff(u**(n+L)*(1-u)**n,u,n)/sp.factorial(n)
        check(sp.expand(R-exact)==0,('Rodrigues',n,L))
        A=sum(comb(n,j)*comb(n+L+j,n) for j in range(n+1))
        check(R.subs(u,-1)==(-1)**L*A,('normalizer',n,L))
        check(A*comb(n+L,n)<=8**(n+L),('global 8^d upper bound',n,L))

for M in [4,6,8,10,12,14,16,18,20,24,30,32]:
    K=RealCyclotomic(M)
    qs=[]
    qs.append([1]+[0]*(K.r-1))
    qs.append([(-1)**j for j in range(K.r)])
    qs.append([j+1 for j in range(K.r)])
    for q in qs:
        U,S=K.partials(q,18)
        for k in range(K.M):
            check(U[(k+K.h)%K.M]==K.scale(U[k],-1),('antiperiod',M,q,k))
        old=[]
        for n in range(0,13):
            X=K.transform(q,n,0)
            old.append(X['B'])
        for n in range(1,12):
            forcing=K.zero
            for v in range(1,K.h+1):
                _,dv=mellin_dual(n,0,F(K.r+v,K.h))
                forcing=K.add(forcing,K.scale(U[(K.r+v)%K.M],-dv/(K.h*K.h)))
            lhs=K.add(K.sub(K.scale(old[n+1],n+1),K.scale(old[n],3*(2*n+1))),K.scale(old[n-1],n))
            check(lhs==K.scale(forcing,2*(2*n+1)),('whole-sum recurrence',M,q,n))
        for n,L in [(0,1),(1,0),(2,1),(3,1),(6,2),(9,3)]:
            X=K.transform(q,n,L)
            # Exact polynomial-division identity in K[u].
            # (A - (-1)^L K(u))/(1+u) is a polynomial, never a period.
            cc=jacobi_coefficients(n,L)
            R=sum(c*u**(L+j) for j,c in enumerate(cc))
            Q,rem=sp.div(sp.Poly(X['A']-(-1)**L*R,u),sp.Poly(1+u,u))
            check(rem.is_zero,('complete cancellation of 1+u',M,q,n,L))
            B=K.scale(S[0],X['A'])
            for (j,),a in Q.terms():
                for v in range(1,K.h+1):
                    fac=F(int(a),(K.h*j+K.r+v)**2)
                    B=K.add(B,K.scale(U[(K.r+v)%K.M],fac))
            check(B==X['B'],('whole numerator by polynomial division',M,q,n,L))
        for m in range(1,5):
            # Type-I moment matrix remains invertible despite the signed kernel.
            for v in range(1,K.r+1):
                V,dV=mellin_dual(3*m,m,F(v,K.h))
                check(V>0 and dV<0,('nonzero low moments',M,m,v))
    print('verified M=',M,flush=True)

summary={'exact_assertions':count,'status':'passed','scope':'finite implementation checks; the all-order statements are proved in REPORT_ZH.md'}
Path(__file__).with_name('exact_verification.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(json.dumps(summary,ensure_ascii=False))
