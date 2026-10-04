"""Two fixed small proof checks only; core 3; no prime sweep or determinant."""
import sympy as s, json, pathlib, time
start=time.time()
X,Y,v,t=s.symbols('X Y v t');z=s.sqrt(3)
def canonical(K):
    N=2*K; ans=[]
    for h in range(K+1):
        P=s.Poly(s.cancel((1-t)**(2*h)*s.chebyshevt(2*h,v/(1-t)))*s.jacobi(2*(K-h),4*h,0,2*t-1),v,t).as_expr().expand()
        for j in range(h):
            c=P.coeff(v,2*j).coeff(t,N-2*j)
            P=s.expand(P-c*ans[j])
        c=P.coeff(v,2*h).coeff(t,N-2*h)
        ans.append(s.expand(P/c))
    return ans

def remR(P):
    return s.expand(sum(c*(-1)**min(a,b)*X**(a-min(a,b))*Y**(b-min(a,b)) for (a,b),c in s.Poly(P,X,Y).terms()))
def quotient(P):
    P=s.expand(P.subs({v:X-Y,t:X*Y})); g=remR(P)-P
    f,rr=s.div(g,1+X*Y,X,Y);assert rr==0
    return s.expand(f)
def ratmod(x,p):
    x=s.cancel(x);return int(x.p)%p*pow(int(x.q)%p,-1,p)%p

def ringmod(x,p):
    x=s.expand(x);return (ratmod(x.coeff(z,0),p),ratmod(x.coeff(z,1),p))

def direct(F,rs):
    return s.expand(sum(c/s.Integer(6*a+rr+1)/s.Integer(6*b+rr+1) for rr,H in enumerate(rs) for (a,b),c in s.Poly(s.expand(F*H),X,Y).terms()))
A=1+2*X*Y;B=z*(1-2*X*Y)
W1=[A,B,2*A,B,A];W2=[(1+X*Y)*R for R in W1]
plus=[quotient(P) for P in canonical(2)]
minus=[quotient((X**2-Y**2)*P.subs({v:X-Y,t:X*Y})) for P in canonical(1)]
fs=plus+minus
for f in [plus[-1],minus[-1]]:
    assert s.Poly(f,X,Y).total_degree()<=2

def strip(f,a):
    return 0 if a<0 else s.Poly(f,X).coeff_monomial(X**(3-a)) if a<=3 else 0

def cauchy(F,n,p,factor=1):
    F=s.Poly(s.expand(F),Y);assert F.coeff_monomial(Y**n)==0
    return sum(ratmod(factor*c/s.Integer(6*(b-n)),p) for (b,),c in F.terms())%p

def simpleD(f,g,n,p):
    r=8-n;R=0
    for d,w in enumerate([1,3,2]):
        ab=r+d-2
        for a in range(max(0,ab+1)):
            R+=w*Y**d*strip(f,a)*strip(g,ab-a)
    return cauchy(R,n,p,2)

def simpleE(f,j,n,p):
    r=8-n;a=2*j-4+r-1
    R=strip(f,a)+2*Y*strip(f,a+1)
    return cauchy(R,n,p)

checks=[]
# Endpoint p=53, n=8. Both terminal directions have p-integral actual D/E.
p=53;n=8
for name,f in [('plus_terminal',plus[-1]),('minus_terminal',minus[-1])]:
    for g in fs:
        D=direct(f*g,W2);assert ringmod(D,p) is not None
        assert ringmod(p*D,p)==(0,0)
    for boundary in [s.Integer(1),X**2,X**4,Y**2,Y**4]:
        E=direct(f*boundary,W1);assert ringmod(E,p) is not None
        assert ringmod(p*E,p)==(0,0)
    checks.append({'case':name,'p':p,'physical_degree':s.Poly(f,X,Y).total_degree(),'actual_D_and_E_p_integral':True})
# Endpoint Hilbert/Cauchy formulas on the complete fixed k2 known-low block.
for sector,polys,indices,shift in [('plus',plus[1:],[1,2],0),('minus',minus,[0,1],2)]:
    for h,f in zip(indices,polys):
        terminal=h==indices[-1]
        for hp,g in zip(indices,polys):
            expected=0 if terminal or hp==indices[-1] else ratmod(-s.Rational(2,6*(h+hp+shift)),p)
            assert simpleD(f,g,n,p)==expected
            assert ringmod(p*direct(f*g,W2),p)==(expected,0)
        expected=0 if terminal else ratmod(s.Rational(2,12*(2+h+(sector=='minus'))),p)
        assert simpleE(f,2,n,p)==expected
        assert ringmod(p*direct(f*X**4,W1),p)==(expected,0)
# Exact raw residue / Cauchy-strip agreement on both known-low sectors at p43.
p=43;n=7
low=[plus[-1]]+minus
for i,f in enumerate(low):
    for j,g in enumerate(low):
        if (i==0)==(j==0):
            assert ringmod(p*direct(f*g,W2),p)==(simpleD(f,g,n,p),0)
        else:
            assert direct(f*g,W2)==0
    for j in range(3):
        assert ringmod(p*direct(f*X**(2*j),W1),p)==(simpleE(f,j,n,p),0)
# Boundary is genuinely necessary: low plus self-pairing vanishes, top E does not.
f=plus[-1]
C=simpleD(f,f,n,p);E=simpleE(f,2,n,p)
assert C==0 and E!=0
out={'all_assertions_passed':True,'endpoint_checks':checks,'fixed_k2_p43_simple_residue_identities':True,'boundary_obstruction':{'k':2,'p':43,'plus_terminal_C':C,'plus_terminal_E_X4_x24':E},'plus_terminal':str(plus[-1]),'minus_terminal':str(minus[-1]),'cpu_affinity':'core3','no_prime_sweep':True,'no_determinants_computed':True,'seconds':time.time()-start}
path=pathlib.Path(__file__).with_name('ACTUAL_SECOND_POLE_LAYER_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
