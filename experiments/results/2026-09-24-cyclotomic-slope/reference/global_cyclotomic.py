#!/usr/bin/env python3
"""Exact endpoint-constrained cyclotomic Padé research prototype.

No assertion of Milnor B or all-order Padé normality is made.
Algebraic calculations use Q[T]/Psi_N(T); all certified error bounds
use rational isolating intervals. Floating point only selects trial rows.
"""
from __future__ import annotations
import argparse, itertools, json, math, platform, time
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
from sympy.polys.polyclasses import ANP
from sympy.polys.domains import QQ
import numpy as np


def fraction(x):
    return F(int(x.numerator), int(x.denominator))


def interval_add(a,b): return (a[0]+b[0], a[1]+b[1])
def interval_mul(a,b):
    c=[x*y for x in a for y in b]
    return min(c),max(c)
def interval_abs(a): return max(abs(a[0]),abs(a[1]))

def eval_interval(a, root):
    v=(F(0),F(0))
    for c in a.to_list():
        v=interval_add(interval_mul(v,root),(fraction(c),fraction(c)))
    return v

def sqrt_lower(q: F, digits=35):
    if q<=0: raise ValueError('Positive rational required')
    s=10**digits
    return F(math.isqrt(q.numerator*s*s//q.denominator),s)

class RealCyclotomic:
    def __init__(self,N:int):
        if N<3: raise ValueError('N must be at least 3')
        self.N=N
        self.I=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
        self.r=len(self.I)
        x,T=sp.symbols('x T')
        self.phi=sp.Poly(sp.cyclotomic_poly(N,x),x)
        res=sp.resultant(self.phi.as_expr(),x*x-T*x+1,x)
        self.psi=sp.Poly(res,T).sqf_part().monic()
        assert self.psi.degree()==self.r
        self.mod=[QQ.from_sympy(c) for c in self.psi.all_coeffs()]
        self.zero=ANP([],self.mod,QQ)
        self.one=self.rational(1)
        self.T=ANP([QQ(1),QQ(0)],self.mod,QQ)
        self.u=[self.zero,self.one]
        self.v=[self.rational(2),self.T]
        for j in range(1,N):
            self.u.append(self.T*self.u[-1]-self.u[-2])
            self.v.append(self.T*self.v[-1]-self.v[-2])
        assert self.u[N]==self.zero and self.u[N-1]==-self.one
        self.roots=[]
        for (lo,hi), mult in self.psi.intervals(eps=sp.Rational(1,10**65)):
            assert mult==1
            self.roots.append((F(lo),F(hi)))
        self.roots.sort(reverse=True)
        assert len(self.roots)==self.r
        self.root=self.roots[0]  # T=2cos(2pi/N) is the largest real root.
    def rational(self,a,b=1): return ANP([QQ(a,b)],self.mod,QQ)
    def coeff(self,a,k):
        return self.zero if k<=0 else self.u[(a*k)%self.N]/self.rational(k*k)
    def serial(self,a): return [str(fraction(c)) for c in a.to_list()]
    def pmul(self,a,b):
        out=[self.zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b): out[i+j]=out[i+j]+x*y
        return out
    def ppow(self,p,k):
        out=[self.one]
        for _ in range(k): out=self.pmul(out,p)
        return out
    def conv(self,p,f,L):
        out=[self.zero]*L
        for i,pi in enumerate(p):
            if not pi: continue
            for j in range(min(L-i,len(f))): out[i+j]=out[i+j]+pi*f[j]
        return out
    def system_metadata(self):
        cols=[]
        for j in range(self.r):
            a=self.T**(j+1)
            vals=[F(0)]*(self.r-len(a.to_list()))+[fraction(c) for c in a.to_list()]
            cols.append(list(reversed(vals)))
        C=sp.Matrix([[sp.Rational(cols[j][i]) for j in range(self.r)] for i in range(self.r)])
        z=sp.symbols('z')
        det=sp.expand((sp.eye(self.r)-z*C+z*z*sp.eye(self.r)).det())
        assert sp.Poly(det,z)==sp.Poly(self.phi.as_expr().subs(self.phi.gen,z),z)
        return {'N':self.N,'r':self.r,'I_N':self.I,'Psi_N':str(self.psi.as_expr()),
                'Phi_N':str(self.phi.as_expr()),'rational_system_dimension':1+2*self.r,
                'C':[[str(x) for x in row] for row in C.tolist()],
                'det_I_minus_zC_plus_z2I_equals_Phi':True,
                'real_root_intervals':[[str(a),str(b)] for a,b in self.roots]}


def solve_exact(A,B,field):
    """Gauss-Jordan with an algebraic nonzero pivot certificate."""
    d=len(A); r=len(B[0]); w=[list(A[i])+list(B[i]) for i in range(d)]
    pivots=[]; swaps=0
    for k in range(d):
        p=next((j for j in range(k,d) if w[j][k]),None)
        if p is None: raise ArithmeticError(f'Singular auxiliary matrix at pivot {k}/{d}')
        if p!=k: w[k],w[p]=w[p],w[k]; swaps+=1
        pivot=w[k][k]; pivots.append(pivot)
        inv=field.one/pivot
        w[k]=[x*inv for x in w[k]]
        for j in range(d):
            if j==k or not w[j][k]: continue
            f=w[j][k]; w[j]=[w[j][l]-f*w[k][l] for l in range(d+r)]
    X=[row[d:] for row in w]
    for i in range(d):
        for j in range(r):
            assert sum((A[i][k]*X[k][j] for k in range(d)),field.zero)==B[i][j]
    det=field.rational((-1)**swaps)
    for p in pivots: det*=p
    assert det
    return X,det,pivots


def construct(field:RealCyclotomic,n:int,m:int):
    """Build P0=(1-z)U0 and Pa=Ba^m(qa/Ba(1)^m+(1-z)Ua).
    deg Pa <= n; order R>=M=n+r(n-2m); qa are unchanged integers.
    Returns the exact lift for each qa=e_j, provided the square system is regular.
    """
    if m<0 or n<=2*m: raise ValueError('Require m>=0 and n>2m')
    r=field.r; s=n-2*m; M=n+r*s; d=r*s; Z=field.zero
    Bs=[]; Cs=[]; fs=[]; targets=[]
    for a in field.I:
        B=[field.one,-field.v[a],field.one]
        Bm=field.ppow(B,m); Bs.append(Bm)
        f=[field.coeff(a,k) for k in range(M)]; fs.append(f)
        c=field.conv(Bm,f,M); Cs.append(c)
        c1=sum(Bm,Z); assert c1
        cumulative=Z; target=[]
        for k in range(M): cumulative+=c[k]; target.append(cumulative/c1)
        targets.append(target)
    A=[]; RHS=[]
    for k in range(n,M):
        A.append([Cs[a][k-j] if k>=j else Z for a in range(r) for j in range(s)])
        RHS.append([-targets[a][k] for a in range(r)])
    X,det,pivots=solve_exact(A,RHS,field)
    # S[a][degree][target index], where Pa=Ba^m Sa.
    S=[[[Z for _ in range(r)] for _ in range(s+1)] for a in range(r)]
    P0s=[]; Ps=[]
    for ell in range(r):
        pas=[]
        for a in range(r):
            ua=[X[a*s+j][ell] for j in range(s)]
            sa=[Z]*(s+1)
            sa[0]=(field.one/sum(Bs[a],Z)) if a==ell else Z
            for j,u in enumerate(ua): sa[j]+=u; sa[j+1]-=u
            assert sum(sa,Z)==((field.one/sum(Bs[a],Z)) if a==ell else Z)
            for j in range(s+1): S[a][j][ell]=sa[j]
            pa=field.pmul(Bs[a],sa); pas.append(pa)
            assert sum(pa,Z)==(field.one if a==ell else Z)
        # U0 cancels the first n coefficients of sum(Pa Ha)/(1-z).
        t=[Z]*M
        for a in range(r):
            c=field.conv(pas[a],fs[a],M)
            t=[x+y for x,y in zip(t,c)]
        cumulative=Z; u0=[]
        for k in range(n): cumulative+=t[k]; u0.append(-cumulative)
        p0=[Z]*(n+1)
        for j,u in enumerate(u0): p0[j]+=u; p0[j+1]-=u
        assert sum(p0,Z)==Z
        for k in range(M): assert t[k]+(p0[k] if k<=n else Z)==Z
        P0s.append(p0); Ps.append(pas)
    return {'n':n,'m':m,'s':s,'M':M,'auxiliary_size_over_real_field':d,
            'det':det,'pivots':pivots,'S':S,'P0':P0s,'P':Ps,
            'exact_endpoint_checks':True,'exact_Taylor_checks':True}


def beta_tail(k,m):
    assert k>0
    v=sum((F((-1)**j*math.comb(m,j),(k+2*j)**2) for j in range(m+1)),F(0))
    assert v>0
    return v


def coeff_intervals(field,model,root):
    r=field.r
    out=[]; weights=[]
    for a,rows in zip(field.I,model['S']):
        cosmax=max(F(0),eval_interval(field.v[a],root)[1]/2)
        # sigma permutes t_a, so |cos| may change but remains <1.
        assert cosmax<1
        invdelta=1/sqrt_lower(1-cosmax*cosmax)
        for row in rows:
            out.append([eval_interval(c,root) for c in row]); weights.append(invdelta)
    return out,weights


def bound_from_intervals(q,intervals,weights,tail):
    total=F(0)
    for row,w in zip(intervals,weights):
        lo=F(0); hi=F(0)
        for a,(x,y) in zip(q,row):
            if a>=0: lo+=a*x; hi+=a*y
            else: lo+=a*y; hi+=a*x
        total+=w*max(abs(lo),abs(hi))
    return total*tail/2


def select_rows(field,model,search_height):
    """Finite search, not an all-order lattice certificate.
    Float arithmetic orders candidates; exact rational bounds certify outputs.
    """
    r=field.r
    if search_height<1: raise ValueError('Search height must be positive')
    if (2*search_height+1)**r>200000: raise ValueError('Candidate box exceeds 200000: reduce --height or use a lattice selector')
    iv,w=coeff_intervals(field,model,field.root)
    tail=beta_tail(model['M']-model['n'],model['m'])
    arr=np.array([[float((lo+hi)/2) for lo,hi in row] for row in iv])
    wt=np.array([float(x) for x in w])
    qs=[]
    for q in itertools.product(range(-search_height,search_height+1),repeat=r):
        if not any(q): continue
        if next(x for x in q if x)!=abs(next(x for x in q if x)): continue
        if math.gcd(*q)!=1: continue
        qs.append(q)
    qa=np.asarray(qs,dtype=np.int64)
    costs=np.abs(qa@arr.T)@wt
    order=np.argsort(costs)
    chosen=[]; oldrank=0
    for idx in order:
        trial=chosen+[qs[int(idx)]]
        newrank=sp.Matrix(trial).rank()
        if newrank>oldrank:
            chosen=trial; oldrank=newrank
            if oldrank==r: break
    assert len(chosen)==r
    Q=sp.Matrix(chosen); assert Q.det()!=0
    bounds=[bound_from_intervals(q,iv,w,tail) for q in chosen]
    H=max(abs(a) for q in chosen for a in q)
    minors_big=[abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-1) for jj in itertools.combinations(range(r),r-1)]
    gamma=math.gcd(*minors_big)
    C=1 if r==2 else max(abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-2) for jj in itertools.combinations(range(r),r-2))
    epsilon=max(bounds)
    # Other real embeddings are independently evaluated, not inferred from a period Galois action.
    conjugate_bounds=[]
    for root in field.roots:
        jv,jw=coeff_intervals(field,model,root)
        conjugate_bounds.append([str(bound_from_intervals(q,jv,jw,tail)) for q in chosen])
    return {'search_height':search_height,'candidate_count':len(qs),'rows':chosen,
            'det_Q':str(Q.det()),'H':H,'bounds_rational':[str(b) for b in bounds],
            'epsilon_upper':float(epsilon),'matrix_score_upper':float(H**max(0,r-2)*epsilon),
            'matrix_score_rational':str(H**max(0,r-2)*epsilon),
            'max_r_minus_2_minor':C,'gcd_r_minus_1_minors':gamma,
            'smith_score_rational':str(C*epsilon/gamma),'smith_score_upper':float(C*epsilon/gamma),
            'tail_integral_rational':str(tail),
            'embeddingwise_bounds_rational':conjugate_bounds,
            'status':'finite certificate only; no limiting assertion'}


def denominator_ledger(field,model):
    # A raw common denominator of the actual lifting coefficients, not an invariant height.
    # Targets are integer e_j before clearing it and become D e_j after clearing.
    D=1; maxnum=1
    for polys in model['P']:
        for p in polys:
            for a in p:
                for c in a.to_list():
                    cc=fraction(c); D=math.lcm(D,cc.denominator); maxnum=max(maxnum,abs(cc.numerator))
    for p in model['P0']:
        for a in p:
            for c in a.to_list():
                cc=fraction(c); D=math.lcm(D,cc.denominator); maxnum=max(maxnum,abs(cc.numerator))
    return {'raw_common_denominator':str(D),'raw_denominator_decimal_digits':len(str(D)),
            'note':'Auxiliary denominator is recorded; raw endpoint targets remain e_j. Do not count D twice.'}


def serialize_model(field,model):
    return {'n':model['n'],'m':model['m'],'M':model['M'],
            'auxiliary_size_over_real_field':model['auxiliary_size_over_real_field'],
            'auxiliary_determinant_power_basis_descending':field.serial(model['det']),
            'nonzero_gaussian_pivots':[field.serial(p) for p in model['pivots']],
            'P0':[ [field.serial(c) for c in p] for p in model['P0']],
            'P':[[[field.serial(c) for c in p] for p in ps] for ps in model['P']],
            'exact_endpoint_checks':model['exact_endpoint_checks'],
            'exact_Taylor_checks':model['exact_Taylor_checks']}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--N',type=int,nargs='+',default=[5,8,12,15,16])
    ap.add_argument('--n',type=int,default=3)
    ap.add_argument('--m',type=int,default=1)
    ap.add_argument('--height',type=int,default=8)
    ap.add_argument('--out',type=Path,default=Path('results'))
    args=ap.parse_args(); args.out.mkdir(parents=True,exist_ok=True)
    if args.n<=2*args.m or args.m<0 or args.height<1: ap.error('Require n>2m>=0 and height>=1')
    summaries=[]
    for N in args.N:
        start=time.time(); field=RealCyclotomic(N)
        info=field.system_metadata()
        if field.r==1:
            info['status']='one-dimensional case: Lambda(pi/N)>0; no approximation required'
            (args.out/f'N{N}_trivial.json').write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf-8')
            summaries.append({k:info[k] for k in ['N','r','status']}); continue
        try:
            model=construct(field,args.n,args.m)
            info['model']=serialize_model(field,model)
            info['denominators']=denominator_ledger(field,model)
            info['certificate']=select_rows(field,model,args.height)
            info['status']='exact finite prototype completed; Milnor B not established'
        except (ArithmeticError,ValueError) as exc:
            info['status']='prototype not completed for these parameters'; info['error']=str(exc)
        info['seconds']=time.time()-start
        p=args.out/f'N{N}_n{args.n}_m{args.m}.json'
        p.write_text(json.dumps(info,ensure_ascii=False,indent=2),encoding='utf-8')
        summary={k:info[k] for k in ['N','r','rational_system_dimension','status','seconds']}
        if 'certificate' in info:
            summary.update({k:info['certificate'][k] for k in ['H','det_Q','epsilon_upper','matrix_score_upper','smith_score_upper']})
            summary['auxiliary_size']=info['model']['auxiliary_size_over_real_field']
            summary['M']=info['model']['M']
        summaries.append(summary)
        print(json.dumps(summary,ensure_ascii=False),flush=True)
    (args.out/f'summary_n{args.n}_m{args.m}.json').write_text(json.dumps(summaries,ensure_ascii=False,indent=2),encoding='utf-8')

if __name__=='__main__': main()
