#!/usr/bin/env python3
"""Re-read and independently check stored finite algebra and certificates.
Exact checks are separate from mpmath diagnostics. Not a proof of Milnor B.
"""
from __future__ import annotations
from pathlib import Path
from fractions import Fraction as F
import json,sys,math,itertools,time,platform
import sympy as sp
import mpmath as mp
import general_filter as gf
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent


def direct_beta_check(model,f):
    """Different accumulation order: prefix Taylor sums, then filter weights."""
    M=model['M'];N=model['N'];r=model['r'];h=model['h'];d=model['d'];L=model['Taylor_cutoff_L']
    A=model['A_in_z_to_h_ascending'];D=model['A_at_1']
    u=[gf.coeff_asc(x,r) for x in f.u[:M]]
    B=[]
    for a in f.I:
        part=[F(0)]*r;out=[F(0)]*r
        for k in range(1,L+1):
            cc=u[(a*k)%M]
            for i in range(r):part[i]+=cc[i]/(k*k)
            if k>=r and (k-r)%h==0:
                j=d-(k-r)//h
                for i in range(r):out[i]+=A[j]*part[i]/D
        B.append(out)
    _,T,_=gf.odd_descent(N)
    transformed=[[sum((F(T[i,j])*B[j][k] for j in range(r)),F(0)) for k in range(r)] for i in range(r)]
    assert transformed==[list(map(F,row)) for row in model['beta_power_basis_ascending']]


def normality_check(model,f):
    """Check the auxiliary coefficient matrix against the diagonal factorization."""
    h=model['h'];d=model['d'];r=model['r'];M=model['M'];A=model['A_in_z_to_h_ascending']
    moments=list(map(F,model['positive_moments_v_1_to_r_plus_1']))
    S=[[f.u[(a*v)%M] for a in f.I] for v in range(1,r+1)]
    for v in range(1,r+1):
        for a,s in zip(f.I,S[v-1]):
            lhs=sum((f.rational(c)*f.coeff(a,h*(d-j)+v) for j,c in enumerate(A)),f.zero)
            val=moments[v-1]
            assert lhs==f.rational(val.numerator,val.denominator)*s
    _,det,_=gf.solve_exact(S,[[f.one if i==j else f.zero for j in range(r)] for i in range(r)],f)
    assert det


def certify(model,f):
    root=tuple(map(F,model['root_interval']))
    lo,hi=map(sp.Rational,root)
    assert f.psi.count_roots(lo,hi)==1 and f.psi.count_roots(hi,sp.oo)==0
    assert hi-lo<=sp.Rational(1,10**(int(1.2*model['d'])+119))
    expected=1-max(root[0]**2,root[1]**2)/4
    assert expected==F(model['sin2_rational_lower']) and expected>0
    R=model['R_ascending'];d=model['d'];h=model['h'];r=model['r'];D=model['A_at_1']
    assert model['degree_common_factor']==h*d
    assert model['degree_P_a_upper']==h*d+1
    x=sp.Symbol('x')
    if model['kernel']=='chebyshev':
        sym=sp.Poly((1+(-1)**d*sp.chebyshevt(d,2*x-1))/2,x)
        assert [int(sym.nth(k)) for k in range(d+1)]==R
    else:assert R==[(-1)**k*math.comb(d,k) for k in range(d+1)]
    assert D==sum((-1)**k*c for k,c in enumerate(R))
    assert model['A_in_z_to_h_ascending']==[(-1)**(d-j)*R[d-j] for j in range(d+1)]
    moments=[sum((F(c,(v+h*k)**2) for k,c in enumerate(R)),F(0)) for v in range(1,r+2)]
    assert all(x>0 for x in moments)
    assert moments==list(map(F,model['positive_moments_v_1_to_r_plus_1']))
    M,T,_=gf.odd_descent(model['N']);assert M==model['M']
    delta= moments[-1]/(D*expected)
    ds=[delta*sum(abs(F(T[i,j])) for j in range(r)) for i in range(r)]
    assert ds==list(map(F,model['deltas']))
    iv=[gf.interval_eval_asc(list(map(F,c)),root) for c in model['beta_power_basis_ascending']]
    assert iv==[tuple(map(F,c)) for c in model['beta_intervals']]
    c=model['certificate'];Q=sp.Matrix(c['Q']);assert Q.det()==c['det_Q'] and Q.det()!=0
    bounds=[]
    for q in Q.tolist():
        left=right=F(0)
        for qi,(a,b) in zip(q,iv):
            qi=int(qi);left+=min(qi*a,qi*b);right+=max(qi*a,qi*b)
        bounds.append(max(abs(left),abs(right))+sum(abs(int(qi))*e for qi,e in zip(q,ds)))
    assert bounds==list(map(F,c['row_error_bounds']))
    combinations=lambda k:list(itertools.combinations(range(r),k))
    cm=1 if r==2 else max(abs(int(Q.extract(i,j).det())) for i in combinations(r-2) for j in combinations(r-2))
    dv=math.gcd(*(abs(int(Q.extract(i,j).det())) for i in combinations(r-1) for j in combinations(r-1)))
    xi=F(cm,dv)*max(bounds)
    assert str(cm)==c['C_r_minus_2'] and str(dv)==c['Delta_r_minus_1'] and xi==F(c['Xi_upper'])
    lower=max(a-e for (a,b),e in zip(iv,ds));H=int(c['excluded_relation_height'])
    assert lower==F(c['target_coordinate_lower_bound'])
    if H:assert (r-1)**2*H*xi<lower
    return xi,H


def diagnostics(model):
    d=model['d'];mp.mp.dps=int(d*.8)+90
    N=model['N'];M=model['M'];root=2*mp.cos(2*mp.pi/M)
    beta=[]
    for row in model['beta_power_basis_ascending']:
        val=mp.mpf(0)
        for q in reversed(row):
            f=F(q);val=val*root+mp.mpf(f.numerator)/f.denominator
        beta.append(val)
    actual=[mp.im(mp.polylog(2,mp.e**(2j*mp.pi*a/N)))/mp.sin(2*mp.pi/M) for a in model['I_N']]
    ds=[mp.mpf(F(s).numerator)/F(s).denominator for s in model['deltas']]
    ratio=max(abs(x-y)/eps for x,y,eps in zip(beta,actual,ds))
    assert ratio<mp.mpf('1.000001')
    cert=model['certificate'];Q=cert['Q']
    vals=[abs(sum(mp.mpf(q)*x for q,x in zip(row,actual))) for row in Q]
    bounds=[mp.mpf(F(s).numerator)/F(s).denominator for s in cert['row_error_bounds']]
    assert all(x<=y*(1+mp.mpf('1e-30')) for x,y in zip(vals,bounds))
    return {'precision_decimal_digits':mp.mp.dps,'max_actual_error_over_certified_delta':mp.nstr(ratio,12),
            'max_actual_row_form':mp.nstr(max(vals),12),'role':'diagnostic only; not used to build bounds or decide zero'}


def counterexample_checks():
    cases=[]
    for m in [1,2,4,8,16,32,64,128]:
        k=math.isqrt(1<<(2*m-1))
        assert k*k<=(1<<(2*m-1))<(k+1)**2
        coeff=sp.Matrix([[sp.Rational(3,2),-sp.Rational(k,2**(m+1))],
                         [sp.Rational(3,2),sp.Rational(k,2**(m+1))]])
        assert coeff.det()==sp.Rational(3*k,2**(m+1)) and coeff.det()!=0
        cases.append({'m':m,'k':str(k),'basis_coefficient_det':str(coeff.det()),
                      'fixed_relation_in_limit':[2,-1],
                      'limit_vector':[1,2],'finite_basis_nonzero':True})
    return cases


def main():
    files=sorted((HERE/'models').glob('*.json'))
    cache={};records=[]
    for path in files:
        t=time.time();m=json.loads(path.read_text());M=m['M']
        if M not in cache:cache[M]=gf.RealCyclotomic(M)
        f=cache[M]
        xi,H=certify(m,f)
        direct_beta_check(m,f)
        # Factorization has an all-degree proof; verify full coefficient matrices at bounded degrees.
        normality=False
        if m['d']<=31:normality_check(m,f);normality=True
        diag=diagnostics(m)
        records.append({'file':path.name,'N':m['N'],'d':m['d'],'r':m['r'],
                        'exact_filter_checked':True,'beta_independent_prefix_reconstruction':True,
                        'root_and_interval_checked':True,'exact_integer_frame_bound_checked':True,
                        'auxiliary_coefficient_matrix_checked':normality,
                        'Xi_display':float(xi),'excluded_relation_height':str(H),
                        'diagnostics':diag})
        print(path.name,'OK',round(time.time()-t,2),flush=True)
        (HERE/'VERIFICATION.json').write_text(json.dumps({'status':'finite checks, not Milnor B',
                     'python':sys.version,'sympy':sp.__version__,'records':records},indent=2))
    out={'status':'all stored finite cases verified; no asymptotic integer-frame theorem',
         'python':sys.version,'sympy':sp.__version__,'total_models':len(records),
         'matrix_factorization_checks':sum(x['auxiliary_coefficient_matrix_checked'] for x in records),
         'records':records,'rational_limit_counterexamples':counterexample_checks()}
    (HERE/'VERIFICATION.json').write_text(json.dumps(out,indent=2),encoding='utf-8')
    print('ALL',len(records),'PASS',flush=True)
if __name__=='__main__':main()
