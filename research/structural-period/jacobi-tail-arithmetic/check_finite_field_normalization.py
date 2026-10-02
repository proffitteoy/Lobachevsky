#!/usr/bin/env python3
"""Independent finite-field normalization and unramified mod-p^2 checks."""
from math import comb
from fractions import Fraction
import json

class Quadratic:
    def __init__(self,p):
        self.p=p; self.q=p*p; self.mod=p*p
        self.D=next(d for d in range(2,p) if pow(d,(p-1)//2,p)==p-1)
        self.zero=(0,0); self.one=(1,0)
    def add(self,x,y): return ((x[0]+y[0])%self.mod,(x[1]+y[1])%self.mod)
    def scale(self,x,k): return (x[0]*k%self.mod,x[1]*k%self.mod)
    def mul(self,x,y):
        return ((x[0]*y[0]+self.D*x[1]*y[1])%self.mod,(x[0]*y[1]+x[1]*y[0])%self.mod)
    def power(self,x,n):
        y=self.one
        while n:
            if n&1: y=self.mul(y,x)
            x=self.mul(x,x); n//=2
        return y
    def fadd(self,x,y): return ((x[0]+y[0])%self.p,(x[1]+y[1])%self.p)
    def fmul(self,x,y):
        return ((x[0]*y[0]+self.D*x[1]*y[1])%self.p,(x[0]*y[1]+x[1]*y[0])%self.p)
    def fneg(self,x): return ((-x[0])%self.p,(-x[1])%self.p)
    def red(self,x): return (x[0]%self.p,x[1]%self.p)

counts=dict(extension_teichmueller=0,extension_fourier_p2=0,extension_greene_tail_mod_p=0)
examples=[]
for m,p in [(1,5),(2,5),(3,7),(4,7),(6,11)]:
    R=Quadratic(p); Q=R.q; n=3*m
    assert Q>8*m+1
    elems=[(a,b) for b in range(p) for a in range(p)]
    nonzero=elems[1:]
    lifts={u:R.power(u,Q) for u in elems}
    for u in nonzero:
        assert R.red(lifts[u])==u
        assert R.power(lifts[u],Q-1)==R.one
        counts['extension_teichmueller']+=1
    cache={}
    def chars(e):
        e%=Q-1
        if e not in cache: cache[e]={u:R.power(lifts[u],e) if u!=R.zero else R.zero for u in elems}
        return cache[e]
    minusone=chars(-1)
    for e in (0,1):
        coeff=[comb(n,j)*comb(4*m+j-e,n) for j in range(n+1)]
        values={}
        for u in nonzero:
            acc=R.zero
            for c in reversed(coeff): acc=R.add(R.mul(acc,lifts[u]),(c%R.mod,0))
            values[u]=acc
        inner={}
        chb,chneg,chn=chars(4*m-e),chars(-n),chars(n)
        for u in nonzero:
            acc=R.zero
            for t in elems:
                one_minus_t=R.fadd(R.one,R.fneg(t))
                one_plus_ut=R.fadd(R.one,R.fmul(u,t))
                acc=R.add(acc,R.mul(R.mul(chb[t],chneg[one_minus_t]),chn[one_plus_ut]))
            inner[u]=acc
            # -Q*Greene 2F1 equals (-1)^(m+1)*inner; polynomial match is mod p.
            assert R.red(R.scale(acc,(-1)**(m+1)))==R.red(values[u])
        def scaled_g(s):
            # Q^2 times Greene 3F2 with third upper omega^s, lower omega^(s-1).
            chs=chars(s); acc=R.zero
            for u in nonzero:
                omu=R.fadd(R.one,R.fneg(u))
                acc=R.add(acc,R.mul(R.mul(chs[u],minusone[omu]),inner[u]))
            return R.scale(acc,(-1)**(m+1))
        for J in range(n+1):
            tail=sum(coeff[J:])%R.mod
            acc=R.zero
            for u in nonzero:
                kernel=R.zero
                for j in range(J,n+1): kernel=R.add(kernel,chars(-j)[u])
                acc=R.add(acc,R.mul(values[u],kernel))
            extracted=R.scale(acc,pow(Q-1,-1,R.mod))
            assert extracted==(tail,0),(m,p,e,J,extracted,tail)
            counts['extension_fourier_p2']+=1
            z=R.add(scaled_g(1-J),R.scale(scaled_g(-n),-1))
            z=R.add(z,R.scale(inner[R.one],(n-J+1)*(-1)**m))
            assert R.red(z)==(tail%p,0),(m,p,e,J,z,tail)
            counts['extension_greene_tail_mod_p']+=1
            if J==m:
                examples.append(dict(m=m,p=p,Q=Q,e=e,J=J,tail_mod_p2=tail,greene_lift_mod_p2=z))

# A prime-field example is an actual M=8 moving cutoff.
prime_counterexamples=[]
m=1; p=11; J=2; pp=p*p; n=3*m
teich=lambda x: pow(x%p,p,pp)
chi=lambda x,a: pow(teich(x),a%(p-1),pp) if x%p else 0
for e in (0,1):
    inner={u:sum(chi(t,4*m-e)*chi(1-t,-n)*chi(1+u*t,n) for t in range(p))%pp for u in range(1,p)}
    def gg(s): return ((-1)**(m+1)*sum(chi(u,s)*chi(1-u,-1)*inner[u] for u in range(1,p)))%pp
    lifted=(gg(1-J)-gg(-n)+(n-J+1)*(-1)**m*inner[1])%pp
    tail=sum(comb(n,j)*comb(4*m+j-e,n) for j in range(J,n+1))%pp
    assert (lifted-tail)%p==0 and lifted!=tail
    prime_counterexamples.append(dict(M=8,m=m,p=p,J=J,e=e,tail_mod_p2=tail,greene_lift_mod_p2=lifted))

completion_examples=[]
for m,p,J in [(7,137,16),(24,359,36)]:
    for e in (0,1):
        N=3*m-J; a=4*m+J+1-e;c=J+1;d=m+J+1-e
        aa=Fraction(N,p-1);bb=Fraction(p-a,p-1);cc=Fraction(p-c,p-1);dd=Fraction(p-d,p-1)
        terms=[Fraction(1)]
        for k in range(1,p): terms.append(-terms[-1]*(aa+k-1)*(bb+k-1)/((cc+k-1)*(dd+k-1)))
        mod=lambda q:q.numerator*pow(q.denominator,-1,p)%p
        pref=comb(3*m,J)*comb(4*m+J-e,3*m)
        tail=sum(comb(3*m,j)*comb(4*m+j-e,3*m) for j in range(J,3*m+1))
        normtail=tail*pow(pref,-1,p)%p
        full,end=mod(sum(terms)),mod(sum(terms[p-J:]))
        assert (full-end)%p==normtail
        completion_examples.append(dict(m=m,p=p,J=J,e=e,normalized_tail=normtail,full_matched_3f2=full,extra_unit_block=end))

print(json.dumps(dict(status="passed",scope="Finite verification, not a distribution theorem",counts=counts,prime_field_failed_lift_examples=prime_counterexamples,matched_completion_examples=completion_examples,extension_samples=examples),indent=2,sort_keys=True))

