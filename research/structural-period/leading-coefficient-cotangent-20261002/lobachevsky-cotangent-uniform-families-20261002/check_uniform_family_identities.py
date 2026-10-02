#!/usr/bin/env python3
"""Exact regression of identities used in the uniform proofs; finite tests are not the proof."""
from pathlib import Path
import json, math
import sympy as s
X=s.symbols('X')
checks=0

def group(poly,n):
    out=[s.S.Zero]*n
    for term in s.expand(poly).as_ordered_terms():
        power=int(term.as_powers_dict().get(X,0))
        coeff=term/X**power
        assert not coeff.has(X)
        out[power % n]+=coeff
    return s.Poly(sum(c*X**j for j,c in enumerate(out)),X,domain=s.QQ)

def rem(poly,n):
    return s.rem(group(poly,n),s.Poly(s.cyclotomic_poly(n,X),X))

def cot_i(j,n):
    phi=s.Poly(s.cyclotomic_poly(n,X),X)
    z=group(X**j,n)
    return s.rem((1+z.as_expr())*s.invert(1-z.as_expr(),phi.as_expr(),X),phi.as_expr(),X)

def P(M,q):
    p=0
    for r in range(1,M):
        for a,c in q.items():
            p+=c*(X**(2*a*r)-X**(-2*a*r))*(X**r-X**(-r))**4*(X**r+X**(-r))
    return group(p,2*M)

w=2*(X+X**-1)-3*(X**3+X**-3)+(X**5+X**-5)
assert s.expand(w-X**-5*(X**2-1)**4*(X**2+1))==0
checks+=1
for M in [3,4,5,8,9,10,16,25]:
    n=2*M
    q={a:s.Rational((-1)**a,a+1) for a in range(1,(M+1)//2) if math.gcd(a,M)==1}
    polynomial=P(M,q)
    cotexpression=0
    for a,c in q.items():
        for k,b in [(1,2),(-1,2),(3,-3),(-3,-3),(5,1),(-5,1)]:
            cotexpression+=2*c*b*cot_i(2*a+k,n)
    assert rem(polynomial.as_expr()-cotexpression,n).is_zero
    checks+=1
    Q=sum(c*(X**(2*a)-X**(-2*a)) for a,c in q.items())
    H=group(w*Q,n)
    assert all(coeff==0 for (j,),coeff in H.terms() if j % 2==0)
    assert group(H.as_expr()+H.as_expr().subs(X,1/X),n).is_zero
    checks+=2
    if M & (M-1)==0:
        assert all(math.gcd(j,n)==1 for (j,),coeff in H.terms() if coeff)
        assert s.rem(group(Q,n),s.Poly(X**4-1,X)).is_zero
        checks+=2

for m in [3,5,9,15,25]:
    M=2*m
    q={a:s.Rational((-1)**((a-1)//2),a+2) for a in range(1,m,2) if math.gcd(a,m)==1}
    qprime={}
    for a,c in q.items():
        aa=a if 2*a<m else m-a
        cc=c if 2*a<m else -c
        assert aa not in qprime
        qprime[aa]=cc
    p=P(M,q)
    averaged=s.expand((p.as_expr()+p.as_expr().subs(X,-X))/2)
    lower=P(m,qprime).as_expr().subs(X,X**2)
    assert rem(averaged-lower,2*M).is_zero
    checks+=1
    assert len(qprime)==s.totient(m)//2
    checks+=1

# Half-grid removal at representative positive and negative odd j, including j=M.
for M in [3,5,9,15]:
    k=pow(2,-1,M)
    # Embed zeta_M as X^2 in Q(zeta_2M).
    for j in [-5,-3,-1,1,3,5,M]:
        if j % M:
            value=2*cot_i(2*j,2*M)-cot_i(2*k*j,2*M)
        else:
            value=0
        assert rem(cot_i(j,2*M)-value,2*M).is_zero
        checks+=1

out={'checks_passed':checks,'verdict':'Exact identity regressions passed. Uniform statements follow from the proofs, not the tested modulus list.'}
Path(__file__).with_name('identity-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
