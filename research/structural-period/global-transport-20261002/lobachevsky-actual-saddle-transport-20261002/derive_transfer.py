from pathlib import Path
import sympy as s, json, time
ROOT=Path(__file__).resolve().parent
x,k,a,b=s.symbols('x k a b')
def clean(e): return s.cancel(e)
def J(N,J):
    a=J+1;b=N+1
    B=s.Poly(s.expand((x-b)**6*(x+a)-(x+b)**6*(x-a)),x)
    D=2*a*(a-b)**6
    Q,rem=s.div(B-s.Poly(D,x),s.Poly(a*a-x*x,x))
    assert rem.is_zero
    r=s.Matrix([[-Q.nth(2*j)/D for j in range(3)]])
    r1=a*a*r-s.Matrix([[1,0,0]])
    r2=a*a*r1-s.Matrix([[0,1,0]])
    return s.Matrix.vstack(r,r1,r2).applyfunc(clean)
def N(N,J):
    b=N+1
    rows={i:s.eye(3)[i-2,:] for i in range(2,5)}
    for n in range(6):
        print('extend',n,flush=True)
        P=s.Poly(s.expand(x**4*((x-b)**6*(x+J)*x**(2*n)-(x+b)**6*(x-J)*(x+1)**(2*n))),x)
        kap=-2*(6*N+6+n-J)
        assert s.expand(P.nth(2*n+10)-kap)==0
        row=s.zeros(1,3)
        for e in range(2,n+5): row-=P.nth(2*e)*rows[e]/kap
        rows[n+5]=row.applyfunc(clean)
    result=s.zeros(3)
    for e in range(2,5):
        row=s.zeros(1,3)
        for l in range(7): row+=s.binomial(6,l)*b**(12-2*l)*(-1)**l*rows[e+l]
        result[e-2,:]=row.applyfunc(clean)
    return result
if __name__=='__main__':
    start=time.time()
    J1=J(k,2*k);J2=J(k,2*k+1);NN=N(k,2*k+2)
    print('steps computed',time.time()-start,flush=True)
    raw=(NN*J2*J1).applyfunc(clean)
    gr=s.prod(4*k+i for i in range(2,6))/(k+1)**12
    A0=(s.diag(*[(k+1)**(-2*e) for e in range(2,5)])*raw*s.diag(*[k**(2*e) for e in range(2,5)])*gr).applyfunc(clean)
    Q=s.lcm([s.denom(e) for e in A0]);Q=s.Poly(Q,k).monic().as_expr()
    P=(Q*A0).applyfunc(clean)
    assert all(s.denom(e)==1 for e in P)
    data={'variable':'k','d_factor':'((k+1)/(k+2))**(2*d)','A0':[[str(s.factor(e)) for e in A0.row(i)] for i in range(3)],'Q0':str(s.factor(Q)),'H0':s.degree(Q,k),'P0':[[str(s.factor(e)) for e in P.row(i)] for i in range(3)]}
    data['H0']=int(data['H0'])
    (ROOT/'exact_transfer.json').write_text(json.dumps(data,indent=2))
    (ROOT/'transfer_expression.txt').write_text('Q0(k) = '+str(s.factor(Q))+'\n\n'+ '\n'.join(f'A0[{i+1},{j+1}] = {s.factor(A0[i,j])}' for i in range(3) for j in range(3)))
    print('Q0',s.factor(Q),'H0',s.degree(Q,k),'elapsed',time.time()-start,flush=True)
    lim=A0.applyfunc(lambda v:s.limit(v,k,s.oo));print('Ainf',lim)
    print('A1',A0.applyfunc(lambda v:s.limit(k*(v-s.limit(v,k,s.oo)),k,s.oo)))
