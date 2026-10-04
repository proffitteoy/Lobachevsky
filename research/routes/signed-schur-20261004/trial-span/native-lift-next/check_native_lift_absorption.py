#!/usr/bin/env python3
"""One pre-existing proof fixture k3r2p61; coefficient/moment identities only."""
import sympy as s, json, time, os
from pathlib import Path
start=time.time()
X,Y,v,t,a,u=s.symbols('X Y v t a u'); z=s.sqrt(3)
p=61;n=10;N=6;r=2;D=3;alpha=s.Rational(1,6);delta=s.Rational(p,6)

def P(M,j,aa):
    angular=sum(cc*v**ij[0]*(1-t)**(2*j-ij[0]) for ij,cc in s.Poly(s.legendre(2*j,v),v).terms())
    return s.Poly(s.expand(angular*s.jacobi(M-2*j,4*j+1,aa-1,2*t-1)),v,t).as_expr()
def xy(f):return s.Poly(f.subs({v:X-Y,t:X*Y}),X,Y).as_expr()
def boundary(f):
    return s.expand(sum(cc*(-1)**min(i,j)*X**(i-min(i,j))*Y**(j-min(i,j)) for (i,j),cc in s.Poly(f,X,Y).terms()))
def quotient(f):
    q,rr=s.div(s.Poly(boundary(f)-f,X,Y),s.Poly(1+X*Y,X,Y));assert rr.is_zero;return q.as_expr()
def vp(q):
    q=s.Rational(q);num,den=int(q.p),int(q.q)
    if not num:return 999
    val=0
    while num%p==0:num//=p;val+=1
    while den%p==0:den//=p;val-=1
    return val
def mod(q):
    q=s.Rational(q);return int(q.p)%p*pow(int(q.q)%p,-1,p)%p
def ringmod(q):
    q=s.expand(q);aa=q.coeff(z,0);bb=q.coeff(z,1);assert s.expand(q-aa-bb*z)==0
    return [mod(aa),mod(bb)]
def ringvp(q):
    q=s.expand(q);aa=q.coeff(z,0);bb=q.coeff(z,1);assert s.expand(q-aa-bb*z)==0
    return min(vp(aa),vp(bb))
def poly_modzero(f):return all(mod(cc)==0 for cc in s.Poly(f,X,Y).coeffs())
def high(f):
    return s.expand(sum(cc*X**i*Y**j for (i,j),cc in s.Poly(f,X,Y).terms() if i>D and j>D))
PN=[xy(P(N,j,alpha)) for j in range(4)];PD=[xy(P(D,j,alpha)) for j in range(2)]
cs=[];lifts=[];derivative_checks=[]
for j in range(2):
    m=N-2*j;mp=D-2*j
    ca=s.cancel((-1)**(m-mp)*s.rf(a,m)*s.factorial(mp)/(s.rf(a,mp)*s.factorial(m)))
    cv=ca.subs(a,alpha);cs.append(cv)
    h=s.expand((PN[j]-cv*PD[j])/delta);lifts.append(h)
    pna=xy(P(N,j,a));pda=xy(P(D,j,a))
    dh=s.expand((s.diff(pna,a)-s.diff(ca,a)*pda-ca*s.diff(pda,a)).subs(a,-n))
    assert poly_modzero(h-dh)
    derivative_checks.append(True)
# The analytic two-node Vandermonde formula, not a rank computation.
A=[]
for h in lifts:
    coeff=s.Poly(h,X,Y);target0=mod(coeff.coeff_monomial(X**N*Y**N));target1=mod(coeff.coeff_monomial(X**N*Y**(N-2)))
    weights1=(-2*target1-20*target0)*pow(42-20,-1,p)%p
    weights0=(target0-weights1)%p
    scales=[mod(s.Poly(PN[j],X,Y).coeff_monomial(X**N*Y**N)) for j in (2,3)]
    aa=[weights0*pow(scales[0],-1,p)%p,weights1*pow(scales[1],-1,p)%p];A.append(aa)
    assert poly_modzero(high(h-aa[0]*PN[2]-aa[1]*PN[3]))
q=[quotient(f) for f in PN];qbar=[s.expand(cs[j]*quotient(PD[j])) for j in range(2)]
qlift=[quotient(f) for f in lifts]
qnew=[s.expand(q[j]-delta*sum(A[j][b]*q[b+2] for b in range(2))) for j in range(2)]
# Full original q=(1,-2) source, exactly as the existing native checker.
Rp=s.div(1+u**6,1-z*u+u*u,u);Rm=s.div(1+u**6,1+z*u+u*u,u);assert Rp[1]==0 and Rm[1]==0
W1=s.Poly(s.expand(Rp[0]+2*u**6*Rm[0]),u);W2=s.Poly(s.expand((1+u**6)*W1.as_expr()),u)
def moment(F,W):
    return s.expand(sum(cc*ww/s.Integer(6*i+vv+1)/s.Integer(6*j+vv+1) for (i,j),cc in s.Poly(F,X,Y).terms() for (vv,),ww in W.terms()))
def QQ(f,g):return s.Poly(s.expand((1+X*Y)*(1+2*X*Y)*f*g),X,Y).coeff_monomial(X**n*Y**n)
H=[[mod(QQ(q[i],q[j])) for j in (2,3)] for i in (2,3)]
Dorig=[[moment(s.expand(q[i]*q[j]),W2) for j in range(4)] for i in range(2)]
K=[[ringmod(p*Dorig[i][j])[0] for j in (2,3)] for i in range(2)]
for i in range(2):
    for b in range(2):
        assert K[i][b]==sum(A[i][c]*H[c][b] for c in range(2))*pow(6,-1,p)%p
        assert mod(QQ(qlift[i],q[b+2]))==sum(A[i][c]*H[c][b] for c in range(2))%p
        assert ringvp(moment(s.expand(qnew[i]*q[b+2]),W2))>=0
G=[]
for i in range(2):
    row=[]
    for j in range(2):
        val=moment(s.expand(qbar[i]*qbar[j]),W2);row.append(ringmod(val))
        lift_square=sum(A[i][b]*H[b][c]*A[j][c] for b in range(2) for c in range(2))*pow(36,-1,p)%p
        dm=ringmod(Dorig[i][j]);assert dm==[(row[-1][0]+lift_square)%p,row[-1][1]]
        assert ringmod(moment(s.expand(qnew[i]*qnew[j]),W2))==row[-1]
    G.append(row)
Echecks=[]
for i in range(2):
    for j in range(4):
        ev=moment(s.expand(qnew[i]*X**(2*j)),W1);assert ringvp(ev)>=0
        if j<2:assert ringmod(ev)==ringmod(moment(s.expand(qbar[i]*X**(2*j)),W1))
        Echecks.append({'i':i,'boundary_j':j,'valuation':ringvp(ev)})
# Explicit Sylvester identities on the high quotient, without calculating rank.
J=s.zeros(3)
for i in range(D+1,N+1):
    if i>D+1:J[i-D-2,i-D-1]=i*(i-1-n)
    if i<N:J[i-D,i-D-1]=(N-i)*(i-D)
for f in PN[2:]+lifts:
    ff=s.Poly(f,X,Y);T=s.Matrix(3,3,lambda i,j:mod(ff.coeff_monomial(X**(D+1+i)*Y**(D+1+j))))
    assert all(int(x)%p==0 for x in J*T+T*J.T)
result={'fixture':{'k':3,'r':2,'p':61,'source_q':[1,-2]},'A_mod_p':A,'H0_mod_p':H,'K_mod_p':K,'G_mod_p_pairs_1_sqrt3':G,'checks':{'parameter_derivative_matches_actual_divided_difference':derivative_checks,'full_high_high_lift_absorbed':True,'all_four_Sylvester_identities':True,'K_equals_AH_over_6':True,'full_original_D_LL_equals_G_plus_AHA_over_36':True,'transformed_D_LH_integral':True,'transformed_D_LL_equals_actual_lower_degree_G':True,'all_transformed_E_low_integral_and_inactive_E_equals_lower_degree':Echecks},'core_affinity':sorted(os.sched_getaffinity(0)),'no_prime_or_rank_or_determinant_scan':True,'seconds':time.time()-start}
Path(__file__).with_name('NATIVE_LIFT_ABSORPTION_CHECKS.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
