"""Independent certificate replay from original Fraction moments, no elimination."""
from fractions import Fraction as F
from pathlib import Path
import json
root=Path(__file__).parent
d=json.loads((root/'SECOND_IMAGE_INERT_WITNESS_CERTIFICATES.json').read_text())
p=d['p'];mod=p*p;L=36;k=3
V=[(12*max(j,0)+a,12*max(-j,0)+a)for j in range(-k,k+1)for a in range(L-12*abs(j)+1)]
B=[(12*max(j,0),12*max(-j,0))for j in range(-k,k+1)]
def rat(x):assert x.denominator%p;return x.numerator*pow(x.denominator,-1,mod)%mod
def multiply(a,b):return(a[0]*b[0]+3*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
count=0
for w in d['certificates']:
 for u,v in V:
  out=[F(0),F(0)]
  for term in w['v_support']:
   a,b=term['monomial'];coef=term['coefficient']
   mom=(F(p*p,(u+a+1)*(v+b+1))+F(p*p,(u+a+3)*(v+b+3)),F(-p*p,(u+a+2)*(v+b+2)))
   prod=multiply(coef,mom);out=[x+y for x,y in zip(out,prod)]
  assert tuple(map(rat,out))==(0,0);count+=1
 for j,(u,v)in enumerate(B):
  out=[F(0),F(0)]
  for term in w['v_support']:
   a,b=term['monomial'];coef=term['coefficient'];mom=F(p*p,(u+a+1)*(v+b+1))
   out=[out[i]+coef[i]*mom for i in(0,1)]
  res=list(map(rat,out));assert all(t%p==0 for t in res)
  assert [t//p%p for t in res]==w['vY_div_p_mod_p'][j];count+=1
print(json.dumps({'all_passed':True,'fraction_moment_identities':count,'Gaussian_elimination_used':False}))
