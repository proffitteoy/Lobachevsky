#!/usr/bin/env python3
"""Check exact O_K-unimodular reduction and recompute the small boundary pair."""
from verify_ok import *

def verify_reduced(name):
 a=json.loads((ROOT/f'{name}.ok_verified.json').read_text());old=json.loads((ROOT/f'{name}.kernel.json').read_text());k=old['k'];s=old['field_rank'];
 N0=[[(int(x),int(y))for x,y in row]for row in a['O_basis']]
 ts=(ROOT/f'{name}.reduced-o-basis').read_text().split();kk,ss,steps=map(int,ts[:3]);assert(kk,ss)==(k,s);it=iter(map(int,ts[3:]));
 def take(m,n):return [[(next(it),next(it))for _ in range(n)]for _ in range(m)]
 N=take(k,s);T=take(s,s);assert next(it,None)is None
 assert abs(norm(kd(T)))==1 and mm(N0,T)==N
 _,alpha,A=load_rows(name,'row-base');_,_,B=load_rows(name,'row-replacement')
 assert mm(A[:k-s],N)==[[(0,0)]*s for _ in range(k-s)]
 AA=mm(A[-s:],N);BB=mm(B[-s:],N);da,db=kd(AA),kd(BB)
 assert abs(norm(da))==int(old['det_image_A_norm']) and abs(norm(db))==int(old['det_image_B_norm'])
 inp=json.loads((ROOT/'input/strip_results.json').read_text())['blocks'][name]
 olda=(int(inp['det_row_base_A']),int(inp['det_row_base_B']));oldb=(int(inp['det_row_A']),int(inp['det_row_B']))
 assert pair_mul(db,olda)==pair_mul(da,oldb)
 L=int(inp['L']);x=pair_scale(da,L**s);y=pair_scale(db,(-alpha)**s);_,g=ideal_hnf([x,y]);dn=abs(norm(x))//g;assert dn==int(old['denominator_ideal_norm'])
 NZ=[[v for a,b in row for v in(a,3*b)]for row in N]+[[v for a,b in row for v in(b,a)]for row in N]
 Gram=[[sum(NZ[i][u]*NZ[i][v]for i in range(2*k))for v in range(2*s)]for u in range(2*s)]
 assert det_int(Gram)==int(old['gram_determinant'])
 digits=max(len(str(abs(x)))for row in N for p in row for x in p)
 out={'block':name,'n':1,'kernel_rank':s,'exact_reduction_rounds':steps,'max_coefficient_decimal_digits':digits,
 'any_O_basis_coefficient_decimal_digits_at_least':a['every_O_basis_has_coefficient_strictly_above_10_to']+1,
 'boundary_matrix_shape':[s,s],
 'O_basis':[[[str(x),str(y)]for x,y in row]for row in N],
 'unimodular_change':[[[str(x),str(y)]for x,y in row]for row in T],
 'boundary_A':[[[str(x),str(y)]for x,y in row]for row in AA],
 'boundary_B':[[[str(x),str(y)]for x,y in row]for row in BB],
 'det_A':[str(x)for x in da],'det_B':[str(x)for x in db],
 'denominator_ideal_norm':str(dn),'outside_45_denominator_norm':str(high(dn)),
 'kernel_equations_exact':True,'unimodularity_exact':True,'covolume_unchanged_exact':True,
 'same_K_scalar_exact':True,'all_assertions_passed':True}
 (ROOT/f'{name}.reduced_verified.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
 print(name,'basis digits',digits,'universal lower digits',out['any_O_basis_coefficient_decimal_digits_at_least'],'same exact auxiliary number',flush=True)
if __name__=='__main__':
 for name in sys.argv[1:]or['minus','plus']:verify_reduced(name)
