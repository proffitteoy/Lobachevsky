#!/usr/bin/env python3
"""Exact arithmetic audit for Rodrigues first-active-band tail sums.

Scans EVEN M, integers 1 <= m <= max_m and candidate t between 1 and r=phi(M)/2.
The first-active t of an actual q is only among 1..r and must be independently verified.
Prime candidate p satisfies T/(t+1)<p<=T/t and gcd(p,M)=1.
For each p, F_{m,p}=sum_{j>=max(0,ceil((tp-r)/h)-m)}^{3m}
 binom(3m,j)binom(4m+j,3m) exactly; test p | F and p^2 | F.
This experiment is *not* a proof that no infinite sparse subseries exists.
"""
import argparse, bisect, json, math, time
from pathlib import Path

def sieve(n):
    flag = bytearray(b'\x01') * (n+1)
    flag[:2]=b'\x00\x00'
    for p in range(2,math.isqrt(n)+1):
        if flag[p]:
            flag[p*p:n+1:p]=b'\x00'*((n-p*p)//p+1)
    return [i for i in range(2,n+1) if flag[i]]

def phi(m):
    ans=m; n=m; p=2
    while p*p<=n:
        if n%p==0:
            while n%p==0:n//=p
            ans-=ans//p
        p+=1
    if n>1:ans-=ans//n
    return ans

def tails(m):
    # recurrence for a_{j,m} exactly, O(m) big integer operations
    a=math.comb(4*m,3*m)
    coeff=[a]
    for j in range(3*m):
        a = a * (3*m-j) * (4*m+j+1) // ((j+1)*(m+j+1))
        coeff.append(a)
    W=[0]*(3*m+2)
    for j in range(3*m,-1,-1):W[j]=W[j+1]+coeff[j]
    return W

def run(max_M,max_m,min_M=8,verbose=False):
    evenMs=range(min_M+(min_M%2),max_M+1,2)
    primes=sieve(2*max_M*max_m+max_M)
    total=divisible1=divisible2=0
    examples=[]
    byM=[]
    for M in evenMs:
        h=M//2; r=phi(M)//2
        ct=c1=c2=0
        for m in range(1,max_m+1):
            W=tails(m)
            T=4*h*m+r
            for t in range(1,r+1):
                # T/(t+1)<p<=T/t, exact integer math
                lo=bisect.bisect_right(primes,T//(t+1))
                hi=bisect.bisect_right(primes,T//t)
                for p in primes[lo:hi]:
                    if M%p==0:continue
                    assert p>4*m, (M,m,t,p)
                    j=max(0,(t*p-r+h-1)//h-m)
                    assert 0<=j<=3*m
                    v=W[j]
                    ct+=1
                    if v%p==0:
                        c1+=1
                        if len(examples)<20:examples.append({'M':M,'m':m,'t':t,'p':p,'j':j,'res_mod_p2':v%(p*p)})
                        if v%(p*p)==0:c2+=1
        byM.append({'M':M,'count':ct,'p_divides':c1,'p2_divides':c2})
        total+=ct;divisible1+=c1;divisible2+=c2
        if verbose:print(f'M={M}: {ct} cases, p|F {c1}, p^2|F {c2}',flush=True)
    return {'definition':'even M in [min_M,max_M], 1<=m<=max_m, all 1<=t<=phi(M)/2, p prime, T/(t+1)<p<=T/t, p coprime to M; F exact integer tail','min_M':min_M,'max_M':max_M,'max_m':max_m,'cases':total,'p_divides':divisible1,'p2_divides':divisible2,'by_M':byM,'examples':examples}

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--max-M',type=int,default=20);ap.add_argument('--min-M',type=int,default=8);ap.add_argument('--max-m',type=int,default=20);ap.add_argument('--output',default='first_band_scan.json');ap.add_argument('--verbose',action='store_true')
    args=ap.parse_args()
    t=time.monotonic();out=run(args.max_M,args.max_m,args.min_M,args.verbose);out['elapsed_seconds']=round(time.monotonic()-t,4)
    Path(args.output).write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps({k:out[k] for k in ('cases','p_divides','p2_divides','elapsed_seconds')},ensure_ascii=False))
