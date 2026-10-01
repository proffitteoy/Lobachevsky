#!/usr/bin/env python3
"""Independent exact audit. Does not import or execute the author's program.

Rodrigues sums are rebuilt by tail-weight interchange; sine ratios by their
recurrence; R7 derivatives by polynomial differentiation; ideal indices by
determinantal divisors and separately by finite quotient enumeration.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, gcd, isqrt, prod
from pathlib import Path
import hashlib
import json
import platform

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'frozen'
EXPECTED = 'd51e16367d8382a98078232c54601f0959e998925e7bb8f395d37b1c4a005b62'
assert hashlib.sha256((SRC/'UNIT_ANISOTROPIC_DIRECTIONAL_PROJECTION_ZH.md').read_bytes()).hexdigest() == EXPECTED

def plus(x,y): return (x[0]+y[0],x[1]+y[1])
def times(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def scalar(x,c): return (x[0]*c,x[1]*c)
def minus(x,y): return plus(x,scalar(y,-1))
def conjugate(x): return (x[0],-x[1])
def fieldnorm(x): return x[0]**2-3*x[1]**2
def power(x,n):
    if n < 0:
        return power(scalar(conjugate(x),1/Q(fieldnorm(x))),-n)
    y = (Q(1),Q(0))
    while n:
        if n&1: y=times(x,y)
        x=times(x,x); n//=2
    return y
def sign(x):
    a,b=x
    if a==0: return (b>0)-(b<0)
    if b==0: return (a>0)-(a<0)
    if a>0 and b>0: return 1
    if a<0 and b<0: return -1
    comparison=(a*a>3*b*b)-(a*a<3*b*b)
    return comparison if a>0 else -comparison
def abs_field(x): return x if sign(x)>=0 else scalar(x,-1)
def round_coordinate(x): return (2*x.numerator+x.denominator)//(2*x.denominator)

@lru_cache(None)
def sine_ratio(k):
    # c = 2 cos(pi/6) = sqrt(3), u_(j+1)=c u_j-u_(j-1).
    before,current=(Q(0),Q(0)),(Q(1),Q(0))
    if k==0: return before
    for _ in range(1,k):
        before,current=current,minus(times((0,1),current),before)
    return current

@lru_cache(None)
def original_input(m,q):
    weights=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
    A=sum(weights)
    # Interchange the complete finite sum, rather than averaging partial sums.
    out=(Q(0),Q(0))
    for t in range(1,24*m+3):
        tail_weight=sum(weights[j] for j in range(3*m+1) if t<=6*(m+j)+2)
        U=plus(scalar(sine_ratio(t),q[0]),scalar(sine_ratio(5*t),q[1]))
        out=plus(out,scalar(U,Q(tail_weight,A*t*t)))
    return out

def evaluate(poly,x):
    v=Q(0)
    for c in reversed(poly): v=v*x+c
    return v

@lru_cache(None)
def rational_certificate(m):
    n=3*m
    polys=[[Q(1)]]
    # Build coefficient lists for prod_(a=1)^j (a-X)/j! first.
    for j in range(1,n+1):
        p=[Q(0)]*(j+1)
        for i,c in enumerate(polys[-1]):
            p[i]+=c; p[i+1]-=c/j
        polys.append(p)
    A=sum(comb(n,j)*comb(4*m+j,n) for j in range(n+1))
    total=Q(0)
    for k in (3,4,5,7,8):
        s=Q(k,6)
        S=T=Q(0)
        for j,p in enumerate(polys):
            derivative=[i*p[i] for i in range(1,len(p))]
            S+=Q(1,2**(n-j))*abs(evaluate(p,s))
            T+=Q(1,2**(n-j))*abs(evaluate(derivative,s))
        denominators=[m+s+j for j in range(n+1)]
        total+=Q(factorial(n))/prod(denominators)*(S*sum(1/d for d in denominators)+T)
    return total/(12*A)

def ideal_index(D,z):
    # Gcd of all rank-two minors of [D I_2 | multiplication(z)].
    a,b=map(int,z)
    columns=[(D,0),(0,D),(a,b),(3*b,a)]
    ans=0
    for i in range(4):
        for j in range(i+1,4):
            ans=gcd(ans,abs(columns[i][0]*columns[j][1]-columns[i][1]*columns[j][0]))
    return ans

def quotient_index(D,z):
    a,b=map(int,z)
    outputs={((a*x+3*b*y)%D,(b*x+a*y)%D) for x in range(D) for y in range(D)}
    return D*D//len(outputs)

den=1<<256
sqrt_lo=Q(isqrt(3*den*den),den)
sqrt_hi=sqrt_lo+Q(1,den)
assert sqrt_lo**2<3<sqrt_hi**2
def envelope(x):
    a,b=x
    return max(abs(a+b*sqrt_lo),abs(a+b*sqrt_hi))

author=json.loads((SRC/'unit-directional-projection-checks.json').read_text())
assert len(author['rows'])==132 and len(author['sharp_countermodel'])==63
eps=(Q(2),Q(1)); eta=Q(1,256)
audit_rows=[]
for saved in author['rows']:
    q=tuple(saved['q']); n=saved['n']; m=(n+2)//3; D=2**n
    old=original_input(m,q)
    k=0
    while sign(minus((D*eta,0),power(eps,k+1)))>=0: k+=1
    inverse=power(eps,k); unit=conjugate(inverse)
    x=scalar(times(inverse,old),D)
    z=tuple(Q(round_coordinate(t)) for t in x)
    beta=times(unit,z)
    assert beta!=(0,0) and all(t.denominator==1 for t in beta)
    assert k==saved['k'] and m==saved['m'] and D==saved['D']
    assert list(map(str,beta))==saved['beta'] and list(map(int,z))==saved['z']
    g=ideal_index(D,beta)
    assert g==ideal_index(D,z)==saved['g']
    error=minus(scalar(beta,Q(1,D)),old)
    e0=envelope(error); e1=envelope(conjugate(error))
    Delta=sum(map(abs,q))*rational_certificate(m)
    other=envelope(conjugate(scalar(beta,Q(1,D))))
    score=Q(D*D,g)*(Delta+e0)*other
    assert str(e0*D*D)==saved['scaled_directional_error_upper']
    assert str(e1)==saved['other_error_upper']
    assert str(Delta*D*D)==saved['scaled_old_error']
    assert str(score)==saved['relation_certificate_upper']
    assert (score<1)==saved['certificate_below_one']
    raw=tuple(Q(round_coordinate(t)) for t in scalar(old,D))
    ordinary=envelope(minus(scalar(raw,Q(1,D)),old))
    assert (e0<ordinary)==saved['directional_beats_isotropic']
    H=(Q(1,2),Q(1,2))
    # Exact algebraic inequalities, independent of rational interval bounds.
    assert sign(minus(scalar(times(H,eps),1/eta),scalar(abs_field(error),D*D)))>=0
    assert sign(minus(scalar(H,eta),abs_field(conjugate(error))))>=0
    cleared=Q(abs(fieldnorm(beta)),g)
    assert cleared.denominator==1 and cleared>=1
    assert cleared==Q(abs(fieldnorm(z)),g)
    assert cleared==Q(D*D,g)*abs(fieldnorm(scalar(beta,Q(1,D))))
    audit_rows.append(dict(q=list(q),n=n,m=m,unit_exponent=k,g=g,
                           exact_cleared_norm=str(cleared),certificate_below_one=score<1))

enumeration_count=0
for D in (1,2,3,4,5,6,8,9,11,12,16):
    for a in range(-6,7):
        for b in range(-6,7):
            assert quotient_index(D,(a,b))==ideal_index(D,(a,b))
            enumeration_count+=1

scaling_count=0
for D in (2,3,4,6,8,12,16,25):
    for beta in ((1,0),(2,1),(4,2),(6,-2),(0,0),(3,3)):
        for c in (2,3,5,7):
            g=ideal_index(D,beta); enlarged=ideal_index(c*D,scalar(beta,c))
            assert enlarged==c*c*g
            assert Q((c*D)**2,enlarged)==Q(D*D,g)
            scaling_count+=1

pell_rows=[]
for k in range(1,21):
    ak,bk=power(eps,k)
    for offset in range(21):
        n=k+offset; an,bn=power(eps,n); a2,b2=power(eps,2*n)
        D=int(2*ak*an); u=power(eps,-n)
        original=scalar(power(eps,-2*n),1/a2)
        x=scalar(times(power(eps,n),original),D)
        assert x==(ak+ak/a2,-ak*b2/a2)
        z=tuple(Q(round_coordinate(t)) for t in x)
        assert z==power(eps,-k)
        beta=times(u,z); result=scalar(beta,Q(1,D))
        assert beta==power(eps,-n-k) and fieldnorm(beta)==1
        assert ideal_index(D,beta)==1
        assert Q(D*D)*abs(fieldnorm(result))==1
        assert sign(original)>0 and sign(minus((1/(a2*a2),0),original))>0
        assert plus(original,conjugate(original))==(2,0)
        other_error=abs_field(conjugate(minus(result,original)))
        # Extra uniform (all n>=k) bound, stronger than the stated limit.
        assert sign(minus(scalar(power(eps,-2*k),4),other_error))>0
        pell_rows.append(dict(k=k,n=n,D=D,z=list(map(str,z)),cleared_norm=1,
                              uniform_other_error_lt_4_epsilon_minus_2k=True))

pell_by_pair={(row['k'],row['n']):row for row in pell_rows}
for saved in author['sharp_countermodel']:
    checked=pell_by_pair[(saved['k'],saved['n'])]
    assert saved['D']==checked['D']
    assert saved['rounded']==checked['z']
    assert saved['cleared_norm']==checked['cleared_norm']==1

# Exact finite-state saturation at all primes above 2, including ramification.
saturation_count=0
for a in range(-12,13):
    for b in range(-12,13):
        Nz=abs(a*a-3*b*b)
        if Nz==0: continue
        odd=Nz
        while odd%2==0: odd//=2
        two_part=Nz//odd
        D=1
        while D<=Nz: D*=2
        g=ideal_index(D,(a,b))
        assert g==two_part and Q(Nz,g)==odd
        saturation_count+=1

summary=dict(status='pass',python=platform.python_version(),
    target_sha256=EXPECTED,original_rows_recomputed=len(audit_rows),
    original_countermodel_rows=len(author['sharp_countermodel']),
    independent_pell_cases=len(pell_rows),ideal_quotient_enumerations=enumeration_count,
    common_scaling_cases=scaling_count,dyadic_finite_state_cases=saturation_count,
    directional_beats_isotropic=author['directional_beats_isotropic'],
    observed_g_values=sorted({r['g'] for r in audit_rows}),
    relation_certificate_below_one=sum(r['certificate_below_one'] for r in audit_rows),
    independence='No import of author code; independent finite-sum ordering, polynomial derivative, determinantal-divisor ideal index, and exact Q(sqrt(3)) inequalities.',
    limits='Finite exact checks are not a general-field implementation or an infinite-order proof about actual relation directions.',
    rows=audit_rows,pell_cases=pell_rows)
(ROOT/'independent-projection-checks.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ('rows','pell_cases')},ensure_ascii=False,indent=2))
