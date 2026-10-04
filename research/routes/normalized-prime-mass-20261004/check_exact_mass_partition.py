#!/usr/bin/env python3
"""Three exact original-object arithmetic checks, not an asymptotic experiment."""
from pathlib import Path
from fractions import Fraction as F
from math import lcm, prod, log
import sys, json, hashlib
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
ROOT=Path(__file__).resolve().parent
INPUT=ROOT/'published/experiments/results/2026-09-30-arithmetic-integration'
sys.path.insert(0,str(INPUT))
from algorithms import Field,make_mellin,field_norm,joint_cost

def split_small(v,T):
    v=int(v); a=1
    for p in sp.primerange(2,T+1):
        while v%p==0:a*=int(p);v//=int(p)
    return a,v

def large_fraction(x,T):
    return F(split_small(x.numerator,T)[1],split_small(x.denominator,T)[1])

def one(M,q,n):
    C=Field(M);a=make_mellin(C,q,n,0);D=a['interior'];t=n*n
    c=sp.Matrix(n,n,lambda i,j:sp.Rational(1,1+M*(i+j)))
    h=sp.kronecker_product(c,c);hi=h.inv()
    Q=[[sum((C.rat(F(hi[i,j]))*D[j][k] for j in range(t)),C.z) for k in range(t)]for i in range(t)]
    # Restriction of scalars in the original integral power basis.
    A=sp.zeros(C.r*t)
    for i in range(t):
        for j in range(t):A[C.r*i:C.r*(i+1),C.r*j:C.r*(j+1)]=C.mulmat(Q[i][j])
    den=lcm(*(int(x.q)for x in A));B=(A*den).applyfunc(int)
    S=smith_normal_form(B,domain=sp.ZZ)
    fac=[F(abs(int(S[i,i])),den)for i in range(C.r*t)]
    plus=prod(x.numerator for x in fac);minus=prod(x.denominator for x in fac)
    gamma=C.det(a['H']);delta=C.det(D)
    normQ=abs(field_norm(C,delta))/F(h.det())**C.r
    assert F(plus,minus)==normQ
    T=max(a['cutoff'],2*M*n+len(a['interior_coeffs']),2*M*n+1)
    small,new=split_small(plus,T)
    dn=large_fraction(abs(field_norm(C,delta)),T)
    assert dn.denominator==1 and dn.numerator==new
    I=1/joint_cost(C,gamma,delta)
    gcdnew=large_fraction(I,T)
    assert gcdnew.denominator==1
    denom_b=abs(field_norm(C,delta))*joint_cost(C,gamma,delta)
    assert denom_b.denominator==1
    bnew=large_fraction(denom_b,T)
    assert bnew==F(new,gcdnew.numerator)
    assert F(small*gcdnew.numerator)==F(minus)*normQ/bnew
    active=[a0 for a0 in range(1,M)if sp.gcd(a0,M)==1 and a0!=1 and any(a['interior_coeffs'][k]!=C.z for k in range(a0-1,len(a['interior_coeffs']),M))]
    return dict(M=M,q=q,n=n,cutoff=T,regular_representation_size=C.r*t,smith_fraction_factors=list(map(str,fac)),positive_mass_integer=str(plus),negative_mass_integer=str(minus),norm_normalized_determinant=str(normQ),small_positive_integer=str(small),new_delta_integer=str(new),new_joint_ideal_integer=str(gcdnew.numerator),new_quotient_denominator_integer=str(bnew.numerator),active_nonreference_classes=active,kappa=str(F(C.r*M*len(active),int(sp.totient(M)))),checks='exact product formula, cutoff partition, genuine joint-ideal cancellation; PASS')

rows=[one(8,[1,-2],1),one(12,[1,-2],1),one(12,[1,-2],2)]
report={'status':'PASS','scope':'Three bounded checks of identities only; no numerical asymptotic inference','python':sys.version,'sympy':sp.__version__,'input_sha256':hashlib.sha256((INPUT/'algorithms.py').read_bytes()).hexdigest(),'rows':rows}
(ROOT/'exact-mass-partition.json').write_text(json.dumps(report,indent=2)+'\n')
for a in rows:print(a['M'],a['n'],a['checks'])
