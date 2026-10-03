#!/usr/bin/env python3
"""Exact bounded checks of Cauchy inverse factorization and its least denominator."""
from pathlib import Path
from fractions import Fraction as F
from math import factorial,prod,lcm
import json

def rising(x,n):return prod(x+j for j in range(n))
def badpart(n,M):
 f=factorial(n);ans=1;p=2
 while p*p<=M:
  if M%p==0:
   while M%p==0:M//=p
   while f%p==0:f//=p;ans*=p
  p+=1
 if M>1:
  while f%M==0:f//=M;ans*=M
 return ans

def main():
 rows=[];identities=0;factors=0
 for M in [4,6,8,10,12]:
  for n in range(7):
   a=F(1,M);C=[[F(1,1+M*(i+j))for j in range(n+1)]for i in range(n+1)]
   inv=[]
   for i in range(n+1):
    row=[]
    for j in range(n+1):
     v=F((-1)**(i+j)*prod(1+M*(i+k)for k in range(n+1))*prod(1+M*(j+k)for k in range(n+1)),(1+M*(i+j))*M**(2*n)*factorial(i)*factorial(j)*factorial(n-i)*factorial(n-j))
     b=M*(-1)**(i+j)*(a+i+j)*rising(a+i,j)/factorial(j)*rising(a+j,i)/factorial(i)*rising(a+i+j+1,n-j)/factorial(n-j)*rising(a+i+j+1,n-i)/factorial(n-i)
     assert v==b;factors+=1;row.append(v)
    inv.append(row)
   for i in range(n+1):
    for j in range(n+1):
     assert sum(C[i][k]*inv[k][j]for k in range(n+1))==int(i==j);identities+=1
   D=lcm(*(x.denominator for row in inv for x in row));pred=M**(2*n)*badpart(n,M)**2
   assert D==pred==inv[0][0].denominator
   tensor_lcd=lcm(*((x*y).denominator for row in inv for x in row for row2 in inv for y in row2))
   assert tensor_lcd==D*D
   rows.append({'M':M,'n':n,'exact_inverse_lcd':str(D),'tensor_inverse_lcd':str(tensor_lcd)})
 out={'status':'PASS','scope':'35 bounded rational matrices; no actual weighted-inverse conclusion or global denominator estimate','inverse_entry_factorizations':factors,'matrix_identity_entries':identities,'rows':rows}
 Path(__file__).with_name('reference-inverse-lcd-results.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'matrices;',factors,'factorizations;',identities,'identity entries')
if __name__=='__main__':main()
