#!/usr/bin/env python3
"""New exact regression checks. Published audit helpers are explicitly reused.
No transcendental period numerics or monodromy word scan. Not an independent audit.
"""
from pathlib import Path
from hashlib import sha256
import json, resource
resource.setrlimit(resource.RLIMIT_AS,(1024**3,1024**3))
ROOT=Path(__file__).resolve().parent
input_paths=json.loads((ROOT.parent/'PUBLIC_INPUTS.json').read_text())['files']
source=(ROOT.parents[3]/input_paths['PUBLISHED_PEARSON_AUDIT_CHECKER.py']['repository_path']).read_text()
exec(source.split('# Meromorphic rational identity in x=-iy')[0],globals())

def high_extend(M,N,J,Y,R):
    # Y contains u2,u3,u4 followed by the original full source ordering.
    full=[Q(0),Q(0)]+list(Y[:3]); state=[Q(0),Q(0)]+list(Y)
    while len(full)<=R:
        n=len(full)-5;P=pearson(M,N,J,[0]*(2*n)+[1])
        check('exact_x4_divisibility',all(v==0 for v in P[:4]))
        kap=-2*M*(6*N+6+n-J)
        full.append((source_from_state(M,N,J,[0]*(2*n)+[1],state)
                     -sum(P[2*j]*full[j] for j in range(2,len(full))))/kap)
    return full

def high_J(M,N,J,Y):
    a,b=M*(J+1),M*(N+1)
    out=[Q(0)]*3
    out.extend(Y[2+r]/(a*a-r*r) for r in range(1,M))
    out.extend(Y[M+1+r]/(a*a-r*r)+2*r*Y[2+r]/(a*a-r*r)**2 for r in range(1,M))
    P=pearson(M,N,J+1,[1]);B=clean(P[4:]);D=2*a*(a-b)**6
    check('reduced_D2_value',value(B,a)==D and D!=0)
    Q2,rem=divide(plus(B,[-D]),[a*a,0,-1])
    check('reduced_even_degree_four',rem==[0] and len(Q2)<=5 and all(Q2[i]==0 for i in range(1,len(Q2),2)))
    out[0]=(source_from_state(M,N,J+1,[1],[Q(0),Q(0)]+out)
            -sum(Q2[2*j]*Y[j] for j in range((len(Q2)+1)//2)))/D
    out[1]=a*a*out[0]-Y[0];out[2]=a*a*out[1]-Y[1]
    return out

def high_N(M,N,J,Y):
    full=high_extend(M,N,J,Y,10);b=M*(N+1);g=power([b*b,0,-1],6)
    out=[sum(g[2*l]*full[e+l] for l in range(7)) for e in (2,3,4)]
    out.extend(value(g,r)*Y[2+r] for r in range(1,M))
    out.extend(value(deriv(g),r)*Y[2+r]+value(g,r)*Y[M+1+r] for r in range(1,M))
    return out

for M in (3,4,5,7):
    dim=2*M+3
    for N in range(4):
        for h in (1,2,3):
            J=N+h
            for col in range(dim):
                Y=[Q(i==col) for i in range(dim)]
                check('all_free_state_J_quotient',step_J(M,N,J,Y)[2:]==high_J(M,N,J,Y[2:]))
                if h>=2:
                    check('all_free_state_N_quotient',step_N(M,N,J,Y)[2:]==high_N(M,N,J,Y[2:]))
                if col<2:
                    check('low_jets_in_exact_transfer_kernel',all(v==0 for v in high_J(M,N,J,Y[2:])))
    c=tuple([0,1]+[0]*(M-3)+[-1])
    for k in range(1,5):
        Y0,YX=state_pair(M,c,k,2*k)
        for original,which in ((Y0,0),(YX,1)):
            Y=high_J(M,k,2*k,original[2:])
            Y=high_J(M,k,2*k+1,Y)
            Y=high_N(M,k,2*k+2,Y)
            target=state_pair(M,c,k+1,2*k+2)[which][2:]
            check('actual_full_ray_constant_or_period',Y==target)
            high=high_extend(M,k,2*k,original[2:],9)
            for d in range(2,10):
                check('actual_target_d_recovery',high[d]==raw_pair(M,c,k,2*k,d)[which])

import sympy as sp
x,a,b,z,lam=sp.symbols('x a b z lambda')
B=sp.expand((x-b)**6*(x+a)-(x+b)**6*(x-a))
D=2*a*(a-b)**6
quot,rem=sp.div(B-D,a*a-x*x,x)
check('symbolic_B_D2',sp.expand(B.subs(x,a)-D)==0)
check('symbolic_Q2',rem==0 and sp.degree(quot,x)<=4 and sp.expand(quot.subs(x,-x)-quot)==0)
f=2*z**3-5*z**2-12*z-1;ideal=z*z*f
R=sp.rem(256*(1-z)**6*sp.invert((4-z)**2,ideal,z),ideal,z)
full=sp.Matrix(5,5,lambda i,j:sp.expand(sp.rem(z**i*R,ideal,z)).coeff(z,j))
A=full[2:5,2:5]
check('symbolic_limit_strict_quotient',full[2:5,0:2]==sp.zeros(3,2))
expected=sp.Matrix([[2135104,26151808,17177664],[8588832,105201088,69095968],[34547984,423164640,277941008]])
check('exact_A_infinity',A==expected)
char=lam**3-385277200*lam**2+707092545536*lam-17592186044416
check('three_saddle_characteristic',sp.expand(A.charpoly(lam).as_expr()-char)==0)
det=sp.factor((sp.eye(3)-A/16).det())
check('ordinary_at_16_exact_determinant',det==-1556966864)
for d in range(1,9):
    xi=sp.symbols('xi')
    al=[sp.Rational(1,2),sp.Rational(3,4),1,sp.Rational(5,4)]+[1-xi]*6+[1+xi]*6+[1]*(2*d)
    be=[(1-xi)/2,(2-xi)/2,(1+xi)/2,(2+xi)/2]+[1]*11+[2]*(2*d)
    excess=sp.simplify(sum(be)-sum(al))
    check('source_excess_constant_half_integer',excess==2*d-sp.Rational(3,2))
    check('source_excess_parameter_derivative_zero',sp.diff(excess,xi)==0)

result={'status':'passed','counts':dict(counts),'total_checks':sum(counts.values()),
 'resource_limit_bytes':1024**3,'computation_type':'Exact Fraction and small symbolic identities; no numerical period or word scans',
 'independent_audit':False,'reused_helpers':'Published Pearson independent audit, definitions only; source hash recorded',
 'published_helper_sha256':sha256(source.encode()).hexdigest(),
 'ordinary_determinant':str(det),'A_infinity':[[int(v) for v in A.row(i)] for i in range(3)],
 'scope':'Regression checks only; all-parameter proof and ordinary analytic lifting are in the manuscript.'}
print(json.dumps(result,ensure_ascii=False,indent=2))
