"""Exact finite-field rank witness for the r=4 dense-pole certificate matrix."""
from math import comb
P=1009

def mul(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=(c[i+j]+x*y)%P
 return c

def rising(a,m):
 p=[1]
 for j in range(m):p=mul(p,[(a+j)%P,1])
 return p

def power(a,k):
 p=[1]
 for _ in range(k):p=mul(p,a)
 return p

def matrix(n,z):
 U=mul([0,0,0,z],power([5*n+1,1],2))
 V=mul(power([-n-1,1],2),power([4*n+20,1],3))
 cols=[]
 for k in range(56):
  a=mul(U,[comb(k,j)%P for j in range(k+1)]); b=[0]*k+V
  cols.append([( (a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0))%P for i in range(61)])
 for i in range(6):
  f=mul(mul(power(rising(-n-i,i),2),power(rising(5*n+1,5*i),2)),power(rising(4*n+1+4*i,20-4*i),3))
  cols.append([-(f[j] if j<len(f) else 0)%P for j in range(61)])
 return [list(x) for x in zip(*cols)]

def rank(a):
 a=[x[:] for x in a]; piv=[];r=0
 for c in range(len(a[0])):
  s=next((j for j in range(r,len(a)) if a[j][c]),None)
  if s is None:continue
  a[r],a[s]=a[s],a[r];v=pow(a[r][c],-1,P);a[r]=[x*v%P for x in a[r]]
  for j in range(len(a)):
   if j!=r:
    v=a[j][c];a[j]=[(x-v*y)%P for x,y in zip(a[j],a[r])]
  piv.append(c);r+=1
  if r==len(a):break
 return r,piv,a
if __name__=='__main__':
 a=matrix(23,2);r,piv,rr=rank(a);free=[i for i in range(62) if i not in piv];v=[0]*62
 assert r==61 and len(free)==1
 v[free[0]]=1
 for j,c in enumerate(piv):v[c]=-rr[j][free[0]]%P
 assert all(sum(x*y for x,y in zip(row,v))%P==0 for row in a)
 assert v[56]!=0 and v[61]!=0
 print('PASS: rank 61 over F_1009 at N=23,z=2; c_0 and c_5 nonzero')
 print('recurrence coefficient residues:',v[56:])
 print('deleted column for nonzero 61x61 minor:',free[0])
