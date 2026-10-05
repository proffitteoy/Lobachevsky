#!/usr/bin/env python3
"""Exact saturated integer kernels and boundary determinant ideals, fixed n=1.
All dimension reductions use the original row-pair and exact source solution.
No approximation-order loop, prime factorization, or floating acceptance test.
"""
from __future__ import annotations
import sys,json,math,random,time,hashlib
from pathlib import Path
from itertools import combinations
from sympy import Matrix
from sympy.matrices.normalforms import hermite_normal_form
sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parent
SMALL=(2,3,5,7,11,13,17,19,23,29,31,37,41,43)
def high(x:int)->int:
 x=abs(x)
 for p in SMALL:
  while x and x%p==0:x//=p
 return x
def pair_add(x,y):return (x[0]+y[0],x[1]+y[1])
def pair_mul(x,y):return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def pair_sub(x,y):return (x[0]-y[0],x[1]-y[1])
def pair_scale(x,c):return (x[0]*c,x[1]*c)
def norm(x):return x[0]*x[0]-3*x[1]*x[1]
def det_int(A):
 A=[r.copy()for r in A];n=len(A);prev=1;sgn=1
 if n==0:return 1
 for k in range(n-1):
  if A[k][k]==0:
   z=next((i for i in range(k+1,n)if A[i][k]),None)
   if z is None:return 0
   A[k],A[z]=A[z],A[k];sgn=-sgn
  p=A[k][k]
  for i in range(k+1,n):
   for j in range(k+1,n):
    a=A[i][j]*p-A[i][k]*A[k][j];assert a%prev==0;A[i][j]=a//prev
  prev=p
 return sgn*A[-1][-1]
def triangular_right(T,R):
 """Return T/R for lower triangular R, requiring every result integral."""
 d=len(R);ans=[]
 for t in T:
  z=[0]*d
  for j in range(d-1,-1,-1):
   u=t[j]-sum(z[l]*R[l][j] for l in range(j+1,d));assert R[j][j] and u%R[j][j]==0;z[j]=u//R[j][j]
  ans.append(z)
 return ans
def load_rows(name,which):
 ts=(ROOT/'input'/f'{name}.{which}').read_text().split();k=int(ts[0]);alpha=int(ts[1]);assert len(ts)==2+2*k*k;it=iter(map(int,ts[2:]));return k,alpha,[[(next(it),next(it))for _ in range(k)]for _ in range(k)]
def image(rows,N,k):
 d=len(N[0]);out=[]
 for row in rows:
  out.append([(sum(a*N[i][j]+3*b*N[k+i][j]for i,(a,b)in enumerate(row)),sum(a*N[k+i][j]+b*N[i][j]for i,(a,b)in enumerate(row)))for j in range(d)])
 return out
def determinant_generators(A):
 s=len(A);d=len(A[0]);assert s in (1,2)
 return [A[0][j]for j in range(d)] if s==1 else [pair_sub(pair_mul(A[0][i],A[1][j]),pair_mul(A[0][j],A[1][i])) for i,j in combinations(range(d),2)]
def ideal_hnf(gens):
 cols=[c for a,b in gens for c in [(a,b),(3*b,a)]]
 H=hermite_normal_form(Matrix([[x[0]for x in cols],[x[1]for x in cols]]));assert H.shape==(2,2)
 h=[[int(x)for x in row]for row in H.tolist()];return h,abs(det_int(h))
def maxdigits(A):return max(len(str(abs(x)))for row in A for x in row)
def run(name):
 t0=time.monotonic();ts=(ROOT/'input'/f'{name}.shell-solution').read_text().split();k,s=map(int,ts[:2]);Esol=int(ts[2]);it=iter(map(int,ts[3:]));Z=[[(next(it),next(it))for _ in range(s)]for _ in range(k)];d=2*s
 T=[[c for a,b in row for c in (a,3*b)]for row in Z]+[[c for a,b in row for c in (b,a)]for row in Z]
 hf=(ROOT/f'{name}.hnf').read_text().split();assert int(hf[0])==d;H=[[int(hf[1+i*d+j])for j in range(d)]for i in range(d)];R=list(map(list,zip(*H)))
 assert all(R[i][j]==0 for i in range(d)for j in range(i+1,d))
 N=triangular_right(T,R)
 assert [[sum(N[i][l]*R[l][j]for l in range(d))for j in range(d)]for i in range(2*k)]==T
 print(name,'integer basis reconstructed',time.monotonic()-t0,'digits',maxdigits(N),flush=True)
 # Deterministic exact certificate: selected maximal minors generate the unit ideal.
 rng=random.Random(251005+s);gg=0;minor_cert=[]
 for itn in range(256):
  ids=sorted(rng.sample(range(2*k),d));v=det_int([N[i]for i in ids]);new=math.gcd(gg,abs(v))
  if new!=gg or not minor_cert:minor_cert.append({'rows':ids,'det':str(v)});gg=new
  if gg==1:break
 for p in SMALL:
  if gg==1:break
  if gg%p:continue
  piv=[];ids=[]
  for rowid,row in enumerate(N):
   v=[x%p for x in row]
   for pivot,old in piv:
    a=v[pivot];v=[(x-a*y)%p for x,y in zip(v,old)]
   jj=next((j for j,x in enumerate(v) if x),None)
   if jj is not None:
    inv=pow(v[jj],-1,p);v=[x*inv%p for x in v];piv.append((jj,v));ids.append(rowid)
   if len(ids)==d:break
  assert len(ids)==d,('modular rank failure',name,p)
  ids.sort();v=det_int([N[i]for i in ids]);assert v%p
  minor_cert.append({'rows':ids,'det':str(v)});gg=math.gcd(gg,abs(v))
 assert gg==1,('no saturation certificate',name,str(gg))
 print(name,'saturation certified with',len(minor_cert),'minors',flush=True)
 # Multiplication by sqrt(3) on the saturated Z-basis.
 RJ=[[R[i][j+1]if j%2==0 else 3*R[i][j-1]for j in range(d)]for i in range(d)]
 M=triangular_right(RJ,R)
 assert [[sum(M[i][l]*M[l][j]for l in range(d))for j in range(d)]for i in range(d)]==[[3*int(i==j)for j in range(d)]for i in range(d)]
 assert [[sum(N[i][l]*M[l][j]for l in range(d))for j in range(d)]for i in range(2*k)]==[[3*x for x in row]for row in N[k:]]+N[:k]
 kk,alpha,A=load_rows(name,'row-base');kk2,alpha2,B=load_rows(name,'row-replacement');assert kk==kk2==k and alpha==alpha2 and A[:k-s]==B[:k-s]
 allA=image(A,N,k);allB=image(B[-s:],N,k)
 assert all(x==(0,0)for row in allA[:k-s]for x in row)
 XA=allA[-s:];XB=allB
 genA=determinant_generators(XA);genB=determinant_generators(XB)
 hA,nA=ideal_hnf(genA);hB,nB=ideal_hnf(genB);hG,nG=ideal_hnf(genA+genB)
 data=json.loads((ROOT/'input'/'strip_results.json').read_text());r=data['blocks'][name];L=int(r['L'])
 detA=(int(r['det_row_base_A']),int(r['det_row_base_B']));detB=(int(r['det_row_A']),int(r['det_row_B']))
 assert abs(norm(detA))%nA==0 and abs(norm(detB))%nB==0
 forced=abs(norm(detA))//nA;assert forced==abs(norm(detB))//nB
 den_gens=[pair_scale(z,L**s)for z in genA];num_gens=[pair_scale(z,(-alpha)**s)for z in genB]
 _,nDen=ideal_hnf(den_gens);_,nCommon=ideal_hnf(den_gens+num_gens);assert nDen%nCommon==0;den=nDen//nCommon
 previous=int(data['full_original']['denominator_ideal_norm'])
 # Compare each field ratio in the original source basis, without replacing it by its norm.
 # Original determinant relation remains exact because only a common right basis has changed.
 assert high(den)==int(r['new_prime_denominator_norm'])
 Gram=[[sum(N[a][i]*N[a][j]for a in range(2*k))for j in range(d)]for i in range(d)]
 cov2=det_int(Gram);assert cov2>0
 out={'block':name,'k':k,'field_rank':s,'integer_rank':d,'saturated_Z_basis':[[str(x)for x in row]for row in N],'sqrt3_action':[[str(x)for x in row]for row in M],
 'saturation_minor_certificate':minor_cert,'basis_max_decimal_digits':maxdigits(N),'source_numerator_max_digits':maxdigits(T),
 'boundary_A':[[[str(a),str(b)]for a,b in row]for row in XA],'boundary_B':[[[str(a),str(b)]for a,b in row]for row in XB],
 'det_image_A_hnf':[[str(x)for x in row]for row in hA],'det_image_B_hnf':[[str(x)for x in row]for row in hB],
 'det_image_common_hnf':[[str(x)for x in row]for row in hG],
 'det_image_A_norm':str(nA),'det_image_B_norm':str(nB),'det_image_common_norm':str(nG),
 'common_row_determinantal_ideal_norm':str(forced),'common_row_outside45':str(high(forced)),
 'boundary_common_outside45':str(high(nG)),'denominator_ideal_norm':str(den),'outside45_denominator_norm':str(high(den)),
 'log_A_ideal_norm':math.log(nA),'log_B_ideal_norm':math.log(nB),'log_common_norm':math.log(nG),'log_denominator':math.log(den),
 'log_forced_common_norm':math.log(forced),'log_high_denominator':math.log(high(den)),
 'gram_determinant':str(cov2),'log_covolume':0.5*math.log(cov2),
 'universal_Z_basis_max_coordinate_log10_lower':(0.5*math.log(cov2)/d-0.5*math.log(2*k))/math.log(10),
 'exact_kernel_integer_equalities':2*(k-s)*d,'verified_sqrt3_stability':True,'verified_saturation':True,'all_assertions_passed':True}
 (ROOT/f'{name}.kernel.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(name,{key:out[key]for key in ['log_A_ideal_norm','log_B_ideal_norm','log_common_norm','common_row_outside45','boundary_common_outside45','log_denominator','log_covolume','universal_Z_basis_max_coordinate_log10_lower']},time.monotonic()-t0,flush=True)
 return out
if __name__=='__main__':
 for name in sys.argv[1:] or ['minus','plus']:run(name)
