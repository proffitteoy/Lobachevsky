"""Only the two already-authorized degrees K=1,2; one actual K1 full block.
Run with Python 3. This check does not establish the all-order theorem.
"""
import json, math, pathlib, time
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
start=time.time(); X,Y,u=S.symbols('X Y u'); t=X*Y; R=1+t

def remR(P):
    return S.expand(sum(c*(-1)**min(a,b)*X**(a-min(a,b))*Y**(b-min(a,b))
                        for (a,b),c in S.Poly(P,X,Y).terms()))
def matrix(ps):
    mons=sorted(set().union(*(set(S.Poly(p,X,Y).monoms()) for p in ps)))
    return S.Matrix([[S.Poly(p,X,Y).coeff_monomial(mon) for p in ps] for mon in mons])
def invariants(ps):
    A=smith_normal_form(matrix(ps),domain=S.ZZ)
    return [abs(int(A[i,i])) for i in range(min(A.shape)) if A[i,i]]
def trials(K):
    vv=X-Y
    C=[S.Integer(1)]
    if K: C.append(S.expand(2*vv**2-(1-t)**2))
    for j in range(2,K+1):
        C.append(S.expand(2*C[1]*C[-1]-(1-t)**4*C[-2]))
    P=[S.expand(C[j]*S.jacobi(2*(K-j),4*j,0,2*t-1)) for j in range(K+1)]
    gs=[S.expand(remR(p)-p) for p in P]
    ps=[]
    for g in gs:
        p,r=S.div(g,R,X,Y); assert r==0; ps.append(p)
    return P,gs,ps
cases=[]
for K in [1,2]:
    N=2*K; P,gs,ps=trials(K)
    c=math.gcd(*(int(S.binomial(N,r)*S.binomial(N+r,r)) for r in range(1,N+1)))
    delta=c//2; index=2*delta**2
    b=[(-1)**r*S.binomial(K,r)*S.binomial(K+r-S.Rational(1,2),r) for r in range(K+1)]
    aa=[sum(b[r]*S.Rational(1,2)**(2*r)*S.binomial(2*r,r) for r in range(K+1))]
    aa += [sum(b[r]*S.Rational(1,2)**(2*r-1)*S.binomial(2*r,r-j) for r in range(j,K+1)) for j in range(1,K+1)]
    F=S.jacobi(K,-S.Rational(1,2),0,2*u-1)
    H=S.expand(F.subs(u,X**2)*F.subs(u,Y**2))
    assert S.expand(sum(a*p for a,p in zip(aa,P))-H)==0
    assert S.expand(F-(-1)**K*S.legendre(2*K,S.sqrt(1-u)))==0
    def residue(q,m):
        q=S.Rational(q); return int(q.p)*pow(int(q.q),-1,m)%m
    lifts=[]
    for a in aa[1:]:
        v=residue(a/aa[0],delta**2) if delta>1 else 0
        if v%2: v+=delta**2
        lifts.append(v)
    new0=S.expand((ps[0]+sum(v*p for v,p in zip(lifts,ps[1:])))/index)
    assert S.Poly(new0,X,Y).domain.is_ZZ
    assert S.expand(ps[0]-index*new0+sum(v*p for v,p in zip(lifts,ps[1:])))==0
    oldinv=invariants(ps); newinv=invariants([new0]+ps[1:])
    assert math.prod(oldinv)==index*math.prod(newinv)
    item={'K':K,'legendre_content':c,'odd_content':delta,'proved_plus_index':index,
          'product_coordinates':[str(a) for a in aa],'even_lifts':lifts,
          'old_plus_smith':oldinv,'new_plus_smith':newinv,
          'new_p0':str(S.factor(new0))}
    if K==2:
        PM,gm,pm=trials(1)
        oldminus=[S.div(S.expand(remR((X**2-Y**2)*p)-(X**2-Y**2)*p),R,X,Y)[0] for p in PM]
        item['full_original_k2_smith']=invariants(ps+oldminus)
        assert item['full_original_k2_smith']==[1,1,1,2,900]
        safe_full=[new0]+ps[1:]+[S.expand(oldminus[0]/6),oldminus[1]]
        item['safe_combined_index']=index*6
        item['safe_new_full_k2_smith']=invariants(safe_full)
        assert math.prod(item['full_original_k2_smith'])==item['safe_combined_index']*math.prod(item['safe_new_full_k2_smith'])
    # Exact recovery matrices for the two canonical boundary lattices.
    v,tt=S.symbols('v tt'); lam=N*(N+1)
    def Lop(f):
        return S.expand((1-tt-v*v)*S.diff(f,v,2)-2*v*tt*S.diff(f,v,tt)+tt*(1-tt)*S.diff(f,tt,2)-2*v*S.diff(f,v)+(1-2*tt)*S.diff(f,tt)+lam*f)
    SS=[S.Integer(2),v*v+2*tt]
    HHb=[S.Integer(1),v*v+2*tt]
    for j in range(2,K+1):
        SS.append(S.expand((v*v+2*tt)*SS[-1]-tt*tt*SS[-2]))
        HHb.append(S.expand((v*v+2*tt)*HHb[-1]-tt*tt*HHb[-2]))
    det_expected=lam*S.prod(lam-2*j*(2*j+1) for j in range(K))
    recovery_dets=[]
    for BB in [[S.Integer(1)]+SS[1:K+1],HHb[:K+1]]:
        LL=[S.Poly(Lop(b),v,tt) for b in BB]
        rows=[(2*j,0) for j in range(K)]+[(N-2,1)]
        MM=S.Matrix([[ll.coeff_monomial(row) for ll in LL] for row in rows])
        assert MM.det()==det_expected
        recovery_dets.append(int(MM.det()))
    assert det_expected==lam*S.factorial(K)**2*S.binomial(4*K,2*K)
    item['plus_and_minus_recovery_determinants']=recovery_dets
    eta=sum(int(j).bit_count() for j in range(K+1))-K
    item['duffy_lattice_two_adic_index_bound']=2**eta
    cases.append(item)
# Actual K1 q=(1,-2), same polynomial weights as the existing checker.
z=S.sqrt(3); RR=1+u**6
Q1=1-z*u+u*u; Q5=1+z*u+u*u
W1=S.expand(S.div(RR,Q1,u,extension=z)[0]+2*u**6*S.div(RR,Q5,u,extension=z)[0]); W2=S.expand(RR*W1)
def moment(poly,a=0,b=0):
    return S.expand(sum(co/S.Integer(n+a+1)/S.Integer(n+b+1) for (n,),co in S.Poly(poly,u).terms()))
bound=[(0,0),(12,0),(0,12)]
pold=[6*(2-u**6),RR]; pnew=[S.Integer(1),RR]
def makeDE(pp):
    DD=S.Matrix(2,2,lambda i,j:moment(S.expand(pp[i]*pp[j]*W2)))
    EE=S.Matrix(2,3,lambda i,j:moment(S.expand(pp[i]*W1),*bound[j]))
    return DD,EE
Do,Eo=makeDE(pold); Dn,En=makeDE(pnew)
A=S.Matrix([[18,0],[-6,1]])
assert all(S.simplify(e)==0 for e in Do-A.T*Dn*A)
assert all(S.simplify(e)==0 for e in Eo-A.T*En)
def alpha(j,zz):
    a,b=S.Integer(0),S.Integer(1)
    for _ in range(j): a,b=b,S.expand(zz*b-a)
    return a
def HH(n,power,zz): return S.expand(sum(alpha(j,zz)/S.Integer(j)**power for j in range(1,n+1)))
def finite(a,b,shift,zz):
    eps=1 if shift==0 else -1
    return -eps*HH(a+shift,2,zz) if a==b else eps*(HH(b+shift,1,zz)-HH(a+shift,1,zz))/(b-a)
BQ=S.Matrix(3,3,lambda i,j:S.expand(finite(bound[i][0]+bound[j][0],bound[i][1]+bound[j][1],0,z)+2*finite(bound[i][0]+bound[j][0],bound[i][1]+bound[j][1],6,-z)))
Go=BQ.row_join(Eo.T).col_join(Eo.row_join(Do)); Gn=BQ.row_join(En.T).col_join(En.row_join(Dn)); AA=S.diag(S.eye(3),A)
assert all(S.simplify(e)==0 for e in Go-AA.T*Gn*AA)
lcm=lambda n:S.ilcm(*range(1,n+1))
ell=lcm(31)**2; ee=S.ilcm(lcm(19),12*lcm(2)); cs=[ee*lcm(19),ee*lcm(31),ee*lcm(31)]
def algint(e):
    e=S.radsimp(e); a=S.simplify((e+e.xreplace({z:-z}))/2); b=S.simplify((e-e.xreplace({z:-z}))/(2*z)); return a.q==1 and b.q==1
assert all(algint(e) for e in S.diag(*cs,ell,ell)*Gn)
# Determinants of matrices no larger than five.
assert S.simplify(Do.det()-18**2*Dn.det())==0
assert S.simplify(Go.det()-18**2*Gn.det())==0
result={'polynomial_cases':cases,'actual_k1_block':{'q':[1,-2],'size':5,'old_to_new_basis_determinant':18,'common_integer_factor_in_cleared_Gamma_and_det_ell_D':324,'new_block_clears_in_O_K':True,'matrix_congruences_exact':True,'determinant_equalities_exact':True},'scope':'only K1,K2 and actual K1 block; no new degree/prime scans','seconds':time.time()-start,'all_assertions_passed':True}
path=pathlib.Path(__file__).with_name('LEGENDRE_SQUARE_CONTENT_CHECKS.json');path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
