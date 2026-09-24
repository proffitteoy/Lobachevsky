#!/usr/bin/env python3
"""Combine the cyclotomic remainder before taking absolute values.
Exact ANP polynomial identity + positive Bernstein/moment bound.
All reported limits remain unproved. mpmath is used only in a separate verifier.
"""
from pathlib import Path
from fractions import Fraction as F
import sys, json, math, itertools, time
import sympy as sp
BASE=Path(__file__).resolve().parent/'reference'
sys.path.insert(0,str(BASE))
from global_cyclotomic import RealCyclotomic, eval_interval, fraction, sqrt_lower, bound_from_intervals
from sympy.polys.polyclasses import ANP
from sympy.polys.domains import QQ
OUT=Path(__file__).resolve().parent

def anp(field,co):return ANP([QQ(F(x).numerator,F(x).denominator) for x in co],field.mod,QQ)
def trim(p):
    while len(p)>1 and not p[-1]:p.pop()
    return p

def pdiv(p,q,f):
    p=list(p); trim(p); z=f.zero
    if len(p)<len(q):return [z],p
    out=[z]*(len(p)-len(q)+1)
    while len(p)>=len(q) and any(p):
        k=len(p)-len(q);c=p[-1]/q[-1];out[k]+=c
        for i,v in enumerate(q):p[k+i]-=c*v
        trim(p)
    return trim(out),p

def bernstein_coeffs(p,degree=None):
    d=len(p)-1 if degree is None else degree
    z=p[0]*0
    return [sum((p[i]*F(math.comb(j,i),math.comb(d,i)) for i in range(min(j,len(p)-1)+1)),z) for j in range(d+1)]

def affine_poly(p,left,right):
    out=[F(0)]*len(p); h=right-left
    for i,c in enumerate(p):
        for j in range(i+1):out[j]+=c*math.comb(i,j)*left**(i-j)*h**j
    return out

def phi_lower(field):
    p=[F(c) for c in reversed(field.phi.all_coeffs())]
    for level in range(0,13):
        K=2**level
        lower=min(min(bernstein_coeffs(affine_poly(p,F(i,K),F(i+1,K)))) for i in range(K))
        if lower>0:return lower,level
    raise ArithmeticError('Cannot certify positive Phi on the interval')

def beta_log(a,b):
    return F(math.factorial(a-1)*math.factorial(b),math.factorial(a+b))*sum((F(1,i) for i in range(a,a+b+1)),F(0))

def combine(field,data):
    r=field.r;n=data['model']['n'];m=data['model']['m'];M=data['model']['M'];z=field.zero
    phi=[field.rational(int(c)) for c in reversed(field.phi.all_coeffs())]
    quot=[]
    for a in field.I:
        q,rem=pdiv(phi,[field.one,-field.v[a],field.one],field)
        assert not any(rem);quot.append(q)
    columns=[]
    for ell in range(r):
        P=[[anp(field,c) for c in p] for p in data['model']['P'][ell]]
        J=[z]*(n+2*r)
        for a,pa,Q in zip(field.I,P,quot):
            R=[z]*(n+2)
            for j,p in enumerate(pa):
                R[n-j]+=p*field.u[(a*(M-j))%field.N]
                R[n-j+1]-=p*field.u[(a*(M-j-1))%field.N]
            T=field.pmul(Q,R)
            for j,v in enumerate(T):J[j]+=v
        J=trim(J)
        fac=field.ppow([field.one,-field.one],m)
        W,rem=pdiv(J,fac,field);assert not any(rem)
        assert field.pmul(W,fac)==J
        columns.append(W)
    deg=max(len(p) for p in columns)-1
    # Bernstein conversion is exact in the number field.
    Bcols=[]
    for p in columns:
        pp=p+[z]*(deg+1-len(p));bb=[]
        for j in range(deg+1):
            bb.append(sum((pp[i]*field.rational(math.comb(j,i),math.comb(deg,i)) for i in range(j+1)),z))
        Bcols.append(bb)
    B=[[Bcols[j][i] for j in range(r)] for i in range(deg+1)]
    lower,level=phi_lower(field)
    t0,t1=field.root
    # T is positive for these five regression cases.
    assert t0>0
    upper_sin2=1-t0*t0/4
    sin_upper=sqrt_lower(upper_sin2,45)+F(1,10**45)
    k=M-n
    weights=[sin_upper/(2*lower)*math.comb(deg,j)*beta_log(k+j,m+deg-j) for j in range(deg+1)]
    iv=[[eval_interval(x,field.root) for x in row] for row in B]
    return {'B':B,'iv':iv,'weights':weights,'phi_lower':lower,'phi_level':level,'sin_upper':sin_upper,'W':columns,'degree':deg,'k':k}

def score(rows,model):
    Q=sp.Matrix(rows);r=Q.rows
    if not Q.det():raise ValueError('Singular target matrix')
    bounds=[bound_from_intervals(q,model['iv'],model['weights'],F(2)) for q in rows]
    C=1 if r==2 else max(abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-2) for jj in itertools.combinations(range(r),r-2))
    delta=math.gcd(*(abs(int(Q.extract(ii,jj).det())) for ii in itertools.combinations(range(r),r-1) for jj in itertools.combinations(range(r),r-1)))
    return {'rows':[[int(x) for x in row] for row in rows], 'det_Q':str(Q.det()),'height':max(abs(int(x)) for x in Q),
       'C_r_minus_2':C,'Delta_r_minus_1':delta,'row_bounds':[str(x) for x in bounds],
       'epsilon_upper':str(max(bounds)), 'score':str(C*max(bounds)/delta), 'score_diagnostic':float(C*max(bounds)/delta)}

def choose_lattice(model, seed):
    r=len(seed); Q=sp.Matrix(seed); best=score(seed,model);trials=[]
    mids=[[(lo+hi)/2*w for lo,hi in row] for row,w in zip(model['iv'],model['weights'])]
    scale=10**35
    right=sp.Matrix([[round(scale*sum(mids[k][j]*int(Q[i,j]) for j in range(r))) for k in range(len(mids))] for i in range(r)])
    for e in [-16,-12,-8,-4,0,4,8]:
        penalty=10**(35+e)
        B=(penalty*Q).row_join(right)
        try:
            R,U=B.lll_transform(delta=sp.Rational(3,4));assert R==U*B and abs(U.det())==1
        except Exception as exc:
            trials.append({'exponent':e,'error':str(exc)});continue
        cert=score((U*Q).tolist(),model);trials.append({'exponent':e,'score':cert['score']})
        if F(cert['score'])<F(best['score']):best=cert
    return best,trials

def main():
    old={(x['N'],x['n'],x['m']):x for x in json.loads((BASE/'LLL_CERTIFICATES.json').read_text())}
    arithmetic={(x['N'],x['n'],x['m']):x for x in json.loads((OUT/'ARITHMETIC_AUDIT.json').read_text())}
    records=[];cache={}
    for path in sorted((BASE/'results').glob('N*_n*_m*.json')):
        data=json.loads(path.read_text());N=data['N'];n=data['model']['n'];m=data['model']['m'];key=N,n,m
        field=cache.setdefault(N,RealCyclotomic(N));r=field.r;new=combine(field,data)
        base=old[key]['certificate'];fixed=score(base['rows'],new)
        unimod,ut=choose_lattice(new,sp.eye(r).tolist())
        a=arithmetic[key];content=int(a['integral_lift_target_invariant_factors'][0])
        primitive=[[int(x)//content for x in row] for row in a['integral_lift_target_basis_Q']]
        lift,lt=choose_lattice(new,primitive)
        best=min([fixed,unimod,lift],key=lambda x:F(x['score']))
        item={'N':N,'n':n,'m':m,'r':r,'phi_lower':str(new['phi_lower']),'phi_subdivision_level':new['phi_level'],
        'sin_upper':str(new['sin_upper']),'combined_polynomial_degree_after_dividing_1_minus_t_m':new['degree'],
        'combined_W_power_basis':[[field.serial(x) for x in col] for col in new['W']],
        'original_score':base['score_rational'],'same_rows_combined_bound':fixed,
        'best_unimodular':unimod,'unimodular_trials':ut,'best_primitive_integral_lift_lattice':lift,
        'integral_lift_trials':lt,'best_combined':best,'identity_factorization_verified':True,
        'status':'finite exact algebra and rational upper bound; LLL search heuristic'}
        records.append(item);(OUT/'CANCELLATION_CERTIFICATES.json').write_text(json.dumps(records,indent=2),encoding='utf-8')
        print(N,n,m,'old',float(F(base['score_rational'])),'same',fixed['score_diagnostic'],'unimod',unimod['score_diagnostic'],'lift',lift['score_diagnostic'],flush=True)
if __name__=='__main__':main()
