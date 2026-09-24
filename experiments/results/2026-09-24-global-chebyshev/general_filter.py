#!/usr/bin/env python3
"""Exact positive polynomial filters for cyclotomic Lobachevsky values.

Produces finite, rationally certified bounds only.  It does not claim
Milnor B, asymptotic integer frames, or an irrationality proof.
The target coordinates are all multiplied by ONE common nonzero scalar.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import argparse, itertools, json, math, sys, time
import sympy as sp
sys.set_int_max_str_digits(0)
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'reference'))
from global_cyclotomic import RealCyclotomic, solve_exact


def signed_representative(x:int,N:int,I:list[int]):
    x %= N
    if x in I: return I.index(x),1
    if N-x in I: return I.index(N-x),-1
    raise ValueError((x,N,I))


def odd_descent(N:int):
    """theta_N = T theta_M, M=N (even) or 2N (odd), over Q."""
    if N < 3: raise ValueError('N >= 3 required')
    I=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
    r=len(I)
    if N%2==0: return N,sp.eye(r),{'even_input':True}
    M=2*N; IM=[b for b in range(1,N) if math.gcd(b,M)==1]
    assert len(IM)==r
    P=sp.zeros(r); J=sp.zeros(r)
    inv2=pow(2,-1,N)
    for i,a in enumerate(I):
        j,sgn=signed_representative(a*inv2,N,I);P[i,j]=sgn
        b=a if a%2 else a+N
        j,sgn=signed_representative(b,M,IM);J[i,j]=sgn
    T=2*(sp.eye(r)-2*P).inv()*J
    assert T.det()!=0 and (sp.eye(r)-2*P)*T==2*J
    assert max(sum(abs(x) for x in row) for row in T.tolist())<=2
    assert max(sum(abs(x) for x in row) for row in T.inv().tolist())<=sp.Rational(3,2)
    return M,T,{'even_input':False,'P':[[str(x) for x in z] for z in P.tolist()],
                'J':[[str(x) for x in z] for z in J.tolist()],
                'T':[[str(x) for x in z] for z in T.tolist()],
                'det_T':str(T.det()),'identity_verified':True}


def trim(a):
    while len(a)>1 and not a[-1]:a.pop()
    return a


def chebyshev_filter(d:int):
    """R_d(u)=(1+(-1)^d T_d(2u-1))/2 in Z[u], 0<=R_d<=1."""
    if d<0:raise ValueError('nonnegative degree required')
    prev=[1];cur=[1,-2]
    if d==0:C=prev
    elif d==1:C=cur
    else:
        for j in range(1,d):
            nxt=[0]*(len(cur)+1)
            for k,x in enumerate(cur):nxt[k]+=2*x;nxt[k+1]-=4*x
            for k,x in enumerate(prev):nxt[k]-=x
            prev,cur=cur,trim(nxt)
        C=cur
    C=list(C);C[0]+=1
    assert all(x%2==0 for x in C)
    R=[x//2 for x in C]
    D=sum((-1)**k*x for k,x in enumerate(R))
    t0,t1=1,3
    for _ in range(d):t0,t1=t1,6*t1-t0
    assert D==(1+t0)//2 and D>0
    A=[(-1)**(d-j)*R[d-j] for j in range(d+1)]
    assert all(x>=0 for x in A) and sum(A)==D
    if d%2:assert sum(R)==0
    return R,A,D


def binomial_filter(d):
    R=[(-1)**k*math.comb(d,k) for k in range(d+1)]
    A=[math.comb(d,k) for k in range(d+1)]
    return R,A,2**d


def coeff_asc(a,r):
    q=[F(int(x.numerator),int(x.denominator)) for x in reversed(a.to_list())]
    return q+[F(0)]*(r-len(q))


def interval_eval_asc(c,root):
    lo=hi=F(0)
    for x in reversed(c):
        v=[lo*root[0],lo*root[1],hi*root[0],hi*root[1]]
        lo=min(v)+x;hi=max(v)+x
    return lo,hi


def field_with_precision(M,digits):
    f=RealCyclotomic(M)
    iv=f.psi.intervals(eps=sp.Rational(1,10**digits))
    f.root=max((F(a),F(b)) for (a,b),mu in iv)
    assert all(mu==1 for pair,mu in iv)
    return f


def make_model(N:int,d:int,kernel='chebyshev',digits=None):
    M,T,descent=odd_descent(N);h=M//2
    f=field_with_precision(M,digits or int(1.2*d)+120);r=f.r
    if r<2:raise ValueError('r=1 is an elementary nonzero case, not a matrix test')
    R,A,D=(chebyshev_filter if kernel=='chebyshev' else binomial_filter)(d)
    L=h*d+r
    moments=[sum((F(c,(h*k+v)**2) for k,c in enumerate(R)),F(0)) for v in range(1,r+2)]
    assert all(0<x<=F(1,v*v) for v,x in enumerate(moments,1))
    cum=[];acc=0
    for a in A:acc+=a;cum.append(acc)
    residues=[F(0)]*M
    for k in range(1,L+1):
        w=cum[min(d,(L-k)//h)]
        residues[k%M]+=F(w,D*k*k)
    ucoeff=[coeff_asc(a,r) for a in f.u[:M]]
    assert all(c.denominator==1 for row in ucoeff for c in row)
    B=[]
    for a in f.I:
        B.append([sum((residues[k]*ucoeff[(a*k)%M][i] for k in range(M)),F(0)) for i in range(r)])
    Btarget=[[sum((F(T[i,j])*B[j][k] for j in range(r)),F(0)) for k in range(r)] for i in range(r)]
    root=f.root
    sin2_lower=1-max(root[0]**2,root[1]**2)/4
    assert sin2_lower>0
    delta_even=moments[-1]/(D*sin2_lower)
    deltas=[delta_even*sum((abs(F(T[i,j])) for j in range(r)),F(0)) for i in range(r)]
    intervals=[interval_eval_asc(c,root) for c in Btarget]
    denominator=math.lcm(*(c.denominator for row in Btarget for c in row))
    return {'N':N,'M':M,'h':h,'r':r,'d':d,'kernel':kernel,
            'target_convention':'xi_N = 2*theta_N/sin(2*pi/M); a common scalar for all coordinates',
            'I_N':[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1],
            'I_M':f.I,'Psi_M':str(f.psi.as_expr()),
            'root_interval':[str(x) for x in root],
            'R_ascending':R,'A_in_z_to_h_ascending':A,'A_at_1':D,
            'degree_common_factor':h*d,'degree_P_a_upper':h*d+1,'Taylor_cutoff_L':L,
            'positive_moments_v_1_to_r_plus_1':[str(x) for x in moments],
            'sin2_rational_lower':str(sin2_lower),'odd_descent':descent,
            'beta_power_basis_ascending':[[str(c) for c in row] for row in Btarget],
            'beta_intervals':[[str(x) for x in iv] for iv in intervals],
            'deltas':[str(x) for x in deltas],
            'raw_common_denominator':str(denominator),
            'raw_denominator_digits':len(str(denominator)),
            'status':'exact finite algebraic approximation; no asymptotic integer-frame conclusion'}


def score(rows,model):
    Q=sp.Matrix(rows);r=model['r'];det=int(Q.det())
    if det==0:raise ArithmeticError('singular candidate')
    iv=[tuple(map(F,x)) for x in model['beta_intervals']]
    ds=list(map(F,model['deltas']))
    bounds=[]
    for q in rows:
        lo=hi=F(0)
        for x,(a,b) in zip(q,iv):
            lo+=min(int(x)*a,int(x)*b);hi+=max(int(x)*a,int(x)*b)
        bounds.append(max(abs(lo),abs(hi))+sum((abs(int(x))*e for x,e in zip(q,ds)),F(0)))
    if r==2:C=1
    else:
        combos=list(itertools.combinations(range(r),r-2))
        C=max(abs(int(Q.extract(i,j).det())) for i in combos for j in combos)
    combos=list(itertools.combinations(range(r),r-1))
    Delta=math.gcd(*(abs(int(Q.extract(i,j).det())) for i in combos for j in combos))
    Xi=F(C,Delta)*max(bounds)
    target_lower=max(a-e for (a,b),e in zip(iv,ds))
    H_excluded=0
    if target_lower>0:
        quotient=target_lower/((r-1)**2*Xi)
        H_excluded=max(0,(quotient.numerator-1)//quotient.denominator)
        assert (r-1)**2*H_excluded*Xi<target_lower
    return {'Q':[[int(x) for x in row] for row in rows],'det_Q':det,
            'height':max(abs(int(x)) for x in Q),'C_r_minus_2':str(C),
            'Delta_r_minus_1':str(Delta),'row_error_bounds':[str(x) for x in bounds],
            'Xi_upper':str(Xi),'Xi_display':float(Xi),
            'target_coordinate_lower_bound':str(target_lower),
            'excluded_relation_height':str(H_excluded),
            'exclusion_statement':'No nonzero integer b with infinity norm <= this bound satisfies b*theta_N=0.'}


def exact_lll_transform(B, lovasz=F(3,4), max_iterations=100000):
    """Small-rank exact fallback: no floating point in the reduction."""
    rows=[[int(x) for x in row] for row in B.tolist()]
    r=len(rows); n=len(rows[0]); U=[[int(i==j) for j in range(r)] for i in range(r)]
    def gso():
        stars=[]; norms=[]; mu=[[F(0)]*r for _ in range(r)]
        for i in range(r):
            v=list(map(F,rows[i]))
            for j in range(i):
                mu[i][j]=sum((F(rows[i][k])*stars[j][k] for k in range(n)),F(0))/norms[j]
                v=[x-mu[i][j]*y for x,y in zip(v,stars[j])]
            norm=sum((x*x for x in v),F(0))
            if not norm:raise ArithmeticError('dependent LLL rows')
            stars.append(v);norms.append(norm)
        return mu,norms
    k=1;iterations=0
    while k<r:
        iterations+=1
        if iterations>max_iterations:raise RuntimeError('exact LLL iteration cap')
        mu,norms=gso()
        for j in range(k-1,-1,-1):
            z=round(mu[k][j])
            if z:
                rows[k]=[x-z*y for x,y in zip(rows[k],rows[j])]
                U[k]=[x-z*y for x,y in zip(U[k],U[j])]
                mu,norms=gso()
        if norms[k]>=(lovasz-mu[k][k-1]**2)*norms[k-1]:k+=1
        else:
            rows[k],rows[k-1]=rows[k-1],rows[k]
            U[k],U[k-1]=U[k-1],U[k]
            k=max(1,k-1)
    mu,norms=gso()
    assert all(abs(mu[i][j])<=F(1,2) for i in range(r) for j in range(i))
    assert all(norms[i]>=(lovasz-mu[i][i-1]**2)*norms[i-1] for i in range(1,r))
    return sp.Matrix(rows),sp.Matrix(U)


def choose_frame(model):
    r=model['r'];best=score(sp.eye(r).tolist(),model);trials=[]
    delta=max(map(F,model['deltas']))
    logdel=(math.log(delta.numerator)-math.log(delta.denominator))/math.log(10)
    prec=max(90,int(-logdel)+90);scale=10**prec
    iv=[tuple(map(F,x)) for x in model['beta_intervals']]
    beta=[(a+b)/2 for a,b in iv]
    for e in [-4,-2,0,2,4]:
        f=F(10**e) if e>=0 else F(1,10**(-e))
        penalty=max(1,round(scale*delta*f))
        B=(penalty*sp.eye(r)).row_join(sp.Matrix([round(scale*x) for x in beta]))
        try:
            try:
                R,U=B.lll_transform(delta=sp.Rational(3,4))
            except AssertionError:
                R,U=exact_lll_transform(B)
            assert U*B==R and abs(U.det())==1
            rec=score(U.tolist(),model)
            trials.append({'e':e,'Xi_upper':rec['Xi_upper'],'height':str(rec['height'])})
            if F(rec['Xi_upper'])<F(best['Xi_upper']):best=rec
        except Exception as exc:
            trials.append({'e':e,'error':repr(exc)})
    return best,trials


def main():
    p=argparse.ArgumentParser();p.add_argument('--N',type=int,nargs='+',default=[5,7,8,9,12,15,16,20,24,30]);p.add_argument('--d',type=int,nargs='+',default=[1,3,7,15,31]);p.add_argument('--kernel',default='chebyshev',choices=['chebyshev','binomial']);p.add_argument('--no-lll',action='store_true');a=p.parse_args()
    out=HERE/'models';out.mkdir(exist_ok=True)
    for N in a.N:
        for d in a.d:
            t=time.time();model=make_model(N,d,a.kernel)
            if not a.no_lll:
                best,trials=choose_frame(model);model['certificate']=best;model['LLL_trials']=trials
            path=out/f'N{N}_d{d}_{a.kernel}.json';path.write_text(json.dumps(model,indent=2),encoding='utf-8')
            cert=model.get('certificate',{})
            print(N,d,'delta',float(max(map(F,model['deltas']))),'Xi',cert.get('Xi_display'),'den_digits',model['raw_denominator_digits'],'sec',round(time.time()-t,2),flush=True)
if __name__=='__main__':main()
