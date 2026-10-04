#!/usr/bin/env python3
"""Small exact checks; no large Hankel determinant or numerical singular-value scan."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sympy as S
x,z,k=S.symbols('x z k')
D=(1-x)**3*(1+3*x)
R=S.series(S.sqrt(D),x,0,10).removeO()
assert S.series(R**2-D,x,0,10).removeO()==0
A=1+3*x*x+15*x**4+93*x**6+639*x**8
F=S.series(R*A,x,0,9).removeO().expand()
assert F.coeff(x,3)==4
assert F.coeff(x,1)==0 and F.coeff(x,2)==0
q=x+2*x**3+9*x**5 # sufficient for the reported coefficients
E=S.series(q**3/(1+q**3),x,0,8).removeO()
C=S.series(q**4/(1+q**4),x,0,9).removeO()
H=S.series(F*(E-k*C),x,0,8).removeO().expand()
assert H.coeff(x,7)==39-4*k
Jodd=S.series(A*q**3/(1-q**6),x,0,8).removeO().expand()
Cs=S.series(A*C,x,0,9).removeO().expand()
odd=[Jodd.coeff(x,2*j+3) for j in range(3)]
even=[Cs.coeff(x,2*j+4) for j in range(3)]
assert odd==[1,9,72] and even==[1,11,98]
assert odd[0]*odd[2]-odd[1]**2==-9
assert even[0]*even[2]-even[1]**2==-23
assert S.Matrix([[0,1],[1,9]]).det()==-1
assert S.expand(D-D.subs(x,-x))==16*x**3
# Exact Schur identity and conjugate-parity identity at a small illustrative size.
B=S.Matrix([[0,1],[1,9]])
C0=S.Matrix([[0,0],[0,1]])
C1=S.Matrix([[0,1],[1,11]])
M=(-k*C0).row_join(B).col_join(B.row_join(-k*C1))
P=S.diag(1,1,-1,-1)
assert M.subs(k,-k)==-P*M*P
assert S.factor(M.det()-B.det()**2*(S.eye(2)-k*k*B.inv()*C1*B.inv()*C0).det())==0
# Direct verification of the universal coefficient of the endpoint expansions.
y=S.symbols('y', positive=True); m=S.symbols('m', positive=True)
u=S.pi*y/(1+y*y);v=S.pi*y*y/(1+y*y)
num=S.cosh(m*u)*S.sin(m*v)+y*S.sinh(m*u)*S.cos(m*v)
den=S.sinh(m*u)**2+S.sin(m*v)**2
assert S.limit(num/den,y,0)==2/(S.pi*m)
# For odd integer m, replacing y=1/z and m*v=m*pi-m*pi*z²+... gives negative lead.
for mm in [1,3,5]:
 val=S.limit((num/den).subs(m,mm)/y**2,y,S.oo)
 assert val==-1/(S.pi*mm)
out={'pass':True,'actual_F_x3':4,'actual_H_x7':'39-4*kappa',
 'gauged_odd_shift3_moments':[str(a) for a in odd], 'odd_minor':-9,
 'gauged_C_shift4_moments':[str(a) for a in even], 'C_minor':-23,
 'checks':['algebraic gauge square','actual F non-even','first kappa-sensitive odd coefficient',
 'two exact indefinite folded minors','small exact parity-conjugation and Schur identity',
 'exact endpoint asymptotic coefficients for m=1,3,5'],
 'limits_note':'General odd-m endpoint statement is proved in the accompanying note; the last three are regression only.'}
Path(__file__).with_name('TWISTED_PARITY_EXACT_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
