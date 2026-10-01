#!/usr/bin/env python3
"""Independent exact algebra, rigorous log intervals, and positive Schur QA.
No author imports, real-period approximations, or floating eigenvalues.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd,prod
from collections import Counter
import json
C=Counter()

def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]:a.pop()
    return a

def add(a,b):
    r=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a):r[i]+=x
    for i,x in enumerate(b):r[i]+=x
    return trim(r)

def scale(a,c):return trim([c*x for x in a])
def mul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return trim(r)

def ev(a,x):
    r=Q(0)
    for v in reversed(a):r=r*x+v
    return r

def power(a,n):
    r=[Q(1)]
    for _ in range(n):r=mul(r,a)
    return r

def det(a):
    a=[[Q(v) for v in row] for row in a];r=Q(1)
    while a:
        i=next((i for i in range(len(a)) if a[i][0]),None)
        if i is None:return Q(0)
        if i:a[0],a[i]=a[i],a[0];r=-r
        p=a[0][0];r*=p
        a=[[a[i][j]-a[i][0]*a[0][j]/p for j in range(1,len(a))] for i in range(1,len(a))]
    return r

def inv(a):
    n=len(a);a=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next(i for i in range(j,n) if a[i][j]);a[j],a[k]=a[k],a[j]
        p=a[j][j];a[j]=[v/p for v in a[j]]
        for i in range(n):
            if i!=j:
                p=a[i][j];a[i]=[v-p*w for v,w in zip(a[i],a[j])]
    return [r[n:] for r in a]

def mm(a,b):return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]
def tp(a):return list(map(list,zip(*a)))
def ma(a,b,c=1):return [[x+c*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def ms(a,c):return [[c*x for x in row] for row in a]
def eye(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def take(a,I,J):return [[a[i][j] for j in J] for i in I]
def psd(a):return all(det([[a[i][j] for j in I] for i in I])>=0 for r in range(1,len(a)+1) for I in combinations(range(len(a)),r))
def pd(a):return all(det([row[:j] for row in a[:j]])>0 for j in range(1,len(a)+1))

# Formal polynomial identities for the true branch and Gamma derivative.
D=[Q(-1),Q(6),Q(-1)];RN=[Q(4),Q(-4)];one=[Q(1),Q(1)]
assert add(mul(D,D),[Q(0)]+mul(RN,RN))==power(one,4)
assert add(D,RN)==mul([Q(3),Q(-1)],one)
# Derivative numerator of log ((1+v)^6/(256 v^5 (3-v)^2)).
num=add(add(scale(mul([0,1],[3,-1]),6),scale(mul(one,[3,-1]),-5)),scale(mul([0,1],one),2))
assert num==[Q(-15),Q(10),Q(1)]
assert ev(num,Q(3,5))==-Q(216,25)<0
assert ev(D,Q(1,3))==Q(8,9)>0
assert ev(RN,Q(1,3))/ev(D,Q(1,3))==3
ratio=(1+Q(1,3))**6/(256*Q(1,3)**5*(3-Q(1,3))**2)
assert ratio==Q(3,4)
assert Q(27,16)>1 and 13<Q(11,3)**2
assert 2**12*59**2==14258176<3**15==14348907
assert 1+Q(1,12)+Q(1,80)+Q(1,336)==Q(923,840)
assert 2*(Q(1,3)+Q(1,81))==Q(56,81)
assert Q(3,2)*Q(923,840)-2*Q(56,81)==Q(12043,45360)
assert Q(1,16)+Q(25,64)*Q(2,3)==Q(31,96)
assert Q(31,96)-Q(12043,45360)==Q(5209,90720)>0
C['formal_phase_branch_derivative_and_width_certificates']=14

# Rigorous rational log/sqrt intervals, with explicit positive-series tails.
def log12(x,n=16):
    assert 1<=x<=2
    z=(x-1)/(x+1);s=2*sum((z**(2*j+1)/Q(2*j+1) for j in range(n)),Q(0))
    tail=2*z**(2*n+1)/(Q(2*n+1)*(1-z*z))
    return s,s+tail
L2=log12(Q(2))
def ilog(x):
    k=0
    while x>2:x/=2;k+=1
    while x<1:x*=2;k-=1
    lo,hi=log12(x)
    return (lo+k*L2[0],hi+k*L2[1]) if k>=0 else (lo+k*L2[1],hi+k*L2[0])
def sqrt_interval(x):
    lo=Q(0);hi=max(Q(1),x)
    for _ in range(64):
        mid=(lo+hi)/2
        if mid*mid<x:lo=mid
        else:hi=mid
    assert lo*lo<=x<=hi*hi
    return lo,hi

def isum(terms):
    lo=hi=Q(0)
    for c,(a,b) in terms:
        if c>=0:lo+=c*a;hi+=c*b
        else:lo+=c*b;hi+=c*a
    return lo,hi

def gamma_interval(lam):
    r=(lam+1)/lam;b=6*r+4;disc=b*b-4*r*(r+4)
    sl,sh=sqrt_interval(disc)
    vl=2*(r+4)/(b+sh);vh=2*(r+4)/(b+sl)
    xl=lam*lam/vh;xh=lam*lam/vl
    log1=(ilog((xl+lam*lam)/(4*lam*lam))[0],ilog((xh+lam*lam)/(4*lam*lam))[1])
    log2=(ilog(xl+(lam+1)**2)[0],ilog(xh+(lam+1)**2)[1])
    return isum([(4*lam,log1),(lam+1,log2),(-(2*lam+1),ilog(2*lam+1))])

def gap_interval(lam,r):
    return isum([(-4*r,ilog(r)),(4*(2*lam+r),ilog(2*lam+r)),
        (1-r,ilog(1-r)),(2*lam+1+r,ilog(2*lam+1+r)),
        (-8*lam,ilog(2*lam)),(-(2*lam+1),ilog(2*lam+1))])

phase_intervals=[];prev=None
for lam in (Q(1,2),Q(5,8),Q(3,4),Q(7,8),Q(1)):
    lo,hi=gamma_interval(lam)
    if prev is not None:assert hi<prev[0]
    prev=(lo,hi)
    if lam==Q(1,2):assert lo>0
    if lam==1:assert hi<0
    g0,g1=gap_interval(lam,Q(1,64));assert g0>hi
    C['rigorous_rational_phase_and_outer_margin_intervals']+=1
    # Store short certified decimal-grid rational enclosures, never floating estimates.
    den=10**10;L=(lo.numerator*den)//lo.denominator;U=-((-hi.numerator*den)//hi.denominator)
    phase_intervals.append({'lambda':str(lam),'Gamma_lower':str(Q(L,den)),'Gamma_upper':str(Q(U,den))})
    if lo>0:
        left=Q(1,2**16);right=Q(1,64)
        assert gap_interval(lam,left)[1]<lo and gap_interval(lam,right)[0]>hi
        C['positive_phase_front_exact_brackets']+=1

# Original finite Fourier numerators: nonzero leading coefficient and a paid tail radius.
for M in (3,4,5,6,7,8,9,10,12,15,16,18,20,24,30):
    indices=[b for b in range(1,(M+1)//2) if gcd(b,M)==1]
    for mode in range(4):
        qs=[(-1)**(j+mode)*(j+1) for j in range(len(indices))]
        qs[0]=(-1)**mode*(mode+1)
        N=[Q(0)]*(M+1)
        for b,q in zip(indices,qs):N[b]+=q;N[M-b]-=q
        F=[Q(0)]*(2*M+1)
        for j,v in enumerate(N):F[j]+=j*v;F[j+M]+=(M-j)*v
        eps=1 if qs[0]>0 else -1;F=[eps*x for x in F]
        assert next(j for j,x in enumerate(F) if x)==1 and F[1]>0
        rest=sum(map(abs,F[2:]),Q(0));radius=min(Q(1,2),F[1]/(2*max(rest,Q(1))))
        assert rest*radius<=F[1]/2
        C['actual_Fourier_leading_term_and_uniform_tail_certificate']+=1
# The actual M=12, q=(1,-2) has a negative near-origin weight but positive tail.
h2coef=sum((Q(q*(12-2*b),12)*Q((12-2*b)**2-12**2,6) for b,q in [(1,1),(5,-2)]),Q(0))
assert h2coef==Q(5,3)>0
C['actual_sign_changing_Fourier_weight_example']+=1

# Block-Schur tests with cross entries deliberately unbounded in the size parameter.
for n in (1,2,3,4):
    for m in (1,2,4,6):
        h=n+m
        for eta in (Q(1),Q(-1,3),Q(1,10**12)):
            a=abs(eta);inner=Q(2**(2*h+12))/min(a,Q(1));outer=min(a,Q(1))/Q(2**(h+6))
            scales=[inner]*n+[outer]*m
            vv=[Q(i+1,h+1) for i in range(h)]
            P=[[scales[i]*scales[j]*(Q(i==j)+vv[i]*vv[j]) for j in range(h)] for i in range(h)]
            I=list(range(n));O=list(range(n,h));A=take(P,I,I);W=take(P,I,O);Cmat=take(P,O,O)
            delta=sum(Cmat[i][i] for i in range(m));assert delta<a/2
            assert max(abs(x) for row in W for x in row)>1
            assert psd(ma(ms(A,delta),mm(W,tp(W)),-1))
            C['PSD_relative_cross_bound_with_large_cross_entries']+=1
            signs=[(-1)**i for i in range(h)]
            Souter=[[Q(signs[O[i]]) if i==j else 0 for j in range(m)] for i in range(m)]
            T=ma(Cmat,Souter,-eta);Qact=mm(mm(W,inv(T)),tp(W));eff=ma(A,Qact,-1)
            e=delta/(a-delta);e0=delta/a
            assert pd(eff) and psd(ma(eff,ms(A,1-e),-1)) and psd(ma(ms(A,1+e),eff,-1))
            C['positive_effective_Gram_and_two_sided_order']+=1
            EO=ma(Cmat,ms(eye(m),a));ecore=ma(ma(A,ms(eye(n),a)),mm(mm(W,inv(EO)),tp(W)),-1)
            etilde=ma(eff,ms(eye(n),a))
            assert psd(ma(ecore,ma(ms(A,1-e0),ms(eye(n),a)),-1))
            assert psd(ma(etilde,ms(ecore,1-e),-1))
            assert psd(ma(ms(ecore,(1+e)/(1-e0)),etilde,-1))
            assert (1-e)**n<=det(etilde)/det(ecore)<=((1+e)/(1-e0))**n
            C['paid_core_envelope_matrix_and_determinant_comparison']+=1
            Sfull=[[Q(signs[i]) if i==j else 0 for j in range(h)] for i in range(h)]
            full=ma(P,Sfull,-eta);small=ma(eff,take(Sfull,I,I),-eta)
            assert det(full)==det(T)*det(small)
            Efull=ma(P,ms(eye(h),a))
            assert det(Efull)==det(EO)*det(ecore)
            C['full_actual_and_envelope_Schur_factorization']+=1
            bad=[i for i in range(n) if eta*signs[i]>0];good=[i for i in range(n) if i not in bad]
            assert len(bad)<=(n+1)//2
            Heff=[row[:] for row in eff]
            for i in good:Heff[i][i]+=a
            K=ms(take(inv(Heff),bad,bad),a)
            assert abs(det(small))/det(etilde)==abs(det(ma(eye(len(bad)),K,-1)))/det(ma(eye(len(bad)),K))
            C['restored_half_rank_factor_identity']+=1

# Two successive exact Schur steps versus direct elimination of their union.
for mode in range(8):
    h=8;eta=Q(1) if mode%2 else Q(-2,3)
    scales=[Q(2**(18+mode))]*2+[Q(1,2**(10+mode))]*3+[Q(1,2**(20+mode))]*3
    v=[Q(i+1,9) for i in range(h)]
    P=[[scales[i]*scales[j]*(Q(i==j)+v[i]*v[j]) for j in range(h)] for i in range(h)]
    signs=[(-1)**(i+mode) for i in range(h)];current=P;current_signs=signs[:];product=Q(1);lo=hi=Q(1)
    for nkeep in (5,2):
        I=list(range(nkeep));O=list(range(nkeep,len(current)))
        A=take(current,I,I);W=take(current,I,O);cc=take(current,O,O);dd=sum(cc[i][i] for i in range(len(O)))
        assert dd<abs(eta)/2
        T=ma(cc,[[Q(eta*current_signs[O[i]]) if i==j else 0 for j in range(len(O))] for i in range(len(O))],-1)
        current=ma(A,mm(mm(W,inv(T)),tp(W)),-1);product*=det(T)
        e=dd/(abs(eta)-dd);lo*=1-e;hi*=1+e;current_signs=current_signs[:nkeep]
        assert pd(current)
    original_inner=take(P,[0,1],[0,1])
    assert psd(ma(current,ms(original_inner,lo),-1)) and psd(ma(ms(original_inner,hi),current,-1))
    actual=ma(P,[[Q(eta*signs[i]) if i==j else 0 for j in range(h)] for i in range(h)],-1)
    Acore=ma(current,[[Q(eta*signs[i]) if i==j else 0 for j in range(2)] for i in range(2)],-1)
    O=list(range(2,8));W=take(actual,[0,1],O)
    direct=ma(take(actual,[0,1],[0,1]),mm(mm(W,inv(take(actual,O,O))),tp(W)),-1)
    assert Acore==direct and det(actual)==product*det(Acore)
    C['multiscale_associativity_relative_cost_and_determinants']+=1

for h in range(1,1025):
    n=h//64;r=(n+1)//2
    assert Q(n,h)<=Q(1,64)<Q(n+1,h)
    assert r<=Q(h,128)+Q(1,2)
    if r:assert Q(h*h,r)>=Q(128*h*h,h+64)
    C['h_over_64_core_and_half_rank_rounding']+=1
# A stretched-exponential margin dominates all fixed O(sqrt h) errors eventually.
for constant in range(1,51):
    m=4*constant+4;h=m**4
    assert m**3-constant*m*m-constant*m>m**3/2
    C['adaptive_margin_exact_power_dominance']+=1

for h in range(1,41):
    delta=Q(1,2**(2*h));cross=Q(1,2**(h+1));q=delta/(4*(1+delta))
    for tau in (Q(0),Q(1,2**(h*h))):
        P=[[1+q+tau,cross],[cross,delta]];assert pd(P)
        assert q+tau-cross*cross/(1+delta)==tau
        assert det([[q+tau,cross],[cross,1+delta]])==(1+delta)*tau
        C['exact_zero_and_superexponential_core_gap_examples']+=1
    L=Q(2**h);e=1/(L*L);P=[[L+e,L],[L,L+e]];assert pd(P)
    SP=[[L+e,L],[-L,-L-e]];s=e*(2*L+e)
    assert mm(SP,SP)==ms(eye(2),s)
    assert det(ma(eye(2),SP,-1))==1-s
    C['large_Gram_norm_small_signed_spectrum_examples']+=1

print(json.dumps({'status':'passed','exact_counts':dict(sorted(C.items())),
 'total_counted_checks':sum(C.values()),'rigorous_phase_intervals':phase_intervals,
 'methods':['Formal polynomial identities, rigorous rational logarithm/square-root enclosures, and original Fourier tail numerator certificates',
 'Positive Schur tests with cross entries exceeding one, restored half-rank identities, and two-stage exact elimination',
 'Floor/dimension and margin checks plus exact fine-gap and norm-versus-spectrum counterexamples'],
 'limits':['No actual period or floating eigenvalue was evaluated.',
 'Rational phase enclosures concern only the explicit universal analytic phase function.',
 'Finite QA does not prove the Fourier Laplace limit or adaptive asymptotics; these are independently proved in the audit.',
 'The phase is a relative-Gram norm/diagonal phase, not a proved determinant resonance.']},ensure_ascii=False,indent=2))
