"""One fixed 12x12 algebraic determinant, no moving-parameter calculations."""
import sympy as s
import json,sys
from pathlib import Path
from sympy.polys.matrices import DomainMatrix
A=int(sys.argv[1]) if len(sys.argv)>1 else 7
assert A in (1,7)
z=s.sqrt(3);K=s.QQ.algebraic_field(z)
def rho(n):return 9-8*int(n%12==0)-2*int(n%12==1)
H=s.Matrix(12,12,lambda a,b:sum(q*s.Rational(rho(a+b+A+u),(a+b+A+u)**2)for u,q in enumerate((1,-z,1))))
d=s.expand(K.to_sympy(DomainMatrix.from_Matrix(H).convert_to(K).det()));aa,bb=d.as_coeff_Add();bb=s.simplify(bb/z)
den=s.ilcm(s.denom(aa),s.denom(bb));a=int(aa*den);b=int(bb*den)
assert d!=0
norm=s.factor(d*d.xreplace({z:-z}))
rec={'A':A,'matrix':'H_ab=sum Qu*rho(a+b+A+u)/(a+b+A+u)^2, a,b=0..11, rho(n)=9-8*[12|n]-2*[n=1 mod12]','determinant':{'rational_numerator':str(a),'sqrt3_numerator':str(b),'denominator':str(den)},'norm_numerator':str(s.numer(norm)),'norm_denominator':str(s.denom(norm)),'all_assertions_passed':True}
Path(__file__).with_name(f'FIXED_THICK_CORNER_A{A}_DETERMINANT.json').write_text(json.dumps(rec,indent=2));print('Fixed 12x12 determinant nonzero; norm numerator bits',int(s.numer(norm)).bit_length())
