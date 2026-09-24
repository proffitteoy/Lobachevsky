#!/usr/bin/env python3
"""Exact common-cyclotomic-factor Padé models; no claim of Milnor B.
Bounds, when requested, are rational certificates. LLL only selects candidates.
"""
from __future__ import annotations
import argparse, json, math, sys
from fractions import Fraction
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'reference'))
from global_cyclotomic import RealCyclotomic,solve_exact

def construct_shared(f:RealCyclotomic,m:int,s:int=1):
    if m<0 or s<1: raise ValueError('m >= 0 and s >= 1 required')
    r=f.r; h=2*r; n=h*m+s; M=n+r*s; Z=f.zero
    phi=[f.rational(int(c)) for c in reversed(f.phi.all_coeffs())]
    C=f.ppow(phi,m); endpoint=sum(C,Z)
    assert endpoint==f.rational(int(f.phi.eval(1))**m)
    hs=[[f.coeff(a,k) for k in range(M)] for a in f.I]
    cs=[f.conv(C,hh,M) for hh in hs]
    cumul=[]
    for ca in cs:
        v=Z;out=[]
        for x in ca:v+=x;out.append(v/endpoint)
        cumul.append(out)
    A=[[cs[a][n+l-j] for a in range(r) for j in range(s)] for l in range(r*s)]
    RHS=[[-cumul[a][n+l] for a in range(r)] for l in range(r*s)]
    U,det,pivots=solve_exact(A,RHS,f)
    Ps=[];P0s=[]
    for ell in range(r):
        PP=[];Rdiv=[Z]*M
        for a in range(r):
            coeff=[Z]*(s+1); coeff[0]=f.one/endpoint if a==ell else Z
            for j in range(s):coeff[j]+=U[a*s+j][ell];coeff[j+1]-=U[a*s+j][ell]
            pa=f.pmul(C,coeff);PP.append(pa)
            assert sum(pa,Z)==(f.one if a==ell else Z)
            for k in range(M):
                Rdiv[k]+= (cumul[a][k] if a==ell else Z)
                for j in range(s):
                    if k>=j:Rdiv[k]+=U[a*s+j][ell]*cs[a][k-j]
        assert all(not x for x in Rdiv[n:])
        U0=[-x for x in Rdiv[:n]];p0=f.pmul([f.one,-f.one],U0)
        assert sum(p0,Z)==Z
        total=p0+[Z]*(M-len(p0))
        for pa,hh in zip(PP,hs):
            for k,x in enumerate(f.conv(pa,hh,M)):total[k]+=x
        assert all(not x for x in total)
        Ps.append([[f.serial(x) for x in pa] for pa in PP]);P0s.append([f.serial(x) for x in p0])
    W=f.one
    for a in f.I:W*=f.u[a]
    for ai in range(r):
        for bi in range(ai+1,r):W*=f.v[f.I[bi]]-f.v[f.I[ai]]
    descended=det/(W**s);assert len(descended.to_list())<=1
    power2=bool(f.N & (f.N-1)==0);identity=False
    if power2 and s==1:
        Js=[]
        for v in range(1,r+1):
            jj=sum((Fraction((-1)**j*math.comb(m,j),(h*j+v)**2) for j in range(m+1)),Fraction(0))
            assert jj>0;Js.append(jj)
            for aind,a in enumerate(f.I):
                assert A[v-1][aind]==f.rational(jj.numerator,jj.denominator)*f.u[(a*v)%f.N]
        expected=W
        for j in Js:expected*=f.rational(j.numerator,j.denominator)
        assert det==expected;identity=True
    return {'N':f.N,'r':r,'family':'common Phi_N(z)^m, endpoints fixed in Z',
       'model':{'n':n,'m':m,'s':s,'M':M,'A':[[f.serial(x) for x in row] for row in A],
        'determinant':f.serial(det),'determinant_divided_by_W_power':f.serial(descended),
        'U':[[f.serial(x) for x in row] for row in U],'P':Ps,'P0':P0s},
       'checks':{'exact_auxiliary_solve':True,'integer_endpoints':True,'Taylor_order':M,
        'determinant_descent':True,'power_of_two_exact_moment_factorization':identity},
       'endpoint_normalization':str(int(f.phi.eval(1))**m)}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--bounds',action='store_true');ap.add_argument('--max-m',type=int,default=8);ap.add_argument('--N',type=int,nargs='+',default=[5,8,12,15,16]);args=ap.parse_args()
    folder=HERE/'shared_models';folder.mkdir(exist_ok=True)
    out=HERE/'SHARED_FACTOR_RESULTS.json'; summary=json.loads(out.read_text()) if out.exists() else []
    if args.bounds:
        import cancellation_refinement as cr
        from subdivision_bound import subdivided
    for N in args.N:
        f=RealCyclotomic(N)
        for m in (1,2,4,8):
            if m>args.max_m:continue
            data=construct_shared(f,m)
            path=folder/f'N{N}_m{m}_s1.json';path.write_text(json.dumps(data,indent=2),encoding='utf-8')
            rec={'N':N,'m':m,'s':1,'n':data['model']['n'],'r':f.r,'file':path.name,'checks':data['checks']}
            if args.bounds:
                bm=subdivided(f,data,3);best,trials=cr.choose_lattice(bm,sp.eye(f.r).tolist())
                rec['best_certificate']=best;rec['selection_trials']=trials
                print(N,m,'n',rec['n'],'bound',best['score_diagnostic'],flush=True)
            else:print(N,m,'exact all PASS',flush=True)
            summary=[x for x in summary if (x['N'],x['m'],x['s'])!=(N,m,1)]+[rec]
            out.write_text(json.dumps(summary,indent=2),encoding='utf-8')
if __name__=='__main__':main()
