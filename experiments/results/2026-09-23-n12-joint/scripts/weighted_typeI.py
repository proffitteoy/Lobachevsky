#!/usr/bin/env python3
"""Arithmetic-aware Type-I search for the N=12 Lobachevsky problem.

The lattice constraints and all target coefficients are exact integers.  Exact
GMP-rational LLL is used only to find finite candidates; no asymptotic theorem
is inferred from LLL output.
"""
from pathlib import Path
import sys,time,math,json,argparse,subprocess
import sympy as sp
from sympy import ZZ
import mpmath as mp
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE))
from direct_type_i import matrix,reconstruct,analytic_bounds
from attack_a import constants

def gmp_lll(rows,numerator=3,denominator=4):
    exe=Path(__file__).with_name('exact_lll')
    text=f'{len(rows)} {len(rows[0])} {numerator} {denominator}\n'+'\n'.join(' '.join(map(str,r)) for r in rows)+'\n'
    p=subprocess.run([str(exe)],input=text,text=True,capture_output=True,check=True)
    return [list(map(int,line.split())) for line in p.stdout.splitlines()]

def kernel_incremental(rows):
    N=len(rows[0]); B=sp.eye(N)
    for ir,r in enumerate(rows):
        z=[sum(r[i]*int(B[k,i]) for i in range(N)) for k in range(B.rows)]
        if not any(z):
            continue
        p=next(i for i,z0 in enumerate(z) if z0)
        if p:
            B.row_swap(0,p); z[0],z[p]=z[p],z[0]
        for j in range(1,len(z)):
            if not z[j]: continue
            a,b=z[0],z[j];u,v,g=map(int,ZZ.gcdex(a,b))
            if b%a==0: u,v,g=(1 if a>0 else -1),0,abs(a)
            rr,ss=B[0,:],B[j,:]
            B[0,:]=u*rr+v*ss; B[j,:]=(-b//g)*rr+(a//g)*ss
            z[0]=g; z[j]=0
        B=B[1:,:]
        if B.rows>1:
            B=sp.Matrix(gmp_lll(B.tolist(),51,100))
        assert sp.Matrix(rows[:ir+1])*B.T==sp.zeros(ir+1,B.rows)
    return B

def test(d,m,Rs):
    start=time.monotonic(); rows=matrix(d,m); K=kernel_incremental(rows)
    assert sp.Matrix(rows)*K.T==sp.zeros(len(rows),K.rows)
    with mp.workdps(max(160,12*d)):
        S=constants(mp.mp.dps); tau=2-mp.sqrt(3); candidates=[]; ell=d-1
        for frac in Rs:
            R=mp.mpf(frac); Ms=analytic_bounds(R)
            if Ms is None: continue
            # Search weight: common scalar is irrelevant to the exact kernel;
            # this normalization keeps magnitudes manageable while emphasizing
            # actual Cauchy contributions of the auxiliary coefficients.
            scale=mp.mpf(10)**6 * R**(-d)
            mu=1+4*R+R**2
            weights=[max(1,int(mp.ceil(scale*M*mu*R**j))) for M in [1,*Ms] for j in range(ell)]
            weights += [max(1,int(mp.ceil(scale*Ms[j]))) for j in range(2)]
            KW=[]
            for row in K.tolist(): KW.append([int(row[i])*weights[i] for i in range(len(weights))])
            L=gmp_lll(KW)
            for ww in L:
                assert all(int(ww[i])%weights[i]==0 for i in range(len(weights)))
                v=[int(ww[i])//weights[i] for i in range(len(weights))]
                assert all(sum(rj*vj for rj,vj in zip(rr,v))==0 for rr in rows)
                a,b=v[-2:]; g=math.gcd(a,b)
                if not g: continue
                Ps=reconstruct(d,v)
                norms=[sum(abs(c)*R**j for j,c in enumerate(p)) for p in Ps]
                MW=norms[0]+Ms[0]*norms[1]+Ms[1]*norms[2]
                bound=MW*(tau/R)**m/g
                form=(a//g)*S[0]+(b//g)*S[1]
                candidates.append(dict(a=str(a//g),b=str(b//g),g=str(g),R=str(frac),
                    log_bound=str(mp.log(bound)),bound=str(bound),
                    log_form=str(mp.log(abs(form))),form=str(form),vector=list(map(str,v))))
        candidates.sort(key=lambda c:float(c['log_bound']))
        sel=[]
        for c in candidates:
            if not sel or int(c['a'])*int(sel[0]['b'])!=int(c['b'])*int(sel[0]['a']): sel.append(c)
            if len(sel)==2: break
    row=dict(d=d,m=m,rank=K.rows,projected_rank=len(sel),
        bounds=[float(c['log_bound'])/d for c in sel],
        forms=[float(c['log_form'])/d for c in sel],seconds=time.monotonic()-start)
    return row,dict(d=d,m=m,selected=sel)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--d',type=int,required=True);ap.add_argument('--m',type=int,required=True)
    ap.add_argument('--radii',default='.75,.85,.95,1.00');ap.add_argument('--output',required=True);a=ap.parse_args()
    row,ex=test(a.d,a.m,a.radii.split(','));p=Path(a.output);p.mkdir(parents=True,exist_ok=True)
    (p/f'd{a.d}_m{a.m}.json').write_text(json.dumps(dict(summary=row,exact=ex),indent=2))
    print(json.dumps(row),flush=True)
if __name__=='__main__':main()
