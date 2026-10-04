"""One symbolic k=2 proof fixture only; no degree/rank/prime scan."""
import json
from pathlib import Path
import sympy as s
import mpmath as mp
u,v,a=s.symbols('u v a', positive=True)
b=a/(a+1)
f1=lambda t:t-b
f2=lambda t:s.expand(t*t-2*(a+1)/(a+3)*t+a*(a+1)/((a+2)*(a+3)))
cols=[f2(v),f1(u)*f1(v),f2(u),f1(v),f1(u)]
def trace(p):
    out=0
    for (i,j),c in s.Poly(s.expand(p),u,v).terms():
        out+=c*(u**(i-j) if i>=j else v**(j-i))
    return s.expand(out)
mons=[1,u,u*u,v,v*v]
def coord(p):
    p=s.Poly(p,u,v)
    return s.Matrix([p.coeff_monomial(m) for m in mons])
C=s.Matrix.hstack(*[coord(trace(p)) for p in cols])
compress=1-b*b
assert s.factor(C.det()**2-compress**2)==0
assert [s.factor(trace(p)-p) for p in cols]==[0,1-u*v,0,0,0]
H1=a/((a+2)*(a+1)**2)
H2=4*a/((a+4)*(a+2)**2*(a+3)**2)
def integ(p):
    return s.factor(sum(c*a*a/((i+a)*(j+a)) for (i,j),c in s.Poly(s.expand(p),u,v).terms()))
H=s.diag(*[integ(p*p) for p in cols])
assert s.factor(H.det()-H2**2*H1**4)==0
D=integ((1-u*v)**2)
expected=1-2*b*b+(a/(a+2))**2
assert s.factor(D-expected)==0
# Integral norms; polynomial orthogonality and four exact zero corrections.
assert all(integ(cols[i]*cols[j])==0 for i in range(5) for j in range(i))
mp.mp.dps=60
catalan=mp.catalan
rel=8*catalan/mp.pi
I=-4*mp.log(2)+rel
out={
 'fixture':'single k=2, symbolic a>0',
 'checks':'passed',
 'trace_matrix':str(C),
 'trace_det':str(s.factor(C.det())),
 'compression_det':str(s.factor(compress)),
 'nonzero_correction':'1-u*v',
 'internal_dimension':1,
 'D_exact':str(D),
 'constants':{key:mp.nstr(value,55) for key,value in {
   'Catalan':catalan,'I':I,'trace_decay':-I/2,
   'absolute_schur_decay':4*mp.log(2)+rel,
   'relative_schur_decay':rel,'norm_D_raw_cost':2*rel,
   'allprime_baseline_cost':264+2*rel,
   'allprime_uniform_bottom_cost':252+2*rel,
   'allprime_final_cost':240+2*rel,
   'coarse_absolute_decay':6*mp.log(2),
   'coarse_relative_decay':2*mp.log(2)
 }.items()}
}
path=Path(__file__).with_name('verification_k2.json')
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
