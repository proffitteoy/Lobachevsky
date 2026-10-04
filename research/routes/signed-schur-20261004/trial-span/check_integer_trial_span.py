import sympy as S, json, math, pathlib, time
start=time.time(); X,Y,u=S.symbols('X Y u'); t=X*Y; w=(X-Y)**2; out=[]
def remR(P):
    out=0
    for (a,b),c in S.Poly(S.expand(P),X,Y).terms():
        n=min(a,b);out+=c*(-1)**n*X**(a-n)*Y**(b-n)
    return S.expand(out)
for k in [1,2]:
    C=[S.Integer(1),S.expand(2*w-(1-t)**2)]
    for j in range(2,k+1):C.append(S.expand(2*(2*w-(1-t)**2)*C[-1]-(1-t)**4*C[-2]))
    trials=[]; gs=[]; bs=[]; lamb=[]
    for minus,K in [(False,k),(True,k-1)]:
        for j in range(K+1):
            m=2*(K-j);b=4*j; dj=1 if j==0 else 2**(2*j-1)
            J=S.jacobi(m,b,0,2*t-1); V=S.jacobi(m,0,b,3);lam=dj*V
            P=S.expand(C[j]*J*((X**2-Y**2) if minus else 1))
            beta=remR(P)/lam;assert S.Poly(beta,X,Y).domain.is_ZZ
            g=S.expand(lam*beta-P);q,rr=S.div(g,1+t,X,Y);assert rr==0
            assert S.Poly(q,X,Y).domain.is_ZZ and S.Poly(P,X,Y).domain.is_ZZ
            assert S.degree(P,X)<=2*k and S.degree(P,Y)<=2*k
            assert S.simplify(S.integrate((1-u)**b*S.jacobi(m,b,0,2*u-1)**2,(u,0,1))-S.Rational(1,4*K+1))==0
            gs.append(g);bs.append(beta);lamb.append(int(lam))
    mons=sorted(set().union(*(set(S.Poly(g,X,Y).monoms()) for g in gs)))
    coeff=S.Matrix([[S.Poly(g,X,Y).coeff_monomial(mon) for g in gs] for mon in mons]);rk=coeff.rank()
    bm=[(0,0)]+[(2*j,0) for j in range(1,k+1)]+[(0,2*j) for j in range(1,k+1)]
    B=S.Matrix([[S.Poly(beta,X,Y).coeff_monomial(mon) for beta in bs] for mon in bm]);assert abs(B.det())==2**k
    out.append({'k':k,'trial_count':len(gs),'actual_internal_rank':rk,'boundary_det':int(B.det()),'normalizers':lamb,'all_integer_divisions_pass':True})
# One actual small complete block, k1 and q=(1,-2), no period relation assumed.
z=S.sqrt(3);Q1=1-z*u+u*u;Q5=1+z*u+u*u;R=1+u**6
S1=S.div(R,Q1,u,extension=z)[0];S5=S.div(R,Q5,u,extension=z)[0]
assert S.expand(S1*Q1-R)==0 and S.expand(S5*Q5-R)==0
p=[6*(2-u**6),R];W1=S.expand(S1+2*u**6*S5);W2=S.expand(R*W1)
def moment(poly,a=0,b=0):return S.expand(sum(c/S.Integer(n+a+1)/S.Integer(n+b+1) for (n,),c in S.Poly(poly,u).terms()))
bound=[(0,0),(12,0),(0,12)]
D=S.Matrix(2,2,lambda i,j:moment(S.expand(p[i]*p[j]*W2)))
E=S.Matrix(2,3,lambda i,j:moment(S.expand(p[i]*W1),*bound[j]))
def alpha(j,zz):
    a,b=S.Integer(0),S.Integer(1)
    for _ in range(j):a,b=b,S.expand(zz*b-a)
    return a
def H(n,power,zz):return S.expand(sum(alpha(j,zz)/S.Integer(j)**power for j in range(1,n+1)))
def finite(a,b,shift,zz):
    eps=1 if shift==0 else -1
    return -eps*H(a+shift,2,zz) if a==b else eps*(H(b+shift,1,zz)-H(a+shift,1,zz))/(b-a)
BQ=S.Matrix(3,3,lambda i,j: S.expand(finite(bound[i][0]+bound[j][0],bound[i][1]+bound[j][1],0,z)+2*finite(bound[i][0]+bound[j][0],bound[i][1]+bound[j][1],6,-z)))
lcm=lambda n:S.ilcm(*range(1,n+1))
ell=lcm(31)**2;ee=S.ilcm(lcm(19),12*lcm(2));cs=[ee*lcm(19),ee*lcm(31),ee*lcm(31)];Cprod=S.prod(cs)
def algint(a):
    a=S.radsimp(a); aa=S.simplify((a+a.xreplace({z:-z}))/2); bb=S.simplify((a-a.xreplace({z:-z}))/(2*z));return aa.q==1 and bb.q==1
big=BQ.row_join(E.T).col_join(E.row_join(D));cleared=S.diag(*cs,ell,ell)*big
assert all(algint(a) for a in cleared)
# Exact Schur identity; determinants size at most5.
def norm(a):return S.simplify(S.expand(a*a.xreplace({z:-z})))
dd=S.simplify(D.det());val=S.simplify((BQ-E.T*D.inv()*E).det());Gamma=S.simplify(big.det())
assert S.simplify(Gamma-dd*val)==0
assert norm(dd)>0
result={'polynomial_cases':out,'complete_block':{'k':1,'q':[1,-2],'internal_rank':2,'block_size':5,'all_entries_cleared_in_O_K':True,'exact_schur_identity':True,'nonzero_internal_norm':True},'scope':'k1/2 polynomial identities and one k1 complete block; no prime scan','seconds':time.time()-start,'all_assertions_passed':True}
path=pathlib.Path(__file__).with_name('INTEGER_TRIAL_SPAN_EXACT_CHECKS.json');path.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
