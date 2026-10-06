"""Non-interval, two-origin analytic continuation cross-checks.
These are diagnostics, not arithmetic/nonvanishing certificates.
"""
from pathlib import Path
import json
import mpmath as mp
import sympy as sp
from return_formula import return_value, local_jump, exceptional_coefficient, exceptional_log_derivative
mp.mp.dps=95
x=mp.mpf(1)/4
rows=[]
for qs,d in [('1/12',2),('1/4',2),('1/3',2),('5/12',2),('1/2',2),('2/3',2),('5/6',2),('1/3',3),('1/3',5)]:
    q=sp.Rational(qs);xi=mp.mpf(int(q.p))/int(q.q)
    left=return_value(xi,x,d,180);right=local_jump(q,x,d,500)
    diff=abs(left-right)
    assert diff<mp.mpf('1e-50')
    rows.append({'xi':qs,'d':d,'x':'1/4','origin_formula':mp.nstr(left,65),
                 'local_frobenius':mp.nstr(right,65),'absolute_computed_difference':mp.nstr(diff,15)})
    print(qs,d,mp.nstr(diff,6),flush=True)
out={'precision_digits':95,'origin_terms':180,'local_at_one_terms':500,
     'rigorous_interval_certificate':False,
     'meaning':'difference between computed expressions, NOT a proven error bound',
     'rows':rows,'K2':mp.nstr(exceptional_coefficient(2),65),
     'L2':mp.nstr(exceptional_log_derivative(2),65)}
Path(__file__).with_name('numerical_checks.json').write_text(json.dumps(out,indent=2)+'\n')
