"""Cheap independent checks of the proved 2-adic and fixed-tail lemmas.

Reuses saved primary output instead of repeating the full-range computation.
"""
from collections import Counter
from fractions import Fraction as F
from math import comb, gcd, isqrt, lcm
from functools import reduce
from pathlib import Path
import json
import sympy as sp

from kummer_tail import valuation
from whole_sum import RealCyclotomic

ROOT=Path(__file__).resolve().parent
COUNTS=Counter()


def check(ok,label):
    if not ok:
        raise AssertionError(label)
    COUNTS[label]+=1


def R_and_derivative(d,x):
    # R_d(x)=sum_{t=0}^d (3x)_down_t (4x)_down_t / (t! (7x)_down_t).
    term, derivative, total, dt = F(1),F(0),F(1),F(0)
    for t in range(d):
        a,b,c=3*x-t,4*x-t,7*x-t
        ratio=a*b/((t+1)*c)
        dr=((3*b+4*a)*c-7*a*b)/((t+1)*c*c)
        term,derivative=term*ratio,derivative*ratio+term*dr
        total+=term
        dt+=derivative
    return total,dt


def mod_fraction(x,mod):
    return x.numerator*pow(x.denominator,-1,mod)%mod


def general_local_checks():
    for M in [4,6,8,10,12,14,18,20]:
        K=RealCyclotomic(M)
        for m in [1,2,3]:
            q=tuple((-1)**i*(i+1) for i in range(K.r))
            tr=K.transform(q,3*m,m)
            T=4*K.h*m+K.r
            ell=reduce(lcm,range(1,T+1),1)
            X=[c*ell*ell for c in tr['B']]
            check(all(c.denominator==1 for c in X),'general integral full numerator')
            tail=[0]*(3*m+2)
            for j in range(3*m,-1,-1):
                tail[j]=tail[j+1]+comb(3*m,j)*comb(4*m+j,3*m)
            for p in sp.primerange(2,T+1):
                p=int(p)
                e=valuation(ell,p)
                for t in [1,2,3]:
                    mod=p**t
                    rhs=[0]*K.r
                    for d in range(min(e,(t-1)//2)+1):
                        power=p**(e-d)
                        for u in range(1,T//power+1):
                            if u%p==0:
                                continue
                            k=power*u
                            j=max(0,(k-K.r+K.h-1)//K.h-m)
                            factor=p**(2*d)*tail[j]*pow(u*u,-1,mod)
                            for i,c in enumerate(tr['U'][k%M]):
                                rhs[i]=(rhs[i]+factor*int(c))%mod
                    unit=pow((ell//p**e)**2,-1,mod)
                    check([int(c)*unit%mod for c in X]==rhs,'general cyclotomic local layer identity')


def main():
    strips=[]
    for d in range(7):
        for eps in [-1,1]:
            x0=F(4*d-eps,16)
            c,dc=R_and_derivative(d,x0)
            check(c>0,'fixed-tail constant positivity')
            factors={int(p):int(v) for p,v in sp.factorint(c.numerator).items()}
            check(sp.prod(p**v for p,v in factors.items())==c.numerator,'constant numerator factorization')
            for p in factors:
                check(p>=2 and (p==2 or (p%2 and all(p%k for k in range(3,isqrt(p)+1,2)))),
                      'fixed-strip prime factors by deterministic trial division')
            exceptions=[]
            for p in factors:
                if (p+4*d-eps)%16:
                    continue
                m=(p+4*d-eps)//16
                if m<1 or p<=8*m+1 or p>16*m+2 or d>3*m:
                    continue
                # m can be huge even for fixed d: evaluate the d-term rational
                # factor, never construct all 3m+1 weights for this check.
                rm,_=R_and_derivative(d,F(m))
                check(rm.denominator%p!=0 and rm.numerator%p==0,
                      'all admissible fixed-tail exceptions')
                exceptions.append({'m':m,'p':p,'vp_tail':valuation(rm.numerator,p)})
            strips.append({'d':d,'eps':eps,'C':str(c),'C_derivative':str(dc),
                           'numerator_factors':factors,'exceptions':exceptions})
    congruences=[]
    for line in (ROOT/'orders.jsonl').read_text(encoding='utf-8').splitlines():
        row=json.loads(line)
        m=row['m']
        A,ell,P,Q=(int(row[k]) for k in ['A','ell','P','Q'])
        e=valuation(ell,2)
        check(A%2==1,'A odd')
        check(valuation(P,2)>=2*e and valuation(Q,2)==2*e-2,'coordinate 2-adic theorem')
        check(valuation(int(row['content']),2)==2*e-2,'content 2-adic theorem')
        for s,eta in [(1,1),(3,-1),(2,2),(6,-2),(4,0),(0,4),(5,3),(6,4)]:
            if (s-eta)%2:
                continue
            D=A*ell*ell
            aa,bb=s*P,eta*Q
            ideal=D*D//gcd(D*D,gcd(D*aa,gcd(D*bb,aa*aa-2*bb*bb)))
            expected=0 if eta==0 else max(0,3-2*valuation(eta,2))
            check(valuation(ideal,2)==expected,'all-order direction ideal formula at 2')
        # Finite checks of the exact combinatorial moment identities.
        if m<=8:
            w=[comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1)]
            check(A==sum(comb(3*m,i)*comb(4*m,i)*2**i for i in range(3*m+1)),
                  'alternate A binomial formula')
            check(sum(j*a for j,a in enumerate(w))%2==m%2,'first moment parity')
        # The ten nonzero common-divisor examples need the first Taylor lift;
        # add small non-cancelling cases, without another full-range run.
        for entry in row['primes']:
            tail=entry.get('large_tail')
            if tail is None or (tail['mod_p']!=0 and m>8):
                continue
            p=entry['p']
            d=3*m-tail['j']
            eps=p-16*m+4*d
            check(eps in [-1,1],'odd-prime tail offset')
            c,dc=R_and_derivative(d,F(4*d-eps,16))
            check(c>0,'variable-tail constant positivity diagnostic')
            check(c.denominator%p!=0 and dc.denominator%p!=0,'admissible local denominators')
            last=comb(7*m,3*m)
            check(int(tail['value'])%p==last*mod_fraction(c,p)%p,'tail constant modulo p')
            lift=c+F(p,16)*dc
            check(int(tail['value'])%(p*p)==last*mod_fraction(lift,p*p)%(p*p),
                  'tail derivative lift modulo p squared')
            if tail['mod_p']==0:
                congruences.append({'m':m,'p':p,'d':d,'eps':eps,
                                    'C_mod_p':mod_fraction(c,p),
                                    'lift_mod_p2':mod_fraction(lift,p*p),
                                    'vp_tail':tail['vp']})
    general_local_checks()
    result={'status':'passed','assertions':dict(COUNTS),'assertion_total':sum(COUNTS.values()),
            'fixed_strips':strips,'exception_lifts':congruences,
            'scope':'Exact finite checks accompany the separate all-order proofs in REPORT_ZH.md.'}
    (ROOT/'lemma_checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'status':'passed','assertions':sum(COUNTS.values()),
                      'strip_exceptions':[{'d':r['d'],'eps':r['eps'],'exceptions':r['exceptions']}
                                           for r in strips if r['exceptions']],
                      'exception_lifts':congruences},ensure_ascii=False))


if __name__=='__main__':
    main()
