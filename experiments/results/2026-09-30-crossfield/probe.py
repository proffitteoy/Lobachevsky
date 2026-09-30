#!/usr/bin/env python3
"""Exact audit of the repository's cubic Hankel family, M=8 and M=12.
No test vector is asserted to satisfy a period relation. Fractions are exact;
logarithms in the CSV are descriptive only. Python >=3.10, sympy >=1.12.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm, factorial, log
from pathlib import Path
import csv, json, sys, platform, argparse
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

@dataclass(frozen=True)
class Q:
    a: F
    b: F
    d: int
    def __add__(self, other):
        if not isinstance(other,Q): other=Q(F(other),F(0),self.d)
        assert self.d==other.d
        return Q(self.a+other.a,self.b+other.b,self.d)
    __radd__=__add__
    def __neg__(self): return Q(-self.a,-self.b,self.d)
    def __sub__(self, other): return self+-other
    def __mul__(self,other):
        if not isinstance(other,Q): other=Q(F(other),F(0),self.d)
        assert self.d==other.d
        return Q(self.a*other.a+self.d*self.b*other.b,
                 self.a*other.b+self.b*other.a,self.d)
    __rmul__=__mul__
    def __truediv__(self,other):
        if not isinstance(other,Q): other=Q(F(other),F(0),self.d)
        den=other.a*other.a-self.d*other.b*other.b
        if not den: raise ZeroDivisionError
        return self*Q(other.a/den,-other.b/den,self.d)
    def __bool__(self): return bool(self.a or self.b)

def determinant(matrix):
    a=[row[:] for row in matrix]; n=len(a); d=a[0][0].d
    ans=Q(F(1),F(0),d)
    for j in range(n):
        k=next((i for i in range(j,n) if a[i][j]),None)
        if k is None: return Q(F(0),F(0),d)
        if k!=j: a[j],a[k]=a[k],a[j]; ans=-ans
        pivot=a[j][j]; ans=ans*pivot
        for i in range(j+1,n):
            scale=a[i][j]/pivot
            for k in range(j+1,n): a[i][k]=a[i][k]-scale*a[j][k]
    return ans

def poly_mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): c[i+j]+=x*y
    return c

def cubic_power(B):
    p=[1]
    for _ in range(B): p=poly_mul(p,[0,0,1,-6,13,-12,4])
    return p

def field_data(M):
    d={8:2,12:3}[M]; h=M//2
    Z=lambda a=0,b=0:Q(F(a),F(b),d)
    # q=(1,2). U(v) = u_v + 2 u_{a v}, a=3 or 5.
    U=([Z(),Z(3),Z(0,-1),Z(3)] if M==8 else
       [Z(),Z(3),Z(0,-1),Z(6),Z(0,-1),Z(3)])
    return d,h,U,Z

def ideal_denominator(x):
    # O_K=Z[sqrt(d)] for d=2,3. The gcd is the index of
    # D O_K + beta O_K, from the 2x2 minors of [D I | mult(beta)].
    D=lcm(x.a.denominator,x.b.denominator)
    A=int(D*x.a); B=int(D*x.b)
    g=gcd(gcd(D*D,D*A),gcd(D*B,A*A-x.d*B*B))
    return D*D//g

def pole_module_bound(mat):
    n=len(mat)
    D=lcm(*(v for row in mat for x in row for v in
            (x.a.denominator,x.b.denominator)))
    reg=[[0]*(2*n) for _ in range(2*n)]
    for i,row in enumerate(mat):
        for j,x in enumerate(row):
            aa=int(D*x.a); bb=int(D*x.b)
            reg[2*i][2*j]=aa; reg[2*i][2*j+1]=x.d*bb
            reg[2*i+1][2*j]=bb; reg[2*i+1][2*j+1]=aa
    S=smith_normal_form(Matrix(reg),domain=ZZ)
    factors=[abs(int(S[i,i])) for i in range(2*n)]
    if not all(factors): raise ArithmeticError('singular regular representation')
    bound=1
    for s in factors: bound*=D//gcd(D,s)
    return D,bound

def flog(x): return log(x.numerator)-log(x.denominator)

def probe(M,B,with_smith=True):
    d,h,U,Z=field_data(M); p=cubic_power(B)
    vmax=8*B  # n0=1, last row B, last column B-1, degree 6B
    v=[Z()]
    for n in range(vmax):
        R=sum((U[j]/((j+h*n)**2) for j in range(1,h)),Z())
        v.append(R-v[-1])
    rows=[[sum((p[k]*v[1+i+j+k] for k in range(len(p))),Z())
            for j in range(B)] for i in range(B+1)]
    for J in combinations(range(B+1),B):
        H=[rows[i] for i in J]; gamma=determinant(H)
        if gamma: break
    else: raise ArithmeticError('no nonzero minor in tested instance')
    e=sum(J)-B*(B-1)//2
    C=3*M; S=F(1,108**B); Aminus=36**B
    calA=F(B**B,factorial(B))*B**e*F(1,4**((B-1)**2))*(C*S)**B
    calT=F((B-1)**(B-1),factorial(B-1))*B**e*F(4)**(B-1-(B-2)**2)*(C*S)**(B-1)*C*Aminus
    calC=calA+calT
    ratio=1+F(B-1,B)**(B-1)*F(12**(5*B),256)
    assert calC/calA==ratio
    Nd=ideal_denominator(gamma)
    integer_norm=Nd*abs(gamma.a*gamma.a-d*gamma.b*gamma.b)
    assert integer_norm.denominator==1 and integer_norm>=1
    # max(|a+b sqrt(d)|,|a-b sqrt(d)|)=|a|+|b| sqrt(d).
    gap=calC-abs(gamma.a)
    assert gap>=0 and gap*gap>=d*gamma.b*gamma.b
    Wexact=Nd*calC**2
    assert Wexact>=1 # unconditional product-formula floor, exact rational check
    identity=(Nd*calA*calC)==Wexact/ratio
    assert identity
    row={'M':M,'B':B,'q':'1,2','rows':','.join(map(str,J)),
         'Hfin_over_B2':log(Nd)/B**2,
         'W_over_B':flog(Wexact)/B,'G_over_B':flog(ratio)/B,
         'conditional_log_certificate':flog(Nd*calA*calC),
         'unconditional_bound_exact_pass':True,'identity_exact_pass':True,
         'algebraic_norm_integrality_pass':True,'all_embedding_bound_pass':True}
    if with_smith:
        D,pole=pole_module_bound(H)
        assert Nd<=pole<=D**(2*B)
        row.update(entrywise_log_bound=2*B*log(D),
                   pole_module_log_bound=log(pole),
                   actual_log_denominator=log(Nd),
                   pole_bound_equals_actual=(Nd==pole))
    return row

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--max-b',type=int,default=5)
    ap.add_argument('--no-smith',action='store_true');ap.add_argument('--out',default='.')
    args=ap.parse_args()
    if args.max_b<2: ap.error('--max-b must be at least 2')
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    data=[]
    for M in (8,12):
        for B in range(2,args.max_b+1):
            row=probe(M,B,not args.no_smith);data.append(row)
            print(json.dumps(row),flush=True)
    with (out/'exact_probe.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]));w.writeheader();w.writerows(data)
    (out/'metadata.json').write_text(json.dumps({'python':platform.python_version(),
        'sympy':__import__('sympy').__version__,'cases':len(data),
        'q_status':'test vectors only, no relation assumed',
        'log_432_times_2':2*log(432),'5_log_12':5*log(12),
        'arithmetic':'exact Fraction; decimal logs are diagnostics'},indent=2),encoding='utf-8')
if __name__=='__main__': main()
