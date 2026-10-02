#!/usr/bin/env python3
"""Exact regression checks for the two-channel proof; standalone, no imports from older packages."""
from pathlib import Path
from collections import defaultdict
import math,json
import sympy as s
X,Y,z,lam=s.symbols('X Y z lam')
checks=0;results=[]
w=2*(X+X**-1)-3*(X**3+X**-3)+X**5+X**-5
assert s.expand(w*X**2-X*(Y**-1+2-3*Y).subs(Y,X**4)-X**3*(-3*Y**-1+2+Y).subs(Y,X**4))==0
checks+=1
A=z+2-3/z;B=-3*z+2+1/z
assert s.expand((3*z+1)*A+(z+3)*B)==0
checks+=1
# Derive the exceptional p=3 base matrix from twisted shift matrices.
E=s.Matrix([[0,1,0],[0,0,1],[lam,0,0]])
AA=E+2*s.eye(3)-3*E.inv();BB=-3*E+2*s.eye(3)+E.inv()
row1=AA[1,:]-z*AA[0,:];row2=BB[2,:]-z*BB[1,:]
C=s.Matrix.vstack(row1,row2).extract([0,1],[0,2]).subs(lam,z**3)
expected=3/z*(z*z+z+1)*(z*z-3*z+1)
assert s.factor(C.det()-expected)==0
checks+=1
for p,m in [(3,3),(3,6),(3,9),(3,12),(3,27),(5,5),(5,10),(5,20),(5,25),(7,7),(7,14),(7,49),(11,11)]:
    E=s.zeros(m)
    for b in range(m):E[b,(b+1)%m]=1
    A=E+2*s.eye(m)-3*E.T;B=-3*E+2*s.eye(m)+E.T
    rows=[list(A[b,:]) for b in range(m) if (4*b+1)%p]+[list(B[b,:]) for b in range(m) if (4*b+3)%p]
    C=s.Matrix(rows)
    assert C*s.ones(m,1)==s.zeros(C.rows,1)
    assert C.to_DM().rank()==m-1
    checks+=2
    results.append({'kind':'rectangular_unique_up_to_constant','p':p,'m':m,'rank':m-1})

def p_weights(N,p,k):
    # Sum p^(-v) along the full eventually periodic multiplication orbit.
    L=N//(p**k)
    order=int(s.n_order(p,L))
    weights=defaultdict(lambda:s.Rational(0))
    for v in range(k):weights[pow(p,v,N)]+=s.Rational(1,p**v)
    for v in range(k,k+order):
        weights[pow(p,v,N)]+=s.Rational(1,p**v)/(1-s.Rational(1,p**order))
    return weights

bands=[(1,2),(-1,2),(3,-3),(-3,-3),(5,1),(-5,1)]
def hcol(M,a):
    N=2*M;h=[0]*N
    for j,c in bands:
        h[(2*a+j)%N]+=c;h[(-2*a+j)%N]-=c
    return h

def corrected_matrix(e,p,k):
    M=2**e*p**k;N=2*M
    allowed=[a for a in range(1,(M+1)//2) if math.gcd(a,M)==1]
    units=[u for u in range(1,N//2) if math.gcd(u,N)==1]
    weights=p_weights(N,p,k)
    cols=[]
    for a in allowed:
        h=hcol(M,a)
        cols.append(s.Matrix([sum(c*h[(r*u)%N] for r,c in weights.items()) for u in units]))
    return M,allowed,units,s.Matrix.hstack(*cols)

def cot_poly(N,j):
    # Finite differentiated geometric sum, avoiding rational-function inversion.
    d=N//math.gcd(N,j)
    return -1-s.Rational(2,d)*sum(r*X**((j*r)%N) for r in range(1,d))

def reduce_coeff(coeff,N):
    phi=s.Poly(s.cyclotomic_poly(N,X),X)
    poly=s.Poly(sum(c*X**j for j,c in enumerate(coeff)),X)
    rem=s.rem(poly,phi)
    return s.Matrix([rem.nth(j) for j in range(phi.degree())])

for e,p,k in [(1,3,1),(2,3,1),(3,3,1),(4,3,1),(5,3,1),(2,3,2),(3,3,2),(2,3,3),(2,5,1),(3,5,1),(2,5,2),(2,7,1),(3,7,1),(2,7,2)]:
    M,allowed,units,K=corrected_matrix(e,p,k)
    assert K.to_DM().rank()==len(allowed)
    checks+=1
    results.append({'kind':'corrected_operator_full_rank','M':M,'e':e,'p':p,'k':k,'shape':[K.rows,K.cols],'rank':len(allowed)})
    if M in [12,20,24,36]:
        N=2*M;phi=s.Poly(s.cyclotomic_poly(N,X),X)
        AU=s.Matrix.hstack(*[s.Matrix([s.Poly(s.rem(2*cot_poly(N,u),phi.as_expr(),X),X).nth(j) for j in range(phi.degree())]) for u in units])
        P=[]
        for a in allowed:
            coeff=[0]*N
            for r in range(1,M):
                for j,c in bands:
                    coeff[((2*a+j)*r)%N]+=c
                    coeff[((-2*a+j)*r)%N]-=c
            P.append(reduce_coeff(coeff,N))
        assert s.Matrix.hstack(*P)==AU*K
        checks+=1
        results.append({'kind':'original_product_equals_corrected_map','M':M})
# Exact arithmetic check that the two bad output residues are never adjacent for p>=5.
for p in [5,7,11,13,17]:
    a=(-pow(4,-1,p))%p;b=(-3*pow(4,-1,p))%p
    assert len({a,(a-1)%p,b,(b-1)%p})==4
    checks+=1
out={'checks_passed':checks,'p3_determinant':str(s.factor(expected)),'results':results,'scope':'Exact regressions only. The all-e,k,p theorem rests on the written proof and requires independent audit.'}
Path(__file__).with_name('exact-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
