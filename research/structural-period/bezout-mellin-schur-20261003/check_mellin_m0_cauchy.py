#!/usr/bin/env python3
"""Bounded actual m=0 Mellin Gram reconstruction and full-place joint cost.
Published construction is compared with a separate polynomial-moment assembly.
No numerical periods, hypothetical-relation assertion, or large scan.
"""
from pathlib import Path
from math import factorial,comb,lcm,prod,log
from fractions import Fraction as F
import sys,json
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'published/experiments/results/2026-09-30-arithmetic-integration'))
from algorithms import Field,make_mellin,coefficients,regular_mod,smith_profile,retained_smith_lower

def ap(a,u,n,M):return prod(a+1+M*(u+j)for j in range(n+1))
def inner(C,cs,u,v):
    return sum((w/C.rat((a+1+C.M*u)*(a+1+C.M*v))for a,w in enumerate(cs)if w!=C.z),C.z)
def cost(C,g,d):
    D=lcm(*(x.denominator for z in [g,d]for x in C.cs(z)))
    A=C.mulmat(C.rat(D)*g).row_join(C.mulmat(C.rat(D)*d))
    assert all(x.q==1 for x in A)
    A=s.Matrix(A.tolist()).applyfunc(int)
    return F(D**C.r,abs(int(hermite_normal_form(A).det())))
def val(n,p):
    n=abs(n);v=0
    if n==0:raise ValueError('zero')
    while n%p==0:n//=p;v+=1
    return v
def fv(x,p):return val(x.numerator,p)-val(x.denominator,p)
def fl(x):return log(abs(x.numerator))-log(x.denominator)

def run(M,q,n):
    C=Field(M);obj=make_mellin(C,q,n,0);reg=obj['regularizer'];t=reg['t']
    R,D,S,Z,lam=[reg[k]for k in ['R','D','S','Z','lam']]
    P=((t**M-1)*R).exquo(D);V=S*D
    W=((t**M-1)**2*R*R*S).exquo(D)
    assert W==P*P*V
    cross=((t**M-1)*R*R*S).exquo(D)
    H=(R*R*S-lam*R).exquo(D)
    wc,vc,hc=[coefficients(C,x)for x in [W,cross,H]]
    E=[(0,0)]+[(j,0)for j in range(1,n+1)]+[(0,j)for j in range(1,n+1)]
    I=[(i,j)for i in range(n)for j in range(n)]
    N=(n+1)**2;b=2*n+1;t0=n*n
    part1=[C.z];part2=[C.z]
    for k in range(1,2*M*n+1):
        u=C.U(q,k);part1.append(part1[-1]+u/C.rat(k));part2.append(part2[-1]+u/C.rat(k*k))
    K=[[C.z for j in range(N)]for i in range(N)]
    for i,(u,v)in enumerate(E):
        for j,(w,z)in enumerate(E):
            a0=M*(u+w);b0=M*(v+z)
            finite=-part2[a0] if a0==b0 else (part1[b0]-part1[a0])/C.rat(b0-a0)
            K[i][j]=C.rat(lam)*finite+inner(C,hc,u+w,v+z)
    for e,(u,v)in enumerate(E):
        for j,(i,k)in enumerate(I):
            z=sum((w/C.rat(ap(a,u,i,M)*ap(a,v,k,M))for a,w in enumerate(vc)if w!=C.z),C.z)*C.rat((-1)**(i+k))
            K[e][b+j]=K[b+j][e]=z
    for row,(i,j)in enumerate(I):
        for col,(k,l)in enumerate(I):
            z=sum((w/C.rat(ap(a,0,i+k,M)*ap(a,0,j+l,M))for a,w in enumerate(wc)if w!=C.z),C.z)
            K[b+row][b+col]=z*C.rat((-1)**(i+j+k+l)*comb(i+k,i)*comb(j+l,j))
    # Published hyperbola matrix, transformed by an integer unimodular Pascal block.
    U=[[C.rat(int(i==j))for j in range(N)]for i in range(N)]
    for row,(i,j)in enumerate(I):
        for col,(k,l)in enumerate(I):
            U[b+row][b+col]=C.rat((-1)**(i+j-k-l)*comb(i,k)*comb(j,l) if k<=i and l<=j else 0)
    original=C.mm(C.mm(U,obj['Hnew']),C.trans(U))
    diag=[1]*b+[M**(i+j)*factorial(i)*factorial(j)for i,j in I]
    assert all(original[i][j]==K[i][j]*C.rat(diag[i]*diag[j])for i in range(N)for j in range(N))
    factor=M**(2*n*n*(n-1))*prod(factorial(i)for i in range(n))**(4*n)
    assert prod(diag)**2==factor
    gamma=C.det(obj['H']);delta=C.det(obj['interior'])
    assert gamma!=C.z and delta!=C.z
    if n<=2:
        assert C.det(K)*C.rat(factor)==gamma
        assert C.det([r[b:]for r in K[b:]])*C.rat(factor)==delta
    J=cost(C,gamma,delta);Jnew=cost(C,gamma/C.rat(factor),delta/C.rat(factor))
    assert Jnew==factor**C.r*J
    cert=J*obj['aid']*obj['other']**(C.r-1)
    assert cert==Jnew*(obj['aid']/factor)*(obj['other']/factor)**(C.r-1)
    cutoff=obj['cutoff'];num=J.numerator;den=J.denominator;local=[]
    for p in s.primerange(2,cutoff+1):
        p=int(p);e=fv(J,p)
        while num%p==0:num//=p
        while den%p==0:den//=p
        # Common entry clearing; full joint cost already includes all branches.
        ell=max([0]+[val(x.denominator,p)for row in obj['Hnew']for z in row for x in C.cs(z)])
        prof=smith_profile(regular_mod(C,obj['interior'],p,4,ell),p,4)
        retained=retained_smith_lower(prof,C.r,t0,b)
        exact=C.r*ell*N-e
        assert retained<=exact
        if retained or e:local.append({'p':p,'entry_clearing':ell,'retained_lower':retained,'actual_scaled_joint_exponent':exact,'cost_exponent':e})
    assert num==1
    return {'M':M,'q':q,'n':n,'filter_m':0,'matrix_size':N,'interior_size':t0,'boundary_size':b,
            'polynomial_weight_degree':W.degree(),'period_coefficient':str(lam),'factor':str(factor),
            'joint_cost':str(J),'log_joint_cost':fl(J),'log_W':fl(J)+C.r*fl(obj['other']),
            'log_G':fl(obj['other'])-fl(obj['aid']),'log_certificate':fl(cert),'passes':cert<1,
            'all_entry_formula_checks':N*N,'cutoff':cutoff,'outside_cutoff_cost_numerator':str(num),
            'outside_cutoff_ideal_credit_integer':str(den),'local_profiles':local}

def main():
    rows=[]
    for M,n in [(8,1),(8,2),(8,3),(12,1),(12,2)]:
        z=run(M,[1,-2],n);rows.append(z)
        print(M,n,'formula entries',z['all_entry_formula_checks'],'log certificate',z['log_certificate'],flush=True)
    out={'status':'PASS','scope':'Five bounded original-object exact tests; no unknown period evaluated and no all-order joint-ideal bound claimed','rows':rows}
    (ROOT/'mellin-m0-exact-results.json').write_text(json.dumps(out,indent=2)+'\n')

if __name__=='__main__':main()
