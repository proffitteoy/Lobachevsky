#!/usr/bin/env python3
"""Original standard-library Q(sqrt(3)) QA; no numerical periods or third-party code."""
from fractions import Fraction as F
from math import comb, factorial, lcm
from itertools import permutations
import json

class K:
    def __init__(self,a=0,b=0):
        if isinstance(a,K):self.a,self.b=a.a,a.b
        else:self.a,self.b=F(a),F(b)
    def __add__(self,o):o=K(o);return K(self.a+o.a,self.b+o.b)
    __radd__=__add__
    def __neg__(self):return K(-self.a,-self.b)
    def __sub__(self,o):return self+-K(o)
    def __rsub__(self,o):return K(o)+-self
    def __mul__(self,o):o=K(o);return K(self.a*o.a+3*self.b*o.b,self.a*o.b+self.b*o.a)
    __rmul__=__mul__
    def inv(self):d=self.a*self.a-3*self.b*self.b;assert d;return K(self.a/d,-self.b/d)
    def __truediv__(self,o):return self*K(o).inv()
    def __rtruediv__(self,o):return K(o)*self.inv()
    def __pow__(self,n):
        if n<0:return self.inv()**(-n)
        r=K(1);a=self
        while n:
            if n&1:r=r*a
            a=a*a;n//=2
        return r
    def __eq__(self,o):o=K(o);return self.a==o.a and self.b==o.b
    def zero(self):return self.a==0 and self.b==0
    def integral(self):return self.a.denominator==self.b.denominator==1
    def out(self):return [str(self.a),str(self.b)]

def trim(p):
    p=list(map(K,p))
    while len(p)>1 and p[-1].zero():p.pop()
    return p

def add(a,b):
    out=[K() for _ in range(max(len(a),len(b)))]
    for j,x in enumerate(a):out[j]+=x
    for j,x in enumerate(b):out[j]+=x
    return trim(out)
def scale(a,c):return trim([x*c for x in a])
def mul(a,b):
    out=[K() for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return trim(out)
def divmodp(a,b):
    a=trim(a);b=trim(b);assert not (len(b)==1 and b[0].zero())
    q=[K() for _ in range(max(1,len(a)-len(b)+1))]
    while len(a)>=len(b) and not (len(a)==1 and a[0].zero()):
        d=len(a)-len(b);c=a[-1]/b[-1];q[d]+=c
        a=add(a,[K()]*d+scale(b,-c))
    return trim(q),trim(a)
def xgcd(a,b):
    r0,r1=trim(a),trim(b);s0,s1=[K(1)],[K(0)];t0,t1=[K(0)],[K(1)]
    while not (len(r1)==1 and r1[0].zero()):
        q,r=divmodp(r0,r1);r0,r1=r1,r
        s0,s1=s1,add(s0,scale(mul(q,s1),-1))
        t0,t1=t1,add(t0,scale(mul(q,t1),-1))
    c=r0[-1];return scale(r0,1/c),scale(s0,1/c),scale(t0,1/c)
def det_poly(mat):
    h=len(mat);out=[K()]
    for p in permutations(range(h)):
        sign=(-1)**sum(p[i]>p[j] for i in range(h) for j in range(i+1,h))
        prod=[K(sign)]
        for i in range(h):prod=mul(prod,mat[i][p[i]])
        out=add(out,prod)
    return trim(out)
def linquad(mat,v):
    out=[K()]
    for i in range(len(v)):
        for j in range(len(v)):out=add(out,scale(mat[i][j],v[i]*v[j]))
    return trim(out)
def lc(n):
    a=1
    for k in range(1,n+1):a=lcm(a,k)
    return a
B=[F(1)]
for j in range(1,12):B.append(-sum(F(comb(j+1,k))*B[k] for k in range(j))/F(j+1))
def bp(n,x):return sum(F(comb(n,k))*B[k]*x**(n-k) for k in range(n+1))
c=[K(0),K(-1),K(0,3),K(-2),K(0,3),K(-1),K(0),K(1),K(0,-3),K(2),K(0,-3),K(1)]
def mu(j):return -K(F(12**j,j+1))*sum((c[h%12]*bp(j+1,F(h,12)) for h in range(1,13)),K())
def H(r):return sum((c[k%12]/(k*k) for k in range(1,r+1)),K())
assert mu(0)==K(-2,3)
assert mu(2)==K(14,-24)
for j in range(1,10,2):assert mu(j)==0
primary=[]
for n in (1,2):
    r=12*n;h=n+2
    def entry(k):
        a=sum((K(r**(k-1-j))*mu(j) for j in range(k)),K())+K(r**k)*H(r)
        return [a,K(-r**k)]
    G=[[entry(i+j) for j in range(h)] for i in range(h)]
    # Exact congruence by 1,(x-r),(x-r)x,...
    basis=[[K(int(j==0)) for j in range(h)]]
    for k in range(n+1):
        v=[K() for _ in range(h)];v[k]=-K(r);v[k+1]=K(1);basis.append(v)
    for k in range(n+1):
        assert linquad(G,basis[k+1])==[mu(2*k+1)-r*mu(2*k)]
    D=det_poly(G);assert len(D)<=2
    E=12*lc(r)**2
    assert all((x*(E**h)).integral() for x in D)
    primary.append({'n':n,'size':h,'det_coefficients_in_X':[x.out() for x in D], 'clearing':str(E),'quadratic_j0':(-r*mu(0)).out(),'quadratic_j1':(-r*mu(2)).out()})
# Bezout kernel: Q=-1+3sqrt(3)u-u^2, Phi=1-u^2+u^4.
Q=[K(-1),K(0,3),K(-1)]
Phi=[K(1),K(0),K(-1),K(0),K(1)]
g,U,_=xgcd(Q,Phi);assert g==[K(1)]
assert divmodp(mul(Q,U),Phi)[1]==[K(1)]
bound=sum((abs(x.a)+2*abs(x.b) for x in U),F(0))
cshift=(4*bound/3).numerator//(4*bound/3).denominator+1
assert F(3*cshift,4)>bound
S=add(U,scale(Phi,K(cshift)))
num=add(mul(mul(Q,Q),S),scale(Q,-1))
W,rem=divmodp(num,Phi);assert rem==[K(0)]
assert len(W)-1<=4
Ew=1
for w in W:Ew=lcm(Ew,w.a.denominator,w.b.denominator)
lam=mu(0);Bstar=1/lam;assert Bstar*lam==1
corrected=[]
for n in (0,1,2):
    h=n+1
    def ak(k):return sum((w/((12*k+j+1)**2) for j,w in enumerate(W)),K())
    def entry(k):
        # tau[-e_(12k)+a_k Bstar] = X-H_(12k)+a_k
        assert ak(k)*Bstar*mu(0)==ak(k)
        return [-H(12*k)+ak(k),K(1)]
    G=[[entry(i+j) for j in range(h)] for i in range(h)]
    D=det_poly(G);assert len(D)==2 and not D[1].zero()
    N=24*n+len(W)
    E=Ew*lc(N)**2
    assert all((x*(E**h)).integral() for x in D)
    corrected.append({'n':n,'size':h,'degree_in_X':1,'det_coefficients_in_X':[x.out() for x in D],'cutoff':N,'clearing':str(E)})
result={'status':'passed','scope':'finite exact QA only; universal sign theorem and integral identities are proved in report','field':'Q(sqrt(3)); coefficients listed as [rational,sqrt3 coefficient]','mu0':mu(0).out(),'mu2':mu(2).out(),'odd_moments_checked':[1,3,5,7,9],'primary':primary,'bezout':{'U':[x.out() for x in U],'U_absolute_coefficient_bound':str(bound),'cshift':cshift,'S_positive_lower_bound':str(F(3*cshift,4)-bound),'W':[x.out() for x in W],'W_degree':len(W)-1,'W_clearing':Ew,'Bstar':Bstar.out()},'corrected':corrected,'not_claimed':['numerical period relations','positive primary determinant','optimal denominators','positive net arithmetic budget','conjecture proof']}
print(json.dumps(result,ensure_ascii=False,indent=2))
