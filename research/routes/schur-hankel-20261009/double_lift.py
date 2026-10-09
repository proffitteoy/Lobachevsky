from __future__ import annotations
import json
from pathlib import Path
import sympy as s
from local_arithmetic import CyclotomicRing,finite_matrices,lift_root,rank_mod
HERE=Path(__file__).parent

def invert_unit(A,p,E):
 m=p**E;n=len(A)
 B=[[int(x)%m for x in row]+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
 for j in range(n):
  k=next(i for i in range(j,n) if B[i][j]%p)
  B[j],B[k]=B[k],B[j]
  u=pow(B[j][j],-1,m);B[j]=[x*u%m for x in B[j]]
  for i in range(n):
   if i!=j:
    v=B[i][j];B[i]=[(x-v*y)%m for x,y in zip(B[i],B[j])]
 return [row[n:] for row in B]

def nullvec(S,p):
 A=[[int(x)%p for x in row] for row in S];n=len(A);piv=[];r=0
 for j in range(n):
  k=next((k for k in range(r,n) if A[k][j]),None)
  if k is None:continue
  A[r],A[k]=A[k],A[r];iv=pow(A[r][j],-1,p);A[r]=[x*iv%p for x in A[r]]
  for i in range(n):
   if i!=r:
    v=A[i][j];A[i]=[(x-v*y)%p for x,y in zip(A[i],A[r])]
  piv.append(j);r+=1
 assert r==n-1
 k=next(j for j in range(n) if j not in piv);v=[0]*n;v[k]=1
 for i,j in enumerate(piv):v[j]=-A[i][k]%p
 return v,k

def main():
 M=10;p=181;z=46;n=32;q=(1,-1);k0=1;E=5;m=p**E
 ring=CyclotomicRing(M);I=[1,3]
 U=[tuple(sum(qa*ring.u[(a*k)%M][i] for a,qa in zip(I,q)) for i in range(ring.d)) for k in range(M)]
 data=finite_matrices(ring,U,M,n,k0,p,z,E)
 B=data['matrix_B_mod_pE'];ell=(p+M-1)//M;R=n-ell
 HH=[row[ell:] for row in B[ell:]];Hi=invert_unit(HH,p,E)
 LH=[row[ell:] for row in B[:ell]]
 S=[[ (B[i][j]-sum(LH[i][u]*Hi[u][v]*LH[j][v] for u in range(R) for v in range(R)))%m for j in range(ell)] for i in range(ell)]
 assert [[x%p for x in row] for row in S]==data['matrix_S_mod_p']
 v,k=nullvec(S,p);J=[j for j in range(ell) if j!=k]
 A=[[S[i][j] for j in J] for i in J];Ai=invert_unit(A,p,E)
 Sv=[sum(S[i][j]*v[j] for j in range(ell))%m for i in range(ell)]
 b=[Sv[i] for i in J];c=sum(v[i]*Sv[i] for i in range(ell))%m
 assert all(t%p==0 for t in b) and c%(p*p)==0
 second_c=c//(p*p)%p
 beta=[t//p%p for t in b]
 second_cross=sum(beta[i]*(Ai[i][j]%p)*beta[j] for i in range(ell-1) for j in range(ell-1))%p
 scalar=(c-sum(b[i]*Ai[i][j]*b[j] for i in range(ell-1) for j in range(ell-1)))%m
 assert scalar%(p*p)==0 and scalar//(p*p)%p!=0
 assert scalar//(p*p)%p==(second_c-second_cross)%p
 # Independent exact INTEGER determinant of a modular representative.
 det_integer=int(s.Matrix(B).det(method='domain-ge'))
 assert det_integer%(p*p)==0 and det_integer%(p**3)!=0
 neighbors=[]
 for nn in range(29,36):
  rr=finite_matrices(ring,U,M,nn,k0,p,z,E)
  neighbors.append({'n':nn,'extra_valuation':rr['valuation_of_scaled_determinant_cap3']})
 out={'M':M,'q':q,'p':p,'root_mod_p':z,'real_generator_mod_p':(z+pow(z,-1,p))%p,
      'root_mod_p5':lift_root(z,M,p,E),'n':n,'ell':ell,'R':R,'null_vector_mod_p':v,'pivot_coordinate':k,
      'quadratic_c_over_p2_mod_p':second_c,'schur_correction_over_p2_mod_p':second_cross,
      'remaining_unit_mod_p':int(scalar//(p*p)%p),
      'det_B_over_p2_mod_p_independent':int(det_integer//(p*p)%p),
      'v_schur':2,'v_original':-2*R+2,'neighbors':neighbors}
 json.dump(out,open(HERE/'double_lift.json','w'),indent=2)
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
