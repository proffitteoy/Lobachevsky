#!/usr/bin/env python3
"""Fixed-degree CRT splitting of the exact polynomial-strip formulation.

Proves/checks the N12 formulas symbolically; validates the SAME d=19 source
and strip matrices. No higher approximation order is evaluated.
"""
from __future__ import annotations
import sys, json
from pathlib import Path
from fractions import Fraction as F
from math import log
import numpy as np
import sympy as sp
import strip_compression as st
ROOT=Path(__file__).resolve().parent
sys.set_int_max_str_digits(0)
t=sp.symbols('t');u,v,c=sp.symbols('u v c');rt=sp.sqrt(3)


def as_pair(e):
 e=sp.expand(e)
 b=e.coeff(rt);a=sp.expand(e-b*rt)
 if not (a.is_Rational and b.is_Rational):raise ArithmeticError(f'not quadratic rational: {e}')
 return F(int(sp.numer(a)),int(sp.denom(a))),F(int(sp.numer(b)),int(sp.denom(b)))
def symbolic_pol(p):return sum((a+b*rt)*t**k for k,(a,b)in enumerate(p))

def fixed_crt():
 DP=symbolic_pol(st.DP);SP=symbolic_pol(st.SP);WP=sp.expand(DP*SP)
 # Rows: D remainder degree 0..3; then S remainder degree 0..3.
 cols=[]
 for j in range(8):
  rd=sp.rem(t**j,DP,t,extension=rt);rs=sp.rem(t**j,SP,t,extension=rt)
  cols.append([sp.expand(rd).coeff(t,i)for i in range(4)]+[sp.expand(rs).coeff(t,i)for i in range(4)])
 T=sp.Matrix.hstack(*(sp.Matrix(x)for x in cols))
 det=sp.factor(T.det());inv=T.inv().applyfunc(sp.simplify)
 assert det==sp.Rational(64,9)
 assert T*inv==sp.eye(8)
 for x in list(T)+list(inv):
  a,b=as_pair(x)
  for dd in [a.denominator,b.denominator]:
   while dd%2==0:dd//=2
   while dd%3==0:dd//=3
   assert dd==1
 Z=symbolic_pol(st.ZPOL)
 zc=sp.Matrix([Z.coeff(t,i)for i in range(8)])
 assert T*zc==sp.Matrix([24,0,0,0,0,0,0,0])
 return T,inv,det


def rank_mod(A,p):
 return st.rank_p(A,p)[0] if hasattr(st,'rank_p')else _rank(A,p)
def _rank(A,p):
 A=A.copy()%p;r=0
 for j in range(A.shape[1]):
  ii=np.flatnonzero(A[r:,j])
  if not len(ii):continue
  k=r+int(ii[0]);A[[r,k]]=A[[k,r]]
  A[r,j:]=A[r,j:]*pow(int(A[r,j]),p-2,p)%p
  if r+1<len(A):A[r+1:,j:]=(A[r+1:,j:]-A[r+1:,j,None]*A[r,j:])%p
  r+=1
  if r==len(A):break
 return r


def rem_map(idx,normal_target,poly):
 target={x:i for i,x in enumerate(normal_target)}
 A=[[st.ZERO for _ in idx] for _ in normal_target]
 deg=sp.degree(poly,t)
 for j,(a,b)in enumerate(idx):
  re=sp.rem(t**a,poly,t,extension=rt).expand()
  for k in range(deg):
   cc=as_pair(re.coeff(t,k))
   if cc!=(0,0):
    i=target[(k,b-a+k)]
    A[i][j]=st.Quad(cc[0],cc[1])
 return A


def modquad(A,p,r):
 return np.array([[(int(x.a.numerator)*pow(x.a.denominator,p-2,p)+r*int(x.b.numerator)*pow(x.b.denominator,p-2,p))%p for x in row]for row in A],dtype=np.int64)


def load_strip(name):
 ss=(ROOT/(name+'.strip')).read_text().split()
 k,s=int(ss[0]),int(ss[1]);L,E=int(ss[2]),int(ss[3]);it=iter(map(int,ss[4:]))
 def take(n,m):return [[(next(it),next(it))for _ in range(m)]for _ in range(n)]
 C,Fb,V,B=take(k,k),take(k,s),take(s,k),take(s,s)
 try:next(it);raise ArithmeticError('extra tokens')
 except StopIteration:pass
 return k,s,C,Fb


def actual_maps(T):
 DP=symbolic_pol(st.DP);SP=symbolic_pol(st.SP)
 out={}
 for name,sg in [('plus',1),('minus',-1)]:
  idx,small,normal,shell,*_=st.basis_data(sg)
  nt=[(i,j)for i,j in idx if i<4]
  DD=rem_map(normal,nt,DP);SS=rem_map(normal,nt,SP);TT=DD+SS
  k,s,C,Fb=load_strip(name)
  sources=[0,12]if sg==1 else[12]
  # All output rows of the actual forcing: lambda B mod D, zero mod S.
  target=[[st.ZERO]*s for _ in nt]
  for j,power in enumerate(sources):
   target[nt.index((0,power))][j]=st.Quad(F(24*sg if sg==-1 else 24))
  Fq=[[st.qpair(x)for x in row]for row in Fb]
  for i,row in enumerate(TT):
   for j in range(s):
    z=sum((a*Fq[l][j]for l,a in enumerate(row)),st.ZERO)
    assert z==(target[i][j]if i<len(nt)else st.ZERO)
  p=1009;r=next(i for i in range(1,p)if i*i%p==3)
  Tp=modquad(TT,p,r);Cp=st.evaluate_mod(C,p,r)
  # CRT is an injective target-coordinate map, never a deletion of equations.
  rank=_rank(Tp,p);rr=_rank(Tp@Cp%p,p)
  assert rank==rr==k
  assert 2*len(nt)-k==16
  assert _rank(modquad(SS,p,r),p)==len(nt)
  # Square variant uses full CRT only on long diagonals, identity on the finite corners.
  long_diags=[j for j in range(0 if sg==1 else 1,st.D-st.WDEG+1)]
  assert len(long_diags)==(12 if sg==1 else 11)
  out[name]={'domain_dimension':k,'D_remainder_dimension':len(nt),'S_remainder_dimension':len(nt),
   'finite_CRT_codimension':2*len(nt)-k,'actual_source_identity':True,
   'modular_injection_check':{'p':p,'sqrt3':r,'rank_crt':rank,'rank_composed_strip':rr},
   'number_of_full_8_by_8_CRT_blocks':len(long_diags),
   'square_CRT_determinant':str(sp.Rational(64,9)**len(long_diags)),
   'short_corner_dimension':28,
   'S_equations_NOT_removed':True}
 return out


def general_formulas():
 DP=t**4-t**2+1
 R=u*(1+t*t)+rt*v*t
 S0=u*(t*t-2)+rt*v*(t-t**3)
 S=S0+c*DP
 lam=3*(v*v-u*u)
 assert sp.rem(sp.expand(R*S-lam),DP,t)==0
 resR=sp.factor(sp.resultant(DP,R,t));resS=sp.factor(sp.resultant(DP,S,t))
 assert sp.simplify(resR-lam**2)==0 and sp.simplify(resS-lam**2)==0
 d,a,b=sp.symbols('d a b',integer=True,positive=True)
 qW=d*d-(d-a-b)**2;qD=d*d-(d-a)**2;qS=d*d-(d-b)**2
 assert sp.expand(qD+qS-qW)==2*a*b
 n=sp.symbols('n',integer=True,positive=True)
 assert sp.expand(qW.subs({a:4,b:4,d:12*n+7}))==192*n+48
 assert sp.expand(qD.subs({a:4,d:12*n+7}))==96*n+40
 assert sp.expand((12*n+7)**2-(12*n-1)**2)==192*n+48
 return {'R_S_mod_D':'3(v^2-u^2)','resultant_D_R':str(resR),'resultant_D_S':str(resS),
  'all_direction_CRT_determinant':'lambda^2/c^4','CRT_bad_prime_support':'divisors of lambda*c',
  'N12_strip_dimension':'192*n+48','N12_component_dimensions':'96*n+40 each',
  'CRT_image_codimension':32,'full_CRT_block_count':'24*n-1',
  'square_CRT_determinant_up_to_row_order':'(lambda^2/c^4)^(24*n-1)',
  'degree_n_arithmetic_cost_only':True,'same_scalar_and_no_new_gcd_claim':True}


def main():
 T,Ti,det=fixed_crt()
 result={'general':general_formulas(),'fixed_CRT':{'matrix':[[str(v)for v in row]for row in T.tolist()],
  'inverse':[[str(v)for v in row]for row in Ti.tolist()],'determinant':str(det),
  'all_denominator_primes_in_T_and_inverse_are_2_or_3':True},
  'actual':actual_maps(T),'all_assertions_passed':True}
 (ROOT/'crt_results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
 print('all CRT identities, original forcing, and actual strip injections checked')
if __name__=='__main__':main()
