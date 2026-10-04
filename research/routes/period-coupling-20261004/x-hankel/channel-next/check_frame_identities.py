"""Small exact regression only; no actual high-order modular Hankel computation."""
from fractions import Fraction as F
from math import comb
import sympy as sp

x=sp.Symbol('x')
def ar(k): return F(comb(k,k//2), 2**k) if k%2==0 else F(0)
def mu(k): return ar(k)+ar(k+1)
def lm(k): return 8*(8*mu(k+3)-4*mu(k+2)-4*mu(k+1)+mu(k))
def em(k): return 8*lm(k+5)-4*lm(k+4)-4*lm(k+3)+lm(k+2)
def rat(q): return sp.Rational(q.numerator,q.denominator)
def func(poly, moment):
    p=sp.Poly(sp.expand(poly),x)
    return sum(coef*rat(moment(k[0])) for k,coef in p.terms())
def inner(p,q): return func(p*q,em)
P=[]; h=[]; b=[]; beta=[]
for j in range(14):
    p=x**j
    for k in range(j): p-=inner(p,P[k])/h[k]*P[k]
    p=sp.expand(p); P.append(p); h.append(inner(p,p))
    b.append(inner(x*p,p)/h[j]); beta.append(h[j]/h[j-1] if j else 0)
    assert h[j]>0
S=8*x**5-4*x**4-4*x**3+x**2
T=sp.zeros(5)
for i in range(4): T[i,i+1]=1
for i in range(5): T[4,i]=-sp.Poly(S,x).nth(i)/8
E=[sp.Matrix([func(x**i*p,lm) for i in range(5)]) for p in P]
for j in range(1,13):
    assert E[j+1]+b[j]*E[j]+beta[j]*E[j-1]==T*E[j]
Q=[]
y=sp.Symbol('y')
for p in P:
    divided=sp.div(p-p.subs(x,y),x-y,x)[0]
    Q.append(sp.expand(sum(coef*rat(em(k[0])) for k,coef in sp.Poly(divided,y).terms())))
for j in range(1,14):
    assert sp.expand(P[j]*Q[j-1]-P[j-1]*Q[j]) == -h[j-1]
for m in range(4):
    W=sp.Matrix.hstack(*E[m:m+10]); assert W.rank()==5
channel=sp.Matrix.hstack(*E[8:13])
assert channel.det()==0  # n=13=7+6: exact old Chebyshev resonance.
W=sp.Matrix.hstack(*E[3:13])
assert (W*W.T).det()>0
print('PASS: exact companion recurrence j=1..12')
print('PASS: second-kind monic Wronskians j=1..13')
print('PASS: all four tested 5x10 sliding frames have full row rank')
print('PASS: n=13 specified 5x5 channel is singular while its 5x10 frame is full rank')
print('Scope: low-degree algebra identities only, not asymptotic or modular numerical evidence')
