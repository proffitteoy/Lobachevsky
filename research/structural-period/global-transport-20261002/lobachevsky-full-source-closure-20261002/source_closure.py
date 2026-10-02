#!/usr/bin/env python3
"""Exact rational circuit for the actual high-three-moment sourced ray.
No period values, numerical fitting, remote access, or source edits are used.
All arguments may be SymPy expressions; symbolic k with rational xi is supported.
"""
from pathlib import Path
import sympy as s
x,k,xi=s.symbols('x k xi')
ROOT=Path(__file__).resolve().parent

def clean(v): return s.cancel(v)
def cm(A): return A.applyfunc(clean)
def source_row(phi,loc):
    return s.Matrix([[s.expand(phi+x*s.diff(phi,x)).subs(x,loc),
                      s.expand(x*phi).subs(x,loc)]])

def J_step(N,J,loc):
    """5x5 matrix on (u2,u3,u4,value,xi derivative), unnormalized."""
    a,b=J+1,N+1
    B=s.Poly(s.expand((x-b)**6*(x+a)-(x+b)**6*(x-a)),x)
    D=2*a*(a-b)**6
    Q,rem=s.div(B-s.Poly(D,x),s.Poly(a*a-x*x,x))
    assert rem.is_zero
    row=s.Matrix([[-Q.nth(2*j)/D for j in range(3)]])
    H=s.Matrix.vstack(row,a*a*row-s.Matrix([[1,0,0]]),
                       a**4*row-s.Matrix([[a*a,1,0]]))
    g=a*a-loc*loc
    C=s.Matrix([[1/g,0],[2*loc/g**2,1/g]])
    phi=x**4*(x-b)**6*(x+a)
    K=s.Matrix([1,a*a,a**4])*source_row(phi,loc)*C/D
    return cm(H.row_join(K).col_join(s.zeros(2,3).row_join(C)))

def N_step(N,J,loc):
    """Uses all six actual sourced Pearson recovery steps, n=0,...,5."""
    b=N+1
    rows={e:s.eye(5)[e-2,:] for e in (2,3,4)}
    for n in range(6):
        am=x**4*(x-b)**6*(x+J)
        ap=x**4*(x+b)**6*(x-J)
        pn=s.Poly(s.expand(am*x**(2*n)-ap*(x+1)**(2*n)),x)
        kap=-2*(6*N+6+n-J)
        assert s.expand(pn.nth(2*n+10)-kap)==0
        sr=s.zeros(1,3).row_join(source_row(am*x**(2*n),loc))
        for e in range(2,n+5): sr-=pn.nth(2*e)*rows[e]
        rows[n+5]=cm(sr/kap)
    top=s.zeros(3,5)
    for e in (2,3,4):
        top[e-2,:]=cm(sum((s.binomial(6,l)*b**(12-2*l)*(-1)**l*rows[e+l]
                          for l in range(7)),s.zeros(1,5)))
    h=(b*b-loc*loc)**6
    C=s.Matrix([[h,0],[-12*loc*(b*b-loc*loc)**5,h]])
    return top.col_join(s.zeros(2,3).row_join(C))

def gamma_ratio(K,d):
    K=s.sympify(K)
    return s.prod(4*K+i for i in range(2,6))/(K+1)**12*((K+1)/(K+2))**(2*d)

def ray(K,loc,d):
    K,loc=s.sympify(K),s.sympify(loc)
    T=cm(N_step(K,2*K+2,loc)*J_step(K,2*K+1,loc)*J_step(K,2*K,loc))
    left=s.diag(*[(K+1)**(-2*e) for e in (2,3,4)],1,1)
    right=s.diag(*[K**(2*e) for e in (2,3,4)],1,1)
    return cm(gamma_ratio(K,d)*left*T*right)

def tau(K,loc,d):
    h=((K+1)**2-loc**2)**6/(((2*K+1)**2-loc**2)*((2*K+2)**2-loc**2))
    return clean(gamma_ratio(K,d)*h)

def source_polys(d):
    q=(k+1)**12*(k+2)**(2*d)*((2*k+1)**2-xi**2)*((2*k+2)**2-xi**2)
    p=s.prod(4*k+i for i in range(2,6))*(k+1)**(2*d)*((k+1)**2-xi**2)**6
    return s.Poly(q,k),s.Poly(p,k)

def source_companion(d,loc,z=None):
    """Explicit 2n by 2n rational first-order source matrix, S then d_xi S."""
    z=z or s.Symbol('z')
    q,p=source_polys(d); n=q.degree()
    theta=s.Symbol('theta')
    op=s.Poly(q.as_expr().subs(k,theta-1)-z*p.as_expr().subs(k,theta),theta)
    lc=op.nth(n)
    A=s.zeros(2*n)
    for offset in (0,n):
        for j in range(n-1): A[offset+j,offset+j+1]=1/z
    for j in range(n):
        A[n-1,j]=-op.nth(j).subs(xi,loc)/(z*lc)
        A[2*n-1,n+j]=-op.nth(j).subs(xi,loc)/(z*lc)
        A[2*n-1,j]=-s.diff(op.nth(j),xi).subs(xi,loc)/(z*lc)
    return A

def safe_clearer(M,d):
    """Displayed all-location denominator; deliberately nonminimal, monic."""
    Q=k**6*(k+1)**26*(k+2)**(2*d)*(2*k+1)*(2*k+2)*s.prod(4*k+4+n for n in range(6))
    for r in range(1,M):
        loc=s.Rational(r,M)
        Q*=((2*k+1)**2-loc**2)**2*((2*k+2)**2-loc**2)**2
    return Q/s.LC(s.Poly(Q,k))

def euler_chain(alpha,m,input_name='f'):
    """Specification retaining every homogeneous Euler kernel.
    For j=1,...,m: z y_j'=alpha*y_j + y_(j-1), y_0=f.
    The actual germ is y_j=sum_(k>=1) f_k/(k-alpha)^j z^k.
    """
    return {'alpha':str(alpha),'length':m,'input':input_name,
            'equations':'z*y_j_prime=alpha*y_j+y_(j-1)',
            'actual_boundary':'coefficientwise k>=1; no constant or Euler-kernel additions',
            'ambient_kernels':'retained, not quotiented out'}

def audited_polys(d):
    """Read audited polynomial data only; do not execute its author modules."""
    import json
    path=ROOT.parent/'lobachevsky-actual-saddle-transport-20261002'/'exact_transfer.json'
    data=json.loads(path.read_text())
    P0=s.Matrix([[s.sympify(v,locals={'k':k}) for v in row] for row in data['P0']])
    Qd=k**2*(k+1)**max(16-2*d,0)*(k+2)**(2*d+1)*(4*k+7)*(4*k+9)/16
    return Qd,P0*(k+1)**max(2*d-16,0),max(21,2*d+5)

def partial_fraction_data(value):
    """Return polynomial and {(alpha,j): coefficient} over Q; linear poles only."""
    polynomial=s.Integer(0); fractions={}
    for term in s.Add.make_args(s.apart(value,k)):
        num,den=s.fraction(term)
        if not den.has(k): polynomial+=term;continue
        const,fac=s.factor_list(den,k)
        assert len(fac)==1 and s.degree(fac[0][0],k)==1
        f,j=fac[0];alpha=s.solve(f,k)[0]
        coefficient=s.cancel(term*(k-alpha)**j)
        assert not coefficient.has(k)
        fractions[alpha,j]=fractions.get((alpha,j),0)+coefficient
    return s.Poly(polynomial,k),fractions

def full_companion(M,d,verbose=False):
    """Construct the actual unchanged-H full first-order matrix.
    Order: moment derivative blocks, source jets/constants, Euler chains.
    Every auxiliary homogeneous direction is retained. No minimal quotient.
    Returns (matrix,metadata); may take minutes for large M,d.
    """
    import json
    z=s.Symbol('z'); Qd,Pd,H=audited_polys(d); n=2*d+16
    Z=s.zeros((2*n+1)*(M-1)); output=s.zeros(3,Z.rows)
    data=[];chains=[]
    for r in range(1,M):
        loc=s.Rational(r,M); offset=(2*n+1)*(r-1); const=offset+2*n
        Z[offset:offset+2*n,offset:offset+2*n]=source_companion(d,loc,z)
        # The checked 1/3 witness may be reused exactly; all other positions are derived.
        witness=ROOT/'symbolic-ray-d2-xi-one-third.json'
        if loc==s.Rational(1,3) and witness.exists():
            vals=json.loads(witness.read_text())['entries']
            B=s.Matrix([[s.sympify(vals[i][j],locals={'k':k}) for j in (3,4)] for i in range(3)])
            B=cm(B*((k+1)/(k+2))**(2*d-4))
        else: B=ray(k,loc,d)[:3,3:]
        if verbose: print('rational B derived',M,d,r,flush=True)
        decompositions={}; orders={}
        for e in range(3):
          for a in range(2):
            poly,frac=partial_fraction_data(clean(Qd*B[e,a]))
            assert poly.is_zero or poly.degree()<n
            decompositions[e,a]=(poly,frac)
            for (alpha,j) in frac:
                assert alpha<=0
                orders[a,alpha]=max(orders.get((a,alpha),0),j)
        chain_index={}
        for (a,alpha),order in sorted(orders.items(),key=lambda pair:(pair[0][0],pair[0][1])):
            start=Z.rows;Z=Z.row_join(s.zeros(Z.rows,order)).col_join(s.zeros(order,Z.cols+order))
            output=output.row_join(s.zeros(3,order))
            for j in range(1,order+1):
                idx=start+j-1;chain_index[a,alpha,j]=idx;Z[idx,idx]=alpha/z
                if j==1:
                    Z[idx,offset+a*n]=1/z
                    if a==0:Z[idx,const]=-1/z
                else:Z[idx,idx-1]=1/z
            chains.append({'r':r,'input':'S-c' if a==0 else 'T','alpha':str(alpha),'length':order,'start_in_source_state':start})
        for (e,a),(poly,frac) in decompositions.items():
            if not poly.is_zero:
                for (j,),coeff in poly.terms():output[e,offset+a*n+j]+=coeff
                if a==0:output[e,const]-=poly.nth(0)
            for (alpha,j),coeff in frac.items():output[e,chain_index[a,alpha,j]]+=coeff
        data.append({'r':r,'xi':str(loc),'source_offset':offset,'constant_index':const,
                     'max_polynomial_degree':max([-1]+[int(p.degree()) for p,f in decompositions.values() if not p.is_zero])})
    # Obtain the original differential moment polynomial coefficients.
    theta=s.Symbol('theta');qshift=s.Poly(s.expand(Qd.subs(k,theta-1)),theta)
    ppolys=[[s.Poly(Pd[e,f],k) for f in range(3)] for e in range(3)]
    Ainf=s.Matrix([[p.LC() for p in row] for row in ppolys])
    inverse=(s.eye(3)-z*Ainf).inv()
    Dmom=s.zeros(3*H)
    for j in range(H-1):Dmom[3*j:3*j+3,3*j+3:3*j+6]=s.eye(3)/z
    for j in range(H):
        Cj=qshift.nth(j)*s.eye(3)-z*s.Matrix([[ppolys[e][f].nth(j) for f in range(3)] for e in range(3)])
        Dmom[3*(H-1):3*H,3*j:3*j+3]=-inverse*Cj/z
    coupling=s.zeros(3*H,Z.rows);coupling[-3:,:]=inverse*output
    full=Dmom.row_join(coupling).col_join(s.zeros(Z.rows,3*H).row_join(Z))
    return full,{'M':M,'d':d,'H':H,'moment_dimension':3*H,'source_dimension':Z.rows,'total_dimension':full.rows,
                 'source_order_per_channel':n,'source_blocks':data,'Euler_chains':chains,
                 'source_poles':['0','1/16'],'actual_Euler_boundaries':'coefficientwise k>=1, zero kernel additions',
                 'ambient_Euler_kernels':'all retained'}
