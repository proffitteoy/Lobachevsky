#!/usr/bin/env python3
"""Independent exact algebra checks for the full-extension audit.

No author/helper imports, no period numerics, and no monodromy-word scan.
SymPy performs exact polynomial/rational arithmetic only. General analytic
claims are proved in the accompanying audit rather than inferred from tests.
"""
from pathlib import Path
from hashlib import sha1, sha256
from collections import Counter
import argparse
import json
import resource
import sympy as s

resource.setrlimit(resource.RLIMIT_AS, (1024**3, 1024**3))
HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument('--author-dir', type=Path,
    default=HERE.parent/'lobachevsky-global-monodromy-20261002')
parser.add_argument('--repository-root', type=Path, default=HERE.parents[3])
args = parser.parse_args()
counts = Counter()

def check(label, condition):
    assert bool(condition), label
    counts[label] += 1

# Public-byte provenance is checked against a Git tree fetched separately by
# this reviewer from the pinned commit, not against author assertions alone.
public = json.loads((HERE/'public-tree-pins.json').read_text())
check('public_tree_complete', public.get('tree_truncated') is False)
input_pins = []
for row in public['entries']:
    name = Path(row['path']).name
    if name == 'check_pearson_system_independent.py':
        name = 'PUBLISHED_PEARSON_AUDIT_CHECKER.py'
    raw = (args.repository_root/row['path']).read_bytes()
    git_hash = sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()
    check('public_input_git_blob_identity', git_hash == row['sha'])
    check('public_input_byte_count', len(raw) == row['size'])
    input_pins.append(dict(path=row['path'], git_blob_sha=git_hash,
        bytes=len(raw), sha256=sha256(raw).hexdigest()))
check('all_six_public_inputs_present', len(input_pins) == 6)

x, a, b, M, z, lam, k, xi = s.symbols('x a b M z lambda k xi')
E = s.expand

# Exact J closure for completely free moment/source data, at symbolic a,b.
B = E((x-b)**6*(x+a)-(x+b)**6*(x-a))
D2 = 2*a*(a-b)**6
Q2, rem2 = s.div(B-D2, a*a-x*x, x)
Q0, rem0 = s.div(x**4*B-a**4*D2, a*a-x*x, x)
check('symbolic_J_B_even_degree_at_most_six',
      E(B.subs(x,-x)-B)==0 and s.degree(B,x)<=6)
check('symbolic_J_D2', E(B.subs(x,a)-D2)==0)
check('symbolic_J_Q2_exact_even_integral',
      rem2==0 and s.degree(Q2,x)<=4 and E(Q2.subs(x,-x)-Q2)==0
      and s.Poly(Q2,x,a,b).domain == s.ZZ)
check('symbolic_J_full_high_quotient_relation',
      rem0==0 and E(Q0-x**4*Q2+D2*(x*x+a*a))==0)
u=s.symbols('u0:5'); source=s.symbols('source')
new0=(source-sum(Q0.coeff(x,2*i)*u[i] for i in range(5)))/(a**4*D2)
new2=s.cancel(a**4*new0-a*a*u[0]-u[1])
reduced=(source-sum(Q2.coeff(x,2*i)*u[i+2] for i in range(3)))/D2
check('symbolic_J_free_state_u2_identity', s.cancel(new2-reduced)==0)
check('symbolic_J_low_inputs_zero',
      s.diff(new2,u[0])==0 and s.diff(new2,u[1])==0)
check('degree_drop_exception_at_a_equals_6b', s.degree(B.subs(a,6*b),x)<6)

# Source-free low jets never enter supplementary even moments or N updates.
for n in range(6):
    P=E(x**4*((x-b)**6*(x+a)*x**(2*n)
              -(x+b)**6*(x-a)*(x+M)**(2*n)))
    check('Pearson_x4_divisibility', all(P.coeff(x,j)==0 for j in range(4)))
    check('Pearson_high_coefficient',
          E(P.coeff(x,2*n+10)-(2*a-12*b-2*n*M))==0)
    check('Pearson_top_degree', s.degree(P,x)<=2*n+10)
for e in (2,3,4):
    test=E(x**(2*e)*(b*b-x*x)**6)
    check('N_test_no_low_jet_input', test.coeff(x,0)==test.coeff(x,2)==0)
    check('N_test_degree_requires_at_most_u10', s.degree(test,x)<=20)

# Normalized leading relation and the 3x3 quotient, constructed directly in
# Q[z]/(f), rather than by copying a submatrix of the author's matrix.
y,eps,j=s.symbols('y epsilon j')
f=2*z**3-5*z**2-12*z-1
check('normalized_Pearson_limit',
      E(y**4*((y-1)**6*(y+2)-(y+1)**6*(y-2))+4*y**4*f.subs(z,y*y))==0)
for n in range(6):
    lead=2*(2+j*eps)-12*(1+eps)-2*n*eps
    check('normalized_reconstruction_denominator',
          E(lead+8+2*eps*(6+n-j))==0)
check('normalized_J_D2_limit',
      (2*(2+(j+1)*eps)*(1+j*eps)**6).subs(eps,0)==4)
check('Geronimus_denominator_invertible_mod_f', f.subs(z,4)==-1)
R=s.rem(256*(1-z)**6*s.invert((4-z)**2,f,z),f,z)
A=s.Matrix(3,3,lambda i,j:E(s.rem(z**i*R,f,z)).coeff(z,j))
expected=s.Matrix([[2135104,26151808,17177664],
                   [8588832,105201088,69095968],
                   [34547984,423164640,277941008]])
check('independent_three_moment_limit',A==expected)
char=lam**3-385277200*lam**2+707092545536*lam-17592186044416
check('independent_characteristic_polynomial',E(A.charpoly(lam).as_expr()-char)==0)
det=s.factor((s.eye(3)-A/16).det())
check('independent_ordinary_determinant',det==-1556966864)
check('char_at_16_matches_determinant',s.cancel(char.subs(lam,16)/16**3)==det)

# Exact source coefficient ratio, with the arbitrary-d factor left symbolic:
# both ratios below are multiplied by ((k+1)/(k+2))**(2*d).
alpha=[s.Rational(1,2),s.Rational(3,4),1,s.Rational(5,4)]+[1-xi]*6+[1+xi]*6
beta=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[1]*11
raw_ratio=s.prod(4*k+i for i in (2,3,4,5))*((k+1)**2-xi**2)**6 / (
    (k+1)**12*((2*k+1)**2-xi**2)*((2*k+2)**2-xi**2))
hyper_ratio=16*s.prod(k+t for t in alpha)/((k+1)*s.prod(k+t for t in beta))
check('source_coefficient_ratio_all_k_xi',s.cancel(raw_ratio-hyper_ratio)==0)
check('source_constant_term',s.rf(s.Rational(1,2),0)==1)
d=s.symbols('d',integer=True,positive=True)
excess=s.simplify(sum(beta)-sum(alpha)+2*d)
p=16+2*d
rho=s.simplify(excess-p+1)
check('source_excess_all_d_xi',excess==2*d-s.Rational(3,2))
check('source_excess_xi_derivative',s.diff(excess,xi)==0)
check('source_companion_residue_constant',rho==-s.Rational(33,2))
check('source_residue_xi_derivative',s.diff(rho,xi)==0)
check('source_residue_d_derivative',s.diff(rho,d)==0)

# Explicit theta-to-ordinary conversion: the highest derivative coefficient
# of theta^H is z^H, and theta^(H-1) cannot contribute at that order.
g=s.Function('g')(z)
current=g
for H in range(1,9):
    current=E(z*s.diff(current,z))
    check('theta_highest_ordinary_coefficient',
          current.coeff(s.diff(g,z,H))==z**H)

# Corollary algebra in a symbolic test representation. The general proof is
# the rank-one tensor multiplication in the audit, not this representation.
aa,bb,cc,dd,ee,ff=s.symbols('aa bb cc dd ee ff')
T=s.diag(1,1,-1,-1); E0=(s.eye(4)-T)/2
h1=s.Matrix([1,0,0,0]); h2=s.Matrix([0,1,0,0])
l1=s.Matrix([[0,aa,bb,cc]]); l2=s.Matrix([[dd,0,ee,ff]])
Ns=[h1*l1,h2*l2]; hs=[h1,h2]; ls=[l1,l2]; Ks=[]
for h,l,N in zip(hs,ls,Ns):
    J=s.eye(4)+N
    K=T*J*T*(s.eye(4)-N)
    check('commutator_rank_one_formula', K==s.eye(4)-2*h*l*E0)
    check('commutator_variation_nilpotent',(K-s.eye(4))**2==s.zeros(4))
    check('commutator_involution_conjugates_inverse',T*K*T==2*s.eye(4)-K)
    Ks.append(K)
for K in Ks:
    for L in Ks:
        check('all_commutator_cross_variations_zero',
              (K-s.eye(4))*(L-s.eye(4))==s.zeros(4))
check('two_commutators_commute',Ks[0]*Ks[1]==Ks[1]*Ks[0])

primary=args.author_dir/'EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md'
result=dict(status='passed',independent_author_code_imports=False,
    total_checks=sum(counts.values()),counts=dict(counts),
    source_commit=public['source_commit'],input_pins=input_pins,
    audited_primary_sha256=sha256(primary.read_bytes()).hexdigest(),
    audited_corollary_sha256=sha256((args.author_dir/'ACTUAL_SADDLE_COMMUTATOR_WORDS_ZH.md').read_bytes()).hexdigest(),
    exact_determinant=str(det),source_residue=str(rho),
    A_infinity=[[int(v) for v in A.row(i)] for i in range(3)],
    computation='Exact symbolic polynomial/rational identities only; no numerical monodromy scan.',
    scope='These checks support the written general proof; they do not prove global good-sheet availability.')
print(json.dumps(result,indent=2,ensure_ascii=False))
