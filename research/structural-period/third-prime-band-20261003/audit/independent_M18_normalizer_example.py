#!/usr/bin/env python3
"""Independent example audit in the full sixth-degree cyclotomic ring.

This does not import or rerun the author's cubic-ring checker.
"""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json

ZERO=(Q(0),)*6
ONE=(Q(1),)+(Q(0),)*5
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,c):return tuple(x*c for x in a)
def mul(a,b):
    c=[Q(0)]*11
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    # Phi_18(w)=w^6-w^3+1, so w^n=w^(n-3)-w^(n-6).
    for n in range(10,5,-1):
        c[n-3]+=c[n];c[n-6]-=c[n]
    return tuple(c[:6])
w=(Q(0),Q(1),Q(0),Q(0),Q(0),Q(0))
powers=[ONE]
for _ in range(18):powers.append(mul(powers[-1],w))
assert powers[18]==ONE
theta=add(w,powers[17])
u=[ZERO,ONE]
for j in range(1,18):u.append(add(mul(theta,u[-1]),scale(u[-2],-1)))
assert u[18]==ZERO
def U(k):return add(add(u[k%18],scale(u[(5*k)%18],-1)),u[(7*k)%18])
assert U(1)==U(2)==ZERO
assert U(3)==scale(add(mul(theta,theta),scale(ONE,-1)),3)

m,p=19,193
h,r=9,3
T=4*h*m+r
a=-(-(3*p-r)//h)
cs=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
A=sum(cs)
f=sum(cs[a-m:])
assert T==687 and a==64 and a-m==45
assert A%p==0 and A%(p*p)!=0
assert f%p==46 and f%(p*p)==818

# Compute the complete original B, including every original partial sum.
partial=[ZERO]
for n in range(1,T+1):partial.append(add(partial[-1],scale(U(n),Q(1,n*n))))
B=ZERO
for j,c in enumerate(cs):B=add(B,scale(partial[h*(m+j)+r],c))
def residue(v,mod):
    return [int(c.numerator)*pow(int(c.denominator),-1,mod)%mod for c in v]
B_res=residue(scale(B,p*p),p*p)
S_res=residue(scale(U(3*p),Q(f,9)),p*p)
assert B_res==S_res

# In basis (1,theta,theta^2), multiplication by 3(theta^2-1) has
# columns (-3,0,3), (3,6,0), (0,3,6), using theta^3=3theta+1.
N=(-3)*(6*6-3*0)-3*(0*6-3*3)
assert N==-81 and N%p!=0
out={'status':'PASS','method':'Independent full-degree cyclotomic coefficient ring Q[w]/(w^6-w^3+1); complete original B19 reconstructed before reduction.',
     'M':18,'q':[1,-1,1],'m':m,'p':p,'T':T,'a':a,'tail_start':a-m,
     'A_mod_p2':A%(p*p),'v_p_A':1,'f_mod_p':f%p,'f_mod_p2':f%(p*p),
     'N_K_U3':N,'p2B_mod_p2_cyclotomic_basis':B_res,
     'S_mod_p2_cyclotomic_basis':S_res,
     'branch_valuation_B':-2,'branch_valuation_b':-3}
Path(__file__).with_name('independent_M18_normalizer_example.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
