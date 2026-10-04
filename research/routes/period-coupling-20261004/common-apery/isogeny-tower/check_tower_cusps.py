from math import gcd
from fractions import Fraction as F
from pathlib import Path
import json

def phi(n):return sum(gcd(i,n)==1 for i in range(1,n+1))
def divs(n):return[d for d in range(1,n+1)if n%d==0]
def width(N,c):return N//gcd(c*c,N)
def c2(n):return 2**((n+1)//2)if n%2 else 3*2**(n//2-1)
rows=[]
for k in range(7):
 m=2**k;N=24*m;n=k+3;cusps=[];count=0;totalW=0;branch=0
 for c in divs(N):
  nu=phi(gcd(c,N//c));w=width(N,c);assert c*w%12==0
  e=width(2*N,c)//w;assert e in[1,2]
  ram=2*gcd(c*c,N)//gcd(c*c,2*N);assert e==ram
  if e==2:branch+=2*nu
  g=gcd(m,c);sourcewidth=width(24,c//g);es=F(g*g*w,m*sourcewidth);assert es.denominator==1
  ordF=F(w,24)*sum(F(a*gcd(c,d)**2,d)for d,a in [(3,-4),(6,10),(12,-4)])
  ordFk=F(w,24)*sum(F(a*gcd(c,d*m)**2,d*m)for d,a in [(3,-4),(6,10),(12,-4)])
  if c<=m and m%c==0:assert ordFk==0 and ordF>=0
  cusps.append({'denominator':c,'Gamma0_count':nu,'full_curve_count':2*nu,'width':w,'next_forgetful_ramification':e,'source_map_ramification':int(es),'J_divisor_order':str(ordF-ordFk)})
  count+=nu;totalW+=nu*w
 assert count==2*c2(n) and totalW==2*N
 gbase=1+N//6-count//2;gfull=2*gbase-1;assert gfull==1+8*m-2*c2(n)
 gnext=1+16*m-2*c2(n+1);assert 2*gnext-2==2*(2*gfull-2)+branch
 assert branch==2**(n//2+2)
 rows.append({'k':k,'level':N,'degree_over_Qx':4*m,'genus_X0':gbase,'genus_full':gfull,'full_cusps':2*count,'next_cover_branch_points':branch,'cusps':cusps})
res={'PASS':True,'levels':rows};p=Path(__file__).resolve().parent;(p/'TOWER_CUSPS_EXACT.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))
