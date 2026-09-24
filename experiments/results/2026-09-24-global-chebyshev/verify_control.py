#!/usr/bin/env python3
"""Independent prefix-sum check of the stored even-parity control examples.
This verifies finite identities and bounds; the target relation is exact
by the Bernoulli polynomial identity, not by a numerical residual.
"""
from pathlib import Path
from fractions import Fraction as F
import json,sys
import sympy as sp
import general_filter as gf
sys.set_int_max_str_digits(0)
HERE=Path(__file__).resolve().parent

def main():
    data=json.loads((HERE/'CONTROL_EVEN_PARITY.json').read_text())
    field=gf.RealCyclotomic(12)
    expected_values=[sp.Rational(2)*sp.bernoulli(2,sp.Rational(a,12)) for a in [1,5]]
    assert expected_values==[sp.Rational(13,72),sp.Rational(-11,72)]
    assert 11*expected_values[0]+13*expected_values[1]==0
    checks=[]
    for model in data:
        d=model['d'];x=sp.Symbol('x')
        poly=sp.Poly((1+(-1)**d*sp.chebyshevt(d,2*x-1))/2,x)
        R=[int(poly.nth(k)) for k in range(d+1)]
        A=[(-1)**(d-j)*R[d-j] for j in range(d+1)]
        D=int(poly.eval(-1));L=6*d+2
        assert D>0 and sum(A)==D
        B=[]
        for a in [1,5]:
            part=[F(0),F(0)];result=[F(0),F(0)]
            for k in range(1,L+1):
                v=gf.coeff_asc(field.v[(a*k)%12],2)
                for i in range(2):part[i]+=v[i]/(k*k)
                if k>=2 and (k-2)%6==0:
                    j=d-(k-2)//6
                    for i in range(2):result[i]+=A[j]*part[i]/D
            B.append(result)
        assert B==[list(map(F,row)) for row in model['beta_power_basis_ascending']]
        root=tuple(map(F,model['root_interval']))
        assert field.psi.count_roots(sp.Rational(root[0]),sp.Rational(root[1]))==1
        assert field.psi.count_roots(sp.Rational(root[1]),sp.oo)==0
        iv=[gf.interval_eval_asc(row,root) for row in B]
        assert iv==[tuple(map(F,row)) for row in model['beta_intervals']]
        J=[sum((F(c,(6*k+v)**2) for k,c in enumerate(R)),F(0)) for v in [1,2,3]]
        assert all(j>0 for j in J)
        assert list(map(F,model['deltas']))==[4*J[2]/D]*2
        cert=gf.score(model['certificate']['Q'],model)
        assert cert==model['certificate']
        assert cert['det_Q']==-1 and int(cert['excluded_relation_height'])<=12
        rational_coeff=sp.Matrix([[sp.Rational(c) for c in row] for row in B])
        assert rational_coeff.det()!=0
        checks.append({'d':d,'independent_prefix_sum':True,'root_interval':True,
            'exact_error_bound':True,'finite_algebraic_basis':True,
            'exact_integer_certificate':True,'Xi_display':cert['Xi_display'],
            'excluded_relation_height':cert['excluded_relation_height']})
        print('control',d,'PASS',flush=True)
    out={'status':'all seven finite controls independently re-read and verified',
         'target_relation':'11*f_1_plus(1)+13*f_5_plus(1)=0',
         'not_a_counterexample_to_Milnor_B':True,'records':checks}
    (HERE/'CONTROL_VERIFICATION.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':main()
