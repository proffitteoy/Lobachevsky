#!/usr/bin/env python3
"""Diagnostics for the no-go proof's local bases; not proof by numerics.
Also verifies the column-minor lemma on deterministic exact integer examples.
"""
from pathlib import Path
import json,math,itertools,random
import mpmath as mp
import sympy as sp
HERE=Path(__file__).resolve().parent

def bases(N,s,m=None):
    I=[a for a in range(1,(N+1)//2) if math.gcd(a,N)==1]
    r=len(I);d=r*s;v=(r+1)*s;paired=N%4==0
    reps=[a for a in I if 4*a<N] if paired else I
    fs=[]
    for a in reps:
        al=mp.exp(2j*mp.pi*a/N);lam=1+al*al
        for p in range(d,v+(2 if paired else 1)):
            def f(y,al=al,lam=lam,p=p):
                w=mp.exp(-lam*y) if m is None else ((1-y/m)*(1-al*al*y/m))**m
                den=1 if m is None or not paired or p<v else 1-al*al*y*y/(m*m)
                if not paired and m is not None and p==v:den=1-al*y/m
                return mp.im(al**p*y**(p-1)*w/den)
            fs.append(f)
    return fs

def main():
    mp.mp.dps=100;out=[]
    for N in [5,7,8,12,15,16]:
        for s in [1,2]:
            fs=bases(N,s);K=len(fs);ys=[mp.mpf(1)+mp.mpf(j)/(K-1) for j in range(K)]
            A=mp.matrix([[f(y) for f in fs] for y in ys]);det=mp.det(A)
            assert det != 0
            errs=[]
            for m in [32,128,512]:
                fms=bases(N,s,m)
                err=max(abs(fm(y)-f(y)) for f,fm in zip(fs,fms) for y in ys)
                errs.append({'m':m,'max_absolute_basis_error':str(err)})
            rec={'N':N,'s':s,'dimension':K,'sample_determinant_diagnostic':str(det),
                 'basis_convergence_diagnostics':errs,
                 'growth_exponent_minus_log_B1_at_one':str(-mp.log(4*mp.sin(mp.pi/N)**2)),
                 'no_go_polynomial_loss':(sum(math.gcd(a,N)==1 for a in range(1,(N+1)//2))+1)*s+int(N%4==0)}
            out.append(rec)
    rng=random.Random(20260924);exact=[]
    for r in [2,3,4]:
        count=0
        while count<25:
            Q=sp.Matrix([[rng.randrange(-7,8) for _ in range(r)] for _ in range(r)])
            if not Q.det():continue
            C=1 if r==2 else max(abs(Q.extract(ii,jj).det()) for ii in itertools.combinations(range(r),r-2) for jj in itertools.combinations(range(r),r-2))
            de=math.gcd(*(abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-1) for jj in itertools.combinations(range(r),r-1)))
            for a in range(r):assert de <= (r-1)*C*max(abs(Q[i,a]) for i in range(r))
            count+=1
        exact.append({'r':r,'full_rank_matrices_checked':count,'all_columns_checked':True})
    report={'precision_digits':100,'basis_diagnostics':out,'exact_column_minor_tests':exact,
            'status':'Theorems are proved in the report. Finite tests do not establish asymptotic nonvanishing.'}
    (HERE/'SLOPE_DIAGNOSTICS.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    print('12 basis diagnostics; 75 exact full-rank matrix tests passed.')
if __name__=='__main__':main()
