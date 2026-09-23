"""Certified finite checks; floating-point budgets are labelled separately.

S_i - R_i,n is enclosed using exact alternating-series endpoints and an
integer-square-root enclosure of sqrt(3). No irrationality is claimed.
"""
from hypergeom_hp import *
from math import isqrt
mp.mp.dps=1600

def build_raw_sums(M):
    ans=[]
    for xx,A,BB in CASES:
        pw=(1,0);s=(Q(0),Q(0));ss=[s];terms=[(Q(0),Q(0))]
        for k in range(1,M+1):
            pw=mul(pw,xx);tt=scale(mul(add(scale(A,k),scale(BB,-1)),pw),Q(1,bden(k)))
            s=add(s,tt);ss.append(s);terms.append(tt)
        ans.append((ss,terms))
    return ans

def interval_pair(pair,L,U):
    a,b=pair
    return (a+b*L,a+b*U) if b>=0 else (a+b*U,a+b*L)

def floorlog10_fraction(x):
    x=abs(x);assert x
    a,b=x.numerator,x.denominator
    # bit-length gives a cheap estimate, followed by exact integer comparisons.
    m=int((a.bit_length()-b.bit_length())*.3010299956639812)
    def cmp(q):return a>=b*10**q if q>=0 else a*10**(-q)>=b
    while not cmp(m):m-=1
    while cmp(m+1):m+=1
    return m

def final_hp(nmax=50):
    K=(mp.polygamma(1,mp.mpf(1)/3)-mp.polygamma(1,mp.mpf(2)/3))/9
    Ss=[mp.mpf(5)/6*(9*mp.sqrt(3)*K-16*mp.catalan),135*(mp.catalan-mp.mpf(11)/16*mp.sqrt(3)*K)]
    # Exact sqrt(3) enclosure. Every endpoint test below uses rational arithmetic.
    ten=10**4096;root=isqrt(3*ten*ten);lo=Q(root,ten);hi=Q(root+1,ten)
    assert lo*lo<3<hi*hi
    raws=build_raw_sums(12*nmax+42)
    rows=[];certs=[];coeff=[]
    for n in range(1,nmax+1):
        pp,qq=hp(n);qv=[peval(qq,c[0]) for c in CASES]
        rv=[hp_evalS(pp,qq,i) for i in [1,2]]
        es=[abs(Ss[i]-mreal(rv[i])) for i in [0,1]]
        DP=lcm(*[a.denominator for v in pp[:2] for a in v]);H=lcm(*range(1,3*n+1))
        # Finite check only; no universal claim about this sharper denominator.
        divisibility=(H**3)%DP==0
        Dcross=lcm(*[denom(mul(add(mul(CASES[i][1],peval(pp[1],CASES[i][0])),scale(mul(CASES[i][2],peval(pp[0],CASES[i][0])),-1)),qv[1-i])) for i in [0,1]])
        nq=[abs(v[0]*v[0]-3*v[1]*v[1]) for v in qv]
        cg=sum(abs(mreal(v,-1)) for v in rv)
        total=2*mp.log(Dcross)+sum(mp.log(v) for v in nq)+mp.log(sum(es))+mp.log(cg)
        R=mp.mpf(100);lambda_n=mp.mpf((3*n)**3)/(6*(8*n-1)*(12*n-2)*(12*n-1))
        row=dict(n=n,degree=3*n,log_DP_over_n=log(DP)/n,log_Dcross_over_n=log(Dcross)/n,log_NQ1_over_n=float(mp.log(nq[0])/n),log_NQ2_over_n=float(mp.log(nq[1])/n),log_error1_over_n=float(mp.log(es[0])/n),log_error2_over_n=float(mp.log(es[1])/n),log_conjugate_approx_sum_over_n=float(mp.log(cg)/n),log_cross_norm_budget_over_n=float(total/n),lcm_cubed_divisibility_checked=divisibility)
        rows.append(row)
        L=12*n+40
        for i in [0,1]:
            ss,terms=raws[i]
            el=interval_pair(add(ss[L],scale(rv[i],-1)),lo,hi)
            eu=interval_pair(add(ss[L+1],scale(rv[i],-1)),lo,hi)
            lower=min(el[0],eu[0]);upper=max(el[1],eu[1])
            assert lower>0 or upper<0,(n,i,'error sign not certified')
            al,au=(lower,upper) if lower>0 else(-upper,-lower)
            certs.append(dict(n=n,case=i+1,truncation=L,sqrt_decimal_digits=4096,sign=1 if lower>0 else -1,error_abs_lower_power10=floorlog10_fraction(al),error_abs_upper_power10=floorlog10_fraction(au)+1))
            assert floorlog10_fraction(al)<=mp.log10(es[i])<=floorlog10_fraction(au)+1
        if n<=5:coeff.append(dict(n=n,q=[str(c) for c in qq],p=[[str(c) for c in v] for v in pp]))
        if n in [1,2,5,10,20,30,40,50]:print(row,flush=True)
    with (O/f'hp_verified_1_to_{nmax}.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys());w.writeheader();w.writerows(rows)
    (O/'hp_interval_certificates.json').write_text(json.dumps(certs,indent=2))
    (O/'hp_exact_small.json').write_text(json.dumps(coeff,indent=2))
    (O/'verification_summary.json').write_text(json.dumps(dict(hp_n_range=[1,nmax],vanishing_degrees='3n+1 through 4n, for ell=0,1,2',exact_nonzero_error_certificates=len(certs),denominator_divisibility_all_finite_cases=all(r['lcm_cubed_divisibility_checked'] for r in rows),arithmetic_type='Python arbitrary-precision integer/Fraction',numerical_decimal_precision=mp.mp.dps,ratio_irrationality_proved=False),indent=2))
    return rows

if __name__=='__main__':final_hp()
