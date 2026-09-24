#!/usr/bin/env python3
"""Exact HNF, p-local Smith factors, projected index and BV determinant diagnostics.
No LLL, no use of numerical target periods. Logs are diagnostics, integer fields exact.
"""
from __future__ import annotations
import argparse,json,math,sys,time,subprocess
from pathlib import Path
from fractions import Fraction as F
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form,smith_normal_form
ROOT=Path(__file__).resolve().parent.parent
SOURCE=ROOT/'input_scripts'
sys.path.insert(0,str(SOURCE))
from direct_type_i import matrix
sys.set_int_max_str_digits(200000)

def vp(a:int,p:int)->int:
    if a==0:return 10**9
    s=0
    while a%p==0:a//=p;s+=1
    return s

def local_smith(H:list[list[int]],p:int,e:int)->list[int]:
    """DVR pivot elimination modulo p^(v_p(det H)+1)."""
    n=len(H);mod=p**(e+1);A=[[v%mod for v in r] for r in H];ss=[]
    for k in range(n):
        s,i,j=min((vp(A[i][j],p),i,j) for i in range(k,n) for j in range(k,n))
        assert s<=e
        A[k],A[i]=A[i],A[k]
        for r in A:r[k],r[j]=r[j],r[k]
        pp=p**s; inv=pow(A[k][k]//pp,-1,mod)
        A[k]=[(x*inv)%mod for x in A[k]]
        assert A[k][k]==pp
        for i in range(k+1,n):
            assert A[i][k]%pp==0
            z=A[i][k]//pp
            A[i]=[(x-z*y)%mod for x,y in zip(A[i],A[k])]
            assert A[i][k]==0
        # Column operations clearing pivot row don't alter the lower block.
        ss.append(s)
    assert ss==sorted(ss) and sum(ss)==e
    return ss

def easy_minor(rows:list[list[int]])->int:
    d=len(rows);col=2*d-3;z=[]
    for k in range(d-1):
        z.append((F(rows[k][col])-sum(rows[k][j]*z[j] for j in range(k)))/rows[k][k])
    last=F(rows[-1][col])-sum(rows[-1][j]*z[j] for j in range(d-1))
    v=last*math.prod(rows[k][k] for k in range(d-1));assert v.denominator==1 and v!=0
    return abs(v.numerator)

def grams(rows:list[list[int]])->tuple[int,int]:
    inp=f'{len(rows)} {len(rows[0])}\n'+'\n'.join(' '.join(map(str,r)) for r in rows)+'\n'
    run=subprocess.run([str(ROOT/'scripts/det_gmp')],input=inp,text=True,capture_output=True,timeout=25,check=True)
    ans=tuple(map(int,run.stdout.split()));assert len(ans)==2 and min(ans)>0
    return ans

def analyze(d:int)->dict:
    start=time.monotonic();rows=matrix(d,d);M=sp.Matrix(rows);bound=easy_minor(rows)
    H=hermite_normal_form(M,D=bound);HC=hermite_normal_form(M[:,:-2],D=bound)
    assert H.rows==H.cols==d and HC.rows==HC.cols==d
    D=math.prod(int(H[i,i]) for i in range(d));DC=math.prod(int(HC[i,i]) for i in range(d));assert DC%D==0
    # Exact column membership, plus determinant-divisor construction via HNF.
    assert all(x.q==1 for x in H.inv()*M)
    assert all(x.q==1 for x in HC.inv()*M[:,:-2])
    factors={}
    for v in H.diagonal():
        for p,e in sp.factorint(v).items():factors[int(p)]=factors.get(int(p),0)+int(e)
    local={str(p):local_smith([[int(x) for x in r] for r in H.tolist()],p,e) for p,e in sorted(factors.items())}
    snf=[math.prod(p**local[str(p)][i] for p in factors) for i in range(d)]
    assert math.prod(snf)==D and all(snf[i+1]%snf[i]==0 for i in range(d-1))
    if d<=12:
        ref=smith_normal_form(M,domain=sp.ZZ) if d<=8 else smith_normal_form(H,domain=sp.ZZ)
        assert snf==[abs(int(ref[i,i])) for i in range(d)]
    da,dc=grams(rows)
    # Integer diagonal upper-cost weights at R=1: M_H1<=41, M_H2<=15417.
    weights=[6]*(d-1)+[246]*(d-1)+[92502]*(d-1)+[41,15417]
    L=math.lcm(*weights);weighted=[[v*(L//w) for v,w in zip(r,weights)] for r in rows]
    dwa,dwc=grams(weighted)
    rank=2*d-1;rank0=2*d-3
    lc=.5*math.log(da)-math.log(D);lc0=.5*math.log(dc)-math.log(DC)
    lw=sum(math.log(x) for x in weights)+.5*math.log(dwa)-d*math.log(L)-math.log(D)
    lw0=sum(math.log(x) for x in weights[:-2])+.5*math.log(dwc)-d*math.log(L)-math.log(DC)
    ans={'d':d,'m':d,'columns':3*d-1,'kernel_rank':rank,'zero_projection_kernel_rank':rank0,
      'HNF':[[str(x) for x in r] for r in H.tolist()],
      'auxiliary_HNF':[[str(x) for x in r] for r in HC.tolist()],
      'maximal_minor_gcd':str(D),'auxiliary_maximal_minor_gcd':str(DC),'projected_index':DC//D,
      'smith_invariants':list(map(str,snf)),'prime_valuations':{str(p):e for p,e in sorted(factors.items())},'local_smith_exponents':local,
      'gram_determinant':str(da),'auxiliary_gram_determinant':str(dc),
      'weighted_integer_gram_determinant':str(dwa),'weighted_auxiliary_integer_gram_determinant':str(dwc),'weight_common_multiple':L,
      'log_kernel_covolume':lc,'log_zero_projection_covolume':lc0,'log_quotient_covolume':lc-lc0,
      'BV_one_vector_log_height_over_d':lc/(rank*d),
      'weighted_log_kernel_covolume':lw,'weighted_log_zero_projection_covolume':lw0,
      'weighted_log_quotient_covolume':lw-lw0,
      'weighted_BV_one_vector_log_height_over_d':lw/(rank*d),
      'seconds':time.monotonic()-start}
    return ans

def main():
    p=argparse.ArgumentParser();p.add_argument('--degrees',default='2,3,4,6,8,10,12,16,20,24,32,40');a=p.parse_args()
    out=ROOT/'results';out.mkdir(exist_ok=True)
    for d in map(int,a.degrees.split(',')):
        v=analyze(d);(out/f'matrix_d{d}.json').write_text(json.dumps(v,indent=2))
        print(json.dumps({k:v[k] for k in ['d','projected_index','maximal_minor_gcd','BV_one_vector_log_height_over_d','weighted_BV_one_vector_log_height_over_d','log_quotient_covolume','weighted_log_quotient_covolume','seconds']}),flush=True)
if __name__=='__main__':main()
