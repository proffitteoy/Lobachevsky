"""Exact checks for the actual source reflection and resonant quotient.

No period-independence assumption. These finite checks verify implementations;
all-parameter statements are proved separately in REPORT_ZH.md.
"""
from __future__ import annotations
from pathlib import Path
import sys,json,hashlib
import sympy as s
ROOT=Path(__file__).resolve().parent
OLD=ROOT/'input/Lobachevsky_full_source_return_20261006/input/Lobachevsky_source_global_connection_20261006'
sys.path.insert(0,str(OLD))
from pearson_direct import ray,source_coeff
k,v,xi,x=s.symbols('k v xi x');c=s.Rational(2,3);rho=-s.Rational(1,3)
counts={};records={}
def check(name,expr):
    if isinstance(expr,(bool,s.logic.boolalg.BooleanTrue,s.logic.boolalg.BooleanFalse)):
        ok=bool(expr)
    else: ok=s.cancel(expr)==0
    if not ok:raise AssertionError((name,expr))
    counts[name]=counts.get(name,0)+1

def ratio(t,u,d):
    gr=s.prod(4*t+i for i in range(2,6))/(16*(t+1)**12)*((t+1)/(t+2))**(2*d)
    return gr*((t+1)**2-u*u)**6/(((2*t+1)**2-u*u)*((2*t+2)**2-u*u))
def refl(t,u):
    return (u/(1-u))**5*((t+1-u)/(t+u))**6*(t+u/2)/(t+(1-u)/2)
R=refl(k,xi)
check('reflection_initial',refl(0,xi)-1)
check('reflection_ratio',refl(k+1,xi)*ratio(k,xi,2)-refl(k,xi)*ratio(k,1-xi,2))
check('reflection_involution',refl(k,xi)*refl(k,1-xi)-1)
C=s.Matrix([[R,0],[-s.diff(R,xi),-R]])
for entry in C.subs(xi,1-xi)*C-s.eye(2):check('reflection_jet_involution',entry)
for n in range(4):
    vec=source_coeff(n,xi,2)/16**n
    other=source_coeff(n,1-xi,2)/16**n
    rr=refl(n,xi)
    check('reflection_coefficients',other[0]-rr*vec[0])
    check('reflection_derivative',other[1]+s.diff(rr,xi)*vec[0]+rr*vec[1])

def polynomials(d):
    # Uncancelled actual source equation, valid for every fixed d >= 2.
    Q=v**12*(v+1)**(2*d)*((2*v-1)**2-xi**2)*((2*v)**2-xi**2)
    P=s.prod(4*v+i for i in range(2,6))*(v+1)**(2*d)*((v+1)**2-xi**2)**6/16
    return s.Poly(Q,v),s.Poly(P,v)
for d in (2,3,8):
    Q,P=polynomials(d)
    qdiv,qrem=s.div(Q,s.Poly(v+xi/2,v));pdiv,prem=s.div(P,s.Poly(v+xi/2,v))
    check('quotient_source_exact_division',qrem.as_expr())
    check('quotient_source_remainder',prem.as_expr()-P.eval(-xi/2))
    check('quotient_source_remainder_value',prem.as_expr().subs(xi,c))
    check('quotient_source_remainder_derivative',s.diff(prem.as_expr(),xi).subs(xi,c))
    for order in range(6):
        check('source_sixth_order_resonance',s.diff(P.eval(-xi/2),xi,order).subs(xi,c))
    check('source_monomial_solution',Q.eval(rho).subs(xi,c))
    check('source_monomial_solution',P.eval(rho).subs(xi,c))
    # Operator product identities through the first parameter jet.
    check('source_jet_operator_identity',s.expand((qdiv.as_expr()*(v+xi/2)-Q.as_expr()).subs(xi,c)))
    check('source_jet_operator_identity',s.expand(s.diff(qdiv.as_expr()*(v+xi/2)-Q.as_expr(),xi).subs(xi,c)))
    check('source_jet_operator_identity',s.expand((pdiv.as_expr()*(v+xi/2)-P.as_expr()).subs(xi,c)))
    check('source_jet_operator_identity',s.expand(s.diff(pdiv.as_expr()*(v+xi/2)-P.as_expr(),xi).subs(xi,c)))
    if d==2:
        records['quotient_source_d2']={'Q':str(s.factor(qdiv.as_expr().subs(xi,c))),
                                     'P':str(s.factor(pdiv.as_expr().subs(xi,c))),
                                     'dQ':str(s.factor(s.diff(qdiv.as_expr(),xi).subs(xi,c))),
                                     'dP':str(s.factor(s.diff(pdiv.as_expr(),xi).subs(xi,c)))}
# The genuinely reduced order-15 source equation for d=2,...,5.
for dd in (2,3,4,5):
    Ap=[s.Rational(1,2),s.Rational(3,4),s.Rational(5,4)]+[1-xi]*6+[1+xi]*6
    Dp=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[s.Integer(1)]*(11-2*dd)+[s.Integer(2)]*(2*dd)
    PP=s.Poly(s.prod(v+a for a in Ap),v); QQ=s.Poly(s.prod(v+b-1 for b in Dp),v)
    qd,qr=s.div(QQ,s.Poly(v+xi/2,v));pd,pr=s.div(PP,s.Poly(v+xi/2,v))
    check('reduced_order_15',QQ.degree()==15 and PP.degree()==15)
    check('reduced_order_14',qd.degree()==14 and pd.degree()==14)
    check('reduced_jet_factor',qr.as_expr())
    check('reduced_jet_factor',pr.as_expr().subs(xi,c))
    check('reduced_jet_factor',s.diff(pr.as_expr(),xi).subs(xi,c))
K,ell=s.symbols('K ell')
y=K*x**rho;z=K*x**rho*(ell-s.log(x)/2)
th=lambda f:s.simplify(x*s.diff(f,x))
check('exceptional_block_removed',th(y)+y/3)
check('exceptional_block_removed',th(z)+z/3+y/2)

data=json.loads((ROOT/'filtered_coupling.json').read_text())
B=s.Matrix([[s.sympify(a,locals={'k':k})for a in row]for row in data['B']])
BF=s.Matrix([[s.sympify(a,locals={'k':k})for a in row]for row in data['filtered_B']])
F=s.Matrix([[k+s.Rational(1,3),0],[s.Rational(1,2),k+s.Rational(1,3)]])
for a in BF*F-B:check('actual_coupling_identity',a)
for i in range(3):
    for j in range(2):
        for mat,label,minimum in ((B,'raw_coupling_vanishing',5+j),(BF,'filtered_coupling_vanishing',4+j)):
            num,den=s.fraction(s.cancel(mat[i,j]));poly=s.Poly(num,k)
            for o in range(minimum):check(label,s.diff(num,k,o).subs(k,rho))
            check(label+'_denominator',den.subs(k,rho)!=0)
            check(label+'_sharp',s.diff(num,k,minimum).subs(k,rho)!=0)
# Independent original finite-update matrices, not only the saved expressions.
for n in (1,2,3):
    original=ray(n,c,2)
    for a in original[:3,3:]-B.subs(k,n):check('original_update_crosscheck',a)
    src=source_coeff(n,c,2)
    filtered=F.subs(k,n)*src
    for a in original[:3,3:]*src-BF.subs(k,n)*filtered:check('original_forcing_preserved',a)
check('retained_boundary',F.subs(k,0)*s.Matrix([1,0])==s.Matrix([s.Rational(1,3),s.Rational(1,2)]))

# Directly generated source coupling at s=-1/3 with symbolic parameter.
cdata=json.loads((ROOT/'coupling_at_exponent.json').read_text())
for row in cdata['B']:
    for j,expr in enumerate(row):
        ex=s.sympify(expr,locals={'xi':xi});num,den=s.fraction(s.cancel(ex))
        for o in range(5+j):check('parameter_vanishing',s.diff(num,xi,o).subs(xi,c))
        check('parameter_vanishing_safe',den.subs(xi,c)!=0)

# Homogeneous companion, original degree bound, and endpoint multiplicities.
A=s.Matrix([[s.sympify(a,locals={'k':k})for a in row]for row in data['A']])
Qd=k**2*(k+1)**12*(k+2)**5*(4*k+7)*(4*k+9)/16
Pd=(Qd*A).applyfunc(s.cancel)
for a in Pd:check('moment_polynomial',s.denom(a)==1 or not s.denom(a).has(k))
Ainf=Pd.applyfunc(lambda a:s.Poly(a,k).nth(21))
check('moment_leading_matrix',Ainf==s.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]]))
check('moment_ordinary_at_reflection',(s.eye(3)-Ainf/16).det()!=0)
for a in B:
    num,den=s.fraction(s.cancel(Qd*a));poly,_=s.div(s.Poly(num,k),s.Poly(den,k))
    check('forcing_degree_bound',poly.degree()<=17)
for d in (2,3,5,8,9):
    H=max(21,2*d+5);m=H-2*d-3;beta=2*d-s.Rational(3,2)
    check('endpoint_exponent',beta-(H-4)==-m-s.Rational(1,2))
    check('endpoint_after_subtraction',-m-s.Rational(1,2)+m==-s.Rational(1,2))
    check('saddle_integrable',m>=2)
# Test finite-part sign with exact half-integer monomials.
t=s.symbols('t',positive=True)
for m in (2,14):
    for j in range(m):
        exponent=j-m-s.Rational(1,2)
        primitive=-t**(exponent+1)/(exponent+1)
        check('finite_part_orientation',s.diff(primitive,t)+t**exponent)
records['assertions']=sum(counts.values());records['categories']=counts
records['field']='Q; source sample xi=2/3; no unknown period set to zero'
records['not_done']=['No numerical or interval evaluation of the full B pairing integral.','No global integer word or positive CDT budget.','No independent mathematical review.']
records['sources']={'actual_frozen_commit':'995355a9c74885918bfaeea7ea8a495dbc952b1f',
 'prior_report_sha256':hashlib.sha256((ROOT/'input/Lobachevsky_full_source_return_20261006/REPORT_ZH.md').read_bytes()).hexdigest()}
path=ROOT/'checks.recomputed.json'
path.write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
frozen=ROOT/'checks.json'
if '--freeze' in sys.argv: frozen.write_bytes(path.read_bytes())
elif frozen.exists():
    assert json.loads(frozen.read_text())==records
print(json.dumps({'assertions':records['assertions'],'categories':counts,'frozen_match':frozen.exists()},ensure_ascii=False,indent=2))
