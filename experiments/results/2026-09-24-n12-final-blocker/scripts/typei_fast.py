#!/usr/bin/env python3
"""Finite arithmetic-aware type-I lattice search. No asymptotic claim.
Exact integer kernel candidates, exact algebraic target projection, analytic bounds.
"""
from pathlib import Path
from fractions import Fraction as F
import subprocess, math, json, time, argparse
import mpmath as mp
from direct_type_i import matrix,reconstruct,analytic_bounds
from attack_a import constants
ROOT=Path(__file__).resolve().parent.parent

def reduce_rows(rows,weights,penalty):
    m=len(rows);N=len(rows[0]);L=[]
    for j in range(N):
        L.append([weights[j] if i==j else 0 for i in range(N)]+[penalty*rows[k][j] for k in range(m)])
    inp=f'{N} {N+m}\n'+'\n'.join(' '.join(map(str,r)) for r in L)+'\n'
    p=subprocess.run([str(ROOT/'scripts/lll_gmp')],input=inp,text=True,capture_output=True,timeout=180)
    if p.returncode:raise RuntimeError(p.stderr)
    out=p.stdout.split();nr,nc=map(int,out[:2]);ints=list(map(int,out[2:]));ret=[]
    for i in range(nr):
        row=ints[i*nc:(i+1)*nc]
        if any(row[N:]):continue
        assert all(row[j]%weights[j]==0 for j in range(N))
        v=[row[j]//weights[j] for j in range(N)]
        assert all(sum(a*b for a,b in zip(r,v))==0 for r in rows)
        ret.append(v)
    return ret,p.stderr.strip()

def solve(d,m,Rweight=0.9):
    st=time.monotonic();rows=matrix(d,m);N=len(rows[0]);ell=d-1
    with mp.workdps(80):
        R=mp.mpf(str(Rweight));Hs=analytic_bounds(R);mu=1+4*R+R*R
        wei=[]
        for H in [1,*Hs]:wei += [max(1,int(mp.ceil(10**10*mu*H*R**j))) for j in range(ell)]
        wei += [max(1,int(mp.ceil(10**10*H))) for H in Hs]
    ker,diag=reduce_rows(rows,wei,10**max(30,3*d))
    cand=[]
    with mp.workdps(max(150,10*d)):
        S=constants(mp.mp.dps);tau=2-mp.sqrt(3)
        for v in ker:
            a,b=v[-2:];g=math.gcd(a,b)
            if not g:continue
            Ps=reconstruct(d,v);best=mp.inf;bestR=None
            for Ri in range(50,111):
                R=mp.mpf(Ri)/100;Hs=analytic_bounds(R)
                if Hs is None:continue
                norms=[sum(abs(c)*R**j for j,c in enumerate(p)) for p in Ps]
                bound=(norms[0]+Hs[0]*norms[1]+Hs[1]*norms[2])*(tau/R)**m/g
                if bound<best:best=bound;bestR=R
            form=(a//g)*S[0]+(b//g)*S[1]
            cand.append({'a':str(a//g),'b':str(b//g),'divisor':str(g),'vector':list(map(str,v)),
                'bound_log':float(mp.log(best)),'form_log':float(mp.log(abs(form))),
                'radius':str(bestR),'bound':mp.nstr(best,25),'form':mp.nstr(form,25)})
    cand.sort(key=lambda c:c['bound_log']);sel=[]
    for c in cand:
        if not sel or int(c['a'])*int(sel[0]['b'])-int(c['b'])*int(sel[0]['a']):sel.append(c)
        if len(sel)==2:break
    result={'d':d,'m':m,'weight_R':Rweight,'kernel_rows_found':len(ker),'selected':sel,'seconds':round(time.monotonic()-st,3),'lll':diag}
    path=ROOT/'results'/f'typei_d{d}_m{m}_r{str(Rweight).replace(".","p")}.json';path.write_text(json.dumps(result,indent=2))
    print(json.dumps({k:v for k,v in result.items() if k!='selected'}),[(x['bound_log'],x['form_log']) for x in sel],flush=True)
    return result
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--cases',default='8:10,12:16,16:20,20:24,24:28');ap.add_argument('--weight',type=float,default=.9);a=ap.parse_args()
    for ds,ms in [x.split(':') for x in a.cases.split(',')]:solve(int(ds),int(ms),a.weight)
