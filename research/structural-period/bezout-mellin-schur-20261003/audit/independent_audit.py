#!/usr/bin/env python3
"""Independent exact audit: imports no author/published construction or bounds.

Only SymPy's generic polynomial inversion, rational matrices and HNF are used.
The tested quadratic density is assembled from its two elementary denominators,
then the field arithmetic, generating coefficients, matrices and certificates
are independently reconstructed. This checks bounded cases, not an ideal asymptotic.
"""
from pathlib import Path
from fractions import Fraction as F
from math import prod, factorial, comb, lcm, log, gcd
import hashlib, json, sys
import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form
sys.set_int_max_str_digits(0)
ROOT=Path(__file__).resolve().parents[1]
FILES=['POSITIVE_REFERENCE_GRAM_CERTIFICATE_ZH.md','check_mellin_m0_cauchy.py','check_mellin_gram_bounds.py','mellin-m0-exact-results.json','mellin-gram-bound-results.json',
'published/experiments/results/2026-09-30-arithmetic-integration/algorithms.py',
'published/experiments/results/2026-09-30-pascal-mellin/core.py',
'published/experiments/results/2026-09-30-pascal-mellin/verify_mellin.py']
def hashes():
    out={}
    for p in FILES:
        b=(ROOT/p).read_bytes()
        out[p]={'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha1':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
    return out
PIN=hashes()

class Q:
    rad=2
    def __init__(self,a=0,b=0):
        if isinstance(a,Q): self.a,self.b=a.a,a.b
        else:self.a,self.b=F(a),F(b)
    def __add__(self,y):
        y=Q(y);return Q(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return Q(-self.a,-self.b)
    def __sub__(self,y):return self+-Q(y)
    def __rsub__(self,y):return Q(y)+-self
    def __mul__(self,y):
        y=Q(y);return Q(self.a*y.a+self.rad*self.b*y.b,self.a*y.b+self.b*y.a)
    __rmul__=__mul__
    def __truediv__(self,y):
        y=Q(y);norm=y.a*y.a-self.rad*y.b*y.b
        assert norm
        return self*Q(y.a/norm,-y.b/norm)
    def __rtruediv__(self,y):return Q(y)/self
    def __eq__(self,y):
        y=Q(y);return self.a==y.a and self.b==y.b
    def __bool__(self):return bool(self.a or self.b)
    def conj(self):return Q(self.a,-self.b)
    def sign(self):
        a,b=self.a,self.b
        s=lambda v:(v>0)-(v<0)
        if not a:return s(b)
        if not b:return s(a)
        if s(a)==s(b):return s(a)
        c=a*a-self.rad*b*b
        return s(a) if c>0 else (s(b) if c<0 else 0)
    def ser(self):return [str(self.a),str(self.b)]

def det(A):
    a=[r[:]for r in A];out=Q(1)
    for k in range(len(a)):
        pivot=next((i for i in range(k,len(a))if a[i][k]),None)
        if pivot is None:return Q()
        if pivot!=k:a[k],a[pivot]=a[pivot],a[k];out=-out
        v=a[k][k];out=out*v
        for i in range(k+1,len(a)):
            c=a[i][k]/v
            for j in range(k+1,len(a)):a[i][j]=a[i][j]-c*a[k][j]
    return out

def congruence(T,A):
    TA=[[sum((T[i][k]*A[k][j]for k in range(len(A))),Q())for j in range(len(A))]for i in range(len(T))]
    return [[sum((TA[i][k]*T[j][k]for k in range(len(A))),Q())for j in range(len(T))]for i in range(len(T))]

def joint_cost(g,d):
    L=lcm(*(x.denominator for v in (g,d)for x in (v.a,v.b)))
    def mul(v):return sp.Matrix([[v.a*L,Q.rad*v.b*L],[v.b*L,v.a*L]])
    mat=mul(g).row_join(mul(d));assert all(v.q==1 for v in mat)
    hnf=hermite_normal_form(mat);return F(L*L,abs(int(hnf.det())))

def poly_data(M):
    rad={8:2,12:3}[M];Q.rad=rad;t=sp.Symbol('t');z=sp.sqrt(rad)
    def P(x):return sp.Poly(x,t,extension=z)
    # q=(1,-2), u_1=u_{M/2-1}=1. This is the elementary rational density.
    dm=P(1-z*t+t*t);dp=P(1+z*t+t*t)
    R=dp-2*dm;D=dm*dp
    assert R.gcd(D).degree()==0 and P(1+t**(M//2)).rem(D).is_zero
    inv=sp.invert(R,D)
    def cs(p):
        ans=[]
        for a in reversed(p.all_coeffs()):
            a=sp.expand(a);v=sp.expand(a).coeff(z);w=sp.simplify(a-v*z)
            assert w.is_Rational and v.is_Rational
            ans.append(Q(F(w),F(v)))
        return ans
    lam=lcm(*(x.denominator for v in cs(inv)for x in (v.a,v.b)))
    S1=lam*inv;B=sum(abs(v.a)+2*abs(v.b)for v in cs(S1))
    lower=F(16,M*M)**2;needed=(B+1)/lower
    shift=-(-needed.numerator//needed.denominator)
    S=S1+shift*D;Z=R*S
    assert (Z-P(lam)).rem(D).is_zero and shift*lower-B>=1
    rho_numerator=R*R*S
    corr=(rho_numerator-lam*R).exquo(D)
    V=((P(t**M)-1)*rho_numerator).exquo(D)
    W=((P(t**M)-1)**2*rho_numerator).exquo(D)
    Zstar=sum(abs(v.a)+2*abs(v.b)for v in cs(Z))
    assert all(x.denominator==1 for p in [R,D,S,Z,corr,V,W]for v in cs(p)for x in (v.a,v.b))
    return {'R':cs(R),'D':cs(D),'corr':cs(corr),'V':cs(V),'W':cs(W),'lam':lam,'Zstar':Zstar,'shift':shift,'S1_bound':str(B),'density_minimum_bound':str(lower)}

def reference(M,n):
    d=n+1;C=sp.Matrix([[sp.Rational(1,1+M*(i+j))for j in range(d)]for i in range(d)])
    # Generic exact inversion is independent of the claimed closed formula.
    inv=C.inv();claimed=sp.Matrix(d,d,lambda i,j:sp.Rational((-1)**(i+j)*prod(1+M*(i+k)for k in range(d))*prod(1+M*(j+k)for k in range(d)),(1+M*(i+j))*M**(2*n)*factorial(i)*factorial(n-i)*factorial(j)*factorial(n-j)))
    assert inv==claimed
    dc=sp.Rational(M**(d*(d-1))*prod(factorial(i)**2 for i in range(d)),prod(1+M*(i+j)for i in range(d)for j in range(d)))
    assert C.det()==dc
    inds=[(i,j)for i in range(d)for j in range(d)];N=d*d;s=2*n+1
    U=sp.Matrix([[int(i-j==a)for a in range(-n,n+1)]for i,j in inds])
    J=sp.Matrix([[int(a==-b)for b in range(-n,n+1)]for a in range(-n,n+1)])
    E=sp.Matrix([[int(i+k==j+l)for k,l in inds]for i,j in inds])
    assert E==U*J*U.T and E.rank()==s and J*J==sp.eye(s)
    # Compute trace as a four-index sum rather than calling the bound implementation.
    theta=sum(inv[i,k]*inv[j,l]for i,j in inds for k,l in inds if i-j==k-l)
    assert theta==sp.trace(U.T*sp.kronecker_product(inv,inv)*U) and theta>0
    assert all(inv[i,k]*inv[j,l]>0 for i,j in inds for k,l in inds if i-j==k-l)
    hilbert=sp.Matrix(d,d,lambda i,j:sp.Rational(1,i+j+1)).inv()
    assert all(abs(inv[i,j])<=M*M*abs(hilbert[i,j])for i in range(d)for j in range(d))
    # Exact rational majorant replaces rho with a larger rational 6.
    assert theta<=M**4*d**6*(2*n+1)**2*6**(4*n)
    return F(dc**(2*d)),F(theta)

def moment(poly,a,b,M):
    return sum((v/F((k+1+M*a)*(k+1+M*b))for k,v in enumerate(poly)),Q())

def check_case(M,n,expected,oldexpected,include_schur=False):
    p=poly_data(M);N=(n+1)**2;s=2*n+1;inds=[(i,j)for i in range(n+1)for j in range(n+1)]
    # Coefficients of R/D from a recurrence, without using cyclotomic sin sequences.
    L=2*M*n;R,D=p['R'],p['D'];power=[]
    for k in range(L):
        v=(R[k]if k<len(R)else Q())-sum((D[j]*power[k-j]for j in range(1,min(k,len(D)-1)+1)),Q())
        power.append(v/D[0])
    one=[Q()];two=[Q()]
    for k in range(1,L+1):one.append(one[-1]+power[k-1]/k);two.append(two[-1]+power[k-1]/(k*k))
    def a0(a,b):
        aa=M*a;bb=M*b
        finite=-two[aa]if aa==bb else (one[bb]-one[aa])/(bb-aa)
        return p['lam']*finite+moment(p['corr'],a,b,M)
    A=[[a0(i+k,j+l)for k,l in inds]for i,j in inds]
    boundary=[(0,0)]+[(i,0)for i in range(1,n+1)]+[(0,j)for j in range(1,n+1)]
    internal=[(i,j)for i in range(n)for j in range(n)]
    # Expand each entire polynomial in the original monomial basis independently.
    T=[]
    for ij in boundary:T.append([int(v==ij)for v in inds])
    for i,j in internal:
        coeff={}
        for k in range(i+1):
            for l in range(j+1):
                c=(-1)**(i+j-k-l)*comb(i,k)*comb(j,l)
                coeff[k+1,l+1]=coeff.get((k+1,l+1),0)+c
                coeff[k,l]=coeff.get((k,l),0)-c
        T.append([coeff.get(v,0)for v in inds])
    assert abs(sp.Matrix(T).det())==1
    transformed=congruence(T,A)
    diag=[1]*s+[M**(i+j)*factorial(i)*factorial(j)for i,j in internal]
    Vn=M**(2*n*n*(n-1))*prod(factorial(i)for i in range(n))**(4*n)
    assert prod(diag)**2==Vn
    def ap(a,u,i):return prod(a+1+M*(u+k)for k in range(i+1))
    K=[[Q()for j in range(N)]for i in range(N)]
    for row,(u,v)in enumerate(boundary):
        for col,(w,z)in enumerate(boundary):K[row][col]=a0(u+w,v+z)
        for col,(i,j)in enumerate(internal):
            x=(-1)**(i+j)*sum((v0/F(ap(a,u,i)*ap(a,v,j))for a,v0 in enumerate(p['V'])),Q())
            K[row][s+col]=K[s+col][row]=x
    for row,(i,j)in enumerate(internal):
        for col,(k,l)in enumerate(internal):
            K[s+row][s+col]=(-1)**(i+j+k+l)*comb(i+k,i)*comb(j+l,j)*sum((v/F(ap(a,0,i+k)*ap(a,0,j+l))for a,v in enumerate(p['W'])),Q())
    assert all(K[i][j]*diag[i]*diag[j]==transformed[i][j]for i in range(N)for j in range(N))
    gamma=det(A);delta=det([r[s:]for r in transformed[s:]])
    assert gamma and delta and delta.sign()>0 and delta.conj().sign()>0
    assert det(K)*Vn==gamma and det([r[s:]for r in K[s:]])*Vn==delta
    cost=joint_cost(gamma,delta);scaled_cost=joint_cost(gamma/Vn,delta/Vn)
    assert scaled_cost==Vn**2*cost
    DH,theta=reference(M,n);density=p['Zstar']*F(M**3*3,64)
    B=density**N*DH;C=density**(N-s)*(density+p['lam']*(M//2)*3*theta)**s*DH
    assert all((C-v).sign()>=0 and (C+v).sign()>=0 for v in (gamma,gamma.conj()))
    cheb=1 if n==0 else 3
    prev=1
    for k in range(2,n+1):prev,cheb=cheb,6*cheb-prev
    f=F((n+1)**N,2**(4*n*n*(n+1))) # sqrt(N^N)=(n+1)^N, exactly.
    B0=f*(M*3*p['Zstar'])**N
    ratio=F(p['lam'],p['Zstar'])*cheb**4
    C0=B0*sum(F(comb(N,j))*ratio**j for j in range(s+1))
    certificate=cost*B*C;oldcertificate=cost*B0*C0
    assert certificate==scaled_cost*(B/Vn)*(C/Vn)
    assert certificate<oldcertificate and certificate>1
    for key,val in [('reference_determinant',DH),('Theta',theta),('density_upper',density),('new_relation_bound',B),('new_all_embedding_bound',C)]:assert F(expected[key])==val,(M,n,key)
    assert F(oldexpected['joint_cost'])==cost
    flog=lambda x:log(abs(x.numerator))-log(x.denominator)
    result={'M':M,'n':n,'q':[1,-2],'N':N,'rank':s,'entry_checks':N*N,'gamma':gamma.ser(),'delta':delta.ser(),'lambda':p['lam'],'Zstar':str(p['Zstar']),'density_upper':str(density),'detH':str(DH),'Theta':str(theta),'Vn':str(Vn),'joint_cost':str(cost),'exact_published_value_matches':True,'all_embedding_bound_exact':True,'common_scaling_invariant_exact':True,'log_old_certificate':flog(oldcertificate),'log_new_certificate':flog(certificate),'log_ratio':flog(certificate/oldcertificate),'new_passes':False}
    if include_schur:
        Cref=sp.Matrix(n+1,n+1,lambda i,j:sp.Rational(1,1+M*(i+j)))
        HH=sp.Matrix(T)*sp.kronecker_product(Cref,Cref)*sp.Matrix(T).T
        Hii=HH[s:,s:];SH=HH[:s,:s]-HH[:s,s:]*Hii.inv()*HH[s:,:s]
        U=sp.Matrix([[int(i-j==a)for a in range(-n,n+1)]for i,j in inds])
        Tsmall=U.T*sp.kronecker_product(Cref.inv(),Cref.inv())*U
        boundary_permutation=sp.Matrix(T[:s])*U
        assert SH.inv()==boundary_permutation*Tsmall*boundary_permutation.T
        assert F(SH.det())==F(1,Tsmall.det()) and F(sp.trace(SH.inv()))==theta
        detHi=F(Hii.det());detSH=F(SH.det())
        assert detHi*detSH==DH
        # Direct all-embedding LDL positivity of both D and A*Hii-D.
        Di=[r[s:]for r in transformed[s:]]
        def positive_every_embedding(mat):
            aa=[r[:]for r in mat]
            for k in range(len(aa)):
                pivot=aa[k][k]
                assert pivot.sign()>0 and pivot.conj().sign()>0
                for i in range(k+1,len(aa)):
                    for j in range(k+1,len(aa)):
                        aa[i][j]=aa[i][j]-aa[i][k]*aa[k][j]/pivot
        positive_every_embedding(Di)
        positive_every_embedding([[Q(density*F(Hii[i,j]))-Di[i][j]for j in range(n*n)]for i in range(n*n)])
        normdelta=delta.a**2-Q.rad*delta.b**2
        denominator_norm=normdelta*cost
        assert denominator_norm.denominator==1
        quotient=gamma/delta
        # Direct quadratic denominator-ideal norm via Smith invariant factors.
        L=lcm(quotient.a.denominator,quotient.b.denominator)
        m=sp.Matrix([[quotient.a*L,Q.rad*quotient.b*L],[quotient.b*L,quotient.a*L]])
        first=gcd(*(abs(int(v))for v in m));second=abs(int(m.det()))//first
        nd_direct=F(L*L,gcd(L,first)*gcd(L,second))
        assert nd_direct==denominator_norm
        Bb=density**s*detSH;Cb=(density+p['lam']*(M//2)*3*theta)**s*detSH
        assert all((Cb-v).sign()>=0 and (Cb+v).sign()>=0 for v in (quotient,quotient.conj()))
        certb=denominator_norm*Bb*Cb
        improvement=normdelta/(density**(2*n*n)*detHi**2)
        assert certb/certificate==improvement and 0<improvement<1
        result['schur_corollary']={'det_reference_internal':str(detHi),'det_reference_schur':str(detSH),'det_Tsmall':str(F(Tsmall.det())),'true_denominator_ideal_norm':str(denominator_norm),'denominator_norm_checked_by_independent_smith_factors':True,'positive_internal_and_upper_difference_both_embeddings':True,'quotient_relation_bound':str(Bb),'quotient_all_embedding_bound':str(Cb),'log_quotient_certificate':flog(certb),'log_quotient_over_full_certificate':flog(improvement),'quotient_passes':certb<1}
    return result

def main():
    reference_tests=[]
    for M,n in [(4,1),(6,2),(8,3),(10,2),(12,3),(18,2),(30,1)]:
        dh,th=reference(M,n);reference_tests.append({'M':M,'n':n,'detH':str(dh),'Theta':str(th)})
    expected=json.loads((ROOT/'mellin-gram-bound-results.json').read_text())['rows']
    oldexpected=json.loads((ROOT/'mellin-m0-exact-results.json').read_text())['rows']
    rows=[]
    for x,y in zip(expected,oldexpected):
        assert (x['M'],x['n'])==(y['M'],y['n'])
        rows.append(check_case(x['M'],x['n'],x,y))
        print('PASS',x['M'],x['n'],'log ratio',rows[-1]['log_ratio'],flush=True)
    assert hashes()==PIN,'Reviewed files changed during audit'
    out={'status':'PASS','independence':'No imports of reviewed implementation; elementary rational density, independent quadratic field arithmetic, exact generating recurrence and direct basis polynomial expansion','scope':'Seven bounded rational reference checks; five original quadratic-field examples; all 450 complete matrix entries; exact full ideal norms and both real embeddings. No claim of all-order finite-place control or Milnor independence.','input_hashes':PIN,'reference_cases':reference_tests,'field_cases':rows,'total_field_entry_checks':sum(r['entry_checks']for r in rows)}
    (ROOT/'audit/independent_audit_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print('ALL PASS',out['total_field_entry_checks'])
if __name__=='__main__':main()
