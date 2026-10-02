#!/usr/bin/env python3
"""Finite identity checks only; not an asymptotic or nonvanishing proof."""
from fractions import Fraction
from math import comb
import json

def primes(n):
    a=[True]*(n+1)
    if n>=1: a[:2]=[False,False]
    for k in range(2,int(n**.5)+1):
        if a[k]: a[k*k::k]=[False]*(((n-k*k)//k)+1)
    return [i for i in range(2,n+1) if a[i]]

def vp(n,p):
    if not n: return 9999
    v=0
    while n%p==0: v+=1; n//=p
    return v

def val(q,p): return vp(q.numerator,p)-vp(q.denominator,p)
def mod(q,modulus): return q.numerator*pow(q.denominator,-1,modulus)%modulus

count={k:0 for k in ('rational_3f2','forcing_polynomial','euler_polynomial','endpoint_correction','fourier_p2','unit_block_terms','complete_truncation_correction')}
for m in range(1,13):
  for e in (0,1):
    coeff=[comb(3*m,j)*comb(4*m+j-e,3*m) for j in range(3*m+1)]
    for J in range(3*m+1):
      N=3*m-J; A=4*m+J+1-e; C=J+1; D=m+J+1-e
      t=Fraction(1); s=t
      for k in range(N):
        t*=Fraction(-(k-N)*(A+k),(C+k)*(D+k)); s+=t
      assert coeff[J]*s==sum(coeff[J:]); count['rational_3f2']+=1
      for j in range(3*m+2):
        v=(j*(j+m-e)*coeff[j] if J<=j<=3*m else 0)
        if J<=j-1<=3*m: v+=(j-1-3*m)*(j-1+4*m+1-e)*coeff[j-1]
        assert v==(J*(J+m-e)*coeff[J] if j==J else 0)
      count['forcing_polynomial']+=1
    for p in primes(12*m+11):
      if p<=4*m: continue
      ce=p-3*m-1; B=4*m-e
      # Verify the finite-field Euler expression coefficientwise, not only at samples.
      ep=[]
      for j in range(3*m+1):
        v=sum(pow(t,B+j,p)*pow(1-t,ce,p) for t in range(p))%p
        ep.append(((-1)**(m+1)*comb(3*m,j)*v)%p)
      expected=[c%p for c in coeff]
      if p==4*m+1 and e==0:
        expected[-1]=(expected[-1]+1)%p; count['endpoint_correction']+=1
      assert ep==expected; count['euler_polynomial']+=1
      pp=p*p
      lifts=[pow(u,p,pp) for u in range(1,p)]
      vals=[sum((c%pp)*pow(u,j,pp) for j,c in enumerate(coeff))%pp for u in lifts]
      for J in sorted({0,m,2*m,3*m}):
        ans=sum(v*sum(pow(u,-j,pp) for j in range(J,3*m+1)) for u,v in zip(lifts,vals))*pow(p-1,-1,pp)%pp
        assert ans==sum(coeff[J:])%pp; count['fourier_p2']+=1
      if p<=7*m+1: continue
      for J in sorted({m,2*m,3*m}):
        N=3*m-J; A=4*m+J+1-e; C=J+1; D=m+J+1-e
        aa=Fraction(N,p-1); bb=Fraction(p-A,p-1); cc=Fraction(p-C,p-1); dd=Fraction(p-D,p-1)
        # N=0 gives literal zero, not a simple p factor: exclude from the block lemma.
        if N==0: continue
        terms=[]; t=Fraction(1)
        for k in range(p):
          if k: t*=-(aa+k-1)*(bb+k-1)/((cc+k-1)*(dd+k-1))
          terms.append(t)
          predicted=int(k>N)+int(k>p-A)-int(k>p-D)-int(k>p-C)
          assert val(t,p)==predicted,(m,e,p,J,k,t,predicted)
          count['unit_block_terms']+=1
        direct=Fraction(sum(coeff[J:]),coeff[J])
        assert mod(sum(terms)-sum(terms[p-J:]),p)==mod(direct,p)
        count['complete_truncation_correction']+=1
print(json.dumps({'status':'passed','scope':'finite verification only; proofs are separate','counts':count},indent=2,sort_keys=True))
