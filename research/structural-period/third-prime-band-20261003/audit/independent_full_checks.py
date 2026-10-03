#!/usr/bin/env python3
"""Independent checks from inequalities and original finite sums.

Does not import the author's checker or use its computed results.
"""
from fractions import Fraction as Q
from math import comb, gcd
from pathlib import Path
from collections import Counter
import json
import sympy as s

counts=Counter()
def check(key, value):
    assert value, key
    counts[key]+=1
def ceildiv(n,d): return -((-n)//d)

# Exhaustive small arithmetic checks across many conductors, including
# cases of primes smaller than h for which the swapped interval is empty.
endpoint_examples=[]
for M in range(14,202,2):
    h=M//2;r=int(s.totient(M))//2
    for p in map(int,s.primerange(2,502)):
        if M%p==0: continue
        lo=max(1,ceildiv(3*p-r,4*h))
        hi=ceildiv(4*p-r,4*h)-1
        cuts=[ceildiv(t*p-r,h) for t in (1,2,3)]
        actual=[m for m in range(1,max(2,hi+3)) if 3*p<=4*h*m+r<4*p]
        check('exact_interval',actual==list(range(lo,hi+1)))
        bad=[m for m in actual if m>=cuts[0]]
        check('unique_upper_endpoint',len(bad)<=1 and all(m==cuts[0] for m in bad))
        if bad and len(endpoint_examples)<8:
            endpoint_examples.append([M,p,bad[0],cuts])
        for m in actual:
            T=4*h*m+r
            check('band_prime_threshold',p>=11 and p>h and p*p>T)
            check('strict_cutoff_order',cuts[0]<cuts[1]<cuts[2]<=4*m)
            check('positions_distinct_mod_p',1<=m<p)
            if m==cuts[0]: continue
            check('numerator_below_p',3*m+cuts[2]<Q(6*p,h)+1<p)
            for e in (0,1):
                for a in cuts:
                    nums=3*m+a-e
                    den=(a-m,4*m-a,a-e)
                    check('all_factorial_arguments',0<=nums<p and all(0<=d<=nums for d in den))

# A separate exact coefficient-ring implementation for K=Q(theta), M=18.
# theta^3=3theta+1; no polynomial factoring or Hensel code is needed:
# equality modulo p^2 in this full ring implies equality at every branch.
ZERO=(Q(0),Q(0),Q(0)); ONE=(Q(1),Q(0),Q(0))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,c):return tuple(x*c for x in a)
def tmul(a):
    a0,a1,a2=a
    return a2,a0+3*a2,a1
sin=[ZERO,ONE]
for n in range(1,18):sin.append(add(tmul(sin[-1]),scale(sin[-2],-1)))
check('sine_period_18',sin[18]==ZERO)
def U(q,k):
    ans=ZERO
    for a,c in zip((1,5,7),q):ans=add(ans,scale(sin[a*k%18],c))
    return ans
special=(1,-1,1)
check('M18_exact_new_direction',U(special,1)==U(special,2)==ZERO
      and U(special,3)==(-3,0,3))

def reduce_mod(x,mod):
    return tuple(int(v.numerator)*pow(int(v.denominator),-1,mod)%mod for v in x)

normalizer_examples=[]
for q in ((1,0,0),(1,-1,1),(2,-3,5),(0,0,0)):
    for m in range(1,21):
        T=36*m+3
        partial=[ZERO]
        for k in range(1,T+1):partial.append(add(partial[-1],scale(U(q,k),Q(1,k*k))))
        coeff0=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
        coeff1=[7*comb(3*m,j)*comb(4*m+j-1,3*m) for j in range(3*m+1)]
        normalizers=[sum(coeff0),sum(coeff1)]
        original=[]
        for coeff in (coeff0,coeff1):
            total=ZERO
            for j,c in enumerate(coeff):total=add(total,scale(partial[9*(m+j)+3],c))
            original.append(total)
        for p in map(int,s.primerange(T//4+1,T//3+1)):
            if 18%p==0:continue
            if any(n%p==0 for n in normalizers) and q==(1,0,0):
                normalizer_examples.append([m,p,normalizers[0]%p,normalizers[1]%p])
            cuts=[ceildiv(t*p-3,9) for t in (1,2,3)]
            for e,coeff in enumerate((coeff0,coeff1)):
                directS=ZERO
                for t,a in zip((1,2,3),cuts):
                    directS=add(directS,scale(U(q,t*p),Q(sum(coeff[max(0,a-m):]),t*t)))
                check('original_numerator_full_ring_mod_p2',
                      reduce_mod(scale(original[e],p*p),p*p)==reduce_mod(directS,p*p))
                if any(n%p==0 for n in normalizers):
                    check('retains_nonunit_normalizers',
                          reduce_mod(scale(original[e],p*p),p*p)==reduce_mod(directS,p*p))

result={'status':'PASS','counts':dict(counts),'total_assertions':sum(counts.values()),
        'scope':'Independent interval/factorial checks for 94 conductors and primes below 502; original full M18 numerators modulo p^2 for m<=20 and four directions, in the full coefficient ring, including p dividing A or Z.',
        'endpoint_examples':endpoint_examples,'normalizer_examples_M18':normalizer_examples}
print(json.dumps(result,indent=2))
Path(__file__).with_name('independent_full_check_results.json').write_text(json.dumps(result,indent=2)+'\n')
