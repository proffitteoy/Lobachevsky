#!/usr/bin/env python3
"""Independent finite exact cross-checks, not proofs of all-M or asymptotic claims.
No imports from the manuscript's checker. Standard library only.
Traces use the multiplication-matrix diagonal, not Ramanujan sums.
"""
from fractions import Fraction as Q
from math import comb,gcd,lcm
from pathlib import Path
import json
PHI={4:[1,0,1],6:[1,-1,1],8:[1,0,0,0,1],10:[1,-1,1,-1,1],12:[1,0,-1,0,1],14:[1,-1,1,-1,1,-1,1],18:[1,0,0,-1,0,0,1]}
class Ring:
 def __init__(self,m):
  self.m=m;self.p=PHI[m];self.d=len(self.p)-1
 def red(self,v):
  v=list(map(Q,v))+[Q(0)]*self.d
  while len(v)>self.d:
   c=v.pop();off=len(v)-self.d
   for j in range(self.d):v[off+j]-=c*self.p[j]
  return tuple(v)
 def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
 def sc(self,a,b):return tuple(x*b for x in a)
 def z(self,k):return self.red([0]*(k%self.m)+[1])
 def mul(self,a,b):
  v=[Q(0)]*(2*self.d-1)
  for i,x in enumerate(a):
   for j,y in enumerate(b):v[i+j]+=x*y
  return self.red(v)
 def power(self,a,n):
  ret=self.z(0)
  for _ in range(n):ret=self.mul(ret,a)
  return ret
 def tr(self,a):return sum(self.mul(a,self.z(j))[j] for j in range(self.d))
 def autom(self,a,p):
  ret=self.sc(a,0)
  for j,c in enumerate(a):ret=self.add(ret,self.sc(self.z(p*j),c))
  return ret
 def u(self,k):
  k%=self.m
  ret=self.sc(self.z(0),0)
  for j in range(k):ret=self.add(ret,self.z(k-1-2*j))
  return ret
 def U(self,q,k):
  I=[a for a in range(1,self.m//2) if gcd(a,self.m)==1]
  ret=self.sc(self.z(0),0)
  for a,c in zip(I,q):ret=self.add(ret,self.sc(self.u(a*k),c))
  return ret
 def partials(self,q,n):
  h=self.m//2;r=len(q);s=self.sc(self.z(0),0);out=[]
  for k in range(1,h*n+r+1):
   s=self.add(s,self.sc(self.U(q,k),Q(1,k*k)))
   if k>=r and (k-r)%h==0:out.append(s)
  return out
 def B(self,q,n):
  ss=self.partials(q,n);b=self.sc(self.z(0),0)
  for j in range(n+1):b=self.add(b,self.sc(ss[j],comb(n,j)*comb(n+j,j)))
  return b
 def goodmod(self,a,p):return all(c.denominator%p and c.numerator%p==0 for c in a)

def run():
 out={'warning':'Finite exact QA only. No unknown period relation, asymptotic claim, or infinite subsequence is inferred.'}
 rows=[]
 for m in PHI:
  R=Ring(m);h=m//2;r=sum(gcd(a,m)==1 for a in range(1,h))
  qs=[[int(i==j) for i in range(r)] for j in range(r)]+[[(-1)**j*(j+1) for j in range(r)]]
  primes=[p for p in [3,5,7,11,13,17] if p>h and m%p][:2]
  delta=R.add(R.z(1),R.sc(R.z(-1),-1));a=R.add(R.sc(R.z(0),2),R.z(1))
  for q in qs:
   Sh=R.sc(R.z(0),0)
   for k in range(1,h+1):Sh=R.add(Sh,R.sc(R.U(q,k),Q(1,k*k)))
   S=R.mul(delta,Sh)
   for p in primes:
    B=R.B(q,p);D=lcm(*range(1,h*p+r+1))
    assert all((c*D*D).denominator==1 for c in B)
    lhs=R.sc(R.mul(delta,B),p*p);rhs=R.sc(R.autom(S,p),2)
    assert R.goodmod(R.add(lhs,R.sc(rhs,-1)),p)
    T=R.tr(R.mul(R.power(a,p),R.mul(delta,B)));target=2*R.tr(R.mul(a,S))
    assert (p*p*T-target).denominator%p and (p*p*T-target).numerator%p==0
    ar=R.add(R.sc(R.z(0),3),R.add(R.z(1),R.z(-1)))
    C=R.tr(R.mul(R.power(ar,p),B))/2
    assert (D*D*C).denominator==1
    rows.append({'M':m,'q':q,'p':p,'full_trace_congruence':True,'algebraic_vector_congruence':True,'integer_trace_lcm':True})
 out['extended_prime_cases']=rows
 R=Ring(12);delta=R.add(R.z(1),R.sc(R.z(-1),-1));theta=R.add(R.z(1),R.z(-1))
 a=R.add(R.add(R.sc(R.z(0),3),theta),R.add(R.sc(delta,-10125),R.sc(R.mul(theta,delta),-4544)))
 Sh=R.sc(a,0)
 for k in range(1,7):Sh=R.add(Sh,R.sc(R.U([1,-2],k),Q(1,k*k)))
 S=R.mul(delta,Sh);T1=R.tr(R.mul(a,R.mul(delta,R.B([1,-2],1))))
 assert R.tr(R.mul(a,S))==0 and T1==Q(-150084,49)
 out['M12_independent_matrix_trace']={'Tr_aS':str(R.tr(R.mul(a,S))),'T1':str(T1)}
 # Independent exact model of the two-cut map identity at rational disk points.
 geom=[]
 for w in [Q(-4,5),Q(-1,2),Q(0),Q(1,3),Q(3,4)]:
  u=2*w/(1+w*w);d=2*(1-w*w)/(1+w*w)**2
  assert (1-w*w)*d==2*(1-u*u)
  geom.append({'w':str(w),'identity':True})
 out['two_cut_conformal_identity']=geom
 Path(__file__).with_name('independent-checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps({'extended_prime_cases':len(rows),'M12_T1':str(T1),'two_cut_checks':len(geom)}))
if __name__=='__main__':run()
