"""The 120-element Thomae group on a *valid* 3F2(1) lift of the Euler residual.
No 3F2(1) identity is applied directly at argument -1.
"""
from fractions import Fraction as Q
from collections import Counter
from math import prod, factorial
import mpmath as mp
LABELS=['00','11','12','13','21','22','23','31','32','33']
PICK=[0,4,7,5,9]

def trans(swaps):
    p=list(range(10))
    for a,b in swaps:
        i,j=LABELS.index(a),LABELS.index(b)
        p[i],p[j]=p[j],p[i]
    return tuple(p)
GEN=[trans([('11','21'),('12','22'),('13','23')]),
     trans([('21','31'),('22','32'),('23','33')]),
     trans([('12','13'),('22','23'),('32','33')]),
     trans([('00','22'),('11','33'),('13','31')])]

def group():
    seen={tuple(range(10))};todo=list(seen)
    while todo:
        a=todo.pop()
        for g in GEN:
            p=tuple(a[g[i]] for i in range(10))
            if p not in seen:seen.add(p);todo.append(p)
    return sorted(seen)
GROUP=group()
assert len(GROUP)==120

def c_affine(n,L,k):
    """c+1, each expressed as slope*s+offset; A=L+k+s,B=n+1,C=k+1."""
    A0=L+k; B=n+1; C=k+1
    return [(Q(0),Q(B)),(Q(0),Q(C)),
            (Q(1,2),Q(A0+B-C,2)),(Q(1,2),Q(A0+B-C+1,2)),
            (Q(1,2),Q(A0,2)),(Q(0),Q(B+C,2)),
            (Q(0),Q(B+C+1,2)),(Q(1,2),Q(A0+1,2)),
            (Q(0),Q(B+C-1,2)),(Q(0),Q(B+C,2))]

def affine_eval(x,s):return x[0]*s+x[1]
def gamma_signature(arg):
    """Sufficient shift-only certificate that quotient is rational in s.
    Constants reduce to Gamma(1) or Gamma(1/2); variable args grouped mod Z.
    """
    slope,off=arg
    return slope,off%1

def gamma_ratio_dual(num,den,s):
    """Ratio prod Gamma(num(s))/prod Gamma(den(s)), and derivative, exactly.
    Requires equal shift signatures; returns None for an unmatched quotient.
    """
    if Counter(map(gamma_signature,num))!=Counter(map(gamma_signature,den)):
        return None
    pools={}
    for a in den:pools.setdefault(gamma_signature(a),[]).append(a)
    val,der=Q(1),Q(0)
    for x in num:
        y=pools[gamma_signature(x)].pop()
        delta=x[1]-y[1]
        assert delta.denominator==1
        k=int(delta);slope=x[0]
        # Gamma(y+k)/Gamma(y)
        yy=affine_eval(y,s)
        if k>=0:
            for j in range(k):
                t=yy+j
                val,der=val*t,der*t+val*slope
        else:
            for j in range(1,-k+1):
                t=yy-j
                if not t:return None
                val,der=val/t,der/t-val*slope/(t*t)
    return val,der

def rational_orbit(n,L,k,s):
    args=c_affine(n,L,k);base=[args[i] for i in PICK]
    out=[]
    for p in GROUP:
        other=[args[p[i]] for i in PICK]
        # H(c)= (P(c)/P(p.c)) H(p.c)
        ratio=gamma_ratio_dual(base,other,Q(s))
        if ratio is not None:out.append({'permutation':p,'ratio':ratio[0],'derivative':ratio[1]})
    return out

def c_values(n,L,k,s):return [affine_eval(x,Q(s))-1 for x in c_affine(n,L,k)]

def H_value(c):
    cc=[mp.mpf(x.numerator)/x.denominator for x in c]
    a=[cc[1]+1,cc[4]+1,cc[7]+1]
    b=[cc[4]+cc[5]+2,cc[7]+cc[9]+2]
    pref=mp.gamma(a[1])*mp.gamma(b[0]-a[1])*mp.gamma(a[2])*mp.gamma(b[1]-a[2])/(mp.gamma(b[0])*mp.gamma(b[1]))
    return pref*mp.hyper(a,b,1)

def lift_value(n,L,k,s):
    s=mp.mpf(s.numerator)/s.denominator
    A=L+s+k; B=n+1; C=k+1
    aa=[C,A/2,(A+1)/2];bb=[(A+B+C)/2,(A+B+C+1)/2]
    return mp.gamma(A)*mp.gamma(B+C)/mp.gamma(A+B+C)*mp.hyper(aa,bb,1)

if __name__=='__main__':
    for m in [1,2,3,4]:
        for k in range(3*m+1):
            rr=rational_orbit(3*m,m,k,Q(1,4))
            pairs=set((z['ratio'],z['derivative']) for z in rr)
            print(m,k,len(rr),len(pairs), 'nonconstant',sum(z['derivative']!=0 for z in rr))

def poch_dual(x,dx,N):
    v,d=Q(1),Q(0)
    for j in range(N):v,d=v*(x+j),d*(x+j)+v*dx
    return v,d

def div_dual(num,den):
    a,da=num;b,db=den
    return a/b,(da*b-a*db)/(b*b)

def four_ratios(n,L,k,s):
    """All four shift-rational Gamma quotients, and their s derivatives."""
    s=Q(s);A=L+k+s;C=k+1;delta=n-k;e=delta//2
    allr=[(Q(1),Q(0))]
    if delta%2==0:
        allr += [div_dual(poch_dual(Q(C),Q(0),e),poch_dual(A/2,Q(1,2),e)),
                 div_dual(poch_dual(Q(C),Q(0),e),poch_dual((A+1)/2,Q(1,2),e))]
    else:
        allr += [div_dual(poch_dual(Q(C+e+1),Q(0),e),poch_dual((A+1)/2,Q(1,2),e)),
                 div_dual(poch_dual(Q(C+e),Q(0),e+1),poch_dual(A/2,Q(1,2),e+1))]
    last=div_dual(poch_dual(Q(C),Q(0),delta),poch_dual(A,Q(1),delta))
    allr.append(tuple((2**delta)*x for x in last))
    return allr
