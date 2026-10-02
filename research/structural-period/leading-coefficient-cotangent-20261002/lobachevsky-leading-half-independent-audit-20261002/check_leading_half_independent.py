#!/usr/bin/env python3
"""Fresh independent exact regression checks. No author/prior-audit helpers imported.
The all-fixed-parameter proof is in INDEPENDENT_LEADING_HALF_AUDIT.md.
"""
import json
import sympy as s
from pathlib import Path

checks = []
def eq(label, lhs, rhs):
    if isinstance(lhs, s.MatrixBase) or isinstance(rhs, s.MatrixBase):
        delta = lhs-rhs
        assert all(s.simplify(x)==0 for x in delta), (label, delta)
    else:
        assert s.simplify(lhs-rhs)==0, (label, lhs, rhs)
    checks.append(label)

y, ep, xi, r = s.symbols('y ep xi r', nonzero=True)
B = s.expand((y-1)**6*(y+2)-(y+1)**6*(y-2))
eq('Pearson limiting polynomial', B, -8*y**6+20*y**4+48*y**2+4)
for j in range(3):
    for n in range(5):
        F = y**(2*n+4)*(y-1-ep)**6*(y+2+j*ep)
        V = s.expand((F+y*s.diff(F,y)).subs(y,xi*ep))
        Z = s.expand(r*F.subs(y,xi*ep))
        for power in range(2*n+4):
            eq(f'Pearson v n{n} j{j} ep{power}',V.coeff(ep,power),0)
            eq(f'Pearson z n{n} j{j} ep{power}',Z.coeff(ep,power),0)
        eq(f'Pearson v leading n{n} j{j}', V.coeff(ep,2*n+4),2*(2*n+5)*xi**(2*n+4))
        eq(f'Pearson z leading n{n} j{j}', Z.coeff(ep,2*n+4),2*r*xi**(2*n+4))

# Direct J source columns, including the off-diagonal derivative-source term.
for j in range(2):
    aa, bb, delta = 2+(j+1)*ep, 1+ep, xi*ep
    F = y**4*(y-bb)**6*(y+aa)
    fd = F.subs(y,delta)
    den = aa**2-delta**2
    dd = 2*aa*(aa-bb)**6
    cv = ((F+y*s.diff(F,y)).subs(y,delta)/den + 2*delta**2*fd/den**2)/dd
    cz = r*fd/(den*dd)
    eq(f'J direct v symbol step{j}',s.cancel(cv/ep**4).subs(ep,0),s.Rational(5,8)*xi**4)
    eq(f'J direct z symbol step{j}',s.cancel(cz/ep**4).subs(ep,0),r*xi**4/8)
    eq(f'J source scalar step{j}',(1/den).subs(ep,0),s.Rational(1,4))

DD = B.subs(y,2)
QQ, remainder = s.div(B-DD,4-y*y,y)
eq('J quotient remainder',remainder,0)
eq('J quotient',QQ,8*y**4+12*y**2)
J = s.zeros(3)
for j in range(3):
    J[0,j] = -QQ.coeff(y,2*j)/DD
J[1,:] = 4*J[0,:]-s.Matrix([[1,0,0]])
J[2,:] = 4*J[1,:]-s.Matrix([[0,1,0]])
W = s.Matrix([s.Rational(1,2),0,0])
cJ = s.Matrix([s.Rational(1,8),s.Rational(1,2),2])
eq('J endpoint intertwiner',J*W+cJ,W/4)

# R_e and S_e are homogeneous row and scalar H coefficient at ep^4.
R = {2:s.Matrix([[1,0,0]]),3:s.Matrix([[0,1,0]]),4:s.Matrix([[0,0,1]])}
S = {2:s.S.Zero,3:s.S.Zero,4:s.S.Zero}
for e in range(5,81):
    R[e] = R[e-3]/2+6*R[e-2]+s.Rational(5,2)*R[e-1]
    S[e] = S[e-3]/2+6*S[e-2]+s.Rational(5,2)*S[e-1]-(s.Rational(1,4) if e==5 else 0)
for e in range(2,81):
    eq(f'endpoint restoration e{e}',(R[e]*W)[0]+S[e],s.Rational(1,2) if e==2 else 0)
N=s.Matrix.vstack(*[sum(((-1)**l*s.binomial(6,l)*R[e+l] for l in range(7)),s.zeros(1,3)) for e in range(2,5)])
cN=s.Matrix([sum((-1)**l*s.binomial(6,l)*S[e+l] for l in range(7)) for e in range(2,5)])
eq('N endpoint intertwiner',N*W+cN,W)
A=256*N*J**2
D4=256*(N*J*cJ+N*cJ/4+cN/16)
eq('ray homogeneous matrix',A,s.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]]))
eq('ordinary determinant',(s.eye(3)-A/16).det(),-1556966864)
eq('ray source D4',D4,s.Matrix([-1067544,-4294416,-17273992]))
eq('ray endpoint intertwiner',D4,(16*s.eye(3)-A)*W)
eq('ordinary inverse endpoint',(16*s.eye(3)-A).inv()*D4,W)

for d in range(2,21):
    beta=s.Rational(4*d-3,2)
    P=s.prod(beta+j for j in range(1,5))
    for H in range(4,36):
        ordinary_ratio=s.ff(beta,H-4)/s.ff(beta+4,H)
        eq(f'ordinary inverse d{d} H{H}',ordinary_ratio,1/P)
    target_factor=s.ff(beta,2*d-4)
    eq(f'restoration scalar d{d}',s.ff(beta+4,2*d)/P,target_factor)
    eq(f'gamma restoration scalar d{d}',target_factor,s.gamma(beta+1)/s.gamma(s.Rational(7,2)))
    eq(f'target coefficient d{d}',target_factor*((R[d]*W)[0]+S[d]),s.Rational(1,2) if d==2 else 0)

x = s.symbols('x', positive=True)
kappa=-s.Rational(16,15)*s.sqrt(2)*(s.sin(s.pi*x)/(s.pi*x))**5
eq('d2 normalization from gamma',4*s.gamma(-s.Rational(5,2))/s.sqrt(2*s.pi),-s.Rational(16,15)*s.sqrt(2))
eq('d2 trigonometric coefficient',s.expand_trig(s.simplify(-x**4*(5*kappa+x*s.diff(kappa,x))/2)),8*s.sqrt(2)/(3*s.pi**4)*s.sin(s.pi*x)**4*s.cos(s.pi*x))

out={"checks_passed":len(checks),"scope":"Exact regression only; arbitrary fixed d and all source columns covered by the written proof.","J":str(J),"N":str(N),"cJ":str(cJ),"cN":str(cN),"A_infinity":str(A),"D4_per_H":str(D4)}
Path(__file__).with_name('independent-check-results.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
