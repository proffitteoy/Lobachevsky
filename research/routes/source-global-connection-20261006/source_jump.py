"""Exact xi=0 source return: symbolic constants, no numerical continuation."""
import sympy as s
z,L=s.symbols('z L', positive=True)
# K(a)=-16**(-a)*beta(2*a,-1/2). Derivatives of log K at a=1.
k0=s.Rational(1,4)
l1=-2
l2=12-4*s.pi**2/3
l3=96*s.zeta(3)-112
K=[k0,k0*l1,s.expand(k0*(l2+l1*l1)),s.expand(k0*(l3+3*l1*l2+l1**3))]
P=s.expand(K[0]*L**3/6-K[1]*L**2/2+K[2]*L/2-K[3]/6)
def origin_polynomial():return P

def regular_coefficient(m,d=2):
    return s.rf(s.Rational(3,2),m)*4**m/(2*s.factorial(m)*(1+s.Rational(m,2))**(2*d))
if __name__=='__main__':
    print('K derivatives',K)
    print('P(L)=',P)
    print('H4 principal=',s.expand(-s.Rational(5,2)*P))
    print('regular first coefficients',[regular_coefficient(m) for m in range(6)])
    assert s.diff(P,L,3)==s.Rational(1,4)
    assert s.diff(P,L,4)==0
