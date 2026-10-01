#!/usr/bin/env python3
"""Independent exact actual/cyclotomic and signed-continuous QA.
No author implementation imported; no real or p-adic periods evaluated.
"""
from fractions import Fraction as Q
from math import comb, gcd, prod
from itertools import combinations, permutations
from functools import cache
from collections import Counter
import json
C=Counter()

def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]: a.pop()
    return a

def add(a,b):
    r=[Q(0)]*max(len(a),len(b))
    for i,v in enumerate(a): r[i]+=v
    for i,v in enumerate(b): r[i]+=v
    return trim(r)

def scale(a,c): return trim([c*v for v in a])
def mul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b): r[i+j]+=v*w
    return trim(r)

def peval(a,x):
    r=Q(0)
    for v in reversed(a): r=r*x+v
    return r

def division(a,b):
    a=trim(a); b=trim(b)
    if len(a)<len(b): return [Q(0)],a
    # Quotient from the reversed denominator's reciprocal power series.
    n=len(a)-len(b); ar=a[::-1]; br=b[::-1]; inv=[1/Q(br[0])]
    for j in range(1,n+1):
        inv.append(-sum((br[k]*inv[j-k] for k in range(1,min(j,len(br)-1)+1)),Q(0))/br[0])
    qr=[sum((ar[k]*inv[j-k] for k in range(j+1)),Q(0)) for j in range(n+1)]
    q=trim(qr[::-1]); r=add(a,scale(mul(b,q),-1))
    assert r==[0] or len(r)<len(b)
    return q,r

def derivative(a): return [i*a[i] for i in range(1,len(a))] or [Q(0)]
def det(a):
    a=[[Q(v) for v in row] for row in a]; ans=Q(1)
    while a:
        r=next((i for i in range(len(a)) if a[i][0]),None)
        if r is None:return Q(0)
        if r: a[0],a[r]=a[r],a[0]; ans=-ans
        p=a[0][0];ans*=p
        a=[[a[i][j]-a[i][0]*a[0][j]/p for j in range(1,len(a))] for i in range(1,len(a))]
    return ans

def inverse(a):
    n=len(a); a=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        r=next(i for i in range(j,n) if a[i][j]);a[j],a[r]=a[r],a[j]
        p=a[j][j];a[j]=[v/p for v in a[j]]
        for i in range(n):
            if i!=j:
                p=a[i][j];a[i]=[v-p*w for v,w in zip(a[i],a[j])]
    return [row[n:] for row in a]

def transpose(a): return [list(row) for row in zip(*a)]
def mm(a,b): return [[sum((v*w for v,w in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]
def ma(a,b,c=1):return [[x+c*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def ms(a,c):return [[c*v for v in row] for row in a]
def gram(nodes,weights,h):return [[sum((w*x**(i+j) for x,w in zip(nodes,weights)),Q(0)) for j in range(h)] for i in range(h)]
def vand(nodes):return prod((y-x for x,y in combinations(nodes,2)),start=Q(1))
def interval_moments(a,b,n):return [(b**(k+1)-a**(k+1))/Q(k+1) for k in range(n)]
def hgram(mu,h):return [[mu[i+j] for j in range(h)] for i in range(h)]
def is_psd(a):
    n=len(a)
    return all(det([[a[i][j] for j in I] for i in I])>=0 for r in range(1,n+1) for I in combinations(range(n),r))
def polynomial_from_values(values):
    values=list(values); result=[Q(0)]; basis=[Q(1)]
    for k in range(len(values)):
        result=add(result,scale(basis,values[0]))
        values=[y-x for x,y in zip(values,values[1:])]
        basis=scale(mul(basis,[-k,1]),Q(1,k+1))
    return trim(result)

def detpencil(a,b):return polynomial_from_values([det(ma(a,b,Q(j))) for j in range(len(a)+1)])

def substitute_shift(p,shift):
    r=[Q(0)];power=[Q(1)]
    for v in p:r=add(r,scale(power,v));power=mul(power,[shift,1])
    return r

def sturm_distinct_real_roots(p):
    # At infinities; repeated roots are allowed and counted distinctly.
    seq=[trim(p),trim(derivative(p))]
    while seq[-1]!=[0]:
        _,r=division(seq[-2],seq[-1])
        if r==[0]:break
        seq.append(scale(r,-1))
    def variations(direction):
        signs=[(1 if f[-1]>0 else -1)*(direction**(len(f)-1)) for f in seq if f!=[0]]
        return sum(x!=y for x,y in zip(signs,signs[1:]))
    return variations(-1)-variations(1)

@cache
def phi(n):
    a=[-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            a,r=division(a,list(phi(d)));assert r==[0]
    return tuple(a)

class Field:
    def __init__(self,M):self.M=M;self.mod=phi(M);self.n=len(self.mod)-1;self.zero=(Q(0),)*self.n;self.one=(Q(1),)+(Q(0),)*(self.n-1)
    def reduce(self,a):
        a=list(a)+[Q(0)]*max(0,self.n-len(a))
        for j in range(len(a)-1,self.n-1,-1):
            z=a[j]
            for k,v in enumerate(self.mod):a[j-self.n+k]-=z*v
        return tuple(a[:self.n])
    def add(self,a,b):return tuple(x+y for x,y in zip(a,b))
    def scale(self,a,c):return tuple(x*c for x in a)
    def mul(self,a,b):return self.reduce(mul(a,b))
    @cache
    def power(self,k):return self.reduce([0]*(k%self.M)+[1])
    @cache
    def ratio(self,k):
        r=self.zero
        for j in range(k):r=self.add(r,self.power(k-1-2*j))
        return r
    def linear(self,a,coeffs):
        r=self.zero
        for x,v in zip(a,coeffs):r=self.add(r,self.scale(x,v))
        return r
    def ev(self,a,x):
        r=self.zero
        for v in reversed(a):r=self.add(self.scale(r,x),v)
        return r
    def determinant(self,a):
        h=len(a);r=self.zero
        for p in permutations(range(h)):
            v=self.one
            for i,j in enumerate(p):v=self.mul(v,a[i][j])
            sign=(-1)**sum(p[i]>p[j] for i,j in combinations(range(h),2))
            r=self.add(r,self.scale(v,sign))
        return r
    def congruence(self,a,c):
        h=len(a)
        return [[self.linear([a[i][j] for i in range(h) for j in range(h)],
                             [c[k][i]*c[l][j] for i in range(h) for j in range(h)]) for l in range(h)] for k in range(h)]
    def sigma(self,a,k):return self.linear([self.power(k*j) for j in range(self.n)],a)

bern=[Q(1)]
for n in range(1,37):bern.append(-sum((comb(n+1,k)*bern[k] for k in range(n)),Q(0))/Q(n+1))
def bp(n,x):return sum((comb(n,k)*bern[k]*x**(n-k) for k in range(n+1)),Q(0))

actual_cases=0;Mlist=(3,4,5,6,7,8,9,10,12,15,16,18,20,24,30)
for M in Mlist:
    F=Field(M);I=[b for b in range(1,(M+1)//2) if gcd(M,b)==1]
    qs=[[1]+[0]*(len(I)-1),[(-1)**j*(j+1) for j in range(len(I))]]
    if qs[0]==qs[1]:qs=qs[:1]
    for q in qs:
        cs=[F.linear([F.ratio(b*k) for b in I],q) for k in range(M)]
        moments=[F.scale(F.linear(cs,[bp(2*e+1,Q(k,M)) for k in range(M)]),(-1)**(e+1)*M**(2*e)) for e in range(17)]
        harmonics=[F.zero]
        for k in range(1,5*M+1):harmonics.append(F.add(harmonics[-1],F.scale(cs[k%M],Q(1,k*k))))
        for N in (0,1,2):
            DN=[Q(1)]
            for k in range(1,N+1):DN=mul(DN,[(M*k)**2,1])
            p5=[Q(1)]
            for _ in range(5):p5=mul(p5,DN)
            for h in (1,2,3):
                nodes=[Q(-(M*k)**2) for k in range(N+1,N+h+1)]
                E=[Q(1)]
                for s in nodes:E=mul(E,[-s,1])
                cp=[division(E,[-s,1])[0] for s in nodes]
                V=[[s**i for s in nodes] for i in range(h)]
                derivatives=[prod((s-t for t in nodes if t!=s),start=Q(1)) for s in nodes]
                assert mm(cp,V)==[[derivatives[i] if i==j else 0 for j in range(h)] for i in range(h)]
                assert det(cp)==(-1)**(h*(h-1)//2)*vand(nodes)
                C['integer_basis_evaluation_and_signed_determinant']+=1
                for d in (0,1,3):
                    P=[Q(0)]*d+p5;L=mul(P,E)
                    Qcoeff=[F.zero]*(len(L)-1)
                    for n,l in enumerate(L):
                        for e in range(n):Qcoeff[n-1-e]=F.add(Qcoeff[n-1-e],F.scale(moments[e],l))
                    qvals=[F.ev(Qcoeff,s) for s in nodes]
                    Lprimes=[peval(P,s)*ep for s,ep in zip(nodes,derivatives)]
                    HH=[harmonics[M*k] for k in range(N+1,N+h+1)]
                    H=[]
                    for k,s in enumerate(nodes):
                        row=[]
                        for l,t in enumerate(nodes):
                            if k==l:
                                dq=[F.scale(Qcoeff[j],j) for j in range(1,len(Qcoeff))]
                                row.append(F.add(F.ev(dq,s),F.scale(HH[k],-Lprimes[k])))
                            else:row.append(F.scale(F.add(qvals[k],F.scale(qvals[l],-1)),1/(s-t)))
                        H.append(row)
                    beta=[peval(P,s)/ep for s,ep in zip(nodes,derivatives)]
                    B=gram(nodes,beta,h);A=[]
                    for i in range(h):
                        row=[]
                        for j in range(h):
                            numerator=[Q(0)]*(i+j)+P;quotient,_=division(numerator,E)
                            poly=F.linear(moments,quotient)
                            residues=[b*s**(i+j) for b,s in zip(beta,nodes)]
                            row.append(F.add(poly,F.scale(F.linear(HH,residues),-1)))
                        A.append(row)
                    assert F.congruence(A,cp)==H
                    C['actual_cyclotomic_Loewner_congruence']+=1
                    assert F.determinant(H)==F.scale(F.determinant(A),vand(nodes)**2)
                    C['actual_Vandermonde_cost']+=1
                    assert mm(mm(cp,B),transpose(cp))==[[Lprimes[i] if i==j else 0 for j in range(h)] for i in range(h)]
                    C['actual_period_diagonalization']+=1
                    for k,s in enumerate(nodes):
                        for l,t in enumerate(nodes):
                            assert F.scale(H[k][l],s-t)==F.add(qvals[k],F.scale(qvals[l],-1))
                    C['actual_displacement_identity']+=1
                    normH=[[F.scale(v,Q(M*h)**(-2*(d+5*N+h-1))) for v in row] for row in H]
                    normA=[[F.scale(A[i][j],Q(M*h)**(-2*(d+5*N-h+i+j+1))) for j in range(h)] for i in range(h)]
                    assert F.determinant(normH)==F.scale(F.determinant(normA),vand([s/Q(M*h)**2 for s in nodes])**2)
                    C['actual_normalized_determinant_scale']+=1
                    for k,b in enumerate(beta,N+1):
                        assert (1 if b>0 else -1)==(-1)**(d+k+1)
                        C['actual_alternating_residue_sign']+=1
                    for a in range(1,M):
                        if gcd(a,M)!=1:continue
                        At=[[F.sigma(v,a) for v in row] for row in A]
                        Ht=[[F.sigma(v,a) for v in row] for row in H]
                        assert F.congruence(At,cp)==Ht
                        C['all_cyclotomic_automorphism_congruence']+=1
                    actual_cases+=1

# Actual continuous signed surrogate: dt on [1,2] minus c dt on [0,1/2].
# Choose c via trace(Pplus^{-1} N) so N*c <= Pplus/2 with exact rational data.
for h in range(1,6):
    mu_plus=interval_moments(Q(1),Q(2),2*h-1)
    mu_neg=interval_moments(Q(0),Q(1,2),2*h-1)
    Pplus=hgram(mu_plus,h);Nmat=hgram(mu_neg,h)
    test=mm(inverse(Pplus),Nmat);trace=sum(test[i][i] for i in range(h))
    c=Q(1)/(2*trace);Pminus=ms(Nmat,c)
    P=ma(Pplus,Pminus,-1);Cabs=ma(Pplus,Pminus)
    mu=[a-c*b for a,b in zip(mu_plus,mu_neg)]
    assert is_psd(ma(Pplus,Pminus,-2)) and det(P)>0
    assert is_psd(ma(Cabs,P,-1)) and is_psd(ma(ms(P,3),Cabs,-1))
    C['paid_signed_continuous_order']+=1
    for N in (0,1,3):
        for d in (0,1):
            nodes=[Q(-k*k,9) for k in range(N+1,N+h+1)]
            beta=[]
            for k,s in enumerate(nodes,N+1):
                beta.append(s**d*prod(((s+Q(l*l,9))**5 for l in range(1,N+1)),start=Q(1)) /
                            prod((s-t for t in nodes if t!=s),start=Q(1)))
            B=gram(nodes,beta,h);Bplus=gram(nodes,[max(b,0) for b in beta],h);Bminus=gram(nodes,[max(-b,0) for b in beta],h)
            subsets=[];pos2={}
            for m in range(h+1):
                for subset in combinations(range(h),m):
                    mod=[Q(1)]
                    for k in subset:mod=mul(mod,mul([-nodes[k],1],[-nodes[k],1]))
                    r=h-m
                    modified=[[sum((v*mu[i+j+l] for l,v in enumerate(mod)),Q(0)) for j in range(r)] for i in range(r)]
                    dd=det(modified);assert dd>0
                    C['signed_continuous_modified_minors_positive']+=1
                    factor=prod((beta[k] for k in subset),start=Q(1))*vand([nodes[k] for k in subset])**2
                    subsets.append((m,factor,dd))
                    a=sum(beta[k]>0 for k in subset);b=m-a
                    pos2[a,b]=pos2.get((a,b),Q(0))+abs(factor)*dd
            np=sum(b>0 for b in beta);nm=h-np
            assert set(pos2)=={(a,b) for a in range(np+1) for b in range(nm+1) if a+b<=h}
            assert all(v>0 for v in pos2.values())
            for x in (Q(0),Q(2,3),Q(-1,2)):
                for y in (Q(0),Q(4,5),Q(-3,7)):
                    assert det(ma(ma(P,Bplus,x),Bminus,y))==sum((v*x**a*y**b for (a,b),v in pos2.items()),Q(0))
            C['bivariate_positive_coefficient_support_and_values']+=1
            for eps in (-1,1):
                G=ms(P,eps)
                coeff=[Q(0)]*(h+1)
                for m,f,dd in subsets:coeff[m]+=f*eps**(h-m)*dd
                assert detpencil(G,B)==trim(coeff)
                C['complete_signed_mixed_node_polynomial']+=1
                roots=sturm_distinct_real_roots(coeff)
                assert roots==h
                C['exact_Sturm_all_real_pencil_roots']+=1
                for xi in (Q(-2,3),Q(0),Q(4,7)):
                    A=ma(G,B,-xi);eta=eps*xi
                    envelope=ma(P,ma(Bplus,Bminus),abs(xi))
                    TV=ma(Cabs,ma(Bplus,Bminus),abs(xi))
                    assert is_psd(ma(TV,envelope,-1)) and is_psd(ma(ms(envelope,3),TV,-1))
                    assert det(envelope)<=det(TV)<=3**h*det(envelope)
                    C['envelope_TV_matrix_and_determinant_sandwich']+=1
                    shifted=substitute_shift(coeff,-xi)
                    assert detpencil(A,B)==shifted
                    C['mixed_polynomial_shift_about_true_parameter']+=1
                    if eta==0:
                        assert ms(A,eps)==envelope
                        C['zero_parameter_no_cancellation']+=1
                        continue
                    good=Bminus if eta>0 else Bplus;bad=Bplus if eta>0 else Bminus
                    base=ma(P,good,abs(eta));idx=[k for k,b in enumerate(beta) if (b>0)==(eta>0)]
                    r=len(idx);assert r<=(h+1)//2
                    if not idx:
                        assert ms(A,eps)==envelope==base
                        C['empty_bad_rank_no_cancellation']+=1
                        continue
                    V=[[nodes[k]**i for k in idx] for i in range(h)]
                    small=mm(mm(transpose(V),inverse(base)),V)
                    small=[[abs(eta)*abs(beta[idx[i]])*v for v in row] for i,row in enumerate(small)]
                    minus=[[Q(i==j)-small[i][j] for j in range(r)] for i in range(r)]
                    plus=[[Q(i==j)+small[i][j] for j in range(r)] for i in range(r)]
                    assert det(A)*eps**h==det(base)*det(minus)
                    assert det(envelope)==det(base)*det(plus)
                    assert abs(det(A))/det(envelope)==abs(det(minus))/det(plus)
                    C['exact_reduced_half_rank_factorization']+=1

# Repeated real roots and singular tau=0 cases are legal outside the nonzero branch.
for h in range(1,8):
    b=[Q((-1)**i) for i in range(h)];I=[[Q(i==j) for j in range(h)] for i in range(h)]
    B=[[b[i] if i==j else Q(0) for j in range(h)] for i in range(h)]
    for xi in (Q(0),Q(1),Q(-1),Q(3,2)):
        A=ma(I,B,-xi);pol=detpencil(A,B);expected=[Q(1)]
        for bi in b:expected=mul(expected,[1-xi*bi,bi])
        assert pol==trim(expected)
        assert sturm_distinct_real_roots(pol)==(1 if h==1 else 2)
        if xi in (1,-1) and any(xi*bi==1 for bi in b):assert det(A)==0
        C['repeated_root_and_singular_branch']+=1
# Positive G alone does not imply the quantitative comparison with factor 3.
assert Q(1)+Q(3,4)>3*(Q(1)-Q(3,4))>0
C['factor_three_requires_paid_order_counterexample']+=1
# Formal half-rank averaging constant: ceil(h/2)/h tends to 1/2, no lower-rank assumption.
for h in range(1,101):
    for g in range(2,15):
        maxrank=(g-1)*((h+1)//2)
        assert Q(g*h*h,maxrank)>=Q(2*g,g-1)*(h-1)
        C['half_rank_averaging_constant_exact']+=1

print(json.dumps({'status':'passed','actual_M':list(Mlist),'actual_parameter_cases':actual_cases,
 'exact_counts':dict(sorted(C.items())),'total_counted_checks':sum(C.values()),
 'methods':['Original cyclotomic power-basis actual Bernoulli and harmonic constants, reciprocal-series quotient, signed determinant and all automorphisms',
 'Exact signed continuous interval measure with trace-certified negative-part domination',
 'Full determinant-polynomial coefficient comparison by Newton interpolation, exact Sturm real-root counts and reduced matrices'],
 'limits':['No author code imported; no real or p-adic periods evaluated.',
 'Synthetic signed continuous tests validate algebraic identities and matrix-order implications, not spectral resonance for the actual family.',
 'Universal proofs and asymptotic necessity are established in the accompanying audit, not inferred from finite QA.']},ensure_ascii=False,indent=2))
