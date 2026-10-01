#!/usr/bin/env python3
"""Original stdlib QA for normalization, residues, interval determinants.
Float optimizations below are labeled illustrations and are not proof inputs.
"""
from fractions import Fraction as Q
from math import factorial, comb, log, atan, pi, gcd
from collections import Counter
import json

counts=Counter()

def det(mat):
 a=[[Q(x) for x in row] for row in mat]
 ans=Q(1)
 for i in range(len(a)):
  r=next((r for r in range(i,len(a)) if a[r][i]),None)
  if r is None:return Q(0)
  if r!=i:a[i],a[r]=a[r],a[i];ans=-ans
  p=a[i][i];ans*=p
  for r in range(i+1,len(a)):
   t=a[r][i]/p
   for c in range(i+1,len(a)):a[r][c]-=t*a[i][c]
 return ans

for N in range(0,5):
 for h in range(1,7):
  J=N+h
  for d in range(0,4):
   for k in range(N+1,J+1):
    z=Q(k,h);u=-z*z
    direct=u**d
    for l in range(1,N+1):direct*=(u+Q(l*l,h*h))**5
    denominator=Q(1)
    for l in range(N+1,J+1):
     if l!=k:denominator*=u+Q(l*l,h*h)
    direct=abs(direct/denominator)
    fact=(Q(2)*Q(k)**(2*d-4)*Q(factorial(k+N),factorial(k-N-1))**6
          /Q(factorial(J-k)*factorial(J+k))
          /Q(h)**(2*(d+5*N-h+1)))
    assert direct==fact
    counts['exact_normalized_atom_factorial']+=1
    for M in [3,4,6,12,15]:
     s=-(M*k)**2
     unscaled=Q(s)**d
     for l in range(1,N+1):unscaled*=Q(s+(M*l)**2)**5
     denom=Q(1)
     for l in range(N+1,J+1):
      if l!=k:denom*=s+(M*l)**2
     assert abs(unscaled/denom)/Q(M*h)**(2*(d+5*N-h+1))==direct
     counts['exact_atom_Mh_scaling']+=1
   exponents=[]
   for i in range(h):exponents.append(2*(d+5*N-h+2*i+1))
   assert sum(exponents)==2*h*(d+5*N)
   counts['exact_determinant_exponent']+=1

for h in range(1,9):
 hilbert=det([[Q(1,i+j+1) for j in range(h)] for i in range(h)])
 product=Q(1)
 for j in range(h):product*=Q(1,(2*j+1)*comb(2*j,j)**2)
 assert hilbert==product
 counts['hilbert_product_formula']+=1
 for M in [3,4,6,12]:
  for alpha,beta in [(Q(1,8),Q(1,2)),(Q(1,16),Q(1,4)),(Q(1,5),Q(3,5))]:
   A,B=alpha/(M*M),beta/(M*M)
   gram=[[(B**(i+j+1)-A**(i+j+1))/(i+j+1) for j in range(h)] for i in range(h)]
   assert det(gram)==(B-A)**(h*h)*hilbert
   counts['exact_interval_gram_scaling']+=1

# Algebra of cancellation checked with exact rational coefficients of symbolic
# log M, log lambda, log(lambda+1), log 2, log pi and the constant term.
for lam in [Q(51,100),Q(3,4),Q(1),Q(3,2),Q(2),Q(5)]:
 A={'logM':10*lam,'loglambda':-12*lam,'logL':2*(lam+1),
    'log2':2*(lam+1),'logpi':Q(0),'constant':10*lam+1}
 C={'logM':Q(-2),'loglambda':12*lam,'logL':-2*(lam+1),
    'log2':Q(0),'logpi':Q(-2),'constant':-10*lam}
 result={k:A[k]+C[k] for k in A}
 assert result=={'logM':10*lam-2,'loglambda':0,'logL':0,
                  'log2':2*(lam+1),'logpi':-2,'constant':1}
 counts['exact_symbolic_budget_cancellations']+=1

# Illustrative floating point optimization; not used to justify any theorem.
def I(L,x):return L*log(x*x+L*L)-2*L+(2*x*atan(L/x) if x else 0)
def J(L,z):
 v=L-z
 return (v*log(abs(v)) if v else 0)+(L+z)*log(L+z)-2*L

def Fc(s,lam,a):
 c=2*pi*a
 if s==0 and c>=5*pi:return 6*I(lam,0)-I(lam+1,0)
 lo,hi=0.,1.
 def derivative(x):return 4*s/x+12*atan(lam/x)-2*atan((lam+1)/x)-c
 while derivative(hi)>0:hi*=2
 for _ in range(58):
  x=(lo+hi)/2
  if derivative(x)>0:lo=x
  else:hi=x
 x=(lo+hi)/2
 return 4*s*log(x)+6*I(lam,x)-I(lam+1,x)-c*x

def Fd(s,lam):
 lo,hi=lam,lam+1
 for _ in range(48):
  z=(lo+hi)/2
  derivative=4*s/z+6*log((z+lam)/(z-lam))-log((lam+1+z)/(lam+1-z))
  if derivative>0:lo=z
  else:hi=z
 z=(lo+hi)/2
 return 4*s*log(z)+6*J(lam,z)-J(lam+1,z)

illustrations=[]
for lam in [.51,.75,1.,2.]:
 continuous=sum(Fc((i+.5)/400,lam,1) for i in range(400))/400
 mixed=sum(max(Fc((i+.5)/400,lam,1),Fd((i+.5)/400,lam)) for i in range(400))/400
 illustrations.append({'lambda':lam,'a':1,'continuous_Hadamard_rate_approx':continuous,
                      'mixed_Hadamard_rate_approx':mixed,
                      'uniform_TV_budget_lower_bound_at_M3_approx':(10*lam-2)*log(3)+1+2*(lam+1)*log(2)-2*log(pi)})
print(json.dumps({'status':'passed','exact_counts':dict(counts),
 'float_illustrations_not_proof_inputs':illustrations,
 'scope':['Exact finite QA checks implementation; the proofs cover all parameters.',
          'The obstruction concerns only total-variation Heine majorants combined with the audited arithmetic certificate in the lambda>1/2 asymptotic regime.',
          'No lower bound on the actual signed determinants and no impossibility claim about the original relation or family.']},ensure_ascii=False,indent=2))
