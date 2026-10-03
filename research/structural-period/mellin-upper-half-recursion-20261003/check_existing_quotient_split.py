#!/usr/bin/env python3
"""Reconstruct the complete quotient denominator from certified quadratic coordinates.
Only primes up to the original entry cutoff are extracted. No factorization above it.
"""
from pathlib import Path
from fractions import Fraction as F
from math import lcm,log
import json,sympy as s
from sympy.matrices.normalforms import hermite_normal_form
ROOT=Path(__file__).resolve().parent

def outside(x,T):
 x=abs(x)
 for p in s.primerange(2,T+1):
  while x%p==0:x//=p
 return x

def main():
 inputs=json.loads((ROOT/'existing-quotient-input-certificate.json').read_text());rows=[]
 for x in inputs['rows']:
  g,d=[list(map(F,x[k]))for k in ['gamma','delta']];D=lcm(*(v.denominator for z in [g,d]for v in z));r=x['radicand']
  def mat(z):
   a,b=z;return s.Matrix([[D*a,D*r*b],[D*b,D*a]])
  integer=mat(g).row_join(mat(d));assert all(v.q==1 for v in integer)
  cost=F(D*D,abs(int(hermite_normal_form(integer).det())));norm=d[0]**2-r*d[1]**2;Nd=cost*abs(norm)
  assert Nd.denominator==1 and str(Nd)==x['true_quotient_denominator_norm'];T=x['cutoff'];assert outside(norm.denominator,T)==1;assert all(outside(v.denominator,T)==1 for z0 in [g,d]for v in z0);z=int(Nd);ps=[]
  for p in s.primerange(2,T+1):
   e=0
   while z%p==0:z//=p;e+=1
   if e:ps.append([int(p),e])
  Ndelta=outside(norm.numerator,T);assert Ndelta%z==0;credit=Ndelta//z;assert credit==1
  rows.append({'M':x['M'],'n':x['n'],'cutoff':T,'Nd':str(Nd),'small_prime_factorization':ps,'outside_cutoff_cofactor':str(z),'log_small':log(int(Nd)//z),'log_large':log(z),'log_total':log(int(Nd)),'large_fraction':log(z)/log(int(Nd)),'outside_cutoff_delta_norm_numerator':str(Ndelta),'outside_cutoff_joint_ideal_credit':str(credit)})
 out={'scope':'Exact extraction of primes up to the original entry cutoff from five independently checked original quotient denominator norms; joint ideal rebuilt by HNF from their quadratic coordinates; no new orders or integer factorization above cutoff; no asymptotic inference','status':'PASS','rows':rows}
 (ROOT/'existing-quotient-prime-split.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS 5 complete denominator norms; outside-cutoff common-ideal credit is1 in all five finite examples')
if __name__=='__main__':main()
