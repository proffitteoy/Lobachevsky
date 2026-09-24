"""Independent rational Taylor expansion of the specified two N=12 functions.
Only the defining hypergeometric series is used. No target-value oracle.
"""
from fractions import Fraction as F
from math import comb

def convolution(a, b, degree):
    c = [F(0)]*(degree+1)
    for i,x in enumerate(a):
        if not x: continue
        for j,y in enumerate(b[:max(0, degree+1-i)]):
            if y: c[i+j] += x*y
    return c

def h_series(degree):
    if degree < 0: raise ValueError('degree must be nonnegative')
    out=[]
    for X,A,B,C,D in [([0,-12,0,12],7,2,3,1),([0,0,0,-27,54,27],81,27,51,16)]:
        power=[F(1)]+[F(0)]*(degree+1)
        h=[F(0)]*(degree+1)
        for k in range(1,degree+3):
            power=convolution(power,X,degree+1)
            if not any(power): break
            ak=F(1,k**3*comb(2*k,k)**2*comb(3*k,k))
            for j in range(degree+1):
                h[j] += ak*((A*k-B)*power[j] + F(C*k-D,2)*(power[j+1]-(power[j-1] if j else 0)))
        out.append(h)
    return out

def divide_mu(h):
    f=[]
    for k,x in enumerate(h):
        f.append(x+(4*f[k-1] if k else 0)-(f[k-2] if k>=2 else 0))
    return f

if __name__=='__main__':
    for h in h_series(4): print([str(x) for x in h])
