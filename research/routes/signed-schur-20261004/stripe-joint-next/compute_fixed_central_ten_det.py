#!/usr/bin/env python3
"""Exact fixed 10x10 internal and 11x11 bordered determinants over Q(sqrt(3))."""
from fractions import Fraction as F
import json,math
from pathlib import Path
zero=(F(0),F(0));one=(F(1),F(0))
def add(x,y):return(x[0]+y[0],x[1]+y[1])
def sub(x,y):return(x[0]-y[0],x[1]-y[1])
def mul(x,y):return(x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def inv(x):
 n=x[0]*x[0]-3*x[1]*x[1];return(x[0]/n,-x[1]/n)
def determinant(a):
 a=[row[:]for row in a];det=one
 for i in range(len(a)):
  j=next(j for j in range(i,len(a))if a[j][i]!=zero)
  if j!=i:a[i],a[j]=a[j],a[i];det=(-det[0],-det[1])
  pivot=a[i][i];det=mul(det,pivot)
  for r in range(i+1,len(a)):
   rat=mul(a[r][i],inv(pivot))
   for s in range(i+1,len(a)):a[r][s]=sub(a[r][s],mul(rat,a[i][s]))
   a[r][i]=zero
 return det

def certificate(det,description):
 C=math.lcm(det[0].denominator,det[1].denominator);A=int(det[0]*C);B=int(det[1]*C)
 g=math.gcd(math.gcd(abs(A),abs(B)),C);A//=g;B//=g;C//=g
 N=A*A-3*B*B
 return {'field':'Q(sqrt(3))','matrix':description,'determinant':{'rational_numerator':str(A),'sqrt3_numerator':str(B),'denominator':str(C)},'norm_numerator':str(N),'norm_denominator':str(C*C),'norm_numerator_bits':abs(N).bit_length()}
H=[[(F(1,(1+r+s)**2)+F(1,(3+r+s)**2),-F(1,(2+r+s)**2))for s in range(10)]for r in range(10)]
v=[(F(1,(r+1)**2),F(0))for r in range(10)]
F11=[[zero]+v]+[[v[r]]+H[r]for r in range(10)]
dh,df=determinant(H),determinant(F11)
for fn,desc,det in [('FIXED_CENTRAL_TEN_DETERMINANT.json','H_rs=(1+r+s)^(-2)-sqrt(3)(2+r+s)^(-2)+(3+r+s)^(-2), r,s=0..9',dh),('FIXED_CENTRAL_ELEVEN_BORDER.json','[[0,v^T],[v,H10]], v_r=(r+1)^(-2), r=0..9',df),('FIXED_CENTRAL_T00.json','-v^T H10^(-1) v = det(border11)/det(H10)',mul(df,inv(dh)))]:
 out=certificate(det,desc);Path(__file__).with_name(fn).write_text(json.dumps(out,indent=2));print(fn,json.dumps(out,indent=2))
