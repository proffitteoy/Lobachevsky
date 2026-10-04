#!/usr/bin/env python3
import sympy as S,json,pathlib,time
start=time.time(); c,g,z=S.symbols('c gamma z')
# Fixed four symbolic recurrence identities; no k or prime selection.
def fc(a,j):return S.rf(a,j)**2/(S.factorial(j)*S.rf(c,j))
H=[S.factor(sum(fc(c/2-g,a)*fc(c/2+g,j-a) for a in range(j+1))) for j in range(5)]
for j in range(4):
    A=(j+1)*(j+c)*(j+2*c-1)
    B=(2*j+2*c-1)*(j*(j+2*c-1)+c*c/2+2*g*g)
    C=(j+c-1)**3
    value=A*H[j+1]-B*H[j]+(C*H[j-1] if j else 0)
    assert S.cancel(value)==0
# Independently audit the cleared symmetric-square ODE coefficients.
p=c/z-1/(1-z);q=-c*c/(4*z*(1-z))-g*g/(z*(1-z)**2)
D=z*z*(1-z)**2
A=D;B=3*z*(1-z)*(c-(c+1)*z)
C=(2*c*c-c)*(1-z)**2+z*z-(c*c+4*c)*z*(1-z)-4*g*g*z
E=(1-2*c)*(c*c/2+2*g*g)+c**3*z
assert S.cancel(B-3*p*D)==0
assert S.cancel(C-(S.diff(p,z)+4*q+2*p*p)*D)==0
assert S.cancel(E-(2*S.diff(q,z)+4*p*q)*D)==0
# The r=3 spectral polynomial's highest coefficient agrees with Chu.
assert S.cancel(S.Poly(H[3],g).coeff_monomial(g**6)-S.rf(2*c+2,3)/(S.factorial(3)*S.rf(c,3)**2))==0
out={'all_assertions_passed':True,'symbolic_recurrence_indices':[0,1,2,3],
'symmetric_square_coefficient_identities':3,'highest_coefficient_r3':True,
'no_k_prime_or_rank_scan':True,'seconds':time.time()-start}
pathlib.Path(__file__).with_name('SPECTRAL_DIAGONAL_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
