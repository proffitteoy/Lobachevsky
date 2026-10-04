"""Fixed k=2 proof checks of original finite() and actual moment identities.
No prime search, rank calculation or determinants. CPU core 3 only.
"""
import sympy as s, json, pathlib, time, os
# CPU affinity is optional and intentionally not fixed.
start=time.time()
X,Y,v,t=s.symbols('X Y v t'); z=s.sqrt(3)

def canonical(K):
    N=2*K; ans=[]
    for h in range(K+1):
        P=s.Poly(s.cancel((1-t)**(2*h)*s.chebyshevt(2*h,v/(1-t)))*s.jacobi(2*(K-h),4*h,0,2*t-1),v,t).as_expr().expand()
        for j in range(h):
            P=s.expand(P-P.coeff(v,2*j).coeff(t,N-2*j)*ans[j])
        ans.append(s.expand(P/P.coeff(v,2*h).coeff(t,N-2*h)))
    return ans

def quotient(P):
    P=s.expand(P.subs({v:X-Y,t:X*Y}))
    rem=s.expand(sum(c*(-1)**min(a,b)*X**(a-min(a,b))*Y**(b-min(a,b)) for (a,b),c in s.Poly(P,X,Y).terms()))
    f,rr=s.div(rem-P,1+X*Y,X,Y); assert rr==0
    return s.expand(f)
plus=[quotient(P) for P in canonical(2)]
minus=[quotient((X**2-Y**2)*P.subs({v:X-Y,t:X*Y})) for P in canonical(1)]
fs=plus+minus
bounds=[s.Integer(1),X**2,X**4,Y**2,Y**4]
physical_bounds=[(0,0),(12,0),(24,0),(0,12),(0,24)]

def alpha(j,zz):
    a,b=s.Integer(0),s.Integer(1)
    for _ in range(j): a,b=b,s.expand(zz*b-a)
    return a

def harmonic(N,power,zz):
    return s.expand(sum(alpha(j,zz)/s.Integer(j)**power for j in range(1,N+1)))

def finite(A,B,shift,zz):
    eps=1 if shift==0 else -1
    return -eps*harmonic(A+shift,2,zz) if A==B else eps*(harmonic(B+shift,1,zz)-harmonic(A+shift,1,zz))/(B-A)

def ratmod(x,p):
    x=s.cancel(x)
    return int(x.p)%p*pow(int(x.q)%p,-1,p)%p

def ringmod(x,p):
    x=s.expand(x)
    return (ratmod(x.coeff(z,0),p),ratmod(x.coeff(z,1),p))

def direct(F,rs):
    return s.expand(sum(c/s.Integer(6*a+rr+1)/s.Integer(6*b+rr+1) for rr,H in enumerate(rs) for (a,b),c in s.Poly(s.expand(F*H),X,Y).terms()))
A=1+2*X*Y;B=z*(1-2*X*Y)
W1=[A,B,2*A,B,A];W2=[(1+X*Y)*q for q in W1]
BQ=s.Matrix(5,5,lambda i,j:s.expand(finite(physical_bounds[i][0]+physical_bounds[j][0],physical_bounds[i][1]+physical_bounds[j][1],0,z)+2*finite(physical_bounds[i][0]+physical_bounds[j][0],physical_bounds[i][1]+physical_bounds[j][1],6,-z)))
E=[[direct(f*b,W1) for b in bounds] for f in fs]

def strip(f,a):
    return 0 if a<0 or a>3 else s.Poly(f,X).coeff_monomial(X**(3-a))

def T(F,n,p):
    poly=s.Poly(s.expand(F),Y); assert poly.coeff_monomial(Y**n)==0
    return sum(ratmod(c/s.Integer(b-n),p) for (b,),c in poly.terms())%p

def expected_B(i,j,p):
    if i==0 or j==0 or ((i<=2)!=(j<=2)):return 0
    I=i if i<=2 else i-2;J=j if j<=2 else j-2
    n=p//6; m=I+J
    return ratmod(s.Rational((-1)**n,12*m)*((2*m>n)-2*(2*m>=n)),p)

def expected_E(f,j,p):
    if j==0:return 0
    n=p//6;r=8-n;a=2*j-4+r-1
    return T((strip(f,a)+2*Y*strip(f,a+1))/6,n,p)

checks=[]
# Three named fixtures exercise both harmonic parity types and the extra clearing.
# These are fixed identity checks, not a scan for favorable primes or ranks.
for name,p in [('odd_n_extra_clearing',43),('odd_n_exact_clearing',47),('even_n_endpoint',53)]:
    n=p//6;r=8-n;eps=p%6
    for i in range(5):
        for j in range(5):assert ringmod(p*BQ[i,j],p)==(expected_B(i,j,p),0)
    for i,f in enumerate(fs):
        for j in range(3):
            ex=expected_E(f,j,p)
            assert ringmod(p*E[i][j],p)==(ex,0)
            if j:
                assert ringmod(p*E[i][j+2],p)==((ex if i<3 else -ex)%p,0)
    c_active=[j for j in [1,2] if 12*2+12*j+7>=p]
    true_active=[j for j in [1,2] if j>=2-r//2]
    if name=='odd_n_extra_clearing':
        assert c_active==[1,2] and true_active==[2]
        for bidx in [1,3]:
            for j in range(5):ringmod(BQ[bidx,j],p)
            for i in range(5):ringmod(E[i][bidx],p)
    else:assert c_active==true_active
    checks.append({'fixture':name,'p':p,'all_25_original_B0_entries_verified':True,'all_25_actual_E_entries_verified':True,'c_active_per_axis':c_active,'true_pole_active_per_axis':true_active})

# One already-used p43 fixture also checks the unified Laurent kernel on low-D.
def laurent_strip(psi,phi,n,axis):
    out=0
    for (a,b),c in s.Poly(s.expand(psi*phi),X,Y).terms():
        if axis=='Y':a,b=b,a
        if a==n:out+=2*c*Y**b
        elif a>n:out+=(-1)*(-1)**(a-n-1)*c*Y**(b-a+n)
    return s.expand(out)
def laurent_T(F,n,p):
    out=0
    for term in s.Add.make_args(s.expand(F)):
        powers=term.as_powers_dict();b=int(powers.get(Y,0));c=s.cancel(term/Y**b)
        assert b!=n or c==0
        if c:out+=ratmod(c/s.Integer(b-n),p)
    return out%p
p=43;n=7
for f in [plus[-1]]+minus:
    for g in fs:
        psi=(1+X*Y)*f;phi=(1+X*Y)*g
        val=(laurent_T(laurent_strip(psi,phi,n,'X'),n,p)+laurent_T(laurent_strip(psi,phi,n,'Y'),n,p))*pow(6,-1,p)%p
        assert ringmod(p*direct(f*g,W2),p)==(val,0)

# Symbolic Toeplitz reciprocal verifies the stated orientation, without determinant.
h0,h1,h2=s.symbols('h0 h1 h2')
R=s.Matrix([[h0,h1,h2],[h1,h2,0],[h2,0,0]])
beta=[1/h2,-h1/h2**2,h1**2/h2**3-h0/h2**2]
Rinv=s.Matrix(3,3,lambda d,e:0 if d+e<2 else beta[d+e-2])
assert (R*Rinv-s.eye(3)).applyfunc(s.cancel)==s.zeros(3)
# All-order endpoint algebra is a rational identity, not a finite rank test.
k,a,b,w=s.symbols('k a b w')
C=-w/(6*(a+b));ua=w/(12*(k+a));ub=w/(12*(k+b));R=-w/(24*k)
updated=C-2*ua*ub/R
factored=-w/s.Integer(6)*(k-a)/(k+a)*(k-b)/(k+b)/(a+b)
assert s.cancel(updated-factored)==0
out={'all_assertions_passed':True,'fixed_k2_cases':checks,'fixed_p43_unified_laurent_kernel_verified':True,'formal_hankel_inverse_orientation_verified':True,'all_order_endpoint_schur_factorization_verified':True,'core_affinity':sorted(os.sched_getaffinity(0)),'no_prime_search':True,'no_rank_or_determinant_computed':True,'seconds':time.time()-start}
path=pathlib.Path(__file__).with_name('ACTUAL_TOP_RESIDUE_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
