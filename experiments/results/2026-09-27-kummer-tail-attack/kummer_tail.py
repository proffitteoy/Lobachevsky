"""Exact local valuation audit of the fixed n=3m, L=m Rodrigues sum.

No input or output path points to the user's note vault.
The range checks are finite evidence, not a growth theorem.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction as F
from functools import reduce
from math import comb, gcd, lcm, log
from pathlib import Path
import json
import platform
import sys
import time

import sympy as sp

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'source'))
from whole_sum import RealCyclotomic, rational_error_certificate

COUNTS = Counter()


def check(ok, label):
    if not ok:
        raise AssertionError(label)
    COUNTS[label] += 1


def valuation(x, p):
    if not x:
        raise ValueError('valuation requires a nonzero integer')
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def weight_valuation(m, j, p):
    total, power = 0, p
    while power <= 7*m:
        total += ((4*m+j)//power - j//power
                  - (3*m-j)//power - (m+j)//power)
        power *= p
    return total


def j_of(m, k):
    return max(0, (k+1)//4-m)


def character(k, component):
    if component == 'P':
        return (1 if k % 8 in (1, 3) else -1) if k % 2 else 0
    return (1 if k % 8 == 2 else -1) if k % 4 == 2 else 0


def data(m):
    cutoff = 16*m+2
    w = [comb(3*m, j)*comb(4*m+j, 3*m) for j in range(3*m+1)]
    tail = [0]*(3*m+2)
    for j in range(3*m, -1, -1):
        tail[j] = tail[j+1]+w[j]
    ell = reduce(lcm, range(1, cutoff+1), 1)
    coords = {c: sum(character(k,c)*tail[j_of(m,k)]*(ell//k)**2
                     for k in range(1, cutoff+1)) for c in ['P','Q']}
    A, P, Q = tail[0], coords['P'], coords['Q']
    D = A*ell*ell
    cL = gcd(ell*ell, gcd(P,Q))
    cA = gcd(A, gcd(P//cL, Q//cL))
    c = gcd(D, gcd(P,Q))
    check(c == cL*cA, 'overlap-safe content')
    return {'m':m,'cutoff':cutoff,'w':w,'tail':tail,'ell':ell,'A':A,
            'P':P,'Q':Q,'D':D,'c':c,'cL':cL,'cA':cA}


def local_residue(x, p, t, component):
    """Return X/(ell/p^e)^2 mod p^t using only the contributing layers."""
    cutoff, tail, m, ell = x['cutoff'],x['tail'],x['m'],x['ell']
    e, modulus = valuation(ell,p), p**t
    result = 0
    for d in range(min(e,(t-1)//2)+1):
        power = p**(e-d)
        for u in range(1, cutoff//power+1):
            if u % p == 0:
                continue
            k = power*u
            result += (p**(2*d)*character(k,component)*tail[j_of(m,k)]
                       *pow(u*u,-1,modulus))
    return result % modulus


def audit_prime(x, p):
    m, ell, cutoff, w, tail = (x[k] for k in ['m','ell','cutoff','w','tail'])
    e = valuation(ell,p)
    va = [weight_valuation(m,j,p) for j in range(3*m+1)]
    check(va == [valuation(a,p) for a in w], 'Legendre weight valuation')
    top = p**e
    row = {'p':p,'vA':valuation(x['A'],p),'vP':valuation(x['P'],p),
           'vQ':valuation(x['Q'],p),'vc':valuation(x['c'],p),
           'components':{}}
    cap = 2*e+row['vA']
    for component in ['P','Q']:
        # Mod p and mod p^2 diagnose ties; cap+1 also audits A/LCM overlap.
        for t in sorted(set([1,2,cap+1])):
            mod = p**t
            scaled = x[component]*pow((ell//top)**2,-1,mod) % mod
            check(local_residue(x,p,t,component)==scaled, 'local layer congruence')
        terms = [(k,tail[j_of(m,k)]) for k in range(1,cutoff+1)
                 if character(k,component)]
        vals = [valuation(W,p)+2*(e-valuation(k,p)) for k,W in terms]
        mu = min(vals)
        indices = [i for i,v in enumerate(vals) if v==mu]
        residue = sum(character(terms[i][0],component)
                      *(terms[i][1]//p**valuation(terms[i][1],p))
                      *pow((terms[i][0]//p**valuation(terms[i][0],p))**2,-1,p)
                      for i in indices) % p
        actual = row['v'+component]
        check(actual>=mu, 'minimum valuation lower bound')
        check((actual==mu)==(residue!=0), 'minimum tie residue criterion')
        if len(indices)==1:
            check(actual==mu, 'unique minimum is exact')
        row['components'][component]={'minimum':mu,'multiplicity':len(indices),
                                     'residue':residue,'extra':actual-mu}
    if 2*p>cutoff:
        j = j_of(m,p)
        check(row['vP']==valuation(tail[j],p) or min(row['vP'],2)==min(valuation(tail[j],p),2),
              'large prime tail modulo square')
        check(row['vQ']>=2,'large prime Q vanishes modulo square')
        check(min(row['vc'],2)==min(valuation(tail[j],p),2),
              'large prime LCM content exact')
        row['large_tail']={'j':j,'value':str(tail[j]),'vp':valuation(tail[j],p),
                           'mod_p':tail[j]%p,'mod_p2':tail[j]%(p*p)}
    return row


def main():
    start = time.perf_counter()
    rows, examples, total = [], {}, Counter()
    # Each completed order survives an interruption; exclusive creation keeps old runs.
    checkpoint = (ROOT/'orders.jsonl').open('x',encoding='utf-8')
    K = RealCyclotomic(8)
    for m in range(1,129):
        x=data(m)
        prime_rows=[]
        for p in sp.primerange(2,x['cutoff']+1):
            p=int(p)
            row=audit_prime(x,p)
            prime_rows.append(row)
            for component,info in row['components'].items():
                kind='unique' if info['multiplicity']==1 else 'tie_cancel' if info['extra'] else 'tie_nonzero'
                total[component+'_'+kind]+=1
                if info['extra'] and component+'_tie_cancel' not in examples:
                    examples[component+'_tie_cancel']={'m':m,**row}
            if 'large_tail' in row:
                total['large_prime_pairs']+=1
                kind = 'zero_mod_p2' if row['large_tail']['mod_p2']==0 else 'zero_mod_p' if row['large_tail']['mod_p']==0 else 'nonzero_mod_p'
                total['large_'+kind]+=1
                if kind!='nonzero_mod_p' and kind not in examples:
                    examples[kind]={'m':m,**row}
        if x['cA']!=1:
            total['normalizer_overlap_nontrivial']+=1
            if 'normalizer_overlap' not in examples:
                examples['normalizer_overlap']={'m':m,'cA':str(x['cA'])}
        # Finite complete-sum checks reuse the isolated frozen implementation.
        if m<=8 or m in [16,32,64,128]:
            tr=K.transform((1,0),3*m,m)
            check(tr['A']==x['A'] and tr['B']==(F(x['P'],x['ell']**2),F(x['Q'],x['ell']**2)),
                  'independent complete double sum')
            for s,e in [(1,1),(3,-1),(1,3),(2,0),(0,2)]:
                a,b,D=s*x['P'],e*x['Q'],x['D']
                ng=gcd(D*D,gcd(D*a,gcd(D*b,a*a-2*b*b)))
                check(K.denominator_norm((F(a,D),F(b,D)))[0]==D*D//ng,'ideal minors versus Smith')
        if m<=4 or m in [8,16,32,64,128]:
            delta=rational_error_certificate(8,3*m,m)
            diagnostic=(log(x['D']//x['c'])+log(delta.numerator)-log(delta.denominator))/m
        else:
            diagnostic=None
        record={'m':m,'A':str(x['A']),'ell':str(x['ell']),'P':str(x['P']),'Q':str(x['Q']),
                'content':str(x['c']),'content_lcm':str(x['cL']),'content_normalizer':str(x['cA']),
                'content_factorization':{str(p):int(v) for p,v in sp.factorint(x['c']).items()},
                'log_content_per_m':log(x['c'])/m,'log_d0_delta_per_m':diagnostic,
                'primes':prime_rows}
        checkpoint.write(json.dumps(record,ensure_ascii=False)+'\n')
        checkpoint.flush()
        rows.append({k:v for k,v in record.items() if k not in ['primes','P','Q','ell','A']})
        if m in [16,32,64,128]:
            print(json.dumps({'m':m,'checks':sum(COUNTS.values()),'seconds':round(time.perf_counter()-start,3)}),flush=True)
    checkpoint.close()
    output={'status':'passed','range':{'m_min':1,'m_max':128},
            'environment':{'python':platform.python_version(),'sympy':sp.__version__},
            'evidence_level':'bounded-check','assertions':dict(COUNTS),'assertion_total':sum(COUNTS.values()),
            'counts':dict(total),'examples':examples,'rows':rows,
            'elapsed_seconds':time.perf_counter()-start,
            'limitations':['Finite valuation checks do not control any infinite subsequence.',
                           'Floating logarithms are diagnostic only; arithmetic assertions use exact integers.',
                           'Large-prime tests concern scalar content; full ideal norm still needs all branches.']}
    (ROOT/'results.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({k:output[k] for k in ['status','assertion_total','counts','examples','elapsed_seconds']},ensure_ascii=False))


if __name__=='__main__':
    main()
