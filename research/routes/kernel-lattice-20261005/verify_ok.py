#!/usr/bin/env python3
"""Independent integer verification of O_K-bases and their small boundary matrices."""
from kernel_lattice import *

def mm(A,B):
 assert len(A[0])==len(B)
 return [[pair_sum(pair_mul(a,b)for a,b in zip(row,col))for col in zip(*B)]for row in A]
def pair_sum(zs):
 a=b=0
 for x,y in zs:a+=x;b+=y
 return a,b
def kd(A):
 return A[0][0]if len(A)==1 else pair_sub(pair_mul(A[0][0],A[1][1]),pair_mul(A[0][1],A[1][0]))
def factor_small(x):
 x=abs(x);out={}
 for p in SMALL:
  v=0
  while x%p==0:x//=p;v+=1
  if v:out[str(p)]=v
 return out,x

def verify(name):
 import time
 t=time.monotonic();a=json.loads((ROOT/f'{name}.kernel.json').read_text());k=a['k'];s=a['field_rank'];r=2*s
 N0=[[int(x)for x in row]for row in a['saturated_Z_basis']];G=[[(N0[i][j],N0[k+i][j])for j in range(r)]for i in range(k)]
 tok=(ROOT/f'{name}.o-basis').read_text().split();kk,ss,rr,steps=map(int,tok[:4]);assert(kk,ss,rr)==(k,s,r);it=iter(map(int,tok[4:]));
 def take(m,n):return [[(next(it),next(it))for j in range(n)]for i in range(m)]
 N=take(k,s);U=take(r,s);V=take(s,r);assert next(it,None)is None
 assert mm(G,U)==N and mm(N,V)==G
 _,alpha,A=load_rows(name,'row-base');_,_,B=load_rows(name,'row-replacement')
 assert mm(A[:k-s],N)==[[(0,0)]*s for _ in range(k-s)]
 AA=mm(A[-s:],N);BB=mm(B[-s:],N);da,db=kd(AA),kd(BB)
 assert abs(norm(da))==int(a['det_image_A_norm']) and abs(norm(db))==int(a['det_image_B_norm'])
 sh=json.loads((ROOT/'input/strip_results.json').read_text())['blocks'][name];L=int(sh['L'])
 # Compare K-valued ratios by cross multiplication, never just by norm.
 oldA=(int(sh['det_row_base_A']),int(sh['det_row_base_B']));oldB=(int(sh['det_row_A']),int(sh['det_row_B']))
 assert pair_mul(db,oldA)==pair_mul(da,oldB)
 x=pair_scale(da,L**s);y=pair_scale(db,(-alpha)**s);_,cg=ideal_hnf([x,y]);assert abs(norm(x))%cg==0
 dn=abs(norm(x))//cg;assert dn==int(a['denominator_ideal_norm'])
 # Small primes in the canonical determinant ideals.
 fam={key:factor_small(int(a[key]))for key in ['common_row_determinantal_ideal_norm','det_image_common_norm']}
 # Basis-independent coordinate bound: det(N^tN) <= m^r H^(2r).
 cov2=int(a['gram_determinant']);power=int(a['universal_Z_basis_max_coordinate_log10_lower']);assert cov2>(2*k)**r*10**(2*r*power)
 # Any O_K-basis induces Z-basis [v_1,sqrt3 v_1,...].
 # Its column squared norms are <=2k H² and <=10k H².
 flog=(math.log(cov2)-s*math.log(20*k*k))/(4*s*math.log(10));fp=int(flog);assert cov2>(20*k*k)**s*10**(4*s*fp)
 out={'block':name,'same_n':1,'O_K':'Z[sqrt(3)]','kernel_rank':s,'euclidean_steps':steps,
 'basis_max_coefficient_digits':max(len(str(abs(x)))for row in N for v in row for x in v),
 'every_Z_basis_has_coefficient_strictly_above_10_to':power,
 'every_O_basis_has_coefficient_strictly_above_10_to':fp,
 'every_O_basis_lower_log10_display':flog,
 'O_basis':[[[str(x),str(y)]for x,y in row]for row in N],
 'change_from_Z_generators':[[[str(x),str(y)]for x,y in row]for row in U],
 'Z_generators_from_O_basis':[[[str(x),str(y)]for x,y in row]for row in V],
 'boundary_A':[[[str(x),str(y)]for x,y in row]for row in AA],
 'boundary_B':[[[str(x),str(y)]for x,y in row]for row in BB],
 'det_boundary_A':[str(x)for x in da],'det_boundary_B':[str(x)for x in db],
 'small_prime_factorization':{key:val[0]for key,val in fam.items()},
 'all_remainders_one':all(val[1]==1 for val in fam.values()),
 'verified_same_K_scalar_ratio':True,'verified_saturated_O_basis':True,
 'verified_all_places_denominator':True,'denominator_ideal_norm':str(dn),
 'all_assertions_passed':True}
 (ROOT/f'{name}.ok_verified.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(name,{z:out[z]for z in ['basis_max_coefficient_digits','every_Z_basis_has_coefficient_strictly_above_10_to','every_O_basis_has_coefficient_strictly_above_10_to','all_remainders_one']},'seconds',time.monotonic()-t,flush=True)
 return out
if __name__=='__main__':
 for name in sys.argv[1:]or['minus','plus']:verify(name)
