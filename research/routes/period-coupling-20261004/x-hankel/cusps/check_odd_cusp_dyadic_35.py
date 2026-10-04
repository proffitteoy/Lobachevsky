from fractions import Fraction as Q
import json
from pathlib import Path


def B2(x):
    x %= 1
    return x*x-x+Q(1,6)


def r(f,a,c):
    return sum(((-1)**(j-1))*(B2(Q(a*j,c)-Q(1,f))-B2(Q(a*j,c)+Q(1,f))) for j in range(1,c+1))/ (4 if f==4 else 6)


def chi(f,n):
    if f==4:
        return 0 if n%2==0 else (1 if n%4==1 else -1)
    return 0 if n%3==0 else (1 if n%3==1 else -1)


def plus(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(a,x): return tuple(a*b for b in x)
def J(x): return (x[1],-x[0])
def rot(x,k):
    for _ in range(k%4): x=J(x)
    return x

def P(x,ell):
    if ell%5==0: return (Q(0),Q(0))
    return rot(x,{1:0,2:1,4:2,3:3}[ell%5])

def sieve(x,f,S):
    for ell in S: x=plus(x,scale(-Q(chi(f,ell),ell*ell),P(x,ell)))
    return x

def primes(n):
    return [a for a in range(2,n+1) if all(a%b for b in range(2,int(a**.5)+1))]

assert [r(4,a,5) for a in range(5)]==[Q(0),Q(1,20),Q(3,20),Q(-3,20),Q(-1,20)]
assert [r(3,a,5) for a in range(5)]==[Q(0),Q(0),Q(4,45),Q(-4,45),Q(0)]
assert r(3,1,3)==Q(2,27)
v4=(Q(-3,20),Q(1,20)); v3=(Q(0),Q(-4,45))
assert plus(J(v4),scale(-1,v4))==(Q(1,5),Q(1,10))
assert scale(-2,v4)==(Q(3,10),Q(-1,10))

# Matrix identity for arbitrary rational t, all dyadic residues.
for k in range(8):
    for t in [(Q(1),Q(0)),(Q(0),Q(1))]:
        u=rot(t,-k)
        b1=-2*u[0]-6*u[1]; b2=-2*u[0]+4*u[1]
        repaired=plus(t,rot(plus(scale(b1,plus(J(v4),scale(-1,v4))),scale(-2*b2,v4)),k))
        assert repaired==(0,0)

results=[]
# Only three small cutoff cases; this is exact regression, not a numerical search.
for p in [7,11,13]:
    N=6*p*p; Z=2*p*p; D=1; k=0
    while D<=Z: D*=2;k+=1
    S=[ell for ell in primes(Z) if ell!=p]
    A={f:Q(1) for f in [3,4]}; C=Q(1)
    for ell in S:
        for f in [3,4]: A[f]*=1-Q(chi(f,ell),ell*ell)
        if ell!=3: C*=1-Q(1,ell*ell)
    eps=(-1)**k
    # rho arbitrary here: linearity tested at two values, not inferred from numerics.
    for rho in [Q(0),Q(2,3)]:
        t=plus(sieve(v4,4,S),scale(-3*rho,sieve(v3,3,S)))
        t=plus(t,scale(A[3]-A[4],rot(v4,k)))
        t=plus(t,scale(3*rho*eps*C/2,rot(plus(v3,scale(-1,J(v3))),k)))
        u=rot(t,-k)
        b1=-2*u[0]-6*u[1]; b2=-2*u[0]+4*u[1]
        alpha=[-b1-b2,b1,b2]
        assert sum(alpha)==0
        for a in range(1,5):
            # Direct Bernoulli-vector evaluation of the delayed repair.
            correction=sum(alpha[j]*r(4,3*(2**j)*D*a,5) for j in range(3))
            target=t[a-1] if a in [1,2] else (-t[1] if a==3 else -t[0])
            assert target+correction==0
        # c3 coefficient normalized by i*pi^2 and written through rho.
        old_c3=-2*rho*C/9
        fix_c3=3*rho*eps*C/2*(r(3,4*D,3)-r(3,8*D,3))
        assert old_c3+fix_c3==0
        assert all(r(4,3*(2**j)*D,3)==0 for j in range(3))
    assert 3*D>N
    results.append({'p':p,'N':N,'D':D,'k_mod_4':k%4,'sieve_primes':len(S),'all_checks':'PASS'})

out={'bernoulli_tables':'PASS','dyadic_matrix_identity':'PASS','c3_and_c5_repairs':'PASS','cases':results}
Path(__file__).with_name('odd_cusp_dyadic_35_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))

# Additional standard-cusp triangular chain, with the same tiny cutoff set.
for p in [7,11,13]:
    N=6*p*p; Z=2*p*p; D=1; k=0; U=1; j=0
    while D<=Z: D*=2;k+=1
    while U<=N: U*=3;j+=1
    S=[ell for ell in primes(Z) if ell!=p]
    B=Q(1); K=Q(1)
    for ell in S:
        B*=1-Q(chi(4,ell),ell**3)
        if ell!=2: K*=1-Q(1,ell**2)
    a=-U*B; eta=chi(4,U); b=-(eta*K+a)/8
    assert B+a/U==0
    assert Q(1)-Q(4,3)+Q(3,9)==0
    assert -(K+a*eta)/16-b*eta/2==0
    assert sum([1,-4,3])==0
    # All dyadic E sources are integer source cusps at c2,c3,c4,c6.
    for c in [2,3,4,6]:
        assert all((3*(2**e)*D)%c==0 for e in range(3))
    assert plus(scale(-2,v4),scale(4,J(v4)))==(Q(1,2),Q(1,2))
    for a5 in range(1,5):
        direct=r(4,3*U*a5,5)-4*r(4,9*U*a5,5)+3*r(4,27*U*a5,5)
        vv=P(plus(scale(-2,v4),scale(4,J(v4))),U)
        expect=vv[a5-1] if a5 in [1,2] else (-vv[1] if a5==3 else -vv[0])
        assert direct==expect
    import math
    PP=math.prod(S)
    assert math.lcm(PP,4*D,9*U)==12*U*math.lcm(PP,D)

out['standard_2364_triangular_repair']='PASS'
Path(__file__).with_name('odd_cusp_dyadic_35_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print('standard_2364_triangular_repair: PASS')
