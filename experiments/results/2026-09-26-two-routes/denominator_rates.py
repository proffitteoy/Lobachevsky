"""Exact step profiles and asymptotic denominator exponents for Rodrigues moments.
The slopes refer to coefficients V_{3m,m}(s), V'_{3m,m}(s), NOT a CDT type.
"""
from fractions import Fraction as Q
from math import gcd, floor, lcm, log, comb
import mpmath as mp

def pieces(alpha: Q):
    """Exact breakpoints for counts A=floor(3t+a), D=floor(4t-a)-floor(t-a)."""
    alpha=Q(alpha)
    if not 0<alpha<1: raise ValueError('alpha must lie in (0,1)')
    points={Q(0),Q(1)}
    for c,shift in [(3,alpha),(4,-alpha),(1,-alpha)]:
        for k in range(-2,7):
            t=(k-shift)/c
            if 0<t<1: points.add(t)
    pp=sorted(points)
    out=[]
    for a,b in zip(pp,pp[1:]):
        t=(a+b)/2
        A=floor(3*t+alpha)
        D=floor(4*t-alpha)-floor(t-alpha)
        F=A-D
        assert A>=0 and D>=0 and F in [-1,0,1]
        w=max(0,-F)
        wd=max(0,1-F) if A+D else 0
        out.append((a,b,A,D,F,w,wd))
    return out

def mpr(q): return mp.mpf(q.numerator)/q.denominator

def residue_rates(alpha: Q):
    v=mp.mpf(0);d=mp.mpf(0)
    for a,b,A,D,F,w,wd in pieces(alpha):
        if w:
            assert a>0
            v+=w*(mp.digamma(mpr(b))-mp.digamma(mpr(a)))
        if wd:
            assert a>0
            d+=wd*(1/mpr(a)-1/mpr(b))
        # for t>=1 all counts are nonzero, and F is periodic
        d+=(1-F)*(mp.digamma(1+mpr(b))-mp.digamma(1+mpr(a)))
    return v,d

def rates(h: int):
    rr=[residue_rates(Q(a,h)) for a in range(1,h) if gcd(a,h)==1]
    return tuple(sum(z[j] for z in rr)/len(rr) for j in [0,1])

def moment_pair(m: int,s: Q):
    """V and derivative, valid at zeros. Exact rational arithmetic."""
    v,d=Q(1),Q(0)
    for j in range(1,3*m+1):
        t=j-s
        v,d=v*t,d*t-v
    for j in range(3*m+1):
        t=m+s+j
        if t==0: raise ZeroDivisionError('pole')
        v,d=v/t,d/t-v/(t*t)
    return v,d

if __name__=='__main__':
    mp.mp.dps=35
    for h in [2,3,4,5,6,7,8,9,10,12,15,16]:
        v,d=rates(h)
        print(h,mp.nstr(v,20),mp.nstr(d,20),flush=True)
    for a in [Q(1,7),Q(4,7),Q(5,7),Q(6,7),Q(7,8)]:
        print('profile',a,[(str(x),str(y),f,w,wd) for x,y,A,D,f,w,wd in pieces(a)])

def coefficient_sequence(N: int, s: Q):
    """Fast exact recurrence in m, including the parameter derivative."""
    s=Q(s)
    if not 0<s<1: raise ValueError('use 0<s<1 for this diagnostic')
    v,d=1/s,-1/(s*s)
    out=[(v,d)]
    for m in range(N):
        rat,der=Q(1),Q(0)
        for j in range(1,4):
            t=3*m+j-s
            rat,der=rat*t,der*t-rat
        t=m+s
        rat,der=rat*t,der*t+rat
        for j in range(1,5):
            t=4*m+s+j
            rat,der=rat/t,der/t-rat/(t*t)
        v,d=v*rat,d*rat+v*der
        out.append((v,d))
    return out

def support_integral(a: Q):
    """Integral 1_{A+D>0}/t^2; exact rational, including endpoints by continuity."""
    if a<Q(1,7): return 3/a+4/(1+a)
    if a<Q(1,4): return 3/a+3/(1-a)
    if a<Q(4,7): return 4/a
    return 3/(1-a)

def derivative_rate_closed(h: int):
    aa=[Q(a,h) for a in range(1,h) if gcd(a,h)==1]
    K=sum((support_integral(a) for a in aa),Q(0))/len(aa)
    return K,mp.log(mp.mpf(256)/27)+mpr(K)

def first_exponents(h: int,a: int,b: int):
    """Exact eventual event order for ell=b+12*h*z.
    Returns first m/ell at which denominator exponents 1/2 occur.
    Captures isolated simultaneous-jump phenomena (e.g. h divisible by 7).
    """
    if gcd(a,h)!=1 or not 0<a<h or gcd(b,12*h)!=1: raise ValueError('unit residues needed')
    mod=12*h
    events={}
    def add(line,dN,dD):
        ev=events.setdefault(line,[0,0]);ev[0]+=dN;ev[1]+=dD
    def ceilq(x: Q):return -((-x.numerator)//x.denominator)
    for k in range(1,3*h):
        if (k*b+a)%h==0:
            # 3m >= (k ell+a)/h
            add((k*mod//(3*h),ceilq(Q(k*b+a,3*h))),1,0)
    for k in range(1,4*h):
        if (k*b-a)%h==0:
            add((k*mod//(4*h),ceilq(Q(k*b-a,4*h))),0,1)
            if k<h:
                add((k*mod//h,(k*b-a)//h+1),0,-1)
    N,D=0,0
    tv={};td={}
    for (slope,off),(dN,dD) in sorted(events.items()):
        N+=dN;D+=dD
        assert N>=0 and D>=0
        v=max(0,D-N);d=max(0,D-N+1) if N+D else 0
        for e in range(1,v+1): tv.setdefault(e,Q(slope,mod))
        for e in range(1,d+1): td.setdefault(e,Q(slope,mod))
    return tv,td

def prefix_rates(h: int,a: int=1):
    vals=[]
    for b in range(1,12*h):
        if gcd(b,12*h)==1:
            tv,td=first_exponents(h,a,b)
            vals.append((sum((1/t for t in tv.values()),Q(0)),sum((1/t for t in td.values()),Q(0))))
    return tuple(sum((v[i] for v in vals),Q(0))/len(vals) for i in (0,1))
