"""Fixed k=3,r=2 proof identities; no prime, rank, or determinant computation."""
import sympy as s
import json, pathlib, time
start=time.time()
Y,X,z,v,t,Lvar=s.symbols('Y X z v t L')
wp,wm=s.symbols('wplus wminus')
k=3; r=2; N=2*k; n=2*N-r

def expand(x): return s.expand(x)
def eval1(x): return s.cancel(x.subs(Y,1))
def T(x):
    out=0
    for term in expand(x).as_ordered_terms():
        b=term.as_powers_dict().get(Y,s.Integer(0))
        c=s.cancel(term/Y**b)
        assert not c.has(Y)
        assert b!=n, (b,term)
        out+=c/(b-n)
    return expand(out)
def coef(x,j):return expand(x).coeff(z,j)
def operator(M,adj=False):
    lam=M*(M+1)
    if not adj:
        return lambda f:expand(Y*(1-Y**2)*s.diff(f,Y,2)+(1-2*Y**2)*s.diff(f,Y)+lam*Y*f)
    return lambda f:expand(Y*(1-Y**2)*s.diff(f,Y,2)+(-2*n-1+(2*n-2)*Y**2)*s.diff(f,Y)+((n+1)**2/Y+(lam-n*(n-1))*Y)*f)
def polynomials(M):
    A=[s.Integer(1)]
    for a in range(1,r+1):
        A.append(expand(-(Lvar*A[a-1]+((M-a+2)**2*A[a-2] if a>=2 else 0))/s.Integer(a*(2*M-a+1))))
    return A

def power(op,j,f):
    for _ in range(j): f=op(f)
    return f

def polyop(P,op,f):
    return expand(sum(c*power(op,j,f) for (j,),c in s.Poly(P,Lvar).terms()))

def concom(P,M,f,h):
    op=operator(M);ad=operator(M,True)
    return expand(sum(c*sum(eval1(power(op,j-1-i,f))*eval1(power(ad,i,h)) for i in range(j)) for (j,),c in s.Poly(P,Lvar).terms()))

ops={}
for eps,M in [(0,N),(1,N-2)]:
    A=polynomials(M);op=operator(M);ad=operator(M,True)
    def D(a,f,A=A,op=op,eps=eps):
        return expand(polyop(A[a],op,f)-(Y**2*polyop(A[a-2],op,f) if eps and a>=2 else 0))
    def Dad(a,f,A=A,ad=ad,eps=eps):
        return expand(polyop(A[a],ad,f)-(polyop(A[a-2],ad,Y**2*f) if eps and a>=2 else 0))
    def End(a,f,h,A=A,M=M,eps=eps):
        return expand(concom(A[a],M,f,h)-(concom(A[a-2],M,f,Y**2*h) if eps and a>=2 else 0))
    ops[eps]=(D,Dad,End)

K=[wm]+[(wp-wm)*(-1)**(ell-1)*Y**(-ell) for ell in range(1,r+1)]
def bare(f,g,eps):
    D,_,_=ops[eps]
    return T(sum(K[ell]*D(a,f)*D(r-ell-a,g) for ell in range(r+1) for a in range(r-ell+1)))/3

def transferred(f,g,eps):
    D,Dad,End=ops[eps];bulk=endpoint=0
    for ell in range(r+1):
        for a in range(r-ell+1):
            h=K[ell]*D(r-ell-a,g)
            bulk+=Dad(a,h);endpoint+=End(a,f,h)
    return expand(T(f*bulk)/3+endpoint/3)

# Canonical actual polynomials, independently reconstructed from Jacobi/Chebyshev.
def canonical(Kdegree):
    NN=2*Kdegree; ans=[]
    for h in range(Kdegree+1):
        P=s.Poly(s.cancel((1-t)**(2*h)*s.chebyshevt(2*h,v/(1-t)))*s.jacobi(2*(Kdegree-h),4*h,0,2*t-1),v,t).as_expr().expand()
        for j in range(h):
            c=P.coeff(v,2*j).coeff(t,NN-2*j);P=expand(P-c*ans[j])
        c=P.coeff(v,2*h).coeff(t,NN-2*h);ans.append(expand(P/c))
    return [expand(P.subs({v:X-Y,t:X*Y})) for P in ans]

def actual_q(P):
    boundary=expand(sum(c*(-1)**min(a,b)*X**(a-min(a,b))*Y**(b-min(a,b)) for (a,b),c in s.Poly(P,X,Y).terms()))
    f,rr=s.div(boundary-P,1+X*Y,X,Y);assert rr==0
    return expand(sum(s.Poly(f,X).coeff_monomial(X**(N-1-a))*z**a for a in range(r+1)))

def qbare(f,eps):
    D,_,_=ops[eps]
    G=sum(D(a,f)*z**a for a in range(r+1))
    inv=sum((-z)**a/Y**(a+1) for a in range(r+1))
    return expand(sum(coef(-G*inv,a)*z**a for a in range(r+1)))

Pmult=(z+Y)*(wp*z+wm*Y)
def raw(q,qq): return T(coef(Pmult*q*qq,r))/3

def overlap(q):
    return [T(coef((wp*z+wm*Y)*q,r-2*d))/6 for d in range(r//2+1)]

# r=2 exact Hankel reciprocal, not a matrix inverse routine.
h0=(wp-wm)/s.Integer(12*N);h1=-wm/s.Integer(12*(N-1))
beta0=1/h1;beta1=-h0/h1**2

def schur(q,qq):
    u=overlap(q);vv=overlap(qq)
    update=2*(beta0*(u[0]*vv[1]+u[1]*vv[0])+beta1*u[1]*vv[1])
    return s.cancel(raw(q,qq)-update)

data={};stripcount=0
for eps,Kdegree in [(0,k),(1,k-1)]:
    D,_,_=ops[eps]
    for h,P in enumerate(canonical(Kdegree)):
        if eps:P=expand((X*X-Y*Y)*P)
        f0=Y**(N-2*eps-2*h)
        for a in range(r+1):
            assert expand(D(a,f0)-s.Poly(P,X).coeff_monomial(X**(N-a)))==0
            stripcount+=1
        data[eps,h]=(f0,actual_q(P),qbare(f0,eps))

transfercount=schurcount=0
for (eps,h),(f,q,bq) in data.items():
    low=h>=(r+1 if eps==0 else max(0,r-1))
    if not low:continue
    for (ee,hh),(g,qq,bqq) in data.items():
        if ee!=eps:continue
        assert s.cancel(bare(f,g,eps)-transferred(f,g,eps))==0
        assert s.cancel(raw(bq,bqq)-transferred(f,g,eps))==0
        transfercount+=1
        assert s.cancel(schur(q,qq)-schur(bq,bqq))==0
        schurcount+=1

highcount=0
for (eps,h),(_,q,bq) in data.items():
    if h>=(r+1 if eps==0 else max(0,r-1)):continue
    for (ee,hh),(_,qq,bqq) in data.items():
        if ee!=eps or hh>=(r+1 if eps==0 else max(0,r-1)):continue
        original=coef(Pmult*q*qq,r).coeff(Y,n)
        barehigh=coef(Pmult*bq*bqq,r).coeff(Y,n)
        assert expand(original-barehigh)==0
        highcount+=1

# Fixed symbolic checks of the all-order Chu--Vandermonde identity.
M=s.symbols('M');leadingchecks=0
for rr in (0,1,2,3):
    lhs=sum(1/(s.factorial(a)*s.factorial(rr-a)*s.rf(-2*M,a)*s.rf(-2*M,rr-a)) for a in range(rr+1))
    rhs=s.rf(-4*M+rr-1,rr)/(s.factorial(rr)*s.rf(-2*M,rr)**2)
    assert s.cancel(lhs-rhs)==0;leadingchecks+=1

# The endpoint operator really uses at most r derivatives: at fixed r=2,
# all endpoint terms vanish on a function whose first r jets vanish at Y=1.
endpointchecks=0
for eps in (0,1):
    D,Dad,End=ops[eps]
    f=(Y-1)**r*(1+Y+Y**2);g=1+Y**3
    endpoint=0
    for ell in range(r+1):
        for a in range(r-ell+1):endpoint+=End(a,f,K[ell]*D(r-ell-a,g))
    assert s.cancel(endpoint)==0;endpointchecks+=1

# Fixed checks for the universal, unshifted Hilbert triangular reduction.
triangularchecks=diagonalchecks=hilbertchecks=0
triangular={}
for (eps,h),(f,q,bq) in data.items():
    D,Dad,End=ops[eps]
    bulk=0
    for ell in range(r+1):
        for a in range(r-ell+1):bulk+=Dad(a,K[ell]*D(r-ell-a,f))
    raised=s.expand(Y**r*bulk)
    b=N-2*eps-2*h;MM=N-2*eps
    allowed={b+2*d for d in range(r+1)}
    poly=s.Poly(raised,Y)
    assert all(power[0] in allowed for power,cc in poly.terms())
    triangularchecks+=1
    coeffs=[poly.coeff_monomial(Y**(b+2*d)) for d in range(r+1)]
    triangular[eps,h]=coeffs
    diagonal=0
    for ell in range(r+1):
        kap=wm if ell==0 else (wp-wm)*(-1)**(ell-1)
        for aa in range(r-ell+1):
            cc=r-ell-aa
            diagonal+=kap*s.rf(b-2*N,aa)**2*s.rf(-b,cc)**2/(s.factorial(aa)*s.factorial(cc)*s.rf(-2*MM,aa)*s.rf(-2*MM,cc))
    assert s.cancel(coeffs[0]-diagonal)==0
    diagonalchecks+=1
for (eps,h),(f,q,bq) in data.items():
    if h<(r+1 if eps==0 else max(0,r-1)):continue
    D,Dad,End=ops[eps]
    for (ee,hh),(g,qq,bqq) in data.items():
        if ee!=eps:continue
        hhpair=sum(-cc/s.Integer(6*(h+hh-dd+2*eps)) for dd,cc in enumerate(triangular[eps,hh]))
        endpoint=0
        for ell in range(r+1):
            for aa in range(r-ell+1):endpoint+=End(aa,f,K[ell]*D(r-ell-aa,g))
        assert s.cancel(raw(bq,bqq)-hhpair-endpoint/3)==0
        hilbertchecks+=1

# Full-Q bare replacement by unit row/column shears, without inverting R.
fullqchecks=0
for eps in (0,1):
    hs=[h for ee,h in data if ee==eps]
    cut=r+1 if eps==0 else max(0,r-1)
    hi=[h for h in hs if h<cut];lo=[h for h in hs if h>=cut]
    bb=r//2+1;aa=len(hi);ll=len(lo);dd=bb+aa+ll
    def makeQ(bareflag):
        qq={h:data[eps,h][2 if bareflag else 1] for h in hs}
        mat=s.zeros(dd)
        mat[0,0]=h0/2;mat[0,1]=mat[1,0]=h1/2
        for jj,h in enumerate(hi):
            for d,u in enumerate(overlap(qq[h])):mat[d,bb+jj]=u
        for jj,h in enumerate(lo):
            for d,u in enumerate(overlap(qq[h])):
                mat[d,bb+aa+jj]=u;mat[bb+aa+jj,d]=u
        for ii,h in enumerate(hi):
            for jj,hh in enumerate(hi):mat[bb+ii,bb+jj]=coef(Pmult*qq[h]*qq[hh],r).coeff(Y,n)
        for ii,h in enumerate(lo):
            for jj,hh in enumerate(hi):mat[bb+aa+ii,bb+jj]=raw(qq[h],qq[hh])
            for jj,hh in enumerate(lo):mat[bb+aa+ii,bb+aa+jj]=raw(qq[h],qq[hh])
        return mat
    correction={}
    for h in hs:
        delta=s.expand((Y+z)*(data[eps,h][1]-data[eps,h][2]))
        vals=[s.cancel(2*coef(delta,2*d)) for d in range(bb)]
        assert all(not val.has(Y) for val in vals)
        correction[h]=vals
    cols=s.eye(dd);rows=s.eye(dd)
    for jj,h in enumerate(hi+lo):
        for d,corr in enumerate(correction[h]):cols[d,bb+jj]=-corr
    for ii,h in enumerate(lo):
        for d,corr in enumerate(correction[h]):rows[bb+aa+ii,d]=-corr
    difference=rows*makeQ(False)*cols-makeQ(True)
    assert all(s.cancel(entry)==0 for entry in difference)
    fullqchecks+=1

out={'all_assertions_passed':True,'fixed_k':k,'fixed_r':r,'symbolic_weights':['wplus','wminus'],'actual_strip_identities':stripcount,'green_low_to_all_identities':transfercount,'actual_schur_low_to_all_identities':schurcount,'unchanged_high_double_residue_identities':highcount,'fixed_symbolic_vandermonde_checks':leadingchecks,'endpoint_jet_checks':endpointchecks,'triangular_operator_checks':triangularchecks,'closed_diagonal_checks':diagonalchecks,'fixed_hilbert_kernel_checks':hilbertchecks,'full_Q_unit_shear_checks_without_R_inverse':fullqchecks,'no_prime_selection':True,'no_rank_or_determinant_computation':True,'cpu_affinity':'core3','seconds':time.time()-start}
path=pathlib.Path(__file__).with_name('GREEN_TRANSFER_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
