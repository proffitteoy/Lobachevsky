from fractions import Fraction
from math import factorial, comb
import json
import sympy as s

def residue(k,d):
    return sum(Fraction(2*(-1)**j * j**(2*d-4) if d>=2 else 2*(-1)**j, 1 if d>=2 else j*j)*Fraction(factorial(j+k)**6, factorial(j-k-1)**6*factorial(2*k-j)*factorial(2*k+j)) for j in range(k+1,2*k+1))*Fraction(factorial(4*k+1),factorial(k)**12*(k+1)**(2*d))
def direct(k,d):
    t=s.symbols('t'); p=t**d
    for j in range(1,k+1):p*= (t+j*j)**5
    den=s.prod(t+j*j for j in range(k+1,2*k+1))
    p=s.Poly(s.expand(p),t); den=s.Poly(s.expand(den),t)
    rem=s.rem(p,den)
    B=rem.nth(k-1)
    return Fraction((-1)**(d+1)*int(B)*factorial(4*k+1),factorial(k)**12*(k+1)**(2*d))
def ct(k,d):
    m=2*d-4
    a=2*sum(Fraction((-1)**j * (j**m if m>=0 else 1),1 if m>=0 else j**(-m))*comb(4*k,2*k-j)*comb(j+k,2*k+1)**6 for j in range(k+1,2*k+1))
    return Fraction((4*k+1)*(2*k+1)**6*comb(2*k,k)**6,(k+1)**(2*d))*a
assertions=0
for k in range(1,11):
 for d in range(1,7):
  assert direct(k,d)==residue(k,d)==ct(k,d),(k,d)
  assertions+=2
v=s.symbols('v'); u=s.symbols('u'); f=2*u**3-5*u**2-12*u-1
assert s.expand((v-1)**6*(v+2)-(v+1)**6*(v-2))==-4*f.subs(u,v*v)
assert s.rem((u-1)*(11-2*u),f,u)!=0
assert s.gcd((u-1)*(11-2*u),f)==1
print(json.dumps({'coefficient_identity_assertions':assertions,'critical_polynomial_verified':True,'morse_nondegeneracy_verified':True,'b2_first':[str(ct(k,2)) for k in range(1,5)]},indent=2))
