"""Fixed k3,r2 symbolic proof identities. No primes, ranks, determinants or scans."""
import sympy as s, json, pathlib, time
start=time.time();X,Y,v,t,wplus,wminus=s.symbols('X Y v t wplus wminus')
k=3;r=2;n=4*k-r

def canonical(K):
    N=2*K;ans=[]
    for h in range(K+1):
        P=s.Poly(s.cancel((1-t)**(2*h)*s.chebyshevt(2*h,v/(1-t)))*s.jacobi(2*(K-h),4*h,0,2*t-1),v,t).as_expr().expand()
        for j in range(h):
            c=P.coeff(v,2*j).coeff(t,N-2*j);P=s.expand(P-c*ans[j])
        c=P.coeff(v,2*h).coeff(t,N-2*h);ans.append(s.expand(P/c))
    return [s.expand(P.subs({v:X-Y,t:X*Y})) for P in ans]

def remR(P):
    return s.expand(sum(c*(-1)**min(a,b)*X**(a-min(a,b))*Y**(b-min(a,b)) for (a,b),c in s.Poly(P,X,Y).terms()))
def quotient(P):
    f,rr=s.div(remR(P)-P,1+X*Y,X,Y);assert rr==0;return s.expand(f)
def DY(F):return s.expand(Y*(1-Y*Y)*s.diff(F,Y,2)+(1-2*Y*Y)*s.diff(F,Y))
def strips(K,h,eps):
    N=2*K;lam=N*(N+1);F=[Y**(N-2*h)]
    for a in range(1,r+1):
        prevprev=F[a-2] if a>=2 else 0
        F.append(s.expand(-(DY(F[a-1])+lam*Y*F[a-1]+(N-a+2)**2*prevprev)/s.Integer(a*(2*N-a+1))))
    G=[s.expand(F[a]-(Y*Y*F[a-2] if eps and a>=2 else 0)) for a in range(r+1)]
    q=[]
    for a in range(r+1):
        H=s.expand(G[a]+(q[a-1] if a else 0))
        q.append(s.cancel(-(H-H.subs(Y,0))/Y).expand())
    return q

data={};strip_count=0
for eps,K in [(0,k),(1,k-1)]:
    for h,P in enumerate(canonical(K)):
        if eps:P=s.expand((X*X-Y*Y)*P)
        f=quotient(P);q=strips(K,h,eps)
        for a in range(r+1):
            assert s.expand(q[a]-s.Poly(f,X).coeff_monomial(X**(2*k-1-a)))==0;strip_count+=1
        data[(eps,h)]=(f,q)

def Q(eps,h,a,j):
    if a<0 or j<0 or j>a:return s.Integer(0)
    exponent=2*k-2*eps-2*h-a-1+2*j
    if exponent<0:return s.Integer(0)
    return s.Poly(data[(eps,h)][1][a],Y).coeff_monomial(Y**exponent)

def Dshift(eps,h,hp):
    ans=0
    for m in range(r+1):
        T=0
        for d,w in enumerate([wplus,wplus+wminus,wminus]):
            total=r+d-2
            for a in range(max(0,total+1)):
                ap=total-a
                for j in range(a+1):
                    T+=w*Q(eps,h,a,j)*Q(eps,hp,ap,m-j)
        ans-=T/s.Integer(6*(h+hp+2*eps-m))
    return s.expand(ans)

def Eshift(eps,h,j):
    d=k-j
    if 2*d>r:return s.Integer(0)
    a=r-2*d-1;ans=0
    for m in range(r-2*d+1):
        ans-=(wplus*Q(eps,h,a,m)+wminus*Q(eps,h,a+1,m))/s.Integer(12*(k+h+eps-d-m))
    return s.expand(ans)

def functional(G,factor):
    assert s.Poly(G,Y).coeff_monomial(Y**n)==0
    return s.expand(sum(factor*c/s.Integer(b-n) for (b,),c in s.Poly(G,Y).terms()))
A=wplus+wminus*X*Y;dcount=ecount=0
for (eps,h),(f,q) in data.items():
    if h<(r+1 if eps==0 else max(0,r-1)):continue
    for (epsp,hp),(g,qg) in data.items():
        if epsp!=eps:continue
        G=s.Poly(s.expand((1+X*Y)*A*f*g),X).coeff_monomial(X**n)
        direct=functional(G,s.Rational(1,3))
        assert s.expand(direct-Dshift(eps,h,hp))==0;dcount+=1
    for j in range(1,k+1):
        G=s.Poly(s.expand(A*f*X**(2*j)),X).coeff_monomial(X**n)
        direct=functional(G,s.Rational(1,6))
        assert s.expand(direct-Eshift(eps,h,j))==0;ecount+=1
# E formula also applies to high directions; complete all seven directions.
for (eps,h),(f,q) in data.items():
    if h>=(r+1 if eps==0 else max(0,r-1)):continue
    for j in range(1,k+1):
        G=s.Poly(s.expand(A*f*X**(2*j)),X).coeff_monomial(X**n)
        direct=functional(G,s.Rational(1,6))
        assert s.expand(direct-Eshift(eps,h,j))==0;ecount+=1
out={'all_assertions_passed':True,'fixed_k':k,'fixed_r':r,'symbolic_weights':['wplus','wminus'],'canonical_strip_identities':strip_count,'low_to_all_same_sector_D_identities':dcount,'all_internal_to_all_X_boundary_E_identities':ecount,'no_prime_selection':True,'no_prime_or_rank_scans':True,'no_determinants_computed':True,'cpu_affinity':'core3','seconds':time.time()-start}
path=pathlib.Path(__file__).with_name('FINITE_STRIP_CAUCHY_RECURRENCE_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
