"""Exact low-order checks plus a prescribed degree-76 kernel; no large determinants.
The proof for every order is in BASELINE_GERONIMUS_FINITE_CHANNEL_ZH.md.
"""
import sympy as sp

t=sp.Symbol('t')

def arcsine_moment(k):
    return sp.binomial(k,k//2)/sp.Integer(2)**k if k%2==0 else sp.S.Zero

def eta0_moment(k):
    return arcsine_moment(k)+arcsine_moment(k+1)

def c(k):
    return 8*(8*eta0_moment(k+3)-4*eta0_moment(k+2)-4*eta0_moment(k+1)+eta0_moment(k))

def apply(poly,moment):
    return sp.expand(sum(a*moment(k[0]) for k,a in sp.Poly(poly,t).terms()))

V=[sp.S.One,2*t-1]
for j in range(1,77):
    V.append(sp.expand(2*t*V[-1]-V[-2]))
assert V[3]==8*t**3-4*t**2-4*t+1
assert [c(k) for k in range(4)]==[0,0,0,1]
print('Initial jets:',[c(k) for k in range(4)])
for n in [6,13,76]:
    f,rem=sp.div(V[n+1]-V[n],V[3],t)
    assert rem==0 and sp.degree(f,t)==n-2
    # Direct moment checks of all kernel coordinates, not a determinant.
    assert all(apply(sp.expand(f*t**j),c)==0 for j in range(n))
    print(f'n={n}: exact quotient, degree {n-2}, all {n} kernel coordinates vanish')

# Pure Geronimus channel with P=V3, S=t²V3 and eta=S Lambda >0.
S=sp.expand(t*t*V[3]); D=sp.degree(S,t); lead=sp.LC(sp.Poly(S,t))
def eta_moment(k):
    return 8*c(k+5)-4*c(k+4)-4*c(k+3)+c(k+2)
pi=[]; h=[]
for j in range(8):
    f=t**j
    for prev,norm in zip(pi,h):
        f=sp.expand(f-apply(f*prev,eta_moment)/norm*prev)
    pi.append(f);h.append(apply(f*f,eta_moment))
    assert h[-1]>0
for n in [5,6,7,8]:
    A=sp.Matrix(n,n,lambda i,j:c(i+j))
    Em=sp.Matrix(D,D,lambda i,j:apply(t**i*pi[n-D+j],c))
    rhs=(-1)**(D*(n-D))*sp.prod(h[:n-D])*Em.det()/lead**(n-D)
    assert sp.factor(A.det()-rhs)==0
    print(f'n={n}: monic fixed-D determinant factor identity verified (D={D})')
print('All exact checks passed')
