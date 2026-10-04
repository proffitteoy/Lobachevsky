#!/usr/bin/env python3
"""Exact small regression only. Infinite statements are proved in the note."""
import json, math
from fractions import Fraction
from pathlib import Path
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

ROOT=Path(__file__).resolve().parent

def add(x,y): return (x[0]+y[0],x[1]+y[1])
def scale(c,x): return (c*x[0],c*x[1])
def mul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def norm(x): return x[0]**2-3*x[1]**2
X1=(288,-168); X2=(14310,-8262)
A1=(7,3); B1=(2,1); A2=(81,51); B2=(27,16)

def h(k): return k**3 * math.comb(2*k,k)**2 * math.comb(3*k,k)
def lcm_upto(n):
    a=1
    for k in range(1,n+1): a=math.lcm(a,k)
    return a

def numerator_rows(a,b,n):
    p1=p2=(1,0)
    for k in range(1,n+1):
        p1=mul(p1,X1);p2=mul(p2,X2)
        z1=mul(add(scale(k,A1),scale(-1,B1)),p1)
        z2=mul(add(scale(k,A2),scale(-1,B2)),p2)
        yield add(scale(b,z1),scale(-a,z2))

def impose(B,row,modulus):
    s,t=(sp.Matrix([row])*B).tolist()[0]
    s,t=int(s),int(t)
    if s==t==0:return B
    u,v,g=sp.gcdex(s,t)
    u,v,g=int(u),int(v),int(g)
    assert s*u+t*v==g and g>0
    step=modulus//math.gcd(g,modulus)
    U=sp.Matrix([[u*step,-t//g],[v*step,s//g]])
    return hermite_normal_form(B*U)

def exact_ideal_prefix(a,b,points):
    B=sp.eye(2); result=[]
    for k,(u,v) in enumerate(numerator_rows(a,b,max(points)),1):
        hk=h(k)
        B=impose(B,(u,3*v),hk)
        B=impose(B,(v,u),hk)
        if k in points:
            det=int(B.det());assert det>0
            D=lcm_upto(3*k)*lcm_upto(2*k)*lcm_upto(3*k//2)
            assert D*D % det==0
            result.append({'n':k,'norm_denominator_ideal':str(det),
                           'log_norm_over_n':math.log(det)/k,
                           'safety_log_norm_over_n':2*math.log(D)/k})
    return result

norms={name:norm(x) for name,x in [('x1',X1),('x2',X2),('x1_minus_x2',add(X1,scale(-1,X2))),('A1',A1),('B1',B1),('A2',A2),('B2',B2)]}
assert norms=={'x1':-1728,'x2':-5832,'x1_minus_x2':77976,'A1':22,'B1':1,'A2':-1242,'B2':-39}
for k in range(1,201):
    D=lcm_upto(3*k)*lcm_upto(2*k)*lcm_upto(3*k//2)
    assert D%h(k)==0

x,y=sp.symbols('x y')
M=sp.Matrix([[x**k,k*x**k,y**k,k*y**k] for k in range(4)])
assert sp.expand(M.det()-x*y*(y-x)**4)==0
for d in range(6):
    for m in [0,2,7]:
        xx,yy=2,3
        mat=sp.Matrix([[k**j*xx**k for j in range(d+1)]+[k**j*yy**k for j in range(d+1)] for k in range(m,m+2*(d+1))])
        expected=(xx*yy)**((d+1)*m+d*(d+1)//2)*(yy-xx)**((d+1)**2)*math.prod(math.factorial(j) for j in range(d+1))**2
        assert mat.det()==expected

# A finite test in F_p[s]/(s^2-3). Split primes test each prime ideal separately;
# inert primes test the degree-two residue field. No period values are evaluated.
prime_tests=0
for p in list(sp.primerange(31,202)):
    if p==19:continue
    roots=[z for z in range(p) if z*z%p==3]
    for a,b in [(0,1),(1,0),(1,1),(2,-3),(17,31),(p,1),(1,p)]:
        vals=list(numerator_rows(a,b,3*p))
        if roots:
            residues=[[ (u+v*z)%p for u,v in vals] for z in roots]
        else:
            residues=[[(u%p,v%p) for u,v in vals]]
        for rr in residues:
            zero=(0,0) if not roots else 0
            for start in range(len(rr)-3):
                assert any(z!=zero for z in rr[start:start+4]),(p,a,b,start)
            prime_tests+=1

out={
    'scope':'Exact finite regression; infinite proof is in SHARP_GERM_DENOMINATOR_ZH.md',
    'algebraic_norms':norms,
    'h_lcm_divisibility_checked_k':200,
    'symbolic_d1_confluent_determinant':str(sp.factor(M.det())),
    'general_confluent_determinant_checks':18,
    'residue_field_direction_tests':prime_tests,
    'exact_common_ideal_examples':{f'a={a},b={b}':exact_ideal_prefix(a,b,[12,24,48,96]) for a,b in [(1,1),(2,-3)]}
}
(ROOT/'EXACT_REGRESSION.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:v for k,v in out.items() if k!='exact_common_ideal_examples'},indent=2))
for direction,rows in out['exact_common_ideal_examples'].items():
    print(direction,[(r['n'],r['log_norm_over_n'],r['safety_log_norm_over_n']) for r in rows])
