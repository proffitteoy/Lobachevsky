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
@lru_cache(None)
def harmonic(M,c,k):return sum(Q(c[n%M],n*n) for n in range(1,M*k+1))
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

# The functions below and all checks are independently written for this audit.
# Earlier helper functions belong to this same auditor; no author code is imported.
@lru_cache(None)
def PE(M,N,J):
    P=power(grid(M,N),5);E=[Q(1)]
    for j in range(N+1,J+1):E=times(E,[(M*j)**2,1])
    return tuple(P),tuple(E)
@lru_cache(None)
def raw_pair(M,c,N,J,e):
    P,E=PE(M,N,J);num=[0]*e+list(P);q,rem=divide(num,E)
    const=hermite(M,c,q);coeff=Q(0)
    for j in range(N+1,J+1):
        s=-(M*j)**2;b=value(rem,s)/value(deriv(E),s)
        const-=b*harmonic(M,c,j);coeff+=b
    return ((-1)**e*const,(-1)**e*coeff)
def F_pair(M,c,N,J,p):
    ans=[Q(0),Q(0)]
    for e in range((len(p)+1)//2):
        if p[2*e]:
            a,b=raw_pair(M,c,N,J,e);ans[0]+=p[2*e]*a;ans[1]+=p[2*e]*b
    return tuple(ans)
def negsquare(p):
    out=[Q(0)]*(2*len(p)-1)
    for e,v in enumerate(p):out[2*e]=(-1)**e*v
    return out
@lru_cache(None)
def ab(M,N,J):
    am=times([0]*4+[1],times(power([-M*(N+1),1],6),[M*J,1]))
    ap=times([0]*4+[1],times(power([M*(N+1),1],6),[-M*J,1]))
    return tuple(am),tuple(ap)
def pearson(M,N,J,p):
    am,ap=ab(M,N,J)
    return plus(times(am,p),scale(times(ap,translate(p,M)),-1))
def sources(M,c,N,J):
    P,E=PE(M,N,J);P=negsquare(P);E=negsquare(E)
    values=[];ders=[]
    for k in range(1,M):
        a,b=value(P,k),value(E,k)
        values.append(c[k]*a/b)
        ders.append(c[k]*(value(deriv(P),k)*b-a*value(deriv(E),k))/b**2)
    return values+ders
def source_from_state(M,N,J,p,Y):
    a=times(ab(M,N,J)[0],p);ad=deriv(a)
    return sum((value(a,k)+k*value(ad,k))*Y[4+k]+k*value(a,k)*Y[M+3+k] for k in range(1,M))
def state_pair(M,c,N,J):
    pairs=[raw_pair(M,c,N,J,e) for e in range(5)];src=sources(M,c,N,J)
    return [a for a,b in pairs]+src,[b for a,b in pairs]+[Q(0)]*len(src)
def extend(M,N,J,Y,R):
    assert J<6*N+6
    u=list(Y[:5])
    while len(u)<=R:
        n=len(u)-5;P=pearson(M,N,J,[0]*(2*n)+[1]);kappa=-2*M*(6*N+6+n-J)
        check('leading_coefficient_during_reconstruction',len(P)==2*n+11 and P[-1]==kappa)
        u.append((source_from_state(M,N,J,[0]*(2*n)+[1],Y)-sum(P[2*j]*u[j] for j in range(len(u))))/kappa)
    return u
def step_N(M,N,J,Y):
    assert J>=N+2
    full=extend(M,N,J,Y,10);b=M*(N+1);g=power([b*b,0,-1],6)
    out=[sum(g[2*l]*full[e+l] for l in range(7)) for e in range(5)]
    out.extend(value(g,k)*Y[4+k] for k in range(1,M))
    out.extend(value(deriv(g),k)*Y[4+k]+value(g,k)*Y[M+3+k] for k in range(1,M))
    return out
def step_J(M,N,J,Y):
    assert J>N
    a,b=M*(J+1),M*(N+1);out=[Q(0)]*5
    out.extend(Y[4+k]/(a*a-k*k) for k in range(1,M))
    out.extend(Y[M+3+k]/(a*a-k*k)+2*k*Y[4+k]/(a*a-k*k)**2 for k in range(1,M))
    p=pearson(M,N,J+1,[1]);D=value(p,a)
    check('Geronimus_denominator_exact_value',D==2*a**5*(a-b)**6 and D>0)
    quotient,rem=divide(plus(p,[-D]),[a*a,0,-1])
    check('Geronimus_integer_even_quotient',rem==[0] and len(quotient)<=9 and all(x.denominator==1 for x in quotient) and all(quotient[i]==0 for i in range(1,len(quotient),2)))
    out[0]=(source_from_state(M,N,J+1,[1],out)-sum(quotient[2*j]*Y[j] for j in range((len(quotient)+1)//2)))/D
    for e in range(1,5):out[e]=a*a*out[e-1]-Y[e-1]
    return out
def falling(M,n):
    p=[Q(1)]
    for j in range(n):p=times(p,[-M*j,1])
    return p
def falling_coeff(M,p):
    p=clean(p);coeff=[Q(0)]*len(p)
    while p!=[0]:
        j=len(p)-1;v=p[-1];coeff[j]+=v;p=plus(p,scale(falling(M,j),-v))
    return coeff
def make_seed(M,c):
    H=harmonic(M,c,1);out=[]
    for e in range(5):
        correction=sum(Q(-M*M)**(e-1-l)*hermite(M,c,[0]*l+[1]) for l in range(e))
        out.append(-M**(2*e)*H+(-1)**e*correction)
    v=[Q(c[k],M*M-k*k) for k in range(1,M)]
    z=[Q(2*k*c[k],(M*M-k*k)**2) for k in range(1,M)]
    return out+v+z,[Q(M)**(2*e) for e in range(5)]+[Q(0)]*(2*M-2)

# Meromorphic rational identity in x=-iy, with the w shift factor included.
for M in range(3,9):
    for n in range(7):
        D=negsquare(grid(M,n));Ds=translate(D,M)
        left=times(Ds,times([-M*n,1],[M,1]))
        right=times(D,times([0,1],[M*(n+1),1]))
        check('square_grid_shift_n0_included',left==right)
    for N in range(3):
        for J in range(N+1,N+5):
            P,E=PE(M,N,J);P,E=negsquare(P),negsquare(E);am,ap=ab(M,N,J)
            # A_-(x+M) r(x+M)(x+M)=x A_+(x)r(x).
            left=times(times(times(translate(am,M),translate(P,M)),E),[M,1])
            right=times(times(times(ap,P),translate(E,M)),[0,1])
            check('rational_Pearson_shift_cross_multiplication',left==right)
            for j in range(N+1,J):
                for u in (M*j,-M*(j+1)):
                    P0,E0=PE(M,N,J)
                    bj=value(P0,-u*u)/value(deriv(E0),-u*u)
                    bn=value(P0,-(u+M)**2)/value(deriv(E0),-(u+M)**2)
                    check('signed_node_period_balance',bn*value(am,u+M)==bj*value(ap,u))
            check('period_balance_four_boundaries',value(ap,M*J)==value(ap,-M*(N+1))==value(am,M*(N+1))==value(am,-M*J)==0)

# Local complex residue/orientation calculation over Gaussian rationals.
def cmul(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def cscale(a,s):return (a[0]*s,a[1]*s)
def cadd(a,b):return (a[0]+b[0],a[1]+b[1])
def cpow(a,n):
    v=(Q(1),Q(0))
    for _ in range(n):v=cmul(v,a)
    return v
I=(Q(0),Q(1));minusI=(Q(0),Q(-1))
for k in range(1,12):
    # w=-yH' with H principal part -i/z (s=pi=c=1 formal units).
    check('double_pole_H_to_w_sign',cscale(cmul((0,k),I),-1)==(Q(k),Q(0)))
    for n in range(15):
        # U(y)=-i(-iy)^n, the pullback of A_- r p monomials.
        coefficient=cmul(minusI,cpow(minusI,n))
        U=cmul(coefficient,cpow((0,k),n))
        Up=(Q(0),Q(0)) if n==0 else cscale(cmul(coefficient,cpow((0,k),n-1)),n)
        residue=cadd(cscale(Up,k),cmul(minusI,U))
        check('half_axis_positive_rectangle_source_sign',cmul(I,residue)==(Q(0),Q(-(n+1)*k**n)))

for M in range(3,9):
    for a in range(1,(M+1)//2):
        c=[0]*M;c[a]=1;c[M-a]=-1;c=tuple(c)
        check('initial_chart_constant_and_X',make_seed(M,c)==state_pair(M,c,0,1))
        for N in range(3):
            for h in (1,2,4):
                J=N+h;Y0,YX=state_pair(M,c,N,J)
                for n in range(9):
                    p=[0]*n+[1];lhs=F_pair(M,c,N,J,pearson(M,N,J,p))
                    rhs=source_from_state(M,N,J,p,Y0)
                    check('sourced_Pearson_constant',lhs[0]==rhs)
                    check('sourced_Pearson_formal_X',lhs[1]==0)
                for Y,which in ((Y0,0),(YX,1)):
                    full=extend(M,N,J,Y,12)
                    for e in range(5,13):check('five_even_moments_reconstruct_actual',full[e]==raw_pair(M,c,N,J,e)[which])
                    target=state_pair(M,c,N,J+1)[which]
                    check('Geronimus_actual_constant_or_X',step_J(M,N,J,Y)==target)
                    if h>=2:check('Christoffel_actual_constant_or_X',step_N(M,N,J,Y)==state_pair(M,c,N+1,J)[which])

# Fixed-width degree relation, including n=0 and precise leading coefficient.
for M in (3,5,7):
    c=tuple([0,1]+[0]*(M-3)+[-1]);chi=[Q(1)]
    for k in range(1,M):chi=times(chi,power([-k,1],2))
    for N,J in ((0,1),(1,4),(2,7)):
        for n in range(7):
            psi=falling(M,n);p=times(chi,psi);L=pearson(M,N,J,p);coeff=falling_coeff(M,L);s=2*M+9
            check('falling_shift_identity',translate(psi,M)==plus(psi,scale(falling(M,n-1),n*M)) if n else translate(psi,M)==psi)
            check('falling_degree_width',len(coeff)==n+s and all(x==0 for x in coeff[:max(n-1,0)]))
            check('falling_highest_coefficient',coeff[-1]==M*(2*J-12*N-2*M-10-n))
            check('source_annihilated_by_double_zeros',F_pair(M,c,N,J,L)==(Q(0),Q(0)))

# Every free-state column is tested against each integer denominator certificate.
for M in (3,4,6,8):
    D=2*M+3
    for N,J in ((0,2),(1,5),(2,8)):
        dn=1
        for n in range(6):dn*=2*M*(6*N+6+n-J)
        a,b=M*(J+1),M*(N+1);dj=2*a**5*(a-b)**6
        for k in range(1,M):dj*=(a*a-k*k)**2
        for col in range(D):
            Y=[Q(j==col) for j in range(D)]
            check('whole_N_matrix_denominator',all((dn*v).denominator==1 for v in step_N(M,N,J,Y)))
            check('whole_J_matrix_denominator',all((dj*v).denominator==1 for v in step_J(M,N,J,Y)))

# First period index, divided-difference sign, and the genuine cone resonance.
for M in (3,5,8):
    for N in range(4):
        for J in range(N+1,6*N+10):
            P,E=PE(M,N,J);star=max(0,J-6*N-1)
            coeff=[]
            for e in range(star+1):
                coeff.append((-1)**e*sum(value(P,-(M*j)**2)*Q(-(M*j)**2)**e/value(deriv(E),-(M*j)**2) for j in range(N+1,J+1)))
            check('earliest_formal_period_index',all(v==0 for v in coeff[:star]) and coeff[star]!=0)
            if J>=6*N+1:check('first_period_unit_coefficient',coeff[star]==(-1)**star)
            else:check('divided_difference_derivative_sign',coeff[0]*(-1)**(6*N-J+1)>0)
            if J>=6*N+6:check('kappa_zero_matches_first_hidden_period',star>=5 and -2*M*(6*N+6+(star-5)-J)==0)

# Canonical paths and an alternative valid order agree on the actual states.
for M in (3,5):
    c=tuple([0,1]+[0]*(M-3)+[-1])
    for Ntarget in range(4):
        for h in (1,3,5):
            Jtarget=Ntarget+h
            if Jtarget>=6*Ntarget+6:continue
            states=make_seed(M,c);N,J=0,1;den=1
            while N<Ntarget:
                check('safe_path_J_before_N',J==N+1 and J+1<6*N+6)
                states=tuple(step_J(M,N,J,Y) for Y in states);J+=1
                states=tuple(step_N(M,N,J,Y) for Y in states);N+=1
            while J<Jtarget:states=tuple(step_J(M,N,J,Y) for Y in states);J+=1
            check('canonical_path_actual_state',states==state_pair(M,c,N,J))
            for d in (0,1,4):
                R=d+2*h-2;full=extend(M,N,J,states[0],R)
                A=[[(-1)**(d+i+j)*full[d+i+j] for j in range(h)] for i in range(h)]
                B=[[(-1)**(d+i+j)*raw_pair(M,c,N,J,d+i+j)[0] for j in range(h)] for i in range(h)]
                check('paid_degree_actual_matrix',A==B)
                check('paid_degree_actual_determinant',determinant(A)==determinant(B))
            if J>=N+2 and J+1<6*N+6:
                for Y in states:
                    nfirst=step_J(M,N+1,J,step_N(M,N,J,Y))
                    jfirst=step_N(M,N,J+1,step_J(M,N,J,Y))
                    check('two_legal_paths_on_actual_state',nfirst==jfirst)

# Explicit pole-free boundary and initial/degree clearing certificates.
for M in (3,4,6):
    c=(0,1,-1) if M==3 else ((0,1,0,-1) if M==4 else (0,1,1,0,-1,-1))
    Htilde=M if M in (3,4) else 1
    C0=Htilde*lcm(*range(1,M+1))**2
    for k in range(1,M):C0*=(M*M-k*k)**2
    for Y in make_seed(M,c):check('initial_chart_integer_clearing',all((C0*v).denominator==1 for v in Y))
    for N in range(3):
        a=M*(N+1)
        check('pole_free_Geronimus_denominator_zero',value(pearson(M,N,N+1,[1]),a)==0)
    for N,J in ((0,5),(1,8),(2,12)):
        D=2*M+3
        for col in range(D):
            Y=[Q(j==col) for j in range(D)]
            for R in (4,5,7,12):
                delta=1
                for n in range(max(R-5,-1)+1):delta*=2*M*(6*N+6+n-J)
                u=extend(M,N,J,Y,R)
                check('whole_degree_reconstruction_denominator',all((delta*v).denominator==1 for v in u[:R+1]))

print(json.dumps({'status':'passed','exact_counts':dict(counts),'total_counted_checks':sum(counts.values()),
 'independent_method':'Auditor-owned step-M moment recurrence, cancelled P/E rational entries, polynomial-quotient source derivatives, Gaussian-rational residue orientation, exact free-state transfer columns and period-mode coefficients.',
 'author_code_imported':False,'Bernoulli_routine_used':False,'period_numerics':False,'floating_proof_steps':False,
 'finite_QA_only':True},ensure_ascii=False,indent=2))
