"""Exact verification of the finite distribution positivity examples."""

from fractions import Fraction as F
from math import comb
import json


def multiply(p,q):
    out=[F(0)]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            out[i+j]+=a*b
    return out


def numerator(N, coefficients):
    nodes={F(a,N):F(c) for a,c in coefficients.items() if c}
    out=[F(0)]*len(nodes)
    for x,c in nodes.items():
        poly=[c*x*(1-x)*(F(1,2)-x)]
        for y in nodes:
            if y!=x:
                poly=multiply(poly,[y*(1-y),F(1)])
        out=[a+b for a,b in zip(out,poly)]
    return out


def distribution(N,d,j):
    assert N%d==0 and 0<j<N//d
    out={}
    def add(a,c):
        a%=N
        if a==0 or 2*a==N:
            return
        if 2*a>N:
            a=N-a
            c=-c
        out[a]=out.get(a,F(0))+c
    add(d*j,F(1))
    for k in range(d):
        add(j+k*(N//d),F(-d))
    return {a:c for a,c in out.items() if c}


def bernoulli_numbers(n):
    out=[F(1)]
    for k in range(1,n+1):
        out.append(-sum(F(comb(k+1,j))*out[j] for j in range(k))/(k+1))
    return out


def bernoulli(k,x,b):
    return sum(F(comb(k,j))*b[j]*x**(k-j) for j in range(k+1))


def main():
    r1=distribution(12,2,2)
    r2=distribution(12,3,1)
    assert r1=={2:F(-2),4:F(3)}
    assert r2=={1:F(-3),3:F(4),5:F(-3)}
    original={1:F(5),5:F(-12)}
    repaired={a:2*original.get(a,0)+4*r1.get(a,0)+3*r2.get(a,0)
              for a in range(1,6)}
    assert repaired=={1:1,2:-8,3:12,4:12,5:-33}
    p=numerator(12,repaired)
    expected=[F(5,17915904)*c for c in (0,23,5580,25920,0)]
    assert p==expected
    assert all(c>=0 for c in p) and any(c>0 for c in p)
    simpler={1:1,2:-2,4:3,5:-2}
    p2=numerator(12,simpler)
    assert p2==[F(1925,40310784),F(325,2985984),F(7,3072),F(17,1728)]
    assert all(c>0 for c in p2)

    # Exact kernel identity and uniform-bound audits at rational test points.
    t0,w0=F(3,16),F(3,64)
    bounds=products=0
    for den in range(3,30):
        for num in range(1,den):
            x=F(num,den);tx=x*(1-x);wx=tx*(F(1,2)-x)
            for u in (F(0),F(1,1000),F(1,10),F(1),F(1000)):
                value=wx/w0*(u+t0)/(u+tx)
                assert abs(value)<=F(8,3)
                bounds+=1
            assert abs(wx/w0)<=F(8,3)
            bounds+=1
    for h in (F(-1,10),F(-1,20),F(0),F(1,30)):
        for k in (F(-1,9),F(-1,25),F(1,40)):
            for v in (F(0),F(1,5),F(1),F(16,3)):
                gh,gk=1/(1+h*v),1/(1+k*v)
                assert gh*gk==(h*gh-k*gk)/(h-k)
                products+=1

    # Distribution constants checked independently on rational odd-order moments.
    bs=bernoulli_numbers(13)
    moments=0
    for d in range(2,8):
        for x in (F(1,7),F(1,4),F(2,5)):
            for k in (1,3,5,7,9,11,13):
                lhs=sum(bernoulli(k,(x+j)/d,bs) for j in range(d))
                assert lhs==F(1,d**(k-1))*bernoulli(k,x,bs)
                moments+=1

    print(json.dumps({
        "status":"all_passed",
        "N12_repaired_integer_direction": [int(repaired[a]) for a in range(1,6)],
        "N12_polynomial_coefficients": [str(c) for c in p],
        "N12_positive_factor": "5*u*(23+5580*u+25920*u^2)/17915904",
        "normalized_kernel_bound_checks":bounds,
        "resolvent_algebra_checks":products,
        "odd_moment_distribution_checks":moments,
        "proof_limit":"No assertion of termination for zero directions or of Milnor B."
    },indent=2))


if __name__=='__main__':
    main()
