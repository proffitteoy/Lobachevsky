#!/usr/bin/env python3
"""Exact polynomial-strip reduction of the ORIGINAL saturated Schur quotient.

Only the previously fixed n=1,d=19 model is evaluated. The dimension formulas
and reduction are symbolic in d,w. No new approximation-order scan is used.
Integer residuals, not modular samples, certify the solution and Schur value.
"""
from __future__ import annotations
import sys, json, hashlib, time
from pathlib import Path
from fractions import Fraction as F
from math import comb, gcd, lcm, log
from functools import reduce
import numpy as np

ROOT=Path(__file__).resolve().parent
CORE=ROOT/'input/Lobachevsky_core_arithmetic_20261005'
BASE=CORE/'input/Lobachevsky_continuation_20261005'
sys.set_int_max_str_digits(0)
sys.path.insert(0,str(BASE))
from verify_saturated import load, describe, block as original_block
sys.path.insert(0,str(BASE/'input/Lobachevsky_five_routes_20261005'))
from checks import Quad, ZERO
sys.path.insert(0,str(CORE))
from core_checks import matdet, common_ideal_norm, high

D=19; WDEG=8; ZDEG=6
# Ascending powers, from the actual R,D,S. Every coefficient is in Z[sqrt(3)].
R=[(-1,0),(0,3),(-1,0)]
DP=[(1,0),(0,0),(-1,0),(0,0),(1,0)]
SP=[(5,0),(0,3),(-4,0),(0,-3),(3,0)]

def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[0],x[1]-y[1]
def mul(x,y):return x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
def scale(x,k):return x[0]*k,x[1]*k
def conv(a,b):
 c=[(0,0)]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=add(c[i+j],mul(x,y))
 return c
W=conv(DP,SP); ZPOL=conv(R,SP)
assert W[-1]==(3,0) and ZPOL[-1]==(-3,0)
assert len(W)==WDEG+1 and len(ZPOL)==ZDEG+1


def qpair(x):return Quad(F(x[0]),F(x[1]))
def require(b,msg):
 if not b:raise ArithmeticError(msg)

def permutation_sign(order):
 require(sorted(order)==list(range(len(order))), 'not a permutation')
 return -1 if sum(order[i]>order[j] for i in range(len(order)) for j in range(i+1,len(order)))%2 else 1

def one_variable_division():
 """t^m = W(t)*quo_m(t)+rem_m(t), for 0<=m<D."""
 ans=[]
 for m in range(D):
  a=[ZERO]*(m+1);a[m]=Quad(F(1));q=[ZERO]*max(m-WDEG+1,0)
  for k in range(m,WDEG-1,-1):
   c=a[k]/3;q[k-WDEG]=c
   for j,w in enumerate(W):a[k-WDEG+j]-=c*qpair(w)
  rem=a[:min(m+1,WDEG)]
  rec=[ZERO]*(m+1)
  for i,c in enumerate(q):
   for j,w in enumerate(W):rec[i+j]+=c*qpair(w)
  for i,c in enumerate(rem):rec[i]+=c
  require(rec==[Quad(F(int(i==m))) for i in range(m+1)], 'polynomial division identity')
  ans.append((q,rem))
 delta=lcm(*(v for qr in ans for ar in qr for x in ar for v in (x.a.denominator,x.b.denominator)))
 require(high(delta)==1,'division introduced nonfixed primes')
 return ans,delta


def projection_numerators(L1):
 """L1 times the coefficients of P_D x^(i+k), all exactly rational."""
 inv=[[(-1)**(i+j)*(i+j+1)*comb(D+i,D-j-1)*comb(D+j,D-i-1)*comb(i+j,i)**2 for j in range(D)]for i in range(D)]
 proj=[]
 for k in range(WDEG+1):
  mat=[[sum(inv[a][h]*(L1//(h+i+k+1)) for h in range(D)) for i in range(D)]for a in range(D)]
  for i in range(D):
   if i+k<D:
    require(all(mat[a][i]==L1*int(a==i+k) for a in range(D)), 'untruncated projection')
  proj.append(mat)
 return proj


def basis_data(sign):
 idx=[(i,j)for i in range(D)for j in range(i if sign==1 else i+1,D)]
 small=[(i,j)for i in range(D-WDEG)for j in range(i if sign==1 else i+1,D-WDEG)]
 normal=[(i,j)for i,j in idx if i<WDEG]
 shell=[(i,j)for i,j in idx if j>=D-WDEG]
 bulk_indices=[idx.index(x)for x in small];shell_indices=[idx.index(x)for x in shell]
 # Row division pivots correspond to shifting the small rectangle by (w,w).
 high_indices=[idx.index((i+WDEG,j+WDEG))for i,j in small]
 normal_indices=[idx.index(x)for x in normal]
 orient=permutation_sign(bulk_indices+shell_indices)*permutation_sign(high_indices+normal_indices)
 return idx,small,normal,shell,bulk_indices,shell_indices,orient


def sparse_division_maps(idx,small,normal,divs,delta):
 si={x:i for i,x in enumerate(small)};ni={x:i for i,x in enumerate(normal)}
 qmap=[];rmap=[]
 for i,j in idx:
  qo,rr=divs[i]
  def out(ar,mapping):
   got=[]
   for t,x in enumerate(ar):
    if x==ZERO:continue
    pos=(t,j-i+t)
    require(pos in mapping,'division goes outside rectangle')
    aa=x.a*delta;bb=x.b*delta
    require(aa.denominator==bb.denominator==1,'division not cleared')
    got.append((mapping[pos],(int(aa),int(bb))))
   return got
  qmap.append(out(qo,si));rmap.append(out(rr,ni))
 return qmap,rmap


def apply_sparse(mp,vec,n):
 out=[(0,0)]*n
 for ar,x in zip(mp,vec):
  if x!=(0,0):
   for i,c in ar:out[i]=add(out[i],mul(c,x))
 return out


def operator_column(ij,idx,sign,proj):
 i,j=ij
 out=[]
 for a,b in idx:
  z=(0,0)
  for k,w in enumerate(W):
   s=proj[k][a][i]*proj[k][b][j]
   if i!=j:s+=sign*proj[k][a][j]*proj[k][b][i]
   z=add(z,scale(w,s))
  out.append(z)
 return out


def det_hilbert_symmetry(idx):
 hs=[F(1,(2*i+1)*comb(2*i,i)**2)for i in range(D)]
 v=F(1)
 for i,j in idx:v*=hs[i]*hs[j]*(2 if i!=j else 1)
 return v


def dot(row,vec):
 z=(0,0)
 for a,b in zip(row,vec):z=add(z,mul(a,b))
 return z


def qnorm(x):return x[0]*x[0]-3*x[1]*x[1]

def save_matrix(path,arrays,header):
 with path.open('w')as f:
  f.write(header+'\n')
  for A in arrays:
   for row in A:f.write(' '.join(str(z)for x in row for z in x)+'\n')
 return hashlib.sha256(path.read_bytes()).hexdigest()


def evaluate_mod(A,p,r):return np.array([[(a+b*r)%p for a,b in row]for row in A],dtype=np.int64)


def run_block(name,sign,divs,delta,proj,L):
 start=time.monotonic()
 n,s,LL,AA,CC,FF,Esol,Sol,*_=load(name)
 require(LL==L,'old L changed')
 idx,small,normal,shell,ib,ij,orient=basis_data(sign)
 require(n==len(idx),'old basis mismatch')
 b=len(small);k=len(shell);E=L*delta
 require(k==len(normal),'strip dimensions')
 qmap,rmap=sparse_division_maps(idx,small,normal,divs,delta)
 print(name,'dims',n,'->',k,'bulk',b,'division delta',delta,flush=True)
 # Cbar=E rem_W(M_W shell); Xbar=E quo_W(M_W shell).
 Cbar=[[(0,0)]*k for _ in range(k)];Xbar=[[(0,0)]*k for _ in range(b)]
 for j,col in enumerate(shell):
  v=operator_column(col,idx,sign,proj) # L*M_W column
  q=apply_sparse(qmap,v,b);r=apply_sparse(rmap,v,k)
  for i in range(k):Cbar[i][j]=r[i]
  for i in range(b):Xbar[i][j]=q[i]
 print(name,'actual strip assembled',flush=True)
 # EXACT source polynomials, naturally in normal strip: no division required.
 Fb=[[(0,0)]*s for _ in range(k)];normal_index={v:i for i,v in enumerate(normal)}
 # plus sources 1,(x^12+y^12), minus source x^12-y^12.
 sources=[0,12] if sign==1 else [12]
 for col,jj in enumerate(sources):
  for a,z in enumerate(ZPOL):
   pos=(a,a+jj)
   require(pos in normal_index,'forcing outside strip')
   Fb[normal_index[pos]][col]=scale(z,1 if sign==1 else -1)
 # Confirm Q(f)=0 and Rem(f)=f for the whole source, not just sampled rows.
 ffull=[[(0,0)]*s for _ in range(n)]
 for row,pos in enumerate(normal):ffull[idx.index(pos)]=Fb[row].copy()
 for j in range(s):
  v=[a[j]for a in ffull]
  require(apply_sparse(qmap,v,b)==[(0,0)]*b,'nonzero quotient in source')
  require(apply_sparse(rmap,v,k)==[scale(a[j],delta)for a in Fb],'forcing remainder changed')
 # Vhat = E*C_shell^t - C_bulk^t*Xbar.
 Vhat=[]
 for j in range(s):
  row=[]
  for col in range(k):
   a=scale(CC[ij[col]][j],E)
   a=sub(a,dot([CC[h][j]for h in ib],[Xbar[h][col]for h in range(b)]))
   row.append(a)
  Vhat.append(row)
 # Original solution, restricted to shell, is an exact solution of Cbar*Y=E*F.
 Y=[Sol[h]for h in ij]
 residuals=0
 for i in range(k):
  for j in range(s):
   require(dot(Cbar[i],[y[j]for y in Y])==scale(Fb[i][j],E*Esol),f'{name}: strip residual {i},{j}')
   residuals+=2
 # Reconstruct ALL bulk coordinates, with the original fixed common denominator.
 for i,h in enumerate(ib):
  for j in range(s):
   require(add(dot(Xbar[i],[y[j]for y in Y]),scale(Sol[h][j],E))==(0,0),f'{name}: bulk reconstruction')
   residuals+=2
 print(name,'all strip and reconstruction integer residuals zero',flush=True)
 # From the compressed presentation b=L^{-s} det(FF-Vhat*Cbar^{-1}*F).
 SC=[]
 for i in range(s):
  row=[]
  for j in range(s):
   z=sub(scale(FF[i][j],E*Esol),dot(Vhat[i],[y[j]for y in Y]))
   row.append(Quad(F(z[0],L*E*Esol),F(z[1],L*E*Esol)))
  SC.append(row)
 if s==1:val=SC[0][0]
 else:val=SC[0][0]*SC[1][1]-SC[0][1]*SC[1][0]
 require(all(SC[i][j]==SC[j][i]for i in range(s)for j in range(s)), 'compressed Schur symmetry')
 frozen=json.loads((BASE/'saturated_exact_results.json').read_text())
 key='symmetric_factor' if name=='plus' else 'antisymmetric_factor'
 A0,B0,d0=val.numerator();old=frozen['results'][key]
 require((str(A0),str(B0),str(d0))==(old['primitive_A'],old['primitive_B'],old['primitive_d']),'compressed quotient differs')
 # Exact strip determinant is recovered via the all-degree proven determinant identity,
 # then separately checked by direct modular determinants of the constructed matrices.
 nn,LL,da,db=map(int,(CORE/(name+'.det')).read_text().split())
 dG=Quad(F(da,L**n),F(db,L**n));dH=det_hilbert_symmetry(idx)
 dc=dG*F(orient*E**k,3**b)/dH
 require(dc.a.denominator==dc.b.denominator==1,'strip determinant not integral')
 dci=(int(dc.a),int(dc.b))
 dk=dc*val*(L**s)
 require(dk.a.denominator==dk.b.denominator==1,'augmented determinant not integral')
 dki=(int(dk.a),int(dk.b))
 Aug=[FF[i]+Vhat[i]for i in range(s)]+[Fb[i]+Cbar[i]for i in range(k)]
 modular=[]
 for p in [1009,1069,1093]:
  rr=next(x for x in range(1,p)if x*x%p==3)
  for rr in [rr,p-rr]:
   got=matdet(evaluate_mod(Cbar,p,rr),p)
   require(got==(dci[0]+dci[1]*rr)%p,'strip determinant check')
   got2=matdet(evaluate_mod(Aug,p,rr),p)
   require(got2==(dki[0]+dki[1]*rr)%p,'augmented determinant check')
   modular.append({'p':p,'sqrt3':rr,'det_strip':got,'det_augmented':got2})
 # Primitive forcing pivot: same fixed coefficient -3 in disjoint diagonals.
 forced=[normal_index[(ZDEG,ZDEG+jj)] for jj in sources]
 alpha=-3 if sign==1 else 3
 require([[Fb[i][j]for j in range(s)]for i in forced]==[[(alpha*int(i==j),0)for j in range(s)]for i in range(s)],'source pivot')
 rest=[i for i in range(k)if i not in forced]
 # Exactly remove source columns without dividing: resulting k by k row-replacement matrix.
 # rows rest: alpha*C_rest - F_rest*C_forced; rows top: alpha*V - FF*C_forced.
 Krow=[]
 for i in rest:
  Krow.append([sub(scale(Cbar[i][j],alpha),dot(Fb[i],[Cbar[h][j]for h in forced]))for j in range(k)])
 for i in range(s):
  Krow.append([sub(scale(Vhat[i][j],alpha),dot(FF[i],[Cbar[h][j]for h in forced]))for j in range(k)])
 Mrow=Krow[:k-s]+[[scale(Cbar[h][j],alpha)for j in range(k)]for h in forced]
 require(Mrow[:k-s]==Krow[:k-s], 'not a true row replacement')
 msign=permutation_sign(rest+forced)
 dmrow=scale(dci,msign*alpha**k)
 # row permutation [forced internal, rest internal, top boundary]
 # pivots then residual rows rest followed by original top.
 sg=permutation_sign([s+h for h in forced]+[s+h for h in rest]+list(range(s)))
 # det row-replacement = sg * alpha^(k-s) * det augmented
 dkr=scale(dki,sg*alpha**(k-s))
 require(sg*msign==(-1)**s, 'row-replacement sign')
 from_rows=Quad(F(dkr[0]),F(dkr[1]))/Quad(F(dmrow[0]),F(dmrow[1]))*F(-alpha,L)**s
 require(from_rows==val, 'integer row replacement scalar mismatch')
 original_value,original_info=original_block(name)
 require(original_value==val,'independent original equations/scalar mismatch')
 for z in modular:
  p=z['p'];rr=z['sqrt3'];got=matdet(evaluate_mod(Krow,p,rr),p)
  require(got==(dkr[0]+dkr[1]*rr)%p,'row-replacement determinant check')
  z['det_row_replacement']=got
  gm=matdet(evaluate_mod(Mrow,p,rr),p)
  require(gm==(dmrow[0]+dmrow[1]*rr)%p, 'row base determinant')
  z['det_row_base']=gm
 # NEW-PRIME common ideals are strictly identical to the original ones.
 gn=common_ideal_norm(dci,dki)
 hgn=high(gn);hden=high(abs(qnorm(dci)))
 require(hgn==1,'unexpected new-prime gcd')
 require(hden==int(old['outside_45_denominator_norm']),'new-prime denominator changed')
 gn2=common_ideal_norm(dci,dkr)
 require(high(gn2)==hgn,'row replacement changed good-prime ideal')
 outputs={}
 outputs['strip_matrix']=save_matrix(ROOT/(name+'.strip'),[Cbar,Fb,Vhat,FF],f'{k} {s}\n{L}\n{E}')
 outputs['row_base_matrix']=save_matrix(ROOT/(name+'.row-base'),[Mrow],f'{k}\n{alpha}')
 outputs['row_matrix']=save_matrix(ROOT/(name+'.row-replacement'),[Krow],f'{k}\n{alpha}')
 outputs['shell_solution']=save_matrix(ROOT/(name+'.shell-solution'),[Y],f'{k} {s}\n{Esol}')
 print(name,'complete',time.monotonic()-start,'seconds; same exact scalar',flush=True)
 return val,{'internal_original':n,'bulk_removed':b,'strip_dimension':k,
  'border':s,'augmented_dimension':k+s,'division_denominator':str(delta),'L':str(L),'E':str(E),
  'orientation':orient,'integer_residuals':residuals,'original_integer_residuals_reverified':original_info['exact_integer_residuals_checked'],
  'forcing_quotient_zero':True,
  'forcing_pivot':alpha,'forced_rows':forced,'row_replacement_sign':sg,
  'det_strip_A':str(dci[0]),'det_strip_B':str(dci[1]),
  'det_aug_A':str(dki[0]),'det_aug_B':str(dki[1]),
  'det_row_A':str(dkr[0]),'det_row_B':str(dkr[1]),
  'det_row_base_A':str(dmrow[0]),'det_row_base_B':str(dmrow[1]),
  'true_integer_row_replacement':True,'same_prefix_rows':k-s,
  'row_ratio_formula':'b=(-alpha/L)^s det(Nrow)/det(Mrow)',
  'new_prime_common_ideal_norm':str(hgn),'new_prime_denominator_norm':str(hden),
  'log_new_prime_denominator':log(hden),'same_primitive_scalar_as_input':True,
  'modular_checks':modular,'files_sha256':outputs,'schur':[[x.data()for x in row]for row in SC]}


def main():
 L1=lcm(*range(1,46));L=L1*L1
 divs,delta=one_variable_division();proj=projection_numerators(L1)
 vals={};out={'baseline':'995355a9c74885918bfaeea7ea8a495dbc952b1f','same_n':1,'d':D,'w':WDEG,'blocks':{}}
 for name,sg in [('minus',-1),('plus',1)]:
  vals[name],out['blocks'][name]=run_block(name,sg,divs,delta,proj,L)
 full=vals['plus']*vals['minus']/4
 desc=describe(full)
 old=json.loads((BASE/'saturated_exact_results.json').read_text())['results']['full_original_saturated']
 for key in ['primitive_A','primitive_B','primitive_d','denominator_ideal_norm','outside_45_denominator_norm']:
  require(desc[key]==old[key],'full original quotient mismatch')
 out['full_original']=desc;out['all_assertions_passed']=True
 (ROOT/'strip_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print('all exact checks passed',flush=True)
if __name__=='__main__':main()
