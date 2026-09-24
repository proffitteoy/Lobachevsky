#!/usr/bin/env python3
"""Direct integral-coefficient type-I attempt at tau=2-sqrt(3).
A saturated Z-kernel is computed by tracked unimodular column reduction. Short vectors are
finite candidates, not an irrationality proof or a claim of optimal height.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import math,time,json,csv,argparse
import sympy as sp
from sympy import ZZ
from sympy.matrices.normalforms import hermite_normal_form
import sympy.polys.matrices.lll as lll_backend
# Exact floor avoids float overflow in this installed SymPy LLL backend.
lll_backend.mfloor = lambda x: int(x.numerator // x.denominator)
import mpmath as mp
from shared_parameter import series,conv
from attack_a import constants
MU=[1,-4,1]

def matrix(d,m):
    ss=series(m-1);ell=d-1;N=3*ell+2;rows=[]
    mus=[conv(MU,s,m-1) for s in [[1],*ss]]
    for k in range(m):
        vals=[]
        for h in mus:
            vals += [h[k-j] if k>=j else 0 for j in range(ell)]
        vals += [ss[0][k],ss[1][k]]
        den=math.lcm(*(F(v).denominator for v in vals));ints=[int(F(v)*den) for v in vals];g=math.gcd(*ints)
        rows.append([v//g for v in ints])
    return rows

def reconstruct(d,v):
    ell=d-1;U=[v[j*ell:(j+1)*ell] for j in range(3)]
    P=[conv(MU,u,d) for u in U]
    P[1][0]+=v[-2];P[2][0]+=v[-1]
    return P

def analytic_bounds(R):
    X1=12*R*(1+R*R)
    c=max(mp.mpf(-1),min(mp.mpf(1),(R*R-1)/(2*R)))
    qnorm=mp.sqrt(R**4+6*R**2+1+4*R*(R*R-1)*c-4*R**2*c*c)
    X2=27*R**3*qnorm
    if max(X1,X2)>=108:return None
    vals=[]
    for x,a,b in [(X1,7+mp.mpf(3)/2*(R+1/R),2+mp.mpf(1)/2*(R+1/R)),(X2,81+mp.mpf(51)/2*(R+1/R),27+8*(R+1/R))]:
        vals.append(a*x/(12*(1-x/108)**2)+b*x/(12*(1-x/108)))
    return vals

def saturated_kernel(rows):
    """Column Hermite reduction, tracking unimodular operations exactly."""
    A=[r[:] for r in rows];m=len(A);N=len(A[0]);V=[[int(i==j) for j in range(N)] for i in range(N)]
    def cols(B,i,j,a,b,c,d):
        for row in B:
            x,y=row[i],row[j];row[i]=a*x+b*y;row[j]=c*x+d*y
    def op(i,j,a,b,c,d):
        assert a*d-b*c in (-1,1)
        cols(A,i,j,a,b,c,d);cols(V,i,j,a,b,c,d)
    k=N
    for i in range(m-1,-1,-1):
        if k==0:break
        k-=1
        for j in range(k-1,-1,-1):
            if A[i][j]:
                aa,bb=A[i][k],A[i][j]
                u,v,g=map(int,ZZ.gcdex(aa,bb))
                if aa and bb%aa==0:u,v=(-1 if aa<0 else 1),0
                r,ss=aa//g,bb//g
                op(k,j,u,v,-ss,r)
        p=A[i][k]
        if p<0:
            for B in (A,V):
                for row in B:row[k]=-row[k]
            p=-p
        if p==0:k+=1
        else:
            for j in range(k+1,N):
                q=A[i][j]//p
                if q:op(j,k,1,-q,0,1)
    assert sp.Matrix(rows)*sp.Matrix(V)==sp.Matrix(A)
    assert all(row[j]==0 for row in A for j in range(k))
    return sp.Matrix(V)[:,:k].T

def test(d,m):
    start=time.monotonic();rows=matrix(d,m);ker=saturated_kernel(rows)
    assert sp.Matrix(rows)*ker.T==sp.zeros(m,ker.rows)
    ker=hermite_normal_form(ker.T).T
    rawbasis=ker.lll(delta=sp.Rational(3,4))
    assert sp.Matrix(rows)*rawbasis.T==sp.zeros(m,rawbasis.rows)
    candidates=[]
    with mp.workdps(max(200,30*d)):
        S=constants(mp.mp.dps);tau=2-mp.sqrt(3)
        for v0 in rawbasis.tolist():
            v=list(map(int,v0));a,b=v[-2:];g=math.gcd(a,b)
            if not g:continue
            Ps=reconstruct(d,v)
            best=mp.inf;bestR=None
            for Ri in range(45,108):
                R=mp.mpf(Ri)/100;Hs=analytic_bounds(R)
                if Hs is None:continue
                norms=[sum(abs(c)*R**j for j,c in enumerate(p)) for p in Ps]
                MW=norms[0]+Hs[0]*norms[1]+Hs[1]*norms[2]
                bound=MW*(tau/R)**m/(1-tau/R)/g
                if bound<best:best=bound;bestR=R
            form=(a//g)*S[0]+(b//g)*S[1]
            candidates.append({'a':str(a//g),'b':str(b//g),'aux_divisor':str(g),'auxiliary_vector':[str(x) for x in v],
                               'log_abs_form':float(mp.log(abs(form))),
                               'log_Cauchy_bound':float(mp.log(best)),'radius':float(bestR)})
        candidates.sort(key=lambda c:c['log_Cauchy_bound'])
        selected=[]
        for c in candidates:
            if not selected or int(c['a'])*int(selected[0]['b'])-int(c['b'])*int(selected[0]['a']):
                selected.append(c)
            if len(selected)==2:break
    row={'d':d,'m':m,'integer_kernel_rank':rawbasis.rows,'projection_rank_found':len(selected),
         'best_log_bound_over_d':selected[0]['log_Cauchy_bound']/d if selected else None,
         'second_log_bound_over_d':selected[1]['log_Cauchy_bound']/d if len(selected)>1 else None,
         'best_log_abs_form_over_d':selected[0]['log_abs_form']/d if selected else None,
         'seconds':round(time.monotonic()-start,3)}
    return row,{'d':d,'m':m,'selected':selected}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--cases',default='4:6,4:8');ap.add_argument('--output',default='results');args=ap.parse_args()
    out=Path(args.output);out.mkdir(parents=True,exist_ok=True);rs=[];ex=[]
    for case in args.cases.split(','):
        d,m=map(int,case.split(':'));r,e=test(d,m);rs.append(r);ex.append(e);print(json.dumps(r),flush=True)
        with (out/'direct_type_i.csv').open('w',newline='') as f:
            w=csv.DictWriter(f,fieldnames=list(r));w.writeheader();w.writerows(rs)
        (out/'direct_type_i_exact.json').write_text(json.dumps(ex,indent=2))
if __name__=='__main__':main()
