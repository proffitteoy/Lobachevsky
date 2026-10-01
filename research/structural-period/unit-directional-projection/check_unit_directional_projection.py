#!/usr/bin/env python3
"""Original exact QA; Python standard library only. No period numerics."""
from fractions import Fraction as F
from math import comb, factorial, gcd, isqrt
from functools import lru_cache
import json
from pathlib import Path

# Q(sqrt(3)), integral basis (1,sqrt(3)).
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def neg(x): return (-x[0],-x[1])
def sub(x,y): return add(x,neg(y))
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scale(x,c): return (c*x[0],c*x[1])
def norm(x): return x[0]*x[0]-3*x[1]*x[1]
def conj(x): return (x[0],-x[1])
def nearest(x): return (x+F(1,2)).numerator//(x+F(1,2)).denominator
BITS=256
L=F(isqrt(3*(1<<(2*BITS))),1<<BITS); U=L+F(1,1<<BITS)
assert L*L<3<U*U

def interval(x,sgn=1):
    a,b=x[0],sgn*x[1]
    return (a+b*L,a+b*U) if b>=0 else (a+b*U,a+b*L)
def absupper(x,sgn=1):
    a,b=interval(x,sgn); return max(abs(a),abs(b))
def positive(x):
    a,b=x
    if a>=0 and b>=0: return a!=0 or b!=0
    if a<=0 and b<=0: return False
    if a>=0: return a*a>3*b*b
    return 3*b*b>a*a

def le_real(x,y): return x==y or positive(sub(y,x))

@lru_cache(None)
def u(k):
    k%=12
    vals=((0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0))
    return tuple(map(F,vals[k]))
def uq(k,q): return add(scale(u(k),q[0]),scale(u(5*k),q[1]))

@lru_cache(None)
def certificate(m):
    n=3*m; A=sum(comb(n,j)*comb(4*m+j,n) for j in range(n+1))
    total=F(0)
    for k in (3,4,5,7,8):
        s=F(k,6); p,dp=F(1),F(0); S,T=F(0),F(0)
        for j in range(n+1):
            if j:
                p,dp=p*(j-s)/j,(dp*(j-s)-p)/j
            weight=F(1,2**(n-j))
            S+=weight*abs(p); T+=weight*abs(dp)
        B=F(factorial(n)); H=F(0)
        for j in range(n+1): B/=m+s+j; H+=1/(m+s+j)
        total+=B*(S*H+T)
    return total/F(12*A)

@lru_cache(None)
def old(m,q):
    n=3*m; partial=[(F(0),F(0))]
    for k in range(1,24*m+3): partial.append(add(partial[-1],scale(uq(k,q),F(1,k*k))))
    A=0; B=(F(0),F(0))
    for j in range(n+1):
        w=comb(n,j)*comb(4*m+j,n); A+=w; B=add(B,scale(partial[6*(m+j)+2],w))
    return scale(B,F(1,A))

def smith_g(D,beta):
    a,b=map(int,beta); s1=gcd(abs(a),abs(b))
    if not s1: return D*D
    s2=abs(a*a-3*b*b)//s1
    assert s2%s1==0
    return gcd(D,s1)*gcd(D,s2)

def residue_g(D,beta):
    # Independent count of the cokernel of multiplication mod D, for small D.
    a,b=map(int,beta)
    image={( (a*x+3*b*y)%D,(b*x+a*y)%D) for x in range(D) for y in range(D)}
    return D*D//len(image)

eta=F(1,256); C=F(1,2)*(1+U); eps=(F(2),F(1))
rows=[]; assertions=1
for q in ((1,-2),(2,-1),(1,1),(1,0)):
  for n in range(8,41):
    D=2**n; m=(n+2)//3; b=old(m,q); power=(F(1),F(0)); k=0
    while le_real(mul(power,eps),(D*eta,F(0))): power=mul(power,eps); k+=1
    assert le_real(power,(D*eta,F(0))) and not le_real(mul(power,eps),(D*eta,F(0)))
    unit=conj(power); assert norm(unit)==1
    x=scale(mul(power,b),D)
    z=tuple(map(nearest,x)); beta=mul(unit,z)
    assert all(v.denominator==1 for v in beta)
    delta=sub(z,x); assert all(abs(v)<=F(1,2) for v in delta)
    e=sub(scale(beta,F(1,D)),b)
    assert e==scale(mul(unit,delta),F(1,D))
    e0=absupper(e); e1=absupper(e,-1)
    # Use certified rational enclosures rather than period approximations.
    assert e0 <= C*absupper(unit)/D
    assert e1 <= C*absupper(unit,-1)/D
    assert e0*D*D <= C*(2+U)/eta
    assert e1<=C*eta
    g=smith_g(D,beta); assert g==smith_g(D,z)
    assert beta!=(0,0)
    Delta=certificate(m)*sum(map(abs,q))
    other=absupper(scale(beta,F(1,D)),-1)
    score=F(D*D,g)*(Delta+e0)*other
    raw=tuple(map(nearest,scale(b,D))); isotropic_e0=absupper(sub(scale(raw,F(1,D)),b))
    rows.append(dict(q=q,n=n,m=m,D=D,k=k,beta=[str(v) for v in beta],z=list(z),g=g,
      scaled_directional_error_upper=str(e0*D*D),other_error_upper=str(e1),
      scaled_old_error=str(Delta*D*D),relation_certificate_upper=str(score),
      directional_beats_isotropic=e0<isotropic_e0,certificate_below_one=score<1))
    assertions+=12

# Smith gcd independently checked by image enumeration, including zero divisors.
for D in (2,4,8,16):
  for beta in ((0,0),(1,0),(2,1),(3,1),(4,2),(6,-2),(12,4)):
    assert residue_g(D,beta)==smith_g(D,beta); assertions+=1
# Forcing common scalar divisibility buys no reduced denominator gain.
for D in (2,4,8,16):
  for beta in ((1,0),(2,1),(4,2),(6,-2)):
    for c in (2,3,5):
      assert smith_g(c*D,scale(beta,c))==c*c*smith_g(D,beta)
      assert F((c*D)**2,smith_g(c*D,scale(beta,c)))==F(D**2,smith_g(D,beta))
      assertions+=2

# Sharp countermodel: accelerated algebraic input, arbitrarily narrow other-place
# error, but the unit projection has exact cleared norm one at every n >= k.
pell=[(F(1),F(0))]
for j in range(1,41): pell.append(mul(pell[-1],eps))
sharp_cases=[]
for k in range(1,8):
  ak,bk=pell[k]
  for n in range(k,k+9):
    an,bn=pell[n]; a2,b2=pell[2*n]
    D=int(2*ak*an); unit=conj(pell[n]); old_input=scale(conj(pell[2*n]),1/a2)
    transformed=scale(mul(pell[n],old_input),D)
    rounded=tuple(map(nearest,transformed))
    assert rounded==conj(pell[k])
    beta=mul(unit,rounded)
    assert beta==conj(pell[n+k]) and norm(beta)==1
    assert smith_g(D,beta)==1
    assert F(D*D,smith_g(D,beta))*abs(norm(scale(beta,F(1,D))))==1
    assert le_real(pell[n],(F(D)/ak,F(0)))
    assert not le_real(mul(pell[n],eps),(F(D)/ak,F(0)))
    # Input tends to (0,2) with the rational all-place certificate 1/a_(2n)^2.
    assert absupper(old_input) < 1/(a2*a2)
    assert sub((F(2),F(0)),conj(old_input))==old_input
    sharp_cases.append(dict(k=k,n=n,D=D,rounded=list(map(str,rounded)),cleared_norm=1))
    assertions+=9

out=dict(status='pass' ,field='Q(sqrt(3))',M=12,eta=str(eta),projection_cases=len(rows),sharp_countermodel_cases=len(sharp_cases),certificate_below_one=sum(r['certificate_below_one'] for r in rows),
  directional_beats_isotropic=sum(r['directional_beats_isotropic'] for r in rows),
  observed_g_values=sorted({r['g'] for r in rows}),
  warning='Finite QA on fixed test directions; no actual zero relation assumed and no asymptotic gcd growth proved.',rows=rows,sharp_countermodel=sharp_cases)
p=Path(__file__).with_name('unit-directional-projection-checks.json'); p.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k not in ('rows','sharp_countermodel')},ensure_ascii=False,indent=2))
