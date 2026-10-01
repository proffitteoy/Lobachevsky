#!/usr/bin/env python3
"""Independent exact QA for relative scaling, support, dominance and Schur costs.
No imports of author code; no unknown periods or floating eigenvalues evaluated.
"""
from fractions import Fraction as Q
from math import factorial, comb, gcd, prod
from itertools import combinations
from collections import Counter
import json
C=Counter()

def trimp(a):
    while len(a)>1 and not a[-1]:a.pop()
    return a

def pmul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return trimp(r)

def peval(a,x):
    r=Q(0)
    for v in reversed(a):r=r*x+v
    return r

def qdiv(a,b):
    # Reverse-series quotient, independently authored for these audits.
    a=trimp(a[:]);b=trimp(b[:])
    if len(a)<len(b):return [Q(0)],a
    n=len(a)-len(b);ar=a[::-1];br=b[::-1];iv=[1/Q(br[0])]
    for i in range(1,n+1):iv.append(-sum((br[j]*iv[i-j] for j in range(1,min(i,len(br)-1)+1)),Q(0))/br[0])
    qr=[sum((ar[j]*iv[i-j] for j in range(i+1)),Q(0)) for i in range(n+1)]
    out=qr[::-1];rem=a[:];qb=pmul(out,b)
    for i,x in enumerate(qb):rem[i]-=x
    rem=trimp(rem);assert rem==[0] or len(rem)<len(b)
    return trimp(out),rem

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
        k=next(i for i in range(j,n) if a[i][j]);a[k],a[j]=a[j],a[k]
        p=a[j][j];a[j]=[v/p for v in a[j]]
        for i in range(n):
            if i!=j:
                p=a[i][j];a[i]=[v-p*w for v,w in zip(a[i],a[j])]
    return [r[n:] for r in a]

def mm(a,b):return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]
def tp(a):return list(map(list,zip(*a)))
def ms(a,c):return [[c*x for x in row] for row in a]
def ma(a,b,c=1):return [[x+c*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def vand(a):return prod((y-x for x,y in combinations(a,2)),start=Q(1))
def gram(xs,ws,h):return [[sum((w*x**(i+j) for x,w in zip(xs,ws)),Q(0)) for j in range(h)] for i in range(h)]
def psd(a):
    return all(det([[a[i][j] for j in S] for i in S])>=0 for r in range(1,len(a)+1) for S in combinations(range(len(a)),r))
def vp(q,p):
    q=Q(q)
    if not q:return None
    n,d=abs(q.numerator),q.denominator;r=0
    while n%p==0:n//=p;r+=1
    while d%p==0:d//=p;r-=1
    return r

# Exact trigonometric/rational certificates and Jensen variance.
assert Q(41,18)**2>5
assert Q(5)-Q(49,18)==Q(41,18)
assert 4<5 and Q(7,8)>Q(81,100)
assert 4*Q(1,5)**2+Q(4,5)**2==Q(4,5)
assert Q(6,7)*(1+Q(1,10))==Q(33,35)<1
assert Q(5,9)*(1+Q(2,5))==Q(7,9)<1
ratio=Q(3,2)*Q(132,35)**22/Q(2**32*5**5)
assert ratio==Q(15694875837511107032853175326421948416,29130436842016786701977252960205078125)<Q(3,5)
assert -Q(14,9)+Q(8,5)-Q(4,3)==-Q(58,45)
# Midpoint integral bounds for log(3/2), log(5/3), log2.
for b,target in [(Q(3,2),Q(2,5)),(Q(5,3),Q(1,2)),(Q(2),Q(2,3))]:
    assert (b-1)/((b+1)/2)==target
C['elementary_uniform_exponent_certificates']=11

for N in range(0,7):
    for h in range(1,8):
        J=N+h
        for d in (0,1,3,6):
            for k in range(N+1,J+1):
                z=Q(k,h);u=-z*z
                direct=abs(u**d*prod(((u+Q(l*l,h*h))**5 for l in range(1,N+1)),start=Q(1))
                    *prod((u+Q(l*l,h*h) for l in range(N+1,J+1) if l!=k),start=Q(1)))
                formula=Q(1,2)*Q(k)**(2*d-6)*Q(factorial(k+N),factorial(k-N-1))**4
                formula*=factorial(J-k)*factorial(J+k)/Q(h)**(2*(d+5*N+h-1))
                assert direct==formula
                C['relative_denominator_factorial_endpoints']+=1
                for M in (3,4,8,12,15,30):
                    s=-(M*k)**2
                    raw=abs(Q(s)**d*prod((Q(s+(M*l)**2)**5 for l in range(1,N+1)),start=Q(1))
                       *prod((Q(s+(M*l)**2) for l in range(N+1,J+1) if l!=k),start=Q(1)))
                    assert raw==direct*Q(M*h)**(2*(d+5*N+h-1))
                    C['relative_denominator_Mh_scale']+=1

# Exact continuous numerator change of variables, including its cancelling scale.
for M in (3,5,12):
    for N in (0,1,3):
        for h in (1,2,4):
            J=N+h
            for d in (0,2,5):
                for k in range(N+1,J+1):
                    for x in (Q(1,4),Q(1),Q(5,2)):
                        c=M*h;t=(c*x)**2;s=-(M*k)**2;z=Q(k,h)
                        P=t**d*prod(((t+(M*l)**2)**5 for l in range(1,N+1)),start=Q(1))
                        E=prod((t+(M*l)**2 for l in range(N+1,J+1)),start=Q(1))
                        # General rational w(y), so the Jacobian identity is exact.
                        w=1/(1+c*x)
                        raw=P*E/(t-s)**2*c*w
                        scaled=Q(c)**(2*(d+5*N+h-1))*(w/c)*x**(2*d)
                        scaled*=prod(((x*x+Q(l*l,h*h))**4 for l in range(1,N+1)),start=Q(1))
                        scaled*=prod((x*x+Q(l*l,h*h) for l in range(1,J+1)),start=Q(1))/(x*x+z*z)**2
                        assert raw==scaled
                        C['continuous_numerator_Jacobian_Mh_scale']+=1

# Exact relative-coordinate trace bound with arbitrary signed finite quadratures.
for h in range(1,6):
    for N in (0,1,3):
        nodes=[Q(-k*k,4) for k in range(N+1,N+h+1)]
        E=[Q(1)]
        for s in nodes:E=pmul(E,[-s,1])
        cp=[qdiv(E,[-s,1])[0] for s in nodes]
        for d in (0,1,2):
            def P(x):return x**d*prod(((x+Q(l*l,4))**5 for l in range(1,N+1)),start=Q(1))
            beta=[P(s)/prod((s-t for t in nodes if t!=s),start=Q(1)) for s in nodes]
            diag=[abs(P(s)*prod((s-t for t in nodes if t!=s),start=Q(1))) for s in nodes]
            Bab=gram(nodes,list(map(abs,beta)),h)
            assert mm(mm(cp,Bab),tp(cp))==[[diag[i] if i==j else 0 for j in range(h)] for i in range(h)]
            C['absolute_node_congruence_to_D']+=1
            xs=[Q(i+1,3) for i in range(h+2)];rho=[Q((-1)**i*(i+1),i+2) for i in range(h+2)]
            weights=[r*P(x)/peval(E,x) for x,r in zip(xs,rho)]
            G=gram(xs,weights,h);Ga=gram(xs,list(map(abs,weights)),h)
            CG=mm(mm(cp,G),tp(cp));CGa=mm(mm(cp,Ga),tp(cp))
            for i,s in enumerate(nodes):
                diagdirect=sum((P(x)*peval(E,x)/(x-s)**2*abs(r) for x,r in zip(xs,rho)),Q(0))
                assert CGa[i][i]==diagdirect
                C['relative_diagonal_integral_identity']+=1
            bound=sum(CGa[i][i]/diag[i] for i in range(h))
            bd=[[bound*diag[i] if i==j else 0 for j in range(h)] for i in range(h)]
            assert psd(ma(bd,CG,-1)) and psd(ma(bd,CG,1))
            C['relative_trace_operator_bound_exact']+=1

# Primitive indices form a regular Galois action modulo sign.
Ms=(3,4,5,6,7,8,9,10,12,15,16,18,20,21,24,30,36,40,42)
for M in Ms:
    I=[b for b in range(1,(M+1)//2) if gcd(b,M)==1]
    action=lambda a,b:min(a*b%M,M-(a*b%M))
    for b in I:
        assert sorted(action(a,b) for a in I)==I
        C['regular_primitive_Galois_action']+=1
    for bits in range(1,1<<len(I)):
        support=[b for j,b in enumerate(I) if bits>>j&1]
        low=[a for a in I if min(action(a,b) for b in support)==1]
        assert len(low)==len(support)
        effective=[a for a in low if a!=1]
        assert len(effective)==len(support)-(1 in support)
        C['exact_low_frequency_and_designated_support_counts']+=1

# Finite-h determinant bounds retain the unknown period parameter explicitly.
for h in range(1,9):
    G=[[Q(1,i+j+1) for j in range(h)] for i in range(h)]
    trace=sum(G[i][i] for i in range(h));G=ms(G,1/trace)
    S=[[Q((-1)**i) if i==j else Q(0) for j in range(h)] for i in range(h)]
    for eps in (-1,1):
        for xi in (Q(1,10**12),Q(-2,3),Q(7,5)):
            a=abs(xi)/Q(2**(h+1));R=ms(G,eps*a);A=ma(R,S,-xi)
            E=ma(ms(G,a),[[abs(xi) if i==j else Q(0) for j in range(h)] for i in range(h)])
            rel=det(A)/((-xi)**h*det(S));eta=a/abs(xi)
            assert eta<Q(1,2) and (1-eta)**h<=rel<=(1+eta)**h and rel>0
            en=det(E)/abs(xi)**h
            assert 1<=en<=(1+eta)**h
            assert 1<=det(E)/abs(det(A))<=((1+eta)/(1-eta))**h
            C['period_dependent_finite_h_signed_dominance']+=1
        R=ms(G,eps*Q(1,7));E=ms(R,eps)
        assert abs(det(R))==det(E)>0
        C['zero_period_positive_branch']+=1

# General block Schur update and valuation audit.
def check_state(H,nodes,u,v):
    assert all((nodes[i]-nodes[j])*H[i][j]==u[i]*v[j]-v[i]*u[j]
               for i in range(len(H)) for j in range(len(H)))

def schur_update(H,nodes,u,v,B):
    R=[i for i in range(len(H)) if i not in B]
    T=[[H[i][j] for j in B] for i in B];D=det(T);assert D
    Z=mm([[H[i][j] for j in B] for i in R],inv(T)) if R else []
    new=[[H[i][j]-sum((Z[a][k]*H[B[k]][j] for k in range(len(B))),Q(0)) for j in R] for a,i in enumerate(R)]
    nu=[u[i]-sum((Z[a][k]*u[B[k]] for k in range(len(B))),Q(0)) for a,i in enumerate(R)]
    nv=[v[i]-sum((Z[a][k]*v[B[k]] for k in range(len(B))),Q(0)) for a,i in enumerate(R)]
    nx=[nodes[i] for i in R];check_state(new,nx,nu,nv)
    assert det(H)==D*det(new)
    return new,nx,nu,nv,D

def eliminate(H,nodes,u,v,label):
    original=det(H);ds=[];check_state(H,nodes,u,v)
    while H:
        i=next((i for i in range(len(H)) if H[i][i]),None)
        if i is None:
            B=next(([i,j] for i,j in combinations(range(len(H)),2) if H[i][j]),None)
            if B is None:
                assert original==0;C[label+'_singular_stop']+=1
                return Q(0),ds
        else:B=[i]
        H,nodes,u,v,d=schur_update(H,nodes,u,v,B);ds.append(d)
        C[label+('_one_by_one_pivot' if len(B)==1 else '_two_by_two_pivot')]+=1
    assert prod(ds,start=Q(1))==original
    C[label+'_complete_elimination']+=1
    return original,ds

for n in range(1,10):
    for mode in range(16):
        xs=[Q(-(i+2)**2,i+1) for i in range(n)]
        u=[x*x+(mode+1)*x+Q(1,3) for x in xs]
        v=[1+Q(mode%3,7)*x for x in xs]
        diag=[Q((i+2*mode)%7-3,i+1) for i in range(n)]
        if mode in (0,1,2):diag=[Q(0)]*n
        if mode==14:u=xs[:];v=[Q(1)]*n;diag=[Q(1)]*n
        if mode==15:u=[Q(0)]*n;v=[Q(1)]*n;diag=[Q(0)]*n
        H=[[diag[i] if i==j else (u[i]*v[j]-v[i]*u[j])/(xs[i]-xs[j]) for j in range(n)] for i in range(n)]
        # Test arbitrary invertible 2x2 blocks, even when diagonal pivots exist.
        pair=next((list(B) for B in combinations(range(n),2) if det([[H[i][j] for j in B] for i in B])),None)
        if pair:schur_update(H,xs,u,v,pair);C['arbitrary_invertible_two_block_update']+=1
        eliminate(H,xs,u,v,'general')

bern=[Q(1)]
for n in range(1,39):bern.append(-sum((comb(n+1,k)*bern[k] for k in range(n)),Q(0))/Q(n+1))
def bp(n,x):return sum((comb(n,k)*bern[k]*x**(n-k) for k in range(n+1)),Q(0))
primes=(2,3,5,7,11,13,17,19,23,29,31)
for M,c in [(3,[0,1,-1]),(4,[0,1,0,-1]),(6,[0,1,1,0,-1,-1])]:
    moments=[(-1)**(e+1)*M**(2*e)*sum((c[k]*bp(2*e+1,Q(k,M)) for k in range(M)),Q(0)) for e in range(19)]
    harmonic=[Q(0)]
    for k in range(1,7*M+1):harmonic.append(harmonic[-1]+Q(c[k%M],k*k))
    for N in (0,1,2):
        DN=[Q(1)]
        for k in range(1,N+1):DN=pmul(DN,[(M*k)**2,1])
        P5=[Q(1)]
        for _ in range(5):P5=pmul(P5,DN)
        for h in range(1,6):
            xs=[Q(-(M*k)**2) for k in range(N+1,N+h+1)];E=[Q(1)]
            for s in xs:E=pmul(E,[-s,1])
            for d in (0,1,3):
                P=[Q(0)]*d+P5;L=pmul(P,E);QQ=[Q(0)]*(len(L)-1)
                for n,l in enumerate(L):
                    for e in range(n):QQ[n-1-e]+=l*moments[e]
                u=[peval(QQ,s) for s in xs];v=[Q(1)]*h
                Qprime=[i*QQ[i] for i in range(1,len(QQ))] or [Q(0)]
                lpr=[peval(P,s)*prod((s-t for t in xs if t!=s),start=Q(1)) for s in xs]
                diag=[peval(Qprime,s)-lp*harmonic[M*k] for s,lp,k in zip(xs,lpr,range(N+1,N+h+1))]
                H=[[diag[i] if i==j else (u[i]-u[j])/(xs[i]-xs[j]) for j in range(h)] for i in range(h)]
                Bvals=[peval(P,s)/prod((s-t for t in xs if t!=s),start=Q(1)) for s in xs]
                A=[]
                for i in range(h):
                    row=[]
                    for j in range(h):
                        q,_=qdiv([Q(0)]*(i+j)+P,E)
                        row.append(sum((a*b for a,b in zip(q,moments)),Q(0))-
                            sum((b*s**(i+j)*harmonic[M*k] for b,s,k in zip(Bvals,xs,range(N+1,N+h+1))),Q(0)))
                    A.append(row)
                D,ds=eliminate(H,xs,u,v,'actual')
                delta=det(A);W=vand(xs)
                assert D==delta*W*W
                C['actual_schur_Vandermonde_determinant']+=1
                if delta:
                    for p in primes:
                        assert vp(delta,p)==sum(vp(z,p) for z in ds)-2*sum(vp(y-x,p) for x,y in combinations(xs,2))
                        C['actual_finite_place_pivot_valuation_identity']+=1
                else:assert D==0

print(json.dumps({'status':'passed','exact_counts':dict(sorted(C.items())),
 'total_counted_checks':sum(C.values()),'exponent_certificate_ratio':str(ratio),'support_conductors':list(Ms),
 'methods':['Independent product/factorial and Mh Jacobian calculations',
 'Primitive regular-action support enumeration',
 'Exact finite-h period-dependent determinant/envelope inequalities',
 'General nonconstant-generator and actual Bernoulli/Hermite Schur elimination, with finite-place valuation identities'],
 'limits':['Finite checks do not prove universal Laplace/Jensen limits.',
 'No actual real period or floating eigenvalue is evaluated.',
 'The original unproved exact-rate equality was corrected to the sufficient exponential upper bound in the audited revision.',
 'No new uniform pivot valuation invariant or cross-h closed recurrence is claimed.']},ensure_ascii=False,indent=2))
