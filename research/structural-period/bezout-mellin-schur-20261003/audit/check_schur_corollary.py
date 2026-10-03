#!/usr/bin/env python3
"""Separate exact audit of Schur quotient and determinant-shift refinements.
Imports only this auditor's independent reconstruction, never author code.
"""
import json, hashlib
from math import factorial, comb
from independent_audit import ROOT,PIN,hashes,check_case,sp,F,Q,prod,log

SCHUR_FILES=['SCHUR_QUOTIENT_CERTIFICATE_ZH.md','check_schur_gram_bounds.py','check_schur_determinant_bound.py','mellin-schur-bound-results.json','mellin-schur-determinant-results.json']
def schur_hashes():
    out={}
    for name in SCHUR_FILES:
        b=(ROOT/name).read_bytes()
        out[name]={'sha256':hashlib.sha256(b).hexdigest(),'git_blob_sha1':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
    return out

def jacobi(M,n):
    alpha=sp.Rational(1,M);X=sp.Symbol('X')
    rising=lambda a,k:prod(a+j for j in range(k))
    def polynomial(k):
        return sum((-1)**(k-j)*comb(k,j)*rising(alpha+j,k)*X**j for j in range(k+1))/rising(alpha+k,k)
    p=sp.Poly(polynomial(n),X);pn=sp.Poly(polynomial(n+1),X)
    assert p.LC()==1 and pn.LC()==1
    for k in range(n):assert sum(p.nth(j)/(alpha+k+j)for j in range(n+1))==0
    assert p.eval(1)==sp.factorial(n)/rising(alpha+n,n)
    assert p.diff().eval(1)==n*(n+alpha)*p.eval(1)
    assert pn.diff().eval(1)==(n+1)*(n+1+alpha)*pn.eval(1)
    wronskian=p.eval(1)*pn.diff().eval(1)-p.diff().eval(1)*pn.eval(1)
    R=sp.factorial(n)*sp.factorial(n+1)/(rising(alpha+n,n)*rising(alpha+n+1,n))
    C=sp.Matrix(n,n,lambda i,j:sp.Rational(1,1+M*(i+j)))
    J=sp.Matrix(n,n,lambda i,j:sum(sp.Rational(w,1+M*(i+j+k))for k,w in [(0,1),(1,-2),(2,1)]))
    assert J.det()/C.det()==wronskian==R
    inds=[(i,j)for i in range(n)for j in range(n)]
    Hii=sp.Matrix(n*n,n*n,lambda a,b:sum(sp.Rational(w,(1+M*(inds[a][0]+inds[b][0]+k))*(1+M*(inds[a][1]+inds[b][1]+k)))for k,w in [(0,1),(1,-2),(2,1)]))
    def positive(m):
        a=[list(m.row(i))for i in range(m.rows)]
        for k in range(len(a)):
            pivot=a[k][k];assert pivot>0
            for i in range(k+1,len(a)):
                for j in range(k+1,len(a)):a[i][j]-=a[i][k]*a[k][j]/pivot
    positive(Hii-sp.kronecker_product(J,J));positive(sp.kronecker_product(C,C)-Hii)
    Cp=sp.Matrix(n+1,n+1,lambda i,j:sp.Rational(1,1+M*(i+j)))
    ids=[(i,j)for i in range(n+1)for j in range(n+1)]
    U=sp.Matrix([[int(i-j==a)for a in range(-n,n+1)]for i,j in ids])
    T=U.T*sp.kronecker_product(Cp.inv(),Cp.inv())*U
    DH=Cp.det()**(2*n+2);lower=J.det()**(2*n)/DH;upper=C.det()**(2*n)/DH
    assert Hii.det()==DH*T.det() and lower<=T.det()<=upper
    return {'M':M,'n':n,'jacobi_ratio':str(F(R)),'detT':str(F(T.det())),'jacobi_T_lower':str(F(lower)),'hilbert_T_upper':str(F(upper)),'rodrigues_orthogonality_endpoints_and_christoffel_exact':True,'both_loewner_differences_exact_positive':True}

def main():
    newpins=schur_hashes()
    jacobi_checks=[jacobi(M,n)for M,n in [(4,1),(6,2),(8,3),(10,2),(12,3),(18,2),(30,1)]]
    expected=json.loads((ROOT/'mellin-gram-bound-results.json').read_text())['rows']
    oldexpected=json.loads((ROOT/'mellin-m0-exact-results.json').read_text())['rows']
    author_sharp=json.loads((ROOT/'mellin-schur-determinant-results.json').read_text())['rows']
    rows=[]
    for x,y in zip(expected,oldexpected):
        row=check_case(x['M'],x['n'],x,y,include_schur=True)
        M,n=row['M'],row['n'];s=2*n+1;A=F(row['density_upper']);c0=F(row['lambda']*(M//2)*3)
        C=sp.Matrix(n+1,n+1,lambda i,j:sp.Rational(1,1+M*(i+j)))
        inds=[(i,j)for i in range(n+1)for j in range(n+1)]
        U=sp.Matrix([[int(i-j==a)for a in range(-n,n+1)]for i,j in inds])
        T=U.T*sp.kronecker_product(C.inv(),C.inv())*U
        r=row['schur_corollary'];Bb=F(r['quotient_relation_bound']);Cbtrace=F(r['quotient_all_embedding_bound']);nd=F(r['true_denominator_ideal_norm'])
        Cbdet=F((A*sp.eye(s)+c0*T).det()/T.det())
        Cbcheap=(A+c0)*prod((c0+A/F(2*M*j+1))**2 for j in range(1,n+1))
        assert Cbdet<=Cbtrace and Cbdet<=Cbcheap
        quotient=Q(*row['gamma'])/Q(*row['delta'])
        assert all((Cbdet-v).sign()>=0 and (Cbdet+v).sign()>=0 for v in (quotient,quotient.conj()))
        exact_author=next(v for v in author_sharp if v['M']==M and v['n']==n)
        for key,value in [('true_quotient_denominator_norm',nd),('relation_bound',Bb),('sharp_all_embedding_bound',Cbdet),('cheap_all_embedding_bound',Cbcheap),('reference_T_determinant',F(T.det()))]:assert F(exact_author[key])==value
        jd=jacobi(M,n)
        assert F(exact_author['jacobi_T_lower'])==F(jd['jacobi_T_lower']) and F(exact_author['hilbert_T_upper'])==F(jd['hilbert_T_upper'])
        cert=nd*Bb*Cbdet;cheapcert=nd*Bb*Cbcheap
        flog=lambda z:log(z.numerator)-log(z.denominator)
        r.update({'c0':str(c0),'determinant_shift_all_embedding_bound':str(Cbdet),'hadamard_boundary_all_embedding_bound':str(Cbcheap),'log_determinant_shift_certificate':flog(cert),'log_boundary_hadamard_certificate':flog(cheapcert),'determinant_shift_no_larger_than_trace':True,'determinant_shift_no_larger_than_hadamard':True,'exact_quotient_bound_both_embeddings':True,'determinant_shift_passes':cert<1})
        rows.append({'M':M,'n':n,'q':[1,-2],'schur':r})
        print('PASS SCHUR',M,n,'log determinant-shift certificate',flog(cert),flush=True)
    assert hashes()==PIN and schur_hashes()==newpins
    out={'status':'PASS','scope':'Separate Schur-complement, true denominator ideal, determinant-shift, and boundary Hadamard checks on the five original field examples. No unknown period relation or asymptotic ideal estimate asserted.','input_hashes':{**PIN,**newpins},'jacobi_reference_cases':jacobi_checks,'field_cases':rows}
    (ROOT/'audit/schur_corollary_audit_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
