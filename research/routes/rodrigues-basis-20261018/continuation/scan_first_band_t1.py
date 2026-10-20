#!/usr/bin/env python3
"""Exact first-active t=1 Rodrigues tail divisibility audit.

Parameters: even M 8..100; m 1..600; p prime T/2<p<=T,
T=4*(M/2)*m+phi(M)/2. Checks the exact integer
F_{m,p} = sum_{j=max(0,ceil((p-r)/h)-m)}^{3m}
             binom(3m,j) binom(4m+j,3m)
mod p, p². This is an arithmetic experiment, not a proof of
missing full ideal denominator inequality or exclusion of sparse sequences.
"""
import argparse, bisect, json, math, time, pathlib

def sieve(N):
    v=bytearray(b'\x01')*(N+1);v[:2]=b'\x00\x00'
    for p in range(2,math.isqrt(N)+1):
        if v[p]:v[p*p:N+1:p]=b'\x00'*(((N-p*p)//p)+1)
    return [p for p in range(2,N+1) if v[p]]

def phi(n):
    t=n;v=n;p=2
    while p*p<=t:
        if t%p==0:
            while t%p==0:t//=p
            v-=v//p
        p+=1
    if t>1:v-=v//t
    return v

def tails(m):
    a=math.comb(4*m,3*m)
    z=[a]
    for j in range(3*m):
        num=a*(3*m-j)*(4*m+j+1)
        den=(j+1)*(m+j+1)
        assert num%den==0
        a=num//den
        z.append(a)
    W=[0]*(3*m+2)
    for j in range(3*m,-1,-1):W[j]=W[j+1]+z[j]
    return W

def run(min_M=8,max_M=100,max_m=600,log_every=100):
    if not (min_M%2==0 and max_M%2==0):raise ValueError('M bounds must be even')
    mvals=list(range(min_M,max_M+1,2));p_max=2*max_M*max_m+max_M
    ps=sieve(p_max)
    rows={M:{'M':M,'cases':0,'p_divides':0,'p2_divides':0} for M in mvals}
    examples=[];p2_examples=[]
    ts=time.monotonic()
    for m in range(1,max_m+1):
        W=tails(m)
        for M in mvals:
            h=M//2;r=phi(M)//2;T=4*h*m+r
            low=bisect.bisect_right(ps,T//2)
            high=bisect.bisect_right(ps,T)
            row=rows[M]
            for p in ps[low:high]:
                if M%p==0: continue
                row['cases']+=1
                j=max(0,(p-r+h-1)//h-m)
                assert 0<=j<=3*m, (M,m,p,j)
                z=W[j];rem=z%p
                if rem==0:
                    row['p_divides']+=1
                    if len(examples)<30: examples.append({'M':M,'m':m,'p':p,'j':j,'mod_p2':z%(p*p)})
                    if z%(p*p)==0:
                        row['p2_divides']+=1
                        if len(p2_examples)<500:p2_examples.append({'M':M,'m':m,'p':p,'j':j})
        if log_every and (m%log_every==0 or m==max_m):
            cc=sum(row['cases'] for row in rows.values())
            print(f'm={m}, checked={cc}, time={round(time.monotonic()-ts,2)}s',flush=True)
    return {
      'definition':'even M in range, m=1..max_m, first-active index t=1 only, prime p strictly T/2<p<=T, gcd(p,M)=1; exact integer tail F',
      'min_M':min_M,'max_M':max_M,'max_m':max_m,
      'cases':sum(row['cases'] for row in rows.values()),
      'p_divides':sum(row['p_divides'] for row in rows.values()),
      'p2_divides':sum(row['p2_divides'] for row in rows.values()),
      'by_M':[rows[M] for M in mvals], 'first_examples':examples,'p2_examples':p2_examples,
      'elapsed_seconds':round(time.monotonic()-ts,2),
      'mathematical_status':'finite exact computation; cannot prove no infinite sparse winning subsequence'}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--min-M',type=int,default=8);parser.add_argument('--max-M',type=int,default=100)
    parser.add_argument('--max-m',type=int,default=600)
    parser.add_argument('--output',default='scan_first_band_t1_results.json');parser.add_argument('--log-every',type=int,default=100)
    a=parser.parse_args(); out=run(a.min_M,a.max_M,a.max_m,a.log_every)
    pathlib.Path(a.output).write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
    print(json.dumps({k:out[k] for k in ('cases','p_divides','p2_divides','elapsed_seconds')},ensure_ascii=False),flush=True)
