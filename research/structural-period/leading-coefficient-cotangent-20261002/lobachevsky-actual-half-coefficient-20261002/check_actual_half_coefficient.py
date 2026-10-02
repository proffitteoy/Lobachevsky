#!/usr/bin/env python3
"""Exact regression checks and a q-specific cyclotomic vanishing test.
No numerical periods, monodromy, or normal-basis assumptions.
Finite tests accompany the proof; they do not prove uniform injectivity.
"""
import argparse
from collections import Counter
from fractions import Fraction
from math import gcd, lcm
import json
import sympy as s

COUNTS=Counter()
def check(name, condition):
    if not condition:
        raise AssertionError(name)
    COUNTS[name]+=1


def primitive_angles(M):
    return [a for a in range(1,(M+1)//2) if gcd(a,M)==1]


def monic_remainder(coeffs, modulus):
    """Ascending integer coefficients, monic modulus."""
    out=list(coeffs)
    n=len(modulus)-1
    assert modulus[-1]==1
    for j in range(len(out)-1,n-1,-1):
        c=out[j]
        if c:
            for i in range(n+1):
                out[j-n+i]-=c*modulus[i]
    return out[:n]+[0]*max(0,n-len(out))


def cyclotomic_matrix(M):
    if M<3: raise ValueError('M must be at least 3')
    X=s.Symbol('X')
    phi=s.Poly(s.cyclotomic_poly(2*M,X),X)
    modulus=[int(phi.nth(j)) for j in range(phi.degree()+1)]
    shifts={5:1,3:-3,1:2,-1:2,-3:-3,-5:1}
    aa=primitive_angles(M)
    cols=[]
    for a in aa:
        coeffs=[0]*(2*M)
        for r in range(1,M):
            for j,c in shifts.items():
                coeffs[((2*a+j)*r)%(2*M)]+=c
                coeffs[((-2*a+j)*r)%(2*M)]-=c
        cols.append(monic_remainder(coeffs,modulus))
    return aa,modulus,cols


def rank_mod_prime(cols,p=1000000007):
    """An exact finite-field rank; full column rank certifies rank over Q."""
    if not cols: return 0
    mat=[[int(v)%p for v in row] for row in zip(*cols)]
    nr,nc=len(mat),len(mat[0]);rank=0
    for j in range(nc):
        pivot=next((i for i in range(rank,nr) if mat[i][j]),None)
        if pivot is None: continue
        mat[rank],mat[pivot]=mat[pivot],mat[rank]
        inv=pow(mat[rank][j],p-2,p)
        mat[rank]=[(v*inv)%p for v in mat[rank]]
        for i in range(rank+1,nr):
            if mat[i][j]:
                c=mat[i][j]
                mat[i]=[(u-c*v)%p for u,v in zip(mat[i],mat[rank])]
        rank+=1
    return rank


def q_test(M,q):
    aa,phi,cols=cyclotomic_matrix(M)
    bad=set(q)-set(aa)
    if bad: raise ValueError(f'Non-admitted angle indices: {sorted(bad)}; allowed={aa}')
    qq=[Fraction(q.get(a,0)) for a in aa]
    scale=lcm(*(v.denominator for v in qq))
    out=[sum(int(scale*qq[i])*cols[i][j] for i in range(len(aa))) for j in range(len(phi)-1)]
    return {'M':M,'q':{str(a):str(v) for a,v in zip(aa,qq)},
            'q_clearing_denominator':scale,
            'phi_2M_ascending':phi,
            'scaled_P_remainder_ascending':out,
            'B_2_zero':all(v==0 for v in out),
            'criterion':'B_2(0)=0 iff this exact remainder is zero',
            'scope':'Original source approach; d>=3 has B_d(0)=0 on every branch independently of this test.'}


def run_checks(max_M=80):
    y,Z=s.symbols('y Z')
    f=2*Z**3-5*Z**2-12*Z-1
    bp=s.expand((y-1)**6*(y+2)-(y+1)**6*(y-2))
    check('limiting_Pearson_polynomial',s.expand(bp+4*f.subs(Z,y*y))==0)
    q,rem=s.div(bp-4,4-y*y,y)
    check('J_polynomial_quotient',rem==0 and q==8*y**4+12*y**2)
    # State is (m2,m3,m4,H); construct limiting sourced restoration directly.
    moments={2:s.Matrix([[1,0,0,0]]),3:s.Matrix([[0,1,0,0]]),4:s.Matrix([[0,0,1,0]])}
    for e in range(5,31):
        moments[e]=(20*moments[e-1]+48*moments[e-2]+4*moments[e-3]
                    -s.Matrix([[0,0,0,2 if e==5 else 0]]))/8
    w=s.Matrix([s.Rational(1,2),0,0,1])
    for e,row in moments.items():
        check('all_tested_restoration_cancellations',(row*w)[0]==(s.Rational(1,2) if e==2 else 0))
    J=s.Matrix([[0,-3,-2,s.Rational(1,8)],[-1,-12,-8,s.Rational(1,2)],[-4,-49,-32,2],[0,0,0,s.Rational(1,4)]])
    N=s.zeros(4)
    for i,e in enumerate((2,3,4)):
        row=s.zeros(1,4)
        for ell in range(7): row+=s.binomial(6,ell)*(-1)**ell*moments[e+ell]
        N[i,:]=row
    N[3,3]=1
    W=s.Matrix([s.Rational(1,2),0,0])
    check('J_source_symbol',J[:3,3]==(s.eye(3)/4-J[:3,:3])*W)
    check('N_source_symbol',N[:3,3]==(s.eye(3)-N[:3,:3])*W)
    ray=256*N*J*J
    A=s.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
    check('actual_ray_A_infinity',ray[:3,:3]==A)
    check('complete_ray_source_symbol',ray[:3,3]==(16*s.eye(3)-A)*W)
    check('source_diagonal_limit',ray[3,3]==16)
    check('ordinary_determinant',(s.eye(3)-A/16).det()==-1556966864)
    for d in range(2,21):
        beta=2*d-s.Rational(3,2)
        for L in range(4,25):
            check('ordinary_gamma_factor',s.ff(beta,L-4)/s.ff(beta+4,L)==1/s.rf(beta+1,4))
        check('full_restoration_common_factor',s.ff(beta+4,2*d)/s.rf(beta+1,4)==s.ff(beta,2*d-4))
        check('restoration_final_exponent',beta+4-2*d==s.Rational(5,2))
    xi=s.Symbol('xi',positive=True)
    kap=-s.Rational(16,15)*s.sqrt(2)*(s.sin(s.pi*xi)/(s.pi*xi))**5
    check('weighted_source_derivative_cancellation',s.simplify(5*kap+xi*s.diff(kap,xi)-5*s.pi*xi*s.cot(s.pi*xi)*kap)==0)
    check('trigonometric_scalar_factor',s.simplify(-s.Rational(1,2)*xi**4*(5*kap+xi*s.diff(kap,xi))-8*s.sqrt(2)/(3*s.pi**4)*s.sin(s.pi*xi)**4*s.cos(s.pi*xi))==0)
    X=s.Symbol('X')
    check('Laurent_product_coefficients',s.expand((X-X**-1)**4*(X+X**-1)-(X**5-3*X**3+2*X+2/X-3/X**3+1/X**5))==0)
    # Independent direct Laurent reduction for small M, all admitted columns.
    for M in range(3,13):
        aa,phi,cols=cyclotomic_matrix(M)
        phip=sum(v*X**j for j,v in enumerate(phi))
        for a,col in zip(aa,cols):
            direct=s.expand(sum((X**(2*a*r)-X**(-2*a*r))*(X**r-X**(-r))**4*(X**r+X**(-r)) for r in range(1,M)))
            pp=s.Poly(s.expand(direct*X**((2*a+5)*M)),X)
            reduced=s.rem(pp.as_expr(),phip,X)
            # Undo the shift in Q[X]/Phi using the root-of-unity period.
            undo=(-((2*a+5)*M))%(2*M)
            reduced=s.rem(reduced*X**undo,phip,X)
            check('direct_cyclotomic_columns',s.expand(reduced-sum(c*X**j for j,c in enumerate(col)))==0)
    finite_ranks=[]
    for M in range(3,max_M+1):
        aa,phi,cols=cyclotomic_matrix(M)
        rank=rank_mod_prime(cols)
        # Report, do not silently upgrade a possible partial rank to a Q-rank claim.
        finite_ranks.append({'M':M,'directions':len(aa),'rank_mod_1000000007':rank,'Q_full_rank_certified':rank==len(aa)})
        COUNTS['finite_modular_rank_tests']+=1
    check('M3_nonzero_exact_test',not q_test(3,{1:1})['B_2_zero'])
    check('zero_q_exact_test',q_test(15,{})['B_2_zero'])
    return {'status':'passed','counts':dict(COUNTS),'total_checks':sum(COUNTS.values()),
            'symbolic_ray_source_H_column':[int(v) for v in ray[:3,3]],
            'finite_rank_results':finite_ranks,
            'finite_rank_boundary':'Full modular rank proves full Q-rank only for each displayed M. It is not a proof for untested M.',
            'uniform_theory':'The manuscript proves B_d(0)=0 for d>=3 on every reachable branch and the displayed d=2 formula.',
            'M3_q1_example':'B_2(0)=243*sqrt(2)/(2*pi^4)',
            'no_claims':['uniform rational injectivity','first nonzero coefficient after cancellation','cross-saddle connection','global good sheet','original conjecture','CDT positive margin']}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--M',type=int)
    parser.add_argument('--q',help='rational directions, e.g. 1:1,2:-3/2')
    parser.add_argument('--max-test-M',type=int,default=80)
    args=parser.parse_args()
    if args.M is not None:
        q={}
        if args.q:
            for item in args.q.split(','):
                a,b=item.split(':');q[int(a)]=Fraction(b)
        result=q_test(args.M,q)
    else:
        result=run_checks(args.max_test_M)
    print(json.dumps(result,indent=2))
