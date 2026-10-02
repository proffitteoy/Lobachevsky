#!/usr/bin/env python3
"""New recovery QA, not the original 1023/3143-check scripts.

Exact finite algebra only. It does not prove saddle estimates, a uniform
asymptotic statement, analytic continuation, or the original period relation.
"""
from fractions import Fraction as F
from math import factorial, lcm, ceil
from pathlib import Path
import hashlib
import json
import sympy as S

counts = {}
def check(group, truth):
    if not truth:
        raise AssertionError(group)
    counts[group] = counts.get(group, 0) + 1

z, u, v, x, t, lam = S.symbols('z u v x t lam')
f = 2*z**3-5*z**2-12*z-1
modulus = z**2*f
R = 256*(1-z)**6/(4-z)**2
inv = S.invert((4-z)**2, modulus, z)
expected = S.Matrix([
    [16,-88,132144,1615976,1061680],
    [0,16,530752,6502224,4270176],
    [0,0,2135104,26151808,17177664],
    [0,0,8588832,105201088,69095968],
    [0,0,34547984,423164640,277941008],
])
actual = S.Matrix([[S.Poly(S.rem(z**i*256*(1-z)**6*inv, modulus,z),z).nth(j)
                    for j in range(5)] for i in range(5)])
for i in range(5):
    for j in range(5):
        check('limit_quotient_matrix_entries', actual[i,j] == expected[i,j])
cubic = lam**3-385277200*lam**2+707092545536*lam-17592186044416
check('limit_characteristic', S.expand(actual.charpoly(lam).as_expr()-(lam-16)**2*cubic)==0)
check('R_at_zero', R.subs(z,0)==16)
check('R_derivative_at_zero', S.diff(R,z).subs(z,0)==-88)
for a,b in [(S.Rational(-3,2),-1),(S.Rational(-1,10),S.Rational(-1,12)),(S.Rational(201,50),S.Rational(81,20))]:
    check('exact_root_brackets', f.subs(z,a)*f.subs(z,b)<0)

def rational(q):
    return F(int(S.numer(q)),int(S.denom(q)))
def coeff_mul(a,b,n):
    ans=[F(0)]*(n+1)
    for i,aa in enumerate(a):
        for j,bb in enumerate(b[:n+1-i]):
            ans[i+j]+=aa*bb
    return ans
def positive_coefficient(k,d):
    n=4*k+d+1
    p=[F(1)]+[F(0)]*n
    for _ in range(d): p=coeff_mul(p,[F(1),F(1)],n)
    for j in range(1,k+1):
        for _ in range(5): p=coeff_mul(p,[F(1),1-F(j*j,k*k)],n)
    for j in range(k+1,2*k+1):
        b=F(j*j,k*k)-1
        p=coeff_mul(p,[b**h for h in range(n+1)],n)
    return p[n]

for M in (3,4,5):
    for k in (1,2,3):
        Dk=S.prod(t+(M*j)**2 for j in range(1,k+1))
        E=S.prod(t+(M*j)**2 for j in range(k+1,2*k+1))
        for d in (1,2,3):
            P=t**d*Dk**5
            B=sum(P.subs(t,-(M*j)**2)/S.diff(E,t).subs(t,-(M*j)**2)
                  for j in range(k+1,2*k+1))
            q=rational((-1)**(d+1)*B/S.Integer(M*k)**(8*k+2*d+2))
            check('actual_B_positive_coefficient',q==positive_coefficient(k,d))
            check('actual_B_strict_positive',q>0)
            gamma=F(factorial(4*k+1),M**(8*k)*factorial(k)**12*(k+1)**(2*d))
            check('gamma_ratio',F(factorial(4*(k+1)+1),M**(8*(k+1))*factorial(k+1)**12*(k+2)**(2*d))/gamma ==
                  F((4*k+2)*(4*k+3)*(4*k+4)*(4*k+5),M**8*(k+1)**12)*F(k+1,k+2)**(2*d))
            # Integrality of the period coefficient after the stated good-prime
            # LCM factor is direct and needs no transcendental evaluation.
            b=F((-1)**(d+1))*gamma*rational(B)
            check('B_LCM_integrality',(b*lcm(*range(1,k+2))**(2*d)).denominator==1)

Fmap=lambda y: 8*y*(1+y*y)/(1+y)**4
factored=8*(u-v)*(1-u*v)*(1+S.I*u-S.I*v-u*v)*(1-S.I*u+S.I*v-u*v)/((1+u)**4*(1+v)**4)
check('bivalent_difference_factorization',S.factor(Fmap(u)-Fmap(v)-factored)==0)
check('bivalent_Mobius_form',S.factor(Fmap(u)-(1-((1-u)/(1+u))**4))==0)
rc=S.sqrt(2)-1
check('two_actual_preimages',S.simplify(Fmap(S.I*rc)-2)==0)
check('two_actual_preimages',S.simplify(Fmap(-S.I*rc)-2)==0)
beta2=(1+t*t-S.sqrt(2)*t)/(1+t*t+S.sqrt(2)*t)
check('exact_minimum_beta',S.simplify(beta2-rc**2-2*(S.sqrt(2)-1)*(t-1)**2/(1+t*t+S.sqrt(2)*t))==0)
check('Gamma_quarter_bound',F(4)-F(4,5)+F(2,9)+F(1,2)==F(353,90))
check('Gamma_quarter_bound',F(353,90)<4)
check('Landau_constant_bound',F(353,90)**4/F(36)<8)
for m in range(2,30):
    for Bstar in (6,15,27,100):
        for d in (1,2,5,10):
            row=Bstar*2+4*d
            tau=F(sum(2*i-1 for i in range(2,m+1)),m*m)*row
            check('CDT_array_weight',tau==(1-F(1,m*m))*row)
            check('CDT_array_positive',tau>0)

root=Path(__file__).resolve().parent
source=root/'MULTIVALENT_CDT_MARGIN_AND_REGISTERED_VALUE_BOUND_ZH.md'
if source.exists():
    check('recovered_multivalent_original_hash',hashlib.sha256(source.read_bytes()).hexdigest()==
          '9f69297e8a83699aa12f7d03cff50deb173eb752bfdbf0bbfabbf8eb4c39aa64')
result={
    'status':'passed',
    'kind':'new_exact_recovery_QA_not_original_script_replay',
    'counts':counts,'total_assertions':sum(counts.values()),
    'scope':'finite exact algebra and hash check only; no finite-check-to-general-proof inference',
    'original_recorded_QA_counts':{'ray':1023,'multivalent':3143},
    'original_scripts_recovered':False,
}
(root/'reconstruction-checks.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
print(json.dumps(result,indent=2,ensure_ascii=False))
