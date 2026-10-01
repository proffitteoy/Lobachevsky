"""Supplementary exact checks only; universal claims proved in the Chinese audit."""
from functools import lru_cache
from math import factorial, comb
import sympy as s
z=s.symbols('z')
A=z*(z-1)
b=2; D=7; S=7
indices=[(1,),(2,),(1,1),(3,),(1,2),(2,1),(1,1,1)]
@lru_cache(None)
def coeff(idx,N):
    if len(idx)==1:return s.Rational(1,N**idx[0])
    return sum((coeff(idx[:-1],j) for j in range(1,N)),s.Rational(0))/N**idx[-1]
def adj(P,N):return s.Poly((-1)**N*s.diff(A**N*P,z,N)/factorial(N),z).as_expr()
def poly(n,l):
    P=z**l
    for N in (b*b*n,b*n,n):P=adj(P,N)
    return s.Poly(P,z)
def mom(idx,P,k=0):return sum((v*coeff(idx,int(a[0])+k+1) for a,v in P.terms()),s.Rational(0))
print('one-letter alpha=1 weight<=3 jet determinant',s.factor(s.Matrix([[coeff(idx,j) for j in range(1,D+1)] for idx in indices]).det()))
for n in (1,2):
    ps=[poly(n,l) for l in range(D+1)]
    for l,P in enumerate(ps):
        assert P.degree()==D*n+l
        assert P.LC()==(-1)**(S*n)*comb(b**3*n+l,b*b*n)*comb(b**3*n+l,b*n)*comb(b**3*n+l,n)
        assert all(v.q==1 for v in P.all_coeffs())
        assert all(mom(idx,P,k)==0 for idx in indices for k in range(n))
    theta=s.factor(s.Matrix([[mom(idx,ps[l],n) for l in range(D)] for idx in indices]).det())
    assert theta!=0
    qs=[[s.Poly(sum((v*sum((z**(int(a[0])-1-i)*coeff(idx,i+1) for i in range(int(a[0]))),s.Rational(0)) for a,v in P.terms()),s.Rational(0)),z) for P in ps] for idx in indices]
    def mat_at(beta):return s.Matrix([[P.eval(beta) for P in ps]]+[[P.eval(beta) for P in row] for row in qs])
    target=ps[-1].LC()*theta
    for beta in (0,1,2):assert s.factor(mat_at(beta).det())==target
    print('n',n,'all degrees, leading coefficients, integer P, moment vanishings and determinants at 0,1,2: PASS; theta=',theta)
# Printed Lemma 7.3 differs already at n=2, ell=1.
n=2;ell=1;r=-1/z
printed=sum(s.binomial(n,j)*s.rf(ell-j+1,j)*s.diff(r,z,n-j-1) for j in range(ell+1))
correct=sum(s.binomial(n,j)*s.rf(ell-j+1,j)*z**(ell-j)*s.diff(r,z,n-j-1) for j in range(ell+1))
assert s.simplify(correct+1/z)==0
assert s.simplify(printed-correct)!=0
print('Lemma 7.3 n=2 ell=1: printed coefficient',s.simplify(printed),'correct',s.simplify(correct))
for n in range(1,9):
 for ell in range(n):
  got=sum(s.binomial(n,j)*s.rf(ell-j+1,j)*z**(ell-j)*s.diff(-1/z,z,n-j-1) for j in range(ell+1))
  want=(-1)**(n-ell)*factorial(ell)*factorial(n-ell-1)*z**(ell-n)
  assert s.simplify(got-want)==0
print('shifted partial-fraction coefficient identity n<=8: PASS (general proof in audit)')
