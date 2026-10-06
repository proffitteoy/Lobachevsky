from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent/'input'))
import sympy as s
from functools import lru_cache
from actual_ray_one_third import A,k as kvar
T=s.symbols('t')
@lru_cache(None)
def coefficients(k,e):
    num=s.Poly(T**e*s.prod((T+j*j)**5 for j in range(1,k+1)),T)
    den=s.Poly(s.prod(T+j*j for j in range(k+1,2*k+1)),T)
    p,rem=s.div(num,den)
    beta={j:s.cancel(rem.eval(-j*j)/s.diff(den.as_expr(),T).subs(T,-j*j)) for j in range(k+1,2*k+1)}
    return p,beta

def harmonic(n,p):return sum((s.Rational(1,j**p) for j in range(1,n+1)),s.S.Zero)

def jet(k,e,m):
    p,beta=coefficients(k,e)
    if m not in (1,3):raise ValueError(m)
    ppart=sum((v*(-1)**(l+1)*s.binomial(2*l+1,m)*s.bernoulli(2*l+1-m,0) for (l,),v in p.terms() if 2*l+1>=m),s.S.Zero)
    ss=m+2; mul=(m+1)//2
    apart=ppart+sum((v*mul*(harmonic(j-1,ss)+harmonic(j,ss)) for j,v in beta.items()),s.S.Zero)
    return s.cancel(apart)

def seed(k,d=2):
    gam=s.factorial(4*k+1)/(s.factorial(k)**12*(k+1)**(2*d))
    ans=[]
    for e in (2,3,4):
        _,b=coefficients(k,e)
        fac=gam*s.Rational((-1)**e,k**(2*e))
        ans.append([fac*sum(b.values()),fac*jet(k,e,1),fac*jet(k,e,3)])
    return s.Matrix(ans)
if __name__=='__main__':
    U=seed(1)
    print('U1=',U)
    print('det=',s.factor(U.det()))
    for n in range(1,4):
        err=seed(n+1)-A.subs(kvar,n)*seed(n)
        print('step',n,'zero',err==s.zeros(3),'err',err if err!=s.zeros(3) else '-')
