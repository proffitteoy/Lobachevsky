#!/usr/bin/env python3
"""Independent exact audit. No author imports, Bernoulli implementation, or period numerics."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial, lcm
from collections import Counter
import json

counts=Counter()
def check(name,statement):
    assert statement,name
    counts[name]+=1
def clean(a):
    a=list(map(Q,a)) or [Q(0)]
    while len(a)>1 and a[-1]==0:a.pop()
    return a
def plus(a,b):
    return clean([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))])
def times(a,b):
    v=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):v[i+j]+=x*y
    return clean(v)
def scale(a,s):return clean([s*x for x in a])
def power(a,n):
    b=[Q(1)]
    for _ in range(n):b=times(b,a)
    return b
def value(a,x):
    s=Q(0)
    for y in reversed(a):s=s*x+y
    return s
def deriv(a):return clean([i*a[i] for i in range(1,len(a))])
def translate(a,s):
    b=[Q(0)]*len(a)
    for k,x in enumerate(a):
        for j in range(k+1):b[j]+=x*comb(k,j)*s**(k-j)
    return clean(b)
def divide(a,b):
    a=clean(a);out=[Q(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        j=len(a)-len(b);v=a[-1]/b[-1];out[j]+=v
        a=plus(a,[0]*j+scale(b,-v))
    return clean(out),a
@lru_cache(None)
def grid(M,n):
    a=[Q(1)]
    for j in range(1,n+1):a=times(a,[(M*j)**2,1])
    return tuple(a)
def newton_x(M,n):
    if n==0:return [Q(1)]
    a=[0,0,1]
    for j in range(1,n):a=times(a,[-(M*j)**2,0,1])
    return a
def central(M,n):
    a=[Q(0),Q(1)]
    for j in range(1,n+1):a=times(a,[-(M*j)**2,0,1])
    return a
@lru_cache(None)
def moments(M,c,D):
    # Solve the monomial step-M relation, rather than use Bernoulli polynomials.
    mu=[]
    for e in range(D+1):
        boundary=-sum(c[r]*Q(r)**(e+1) for r in range(1,M))
        lower=sum(comb(e+1,j)*Q(M)**(e+1-j)*mu[j] for j in range(e))
        mu.append((boundary-lower)/((e+1)*M))
    return tuple(mu)
def hermite(M,c,p):
    mu=moments(M,tuple(c),2*(len(p)-1))
    return sum(x*(2*j+1)*(-1)**j*mu[2*j] for j,x in enumerate(p))
def hyper(alpha,T):
    a=[Q(1)]
    for n in range(T):a.append(a[-1]*((n+1)**2-alpha**2)/(2*(n+1)*(2*n+3)))
    return a
def seed(M,c,T):
    A=hyper(Q(0),T);out=[Q(0)]*(T+1)
    for r in range(1,M):
        b=hyper(Q(r,M),T)
        for n in range(T+1):out[n]-=c[r]*Q(r,M)*sum(A[n-j]*b[j] for j in range(n+1))
    return out
def valuation(x,p):
    if not x:return 10**9
    a,b=abs(x.numerator),x.denominator;v=0
    while a%p==0:a//=p;v+=1
    while b%p==0:b//=p;v-=1
    return v
def ell(x,p):
    v=0
    while x>=p:x//=p;v+=1
    return v
def antidifference(M,p):
    # Independent triangular solution of G(x+M)-G(x)=p(x), constant set to zero.
    rem=clean(p);G=[Q(0)]*(len(rem)+1)
    while rem!=[0]:
        n=len(rem)-1;v=rem[-1]/((n+1)*M)
        mon=[Q(0)]*(n+1)+[v];G=plus(G,mon)
        rem=plus(rem,scale(plus(translate(mon,M),scale(mon,-1)),-1))
    return clean(G)
def pole_primitive(M,k,x):
    return (sum(Q(1,(x+M*j)**2) for j in range(k))-sum(Q(1,(x-M*j)**2) for j in range(1,k+1)))/2
@lru_cache(None)
def harmonic(M,c,k):return sum(Q(c[n%M],n*n) for n in range(1,M*k+1))
def cut(a,T):return (list(a)+[Q(0)]*(T+1))[:T+1]
def smul(a,b,T):return cut(times(a,b),T)
def squot(a,b,T):
    assert b[0]
    q=[]
    for n in range(T+1):q.append(((a[n] if n<len(a) else 0)-sum(b[j]*q[n-j] for j in range(1,min(n,len(b)-1)+1)))/b[0])
    return q
def expseries(a,T):return [Q(a)**n/factorial(n) for n in range(T+1)]
def determinant(a):
    a=[list(r) for r in a];v=Q(1)
    for j in range(len(a)):
        k=next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None:return Q(0)
        if k!=j:a[k],a[j]=a[j],a[k];v=-v
        v*=a[j][j]
        for k in range(j+1,len(a)):
            t=a[k][j]/a[j][j]
            for i in range(j+1,len(a)):a[k][i]-=t*a[j][i]
    return v
def actual(M,c,N,h,d,square=False):
    P=times([0]*d+[1],power(grid(M,N),5));E=[Q(1)]
    for k in range(N+1,N+h+1):E=times(E,[(M*k)**2,1])
    A=[];B=[]
    for i in range(h):
        aa=[];bb=[]
        for j in range(h):
            num=times(P,times(grid(M,i),grid(M,j))) if square else [0]*(i+j)+P
            quo,rem=divide(num,E);res=[]
            for k in range(N+1,N+h+1):
                s=-(M*k)**2;res.append(value(rem,s)/value(deriv(E),s))
            val=hermite(M,c,quo)-sum(v*harmonic(M,tuple(c),k) for k,v in zip(range(N+1,N+h+1),res))
            aa.append(val);bb.append(sum(res))
            # Integer Newton expansion independently reconstructed from monic quotient.
            todo=quo[:];coeff=[]
            while todo!=[0]:
                n=len(todo)-1;a=todo[-1];coeff.append((n,a));todo=plus(todo,scale(grid(M,n),-a))
            check('integer_Newton_coefficients',all(v.denominator==1 for _,v in coeff))
            T=len(quo)-1;ss=seed(M,c,T)
            via=sum(v*M**(2*n)*factorial(2*n+1)*ss[n] for n,v in coeff)
            check('actual_quotient_seed_interface',via==hermite(M,c,quo))
        A.append(aa);B.append(bb)
    return A,B

for M in range(3,12):
    for n in range(10):
        f=central(M,n);rhs=[Q(0)]
        for j in range(n+1):rhs=plus(rhs,scale(newton_x(M,j),(-1)**(n-j)*M**(2*(n-j))*factorial(n-j)**2*comb(2*n+1,2*j)))
        check('derivative_Newton_identity',deriv(f)==rhs)
        check('central_difference_including_n0',plus(translate(f,M),scale(translate(f,-M),-1))==scale(newton_x(M,n),2*M*(2*n+1)))
        for k in range(n+1):check('central_node_derivative_values',value(deriv(f),M*k)==(-1)**(n-k)*M**(2*n)*factorial(n-k)*factorial(n+k))
    for r in range(1,(M+1)//2):
        c=[0]*M;c[r]=1;c[M-r]=-1;c=tuple(c);ss=seed(M,c,9)
        mu=moments(M,c,20)
        check('odd_moments_zero',all(mu[j]==0 for j in range(1,20,2)))
        for n in range(10):
            check('seed_vs_step_relation_moments',ss[n]*M**(2*n)*factorial(2*n+1)==hermite(M,c,grid(M,n)))
            for p in (2,3,5,7,11,13):
                if M%p:check('good_prime_seed_bound',valuation(ss[n],p)>=-2*ell(2*n+1,p))
        for e in range(10):
            target=[Q(0)]*(2*e)+[Q((2*e+1)*(-1)**e)];G=antidifference(M,target)
            check('polynomial_antidifference',plus(translate(G,M),scale(G,-1))==target)
            check('polynomial_boundary_original_functional',-sum(c[k]*value(G,k) for k in range(1,M))==hermite(M,c,[0]*e+[1]))
        for k in range(7):
            check('pole_boundary_sign_and_k0',sum(c[a]*pole_primitive(M,k,a) for a in range(1,M))==harmonic(M,c,k))
            for a in range(1,M):
                lhs=pole_primitive(M,k,a+M)-pole_primitive(M,k,a)
                rhs=(Q(1,(a-M*k)**2)+Q(1,(a+M*k)**2))/2-Q(1,a*a)
                check('pointwise_rational_antidifference',lhs==rhs)
        # Ramification checked in u=log w, distinct from the author's w-1 expansion.
        T=14;em=expseries(M,T+2);N=[sum(c[a]*Q(a)**j/factorial(j) for a in range(1,M)) for j in range(T+3)]
        numer=scale(smul(smul(em,N,T+2),[0,1],T+2),-2*M)
        den=smul(smul(plus(em,[-1]),plus(em,[-1]),T+2),plus(em,[1]),T+2)
        check('ramified_zero_orders',numer[:2]==[0,0] and den[:2]==[0,0] and den[2]!=0)
        rhs=squot(numer[2:],den[2:],T);z=plus([2],scale(plus(expseries(M,T),expseries(-M,T)),-1))
        lhs=[Q(0)]*(T+1);zn=[Q(1)]
        for n in range(T//2+1):lhs=plus(lhs,scale(zn,ss[n]));zn=smul(zn,z,T)
        check('algebraic_log_identity_in_log_coordinate',cut(lhs,T)==rhs)
        check('no_odd_log_coordinate_terms',all(rhs[j]==0 for j in range(1,T+1,2)))

# Valuation floor digits are checked independently, including p=2.
for p in (2,3,5,7,11):
    for j in range(100):
        v=valuation(Q(factorial(2*j+1),factorial(j)**2),p)
        check('factorial_digit_valuation_bound',0<=v<=ell(2*j+1,p))

# Symbolic polynomial reduction in z and w proves the explicit system denominators.
def bpadd(a,b):
    d=dict(a)
    for k,v in b.items():d[k]=d.get(k,0)+v
    return {k:v for k,v in d.items() if v}
def bpmul(a,b):
    d={}
    for (i,j),u in a.items():
        for (k,l),v in b.items():d[(i+k,j+l)]=d.get((i+k,j+l),0)+u*v
    return {k:v for k,v in d.items() if v}
def reduce_w(a,M):
    a=dict(a)
    while any(w>=2*M for z,w in a):
        z,w=next(k for k in a if k[1]>=2*M);v=a.pop((z,w))
        a=bpadd(a,{(z,w-M):2*v,(z+1,w-M):-v,(z,w-2*M):-v})
    return a
for M in range(3,18):
    delta={(0,M):2,(1,0):1,(0,0):-2}
    check('algebraic_delta_square',reduce_w(bpadd(bpmul(delta,delta),{(2,0):-1,(1,0):4}),M)=={})
    check('algebraic_rational_factor_inverse',reduce_w(bpadd(bpmul({(0,M):1,(0,0):1},{(0,0):3,(1,0):-1,(0,M):-1}),{(0,0):-4,(1,0):1}),M)=={})
    for k in range(2*M):check('four_M_system_derivative_degree',all(w<2*M for z,w in reduce_w(bpmul({(0,k):1},delta),M)))

# Orbit residues: arbitrary finite inputs and their exact finite-support antiderivatives.
for n in range(1,35):
    source={k:Q((k*k+3*k+7)%13-6,1+(k%4)) for k in range(-n,n+1)}
    residue=sum(source.values());target=dict(source);target[0]-=residue
    primitive={};running=Q(0)
    for k in range(-n,n+1):
        # Δ e_j=e_(j-1)-e_j; coefficients satisfy target[k]=g[k+1]-g[k].
        primitive[k]=running;running+=target[k]
    primitive[n+1]=running
    check('orbit_residue_vanishes',running==0)
    check('finite_support_shift_reconstruction',all(primitive.get(k+1,0)-primitive.get(k,0)==target.get(k,0) for k in range(-n-1,n+2)))

for M in (3,4,5):
    c=tuple([0,1]+[0]*(M-3)+[-1])
    for N in (0,1):
        for h in range(1,5):
            for d in (0,1):
                for square in (False,True):
                    A,B=actual(M,c,N,h,d,square)
                    check('period_coefficient_nonsingular',determinant(B)!=0)
                    for r in (2,3):
                        L=M*r;cc=tuple(r*r*c[k//r] if k%r==0 else 0 for k in range(L))
                        AA,BB=actual(L,cc,N,h,d,square)
                        for i in range(h):
                            for j in range(h):
                                e=2*(d+5*N-h+i+j+1);factor=Q(r)**e
                                check('full_pencil_A_scaling',AA[i][j]==factor*A[i][j])
                                check('full_pencil_B_scaling',BB[i][j]==factor*B[i][j])
                                check('normalized_pencil_exact_equality',AA[i][j]/Q(L*h)**e==A[i][j]/Q(M*h)**e and BB[i][j]/Q(L*h)**e==B[i][j]/Q(M*h)**e)
                        for X in (Q(0),Q(1),Q(-2,3)):
                            D=determinant([[A[i][j]+X*B[i][j] for j in range(h)] for i in range(h)])
                            DD=determinant([[AA[i][j]+X*BB[i][j] for j in range(h)] for i in range(h)])
                            check('whole_pencil_determinant_scaling',DD==Q(r)**(2*h*(d+5*N))*D)
                            if D:
                                for p in (2,3,5):check('finite_place_determinant_fee',valuation(DD,p)-valuation(D,p)==2*h*(d+5*N)*valuation(Q(r),p))
                        for k in range(5):check('lift_harmonic_exact_period_boundary',harmonic(L,cc,k)==harmonic(M,c,k))

# Primitive-conductor scope witness and finite scalar lift frequency arithmetic.
lifted=(0,0,4,0,-4,0)
check('imprimitive_clearing_counterexample',hermite(6,lifted,[1])==Q(4,3))
for M in range(3,9):
    directions=[]
    for r in range(1,(M+1)//2):
        cc=[0]*M;cc[r]=1;cc[M-r]=-1;directions.append(tuple(cc))
    if M==5:directions.append((0,4,-27,27,-4))
    D=[Q(1)]
    for r in range(1,M):D=times(D,power([r,M],2))
    for cc in directions:
        P=[Q(0)]
        for r in range(1,M):
            quotient,remainder=divide(D,power([r,M],2));assert remainder==[0]
            P=plus(P,scale(quotient,cc[r]))
        check('tail_step_rational_nonzero',P!=[0])
        for k in range(9):
            h0=harmonic(M,cc,k);h1=harmonic(M,cc,k+1);h2=harmonic(M,cc,k+2)
            check('tail_rational_step',value(P,k)==value(D,k)*(h1-h0))
            check('tail_homogeneous_order_two',value(P,k)*value(D,k+1)*(h2-h1)-value(P,k+1)*value(D,k)*(h1-h0)==0)
cc=(0,4,-27,27,-4)
check('tail_zero_leading_coefficient_witness',harmonic(5,cc,1)==0 and harmonic(5,cc,2)!=0)
A,B=actual(5,cc,0,1,0)
AA,BB=actual(10,tuple(4*cc[k//2] if k%2==0 else 0 for k in range(10)),0,1,0)
check('exact_singular_pencil_branch',A==AA==[[Q(0)]] and B==BB==[[Q(1)]] )
for rates in ((1,2),(2,3),(1,2,4),(2,4,6),(3,5,7),(4,6)):
    R=lcm(*rates);rmax=max(rates)
    for a in range(1,8):
        freqs=[Q(a*R,r) for r in rates]
        check('mixed_lift_unique_slowest_frequency',min(freqs)==a*R//rmax and freqs.count(min(freqs))==1)
        check('mixed_lift_common_conductor_integrality',all(f.denominator==1 for f in freqs))

print(json.dumps({'status':'passed','exact_counts':dict(counts),'total_counted_checks':sum(counts.values()),
 'independent_method':'Step-M triangular moments; no author code or Bernoulli routine; exact Fraction polynomial, log-coordinate series and algebraic-ring calculations.',
 'finite_QA_only':True,'real_period_numerics':False,'floating_proof_steps':False,
 'scope_witness':{'original_M':3,'pure_lift_r':2,'new_period_L':6,'lifted_m0':'4/3','consequence':'The primitive-conductor clearing formula cannot be reapplied to arbitrary lifted directions.'}},ensure_ascii=False,indent=2))
