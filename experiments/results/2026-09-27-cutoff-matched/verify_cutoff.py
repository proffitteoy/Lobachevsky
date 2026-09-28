"""Exact cutoff-matched cancellation experiment; Python 3.10+.
No unknown periods are used to construct weights. Euler enclosures use only
Fraction arithmetic. Floating-point logarithms are used only to display rates.
"""
from __future__ import annotations
from fractions import Fraction as F
from math import comb, gcd, lcm, log
from functools import reduce
import json
import time
from pathlib import Path

def primes_up_to(n: int) -> list[int]:
    if n < 2: return []
    a = bytearray(b'\x01')*(n+1); a[0:2]=b'\x00\x00'
    for p in range(2,int(n**0.5)+1):
        if a[p]: a[p*p:n+1:p]=b'\x00'*(((n-p*p)//p)+1)
    return [p for p in range(2,n+1) if a[p]]

def phi(n:int) -> int:
    return sum(gcd(n,k)==1 for k in range(1,n+1))

def matched(M:int,m:int):
    if M<4 or M%2 or m<1: raise ValueError('even M >= 4, m >= 1 required')
    h=M//2;r=phi(M)//2;B=h*m+r;T=2*h*m+r
    raw=[comb(m,j)*comb(B+h*j,h*j)**2 for j in range(m+1)]
    A=sum(raw); ps=[p for p in primes_up_to(T) if p>B]
    P=1
    for p in ps:P*=p
    d=(1-A)%P
    out=raw.copy();out[0]+=d
    return {'M':M,'m':m,'h':h,'r':r,'B':B,'T':T,'weights':out,'A_raw':A,'A':A+d,'delta':d,'P':P,'primes':ps}

def rational_residue_coeffs(z:dict) -> list[F]:
    """Coefficient of U(v), v mod M, in the entire finite approximation."""
    h=z['h'];r=z['r'];m=z['m']; a=z['weights']; A=z['A'];T=z['T'];M=z['M']
    W=[0]*(m+2)
    for j in range(m,-1,-1):W[j]=W[j+1]+a[j]
    out=[F(0) for _ in range(M)]
    for k in range(1,T+1):
        J=max(0,(k-r+h-1)//h-m)
        out[k%M]+=F(W[J],A*k*k)
    return out

def euler_interval(a:int,b:int,K:int) -> tuple[F,F]:
    """Enclose sum_{j>=0} (-1)^j/(a*j+b)^2.
    Difference d_k = k!*a^k/prod(b+a*j) * sum 1/(b+a*j), 0<d_k<=1/b^2.
    Remaining Euler-transform series is between 0 and 1/(b^2*2^K).
    """
    B=F(1,b);H=F(1,b);S=F(0);den2=2
    for k in range(K):
        if k:
            B*=F(a*k,b+a*k);H+=F(1,b+a*k)
        S+=B*H/den2;den2*=2
    return S,S+F(1,b*b*2**K)

def logfrac(x:F)->float:
    if x<=0:raise ValueError('positive Fraction required')
    return log(x.numerator)-log(x.denominator)

def calc_m8(a:list[int],L:int,n:int,intervals:dict,q:tuple[int,int]=(1,-2)):
    A=sum(a);T=4*(L+n)+2
    W=[0]*(n+2)
    for j in range(n,-1,-1):W[j]=W[j+1]+a[j]
    x=F(0);y=F(0)
    for k in range(1,T+1):
        J=max(0,(k-2+3)//4-L);c=F(W[J],A*k*k)
        if k%8 in (1,3):x+=c
        elif k%8 in (5,7):x-=c
        elif k%8==2:y+=c
        elif k%8==6:y-=c
    s=q[0]+q[1];e=q[0]-q[1]
    xb=s*x;yb=e*y
    D=lcm(xb.denominator,yb.denominator)
    X=xb.numerator*(D//xb.denominator);Y=yb.numerator*(D//yb.denominator)
    assert gcd(gcd(X,Y),D)==1
    Nd=D*D//gcd(D,X*X-2*Y*Y)
    ex=max(abs(x-intervals['L8'][0]),abs(x-intervals['L8'][1]))
    ey=max(abs(y-intervals['G'][0]/4),abs(y-intervals['G'][1]/4))
    # 99/70 > sqrt(2); common upper bound for both real embeddings.
    Q=abs(q[0])+abs(q[1]); eps=(abs(s)*ex+F(99,70)*abs(e)*ey)/Q
    Ncrit=Nd*Q**2*eps*(4+eps)
    return {'T':T,'logA':log(A),'log_denominator_norm':log(Nd),
            'log_error_certificate':logfrac(eps),'log_criterion':logfrac(Ncrit),
            'criterion_gt_one':Ncrit>1,'denominator':D,'Nd':Nd}

def main():
    start=time.time(); base=Path(__file__).resolve().parent
    for a,b in ((2,1),(4,1),(4,3)):
        B=F(1,b);H=F(1,b)
        for k in range(13):
            if k:B*=F(a*k,b+a*k);H+=F(1,b+a*k)
            direct=sum(((-1)**j)*comb(k,j)*F(1,(a*j+b)**2) for j in range(k+1))
            assert direct==B*H and 0<direct<=F(1,b*b)
    counts={'parameter_cases':0,'prime_cases':0,'tail_square_assertions':0,
            'full_residue_cases':0,'full_residue_denominator_checks':0}
    for M in (4,6,8,10,12,16,18,20,24,30):
        for m in range(1,65):
            z=matched(M,m);counts['parameter_cases']+=1
            W=[0]*(m+2)
            for j in range(m,-1,-1):W[j]=W[j+1]+z['weights'][j]
            assert z['A']%z['P']==1%z['P']
            for p in z['primes']:
                J=max(0,(p-z['r']+z['h']-1)//z['h']-m)
                assert W[J]%(p*p)==0
                counts['tail_square_assertions']+=1
                assert z['A']%p==1
                counts['prime_cases']+=1
            if m<=16:
                coeff=rational_residue_coeffs(z);counts['full_residue_cases']+=1
                for c in coeff:
                    assert gcd(c.denominator,z['P'])==1
                    counts['full_residue_denominator_checks']+=1
    orders=[4,8,16,32,64]
    K=32*max(orders)+128
    print('local tests',counts,flush=True)
    u=euler_interval(4,1,K);v=euler_interval(4,3,K);G=euler_interval(2,1,K)
    intervals={'L8':(u[0]+v[0],u[1]+v[1]),'G':G}
    rows=[]
    for m in orders:
        old=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
        zo=calc_m8(old,m,3*m,intervals)
        new=matched(8,2*m)
        zn=calc_m8(new['weights'],2*m,2*m,intervals)
        assert zo['T']==zn['T']==16*m+2
        assert gcd(zn['denominator'],new['P'])==1
        for name,z in [('Rodrigues_3m_m',zo),('cutoff_matched_corrected',zn)]:
            row={k:v for k,v in z.items() if k not in ('denominator','Nd')}
            row.update({'family':name,'comparison_m':m,'q':[1,-2],
                        'logA_per_m':z['logA']/m,
                        'height_per_m':z['log_denominator_norm']/m,
                        'error_decay_per_m':-z['log_error_certificate']/m,
                        'log_criterion_per_m':z['log_criterion']/m})
            if name=='cutoff_matched_corrected':
                row.update({'removed_interval_lower':new['B'],'removed_interval_upper':new['T'],
                            'removed_prime_count':len(new['primes']),
                            'all_interval_primes_absent_from_denominator':True,
                            'log_delta_over_A':None if not new['delta'] else log(new['delta'])-log(new['A_raw'])})
            rows.append(row)
            print(name,m,{k:round(row[k],6) for k in ('height_per_m','error_decay_per_m','log_criterion_per_m')},flush=True)
    result={'baseline_commit':'8f9f8b8845f56a56a9a90637a4733d02c60d0490',
            'counts':counts,'euler_terms':K,'rows':rows,'elapsed_seconds':time.time()-start,
            'test_direction_note':'q=(1,-2) is a fixed mixed-sign diagnostic, not an asserted relation.',
            'scope':'Local cancellation proved in accompanying note; finite tests do not establish conjecture or infinite-order net decay.'}
    (base/'recomputed_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
    print('finished seconds',result['elapsed_seconds'],flush=True)
if __name__=='__main__':main()
