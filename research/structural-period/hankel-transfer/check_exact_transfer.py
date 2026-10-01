"""Original exact checks only. Does not import or execute upstream source."""
from fractions import Fraction as F
import json
q=(1,-2); pq=(-2,1)
det=q[0]*pq[1]-q[1]*pq[0]
assert det==-3
# sqrt(3)<7/4: both sides positive and square inequality exact.
assert F(7,4)**2>3
assert -1+3*F(7,4)*F(1,10)==-F(19,40)
# denominator 1-u^2+u^4=(u^2-1/2)^2+3/4;
# numerator bound 1+3sqrt(3)+1 < 29/4, so |R|<29/3<10.
assert F(29,3)<10
assert F(9,10)**10<F(1,2)
bound=-F(19,32000)+F(10,2**20)
assert bound<0
# Unit-translation values for g_r=(x-r)^-1 at r=1,2:
# U_q(1)=-1, U_q(2)=3sqrt(3); not a constant periodic sequence.
out={
 "scope":"Exact coefficient and rational-inequality checks; no numerical period evaluation and no Lean run",
 "M":12,"q":q,"P5q":pq,"direction_determinant":det,
 "negative_square_degree":100,"moment_matrix_size":101,
 "strict_rational_upper_bound":str(bound),
 "all_checks_passed":True
}
print(json.dumps(out,ensure_ascii=False,indent=2))
