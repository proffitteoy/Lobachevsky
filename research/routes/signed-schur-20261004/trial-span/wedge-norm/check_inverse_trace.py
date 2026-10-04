import sympy as S, json, pathlib
X,Y,lam=S.symbols('X Y lam')
def A(f):
    return S.expand(X*(1-X**2)*S.diff(f,X,2)+(1-2*X**2)*S.diff(f,X)+Y*(1-Y**2)*S.diff(f,Y,2)+(1-2*Y**2)*S.diff(f,Y)+lam*(X+Y)*f)
checks=[]
b=S.symbols('b0:4')
f=sum(b[j]*X**(2*j) for j in range(1,4))
B=b[0]+f+f.xreplace({X:Y})
R=A(B)
assert S.expand(S.diff(R,X,Y).subs(Y,0)-lam*S.diff(f,X))==0
assert S.expand(S.diff(R,X).subs({X:0,Y:0})-lam*b[0]-2*S.diff(f,X,2).subs(X,0))==0
checks.append('plus fixed-order recovery for arbitrary coefficients through degree 6')
for j in range(3):
    H=sum(X**(2*(j-l))*Y**(2*l) for l in range(j+1))
    h0=H.subs(Y,0)
    ss=S.diff(A(H),Y).subs(Y,0)
    assert S.expand(X**2*ss-lam*X**2*h0-4*(h0-h0.subs(X,0)))==0
checks.append('minus exact divided-difference identity on H0,H1,H2')
for N in [2,4]:
    z=2*S.I/S.sqrt(N*(N+1))
    hh=1+3*X**2+(2*X**4 if N==4 else 0)
    ss=S.cancel(N*(N+1)*hh+4*(hh-hh.subs(X,0))/X**2)
    assert S.simplify(ss.subs(X,z)/(N*(N+1))-hh.subs(X,0))==0
checks.append('complex recovery identity, N=2 and 4')
out={'status':'PASS','checks':checks,'scope':'Small exact identity regression only; all-order norm proof is in the companion manuscript.'}
path=pathlib.Path(__file__).with_name('INVERSE_TRACE_EXACT_CHECKS.json');path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
