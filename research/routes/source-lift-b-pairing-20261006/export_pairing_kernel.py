"""Export the ACTUAL homogeneous operator in x=16z for the pairing integral.

This exports exact ODE and canonical algebraic endpoint data. It does NOT
numerically integrate the connection, evaluate c_B(q), or certify a CDT budget.
"""
from pathlib import Path
import json, argparse
import sympy as s
ROOT=Path(__file__).resolve().parent
p=argparse.ArgumentParser();p.add_argument('--d',type=int,default=2);args=p.parse_args()
d=args.d
if d<2:raise ValueError('The original fixed integer d must be at least 2.')
k,z,lam=s.symbols('k x lam')
data=json.loads((ROOT/'filtered_coupling.json').read_text())
A2=s.Matrix([[s.sympify(t,locals={'k':k})for t in row]for row in data['A']])
Ad=(A2*((k+1)/(k+2))**(2*d-4)).applyfunc(s.cancel)
Q=k**2*(k+1)**max(16-2*d,0)*(k+2)**(2*d+1)*(4*k+7)*(4*k+9)/16
P=(Q*Ad).applyfunc(s.cancel);H=max(21,2*d+5);m=H-2*d-3
polys=[[s.Poly(P[i,j],k)for j in range(3)]for i in range(3)]
qpol=s.Poly(s.expand(Q.subs(k,k-1)),k)
Pj=[s.Matrix([[polys[i][j].nth(t)for j in range(3)]for i in range(3)])for t in range(H+1)]
Ainf=Pj[-1]
chi=lam**3-385277200*lam**2+707092545536*lam-17592186044416
g=lam**2-383142096*lam+726017245184
vv=s.Matrix([1,(8588832*lam-62226694144)/g,(34547984*lam+4496293888)/g])
ww=s.Matrix([[g,26151808*lam+320126058496,17177664*lam-124453388288]])/s.diff(chi,lam)
def check_zero(expr):
    num,den=s.fraction(s.cancel(expr))
    assert s.rem(s.Poly(num,lam),s.Poly(chi,lam)).is_zero
    assert s.gcd(s.Poly(den,lam),s.Poly(chi,lam)).degree()==0
check_zero((ww*vv)[0]-1)
for a in Ainf*vv-lam*vv:check_zero(a)
for a in ww*Ainf-lam*ww:check_zero(a)
Dlast=qpol.nth(H-1)*s.eye(3)-Pj[H-1]/lam
check_zero((ww*Dlast*vv)[0]+m)
a0last=ww*Dlast/(-m)
for a in a0last*(vv*ww)-ww:check_zero(a)
# Therefore K_B(x) = t^(m-1) w/16 + O(t^m), t=1-x/x_B.
payload={'d':d,'H':H,'m':m,'variable':'x=16z','x_B':'16/lam, lam = largest real root of chi',
 'chi':str(chi),'Q':str(s.factor(Q)),
 'q_shift_coefficients':[str(qpol.nth(j))for j in range(H+1)],
 'P_coefficients':[[[str(Pj[a][i,j])for j in range(3)]for i in range(3)]for a in range(H+1)],
 'A_infinity':[[str(Ainf[i,j])for j in range(3)]for i in range(3)],
 'v':[str(t)for t in vv],'w':[str(t)for t in ww],
 'kernel_leading_coefficient':[str(t/16)for t in ww],
 'canonical_factor':f'-2*pi*I/{s.factorial(m-1)}',
 'counterterms_at_most':m,
 'pairing':'-2*pi*I/(m-1)! * FP integral_1^x_B K_B(x) F_q^-(x) dx',
 'actual_full_pairing_evaluated':False}
(ROOT/f'pairing_kernel_d{d}.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
print('exported exact homogeneous data and verified cubic-field endpoint identities:',d,H,m)
