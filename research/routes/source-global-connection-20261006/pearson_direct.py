"""Direct finite Pearson updates, following the original source_closure.py formulas."""
import sympy as s
x=s.symbols('x')
def cm(A): return A.applyfunc(s.cancel)
def sr(phi,loc):
    return s.Matrix([[(phi+x*s.diff(phi,x)).subs(x,loc),(x*phi).subs(x,loc)]])
def J_step(N,J,loc):
    N,J,loc=map(s.sympify,(N,J,loc));a,b=J+1,N+1
    bb=s.Poly((x-b)**6*(x+a)-(x+b)**6*(x-a),x);D=2*a*(a-b)**6
    q,r=s.div(bb-s.Poly(D,x),s.Poly(a*a-x*x,x));assert r.is_zero
    row=s.Matrix([[-q.nth(2*j)/D for j in range(3)]])
    hh=s.Matrix.vstack(row,a*a*row-s.Matrix([[1,0,0]]),a**4*row-s.Matrix([[a*a,1,0]]))
    gg=a*a-loc*loc;cc=s.Matrix([[1/gg,0],[2*loc/gg**2,1/gg]])
    kk=s.Matrix([1,a*a,a**4])*sr(x**4*(x-b)**6*(x+a),loc)*cc/D
    return cm(hh.row_join(kk).col_join(s.zeros(2,3).row_join(cc)))
def N_step(N,J,loc):
    N,J,loc=map(s.sympify,(N,J,loc));b=N+1
    rows={e:s.eye(5)[e-2,:] for e in (2,3,4)}
    am=x**4*(x-b)**6*(x+J);ap=x**4*(x+b)**6*(x-J)
    for n in range(6):
        pn=s.Poly(am*x**(2*n)-ap*(x+1)**(2*n),x);kap=-2*(6*N+6+n-J)
        assert pn.nth(2*n+10)==kap
        rr=s.zeros(1,3).row_join(sr(am*x**(2*n),loc))
        for e in range(2,n+5):rr-=pn.nth(2*e)*rows[e]
        rows[n+5]=cm(rr/kap)
    top=s.Matrix.vstack(*[cm(sum((s.binomial(6,l)*b**(12-2*l)*(-1)**l*rows[e+l] for l in range(7)),s.zeros(1,5))) for e in (2,3,4)])
    hh=(b*b-loc*loc)**6;cc=s.Matrix([[hh,0],[-12*loc*(b*b-loc*loc)**5,hh]])
    return top.col_join(s.zeros(2,3).row_join(cc))
def ray(k,loc,d=2):
    k,loc=map(s.sympify,(k,loc));t=N_step(k,2*k+2,loc)*J_step(k,2*k+1,loc)*J_step(k,2*k,loc)
    gr=s.prod(4*k+i for i in range(2,6))/(k+1)**12*((k+1)/(k+2))**(2*d)
    le=s.diag(*[(k+1)**(-2*e) for e in (2,3,4)],1,1);ri=s.diag(*[k**(2*e) for e in (2,3,4)],1,1)
    return cm(gr*le*t*ri)
def source_coeff(k,loc,d=2):
    v=s.symbols('v')
    ex=s.factorial(4*k+1)/(s.factorial(k)**12*(k+1)**(2*d))*s.prod((j*j-v*v)**5 for j in range(1,k+1))/s.prod(j*j-v*v for j in range(k+1,2*k+1))
    return s.Matrix([ex.subs(v,loc),s.diff(ex,v).subs(v,loc)])
