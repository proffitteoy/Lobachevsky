#!/usr/bin/env python3
"""Independent exact checks supporting the written quadratic-cover audit.
No imports from author or earlier audit implementations. Finite checks are not
used in place of the arbitrary-parameter arguments in the accompanying audit.
"""
from collections import Counter
from pathlib import Path
from hashlib import sha256
import argparse
import json
import sympy as s

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--author-dir", "--base-author-dir", type=Path,
    default=HERE.parent/"lobachevsky-global-monodromy-20261002",
    help="Directory containing the accepted three-moment manuscript")
parser.add_argument("--full-audit-dir", type=Path,
    default=HERE.parent/"lobachevsky-full-extension-audit-20261002",
    help="Directory containing the accepted full-extension audit")
parser.add_argument("--refinement-dir", type=Path,
    default=HERE.parent/"lobachevsky-actual-connection-refinement-20261002",
    help="Directory containing REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md")
parser.add_argument('--repository-root', type=Path, default=HERE.parents[3])
args = parser.parse_args()
input_paths=json.loads((HERE.parent/'PUBLIC_INPUTS.json').read_text())['files']

counts = Counter()
def check(name, condition):
    assert bool(condition), name
    counts[name] += 1

y, e, xi, j, r, n = s.symbols('y epsilon xi j r n')
b = 1+e
c = 2+j*e
# Normalized Pearson polynomials use h=Mk, epsilon=1/k and y=x/h.
for nn in range(9):
    P = s.Poly(s.expand(y**4*((y-b)**6*(y+c)*y**(2*nn)
                     -(y+b)**6*(y-c)*(y+e)**(2*nn))), y)
    check('normalized_high_coefficient',
          s.expand(P.nth(2*nn+10)+8+2*(6+nn-j)*e)==0)
    check('exact_x4_divisibility', all(P.nth(i)==0 for i in range(4)))
    F=y**(2*nn+4)*(y-b)**6*(y+c)
    source_v=s.expand((F+y*s.diff(F,y)).subs(y,xi*e))
    source_z=s.expand((r*F).subs(y,xi*e))
    for channel in (source_v,source_z):
        pe=s.Poly(channel,e)
        check('source_epsilon_divisibility',
              all(pe.nth(i)==0 for i in range(2*nn+4)))
    # Fixed nodes with nonzero xi have exact source order 2n+4, unless a
    # weighting/linear combination subsequently cancels it.
    check('source_v_first_coefficient',
          s.expand(s.Poly(source_v,e).nth(2*nn+4)-2*(2*nn+5)*xi**(2*nn+4))==0)
    check('source_z_first_coefficient',
          s.expand(s.Poly(source_z,e).nth(2*nn+4)-2*r*xi**(2*nn+4))==0)

# J quotient: all denominators are units at epsilon=0. The normalized
# source row is the n=0 expression just checked, hence divisible by e^4.
a=2+(j+1)*e
B=s.expand((y-b)**6*(y+a)-(y+b)**6*(y-a))
D=2*a*(a-b)**6
Q,rem=s.div(B-D,a*a-y*y,y)
check('J_quotient_exact', rem==0)
check('J_quotient_degree', s.degree(Q,y)<=4)
check('J_D_is_unit', D.subs(e,0)==4)
node_den=a*a-xi*xi*e*e
check('J_source_denominator_is_unit', node_den.subs(e,0)==4)
Nsrc=(b*b-xi*xi*e*e)**6
check('N_source_value_is_unit', Nsrc.subs(e,0)==1)
# The derivative-source off-diagonal after h^-12 scaling is O(e^2).
check('N_source_derivative_offdiagonal_order_two',
      s.Poly(-12*r*e**2*(b*b-xi*xi*e*e)**5,e).nth(0)==0
      and s.Poly(-12*r*e**2*(b*b-xi*xi*e*e)**5,e).nth(1)==0)

# A separate direct quotient calculation verifies the ordinary certificate.
z=s.symbols('z'); f=2*z**3-5*z**2-12*z-1
mult=s.rem(256*(1-z)**6*s.invert((4-z)**2,f,z),f,z)
A=s.Matrix(3,3,lambda i,j:s.expand(s.rem(z**i*mult,f,z)).coeff(z,j))
check('ordinary_determinant', (s.eye(3)-A/16).det()==-1556966864)

# Edge parameters: smallest M, first ray index, both intermediate J steps,
# and restoration beyond the stored moments. This is an implementation
# check; positivity for arbitrary k,n is proved in the audit.
for MM in (3,4,5,7):
    for kk in (1,2,7):
        for jj in (0,1,2):
            for nn in (0,1,5,17):
                kappa=-2*MM*(4*kk+6+nn-jj)
                check('legal_Pearson_denominator',kappa != 0)
        for jj in (0,1):
            aa=MM*(2*kk+jj+1); bb=MM*(kk+1)
            check('legal_J_D',2*aa*(aa-bb)**6>0)
            for rr in range(1,MM):
                check('legal_J_source_denominator',aa*aa-rr*rr>0)

# The exact exponent bookkeeping, including arbitrarily large fixed d.
d=s.symbols('d',integer=True,positive=True)
beta=2*d-s.Rational(3,2)
check('moment_restoration_exponent',s.simplify(beta+4-2*d)==s.Rational(5,2))
check('direct_source_restoration_exponent',s.simplify(beta-(2*d-4))==s.Rational(5,2))
for dd in (2,3,4,5,18,100):
    check('edge_d_positive_final_exponent',
          (2*dd-s.Rational(3,2))+4-2*dd==s.Rational(5,2))
# Arbitrary noninteger half-exponents cannot produce an ordinary-resonance
# zero. These examples include very negative forcing exponents.
for exponent in [s.Rational(-41,2),s.Rational(-1,2),s.Rational(5,2),s.Rational(405,2)]:
    for order in range(21):
        check('nonzero_half_integer_falling_factorial',
              s.prod(exponent-i for i in range(order))!=0)

# Separately reviewed local source normalization: symbolic gamma recurrence
# and exact finite regression identities, independent of the author's code.
n=s.symbols('n',integer=True,nonnegative=True)
check('symbolic_half_gamma_recurrence',
      s.simplify(-4*(n+1)/((2*n+2)*(2*n+1))-1/(-n-s.Rational(1,2)))==0)
sinc_power=(s.sin(s.pi*xi)/(s.pi*xi))**5
check('symbolic_source_amplitude_derivative',
      s.simplify(s.diff(sinc_power,xi)-5*sinc_power*(s.pi*s.cot(s.pi*xi)-1/xi))==0)
for dd in range(2,22):
    beta=2*dd-s.Rational(3,2); m=2*dd-1
    check('gamma_Abelian_normalization',
          s.simplify(s.gamma(-beta)*(-1)**m*s.prod(beta-j for j in range(m))-s.sqrt(s.pi))==0)
    check('gamma_amplitude_sign_and_factor',
          s.simplify(4*s.gamma(-beta)/s.sqrt(2*s.pi)+2**(4*dd-1)*s.sqrt(2)*s.factorial(2*dd-1)/s.factorial(4*dd-2))==0)

base=args.author_dir
audit=args.full_audit_dir
pins={}
for path in [base/'EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md',
             args.repository_root/input_paths['PEARSON_SOURCE_ORIGINAL.md']['repository_path'],
             audit/'INDEPENDENT_FULL_EXTENSION_AUDIT.md',
             args.refinement_dir/'REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md']:
    pins[path.name]=sha256(path.read_bytes()).hexdigest()
print(json.dumps({'status':'passed','independent_author_or_auditor_code_imports':False,
 'total_checks':sum(counts.values()),'counts':dict(counts),'input_sha256':pins,
 'proof_boundary':'The written all-parameter degree, valuation and continuation arguments establish the theorem; finite checks only audit implementation.'},indent=2))
