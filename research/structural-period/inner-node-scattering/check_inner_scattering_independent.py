#!/usr/bin/env python3
"""Independent exact Bezout/Euclid and paid Schur-core checks.
No author implementation, period approximation, or floating eigensolver.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import prod,gcd
from collections import Counter
import json
C=Counter()

def trim(a):
    a=list(a)
    while len(a)>1 and not a[-1]:a.pop()
    return a

def add(a,b):
    r=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a):r[i]+=x
    for i,x in enumerate(b):r[i]+=x
    return trim(r)

def scale(a,c):return trim([c*x for x in a])
def mul(a,b):
    r=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return trim(r)

def ev(a,x):
    r=Q(0)
    for v in reversed(a):r=r*x+v
    return r

def division(a,b):
    a=trim(a);b=trim(b)
    if len(a)<len(b):return [Q(0)],a
    n=len(a)-len(b);ar=a[::-1];br=b[::-1];iv=[1/Q(br[0])]
    for j in range(1,n+1):iv.append(-sum((br[k]*iv[j-k] for k in range(1,min(j,len(br)-1)+1)),Q(0))/br[0])
    qr=[sum((ar[k]*iv[j-k] for k in range(j+1)),Q(0)) for j in range(n+1)]
    q=trim(qr[::-1]);r=add(a,scale(mul(q,b),-1));assert r==[0] or len(r)<len(b)
    return q,r

def modular_inverse(P,E):
    # Extended Euclidean algorithm, independent of source interpolation construction.
    a,b=E,P;x,y=[Q(0)],[Q(1)]
    while b!=[0]:
        q,r=division(a,b);a,b=b,r;x,y=y,add(x,scale(mul(q,y),-1))
    assert len(a)==1 and a[0]
    return division(scale(x,1/a[0]),E)[1]

def det(a):
    a=[[Q(v) for v in row] for row in a];r=Q(1)
    while a:
        i=next((i for i in range(len(a)) if a[i][0]),None)
        if i is None:return Q(0)
        if i:a[0],a[i]=a[i],a[0];r=-r
        p=a[0][0];r*=p
        a=[[a[i][j]-a[i][0]*a[0][j]/p for j in range(1,len(a))] for i in range(1,len(a))]
    return r

def inverse(a):
    n=len(a);a=[[Q(v) for v in row]+[Q(i==j) for j in range(n)] for i,row in enumerate(a)]
    for j in range(n):
        k=next(i for i in range(j,n) if a[i][j]);a[j],a[k]=a[k],a[j]
        p=a[j][j];a[j]=[v/p for v in a[j]]
        for i in range(n):
            if i!=j:
                p=a[i][j];a[i]=[v-p*w for v,w in zip(a[i],a[j])]
    return [row[n:] for row in a]

def mm(a,b):return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*b)] for row in a]
def tp(a):return list(map(list,zip(*a)))
def ms(a,c):return [[c*x for x in row] for row in a]
def ma(a,b,c=1):return [[x+c*y for x,y in zip(r,s)] for r,s in zip(a,b)]
def take(a,I,J):return [[a[i][j] for j in J] for i in I]
def eye(n):return [[Q(i==j) for j in range(n)] for i in range(n)]
def outer(v):return [[x*y for y in v] for x in v]
def psd(a):return all(det([[a[i][j] for j in I] for i in I])>=0 for r in range(1,len(a)+1) for I in combinations(range(len(a)),r))
def vand(a):return prod((y-x for x,y in combinations(a,2)),start=Q(1))

for M in (3,4,5,8,12,15):
    for N in range(4):
        DN=[Q(1)]
        for l in range(1,N+1):DN=mul(DN,[(M*l)**2,1])
        P5=[Q(1)]
        for _ in range(5):P5=mul(P5,DN)
        for h in range(1,7):
            nodes=[Q(-(M*k)**2) for k in range(N+1,N+h+1)];E=[Q(1)]
            for s in nodes:E=mul(E,[-s,1])
            derivs=[prod((s-t for t in nodes if t!=s),start=Q(1)) for s in nodes]
            for d in (0,1,3):
                P=[Q(0)]*d+P5;U=modular_inverse(P,E)
                assert len(U)<=h and division(add(mul(P,U),[-1]),E)[1]==[0]
                assert all(ev(P,s)*ev(U,s)==1 for s in nodes)
                C['Euclidean_modular_inverse_and_interpolation']+=1
                beta=[ev(P,s)/e for s,e in zip(nodes,derivs)]
                B=[[sum((b*s**(i+j) for b,s in zip(beta,nodes)),Q(0)) for j in range(h)] for i in range(h)]
                assert all(x.denominator==1 for row in B for x in row)
                db=det(B);assert db==(-1)**(h*(h-1)//2)*prod((ev(P,s) for s in nodes),start=Q(1))!=0
                K=inverse(B)
                # Full bivariate coefficient comparison: (u-t)K = E(u)U(t)-E(t)U(u).
                lhs=[[Q(0)]*(h+1) for _ in range(h+1)]
                rhs=[[Q(0)]*(h+1) for _ in range(h+1)]
                for i in range(h):
                    for j in range(h):lhs[i][j+1]+=K[i][j];lhs[i+1][j]-=K[i][j]
                for i in range(h+1):
                    for j in range(h+1):
                        rhs[i][j]=((U[i] if i<len(U) else 0)*E[j]-E[i]*(U[j] if j<len(U) else 0))
                assert lhs==rhs
                assert K[-1]==U+[Q(0)]*(h-len(U))
                assert all((db*x).denominator==1 for x in U)
                assert all((db*x).denominator==1 for row in K for x in row)
                C['full_Bezout_bivariate_identity_and_last_row']+=1
                C['integer_B_inverse_denominator_cost']+=1
                for x in (Q(0),Q(2,3),nodes[0]):
                    diagonal=sum((K[i][j]*x**(i+j) for i in range(h) for j in range(h)),Q(0))
                    Ep=sum((i*E[i]*x**(i-1) for i in range(1,len(E))),Q(0))
                    Up=sum((i*U[i]*x**(i-1) for i in range(1,len(U))),Q(0))
                    assert diagonal==Ep*ev(U,x)-ev(E,x)*Up
                    C['Bezout_diagonal_no_pole']+=1
                eps=(-1)**(d+N);zs=[-s for s in nodes]
                values=[eps/ev(P,-z) for z in zs];coeff=[]
                for m in range(h):
                    coeff.append((-1)**m*values[0])
                    values=[(values[j+1]-values[j])/(zs[j+m+1]-zs[j]) for j in range(len(values)-1)]
                prefix=[Q(1)];reconstruction=[Q(0)]
                for m,a in enumerate(coeff):
                    reconstruction=add(reconstruction,scale(prefix,a));prefix=mul(prefix,[zs[m],1])
                assert reconstruction==scale(U,eps)
                assert all(eps*x>=0 for row in K for x in row)
                if N or d:assert all(a>0 for a in coeff) and all(eps*x>0 for row in K for x in row)
                else:assert coeff==[Q(1)]+[Q(0)]*(h-1)
                C['positive_Newton_coefficients_and_entrywise_sign']+=1
                c=Q(M*h)**2;m=d+5*N
                Pb=[x*c**(i-m) for i,x in enumerate(P)];Eb=[x*c**(i-h) for i,x in enumerate(E)];Ub=[x*c**(i+m) for i,x in enumerate(U)]
                assert division(add(mul(Pb,Ub),[-1]),Eb)[1]==[0]
                Bb=[[B[i][j]*c**(-(m-h+1+i+j)) for j in range(h)] for i in range(h)]
                Kb=[[K[i][j]*c**(m-h+1+i+j) for j in range(h)] for i in range(h)]
                assert mm(Bb,Kb)==eye(h)
                assert det(Bb)==db*c**(-h*m)
                C['paid_Mh_inverse_and_determinant_scaling']+=1
                # Operator orientation test, using an independent signed positive-node quadrature.
                xs=[Q(1,3),Q(2),Q(7,2)];ws=[Q(2,5),Q(-1,7),Q(3,4)]
                G=[[sum((w*x**(i+j) for x,w in zip(xs,ws)),Q(0)) for j in range(h)] for i in range(h)]
                f=[Q((-1)**j,j+1) for j in range(h)]
                integral=[sum((w*ev(f,x)*sum((K[i][j]*x**j for j in range(h)),Q(0)) for x,w in zip(xs,ws)),Q(0)) for i in range(h)]
                assert [[x] for x in integral]==mm(mm(K,G),[[x] for x in f])
                xi=Q(2,7)
                assert det(ma(G,B,-xi))==db*det(ma(mm(K,G),eye(h),-xi))
                C['scattering_operator_orientation_and_characteristic_det']+=1

# Strictly positive entries do not imply PSD, and the constant P case has zeros.
for a,b in [(Q(1),Q(2)),(Q(9),Q(36)),(Q(1,3),Q(5,7))]:
    K=[[a+b,Q(1)],[Q(1),Q(0)]]
    assert det(K)==-1
    z=[Q(1),-(a+b+1)]
    assert sum((z[i]*K[i][j]*z[j] for i in range(2) for j in range(2)),Q(0))<0
    C['entrywise_nonnegative_not_PSD_counterexample']+=1

# Exact rational gates, including formal derivative coefficients and floor layers.
assert Q(53,25)**2<5 and (5-Q(72,25))==Q(53,25)
assert Q(1,2)*Q(4,5)==Q(2,5)
assert Q(2,5)*Q(3,4)==Q(3,10)
assert 10*Q(1,5)-2*Q(1,2)==1
assert -5*Q(1,25)+Q(1,4)-Q(3,10)==-Q(1,4)
assert Q(10,375)==Q(2,75)
assert 2-Q(4,4)+Q(16,75)==Q(91,75)
assert -Q(20,13)+Q(91,75)==-Q(317,975)<0
assert Q(1,5)-Q(1,50)+Q(1,375)==Q(137,750)
assert 2*(Q(1,3)+Q(1,81))==Q(56,81)
assert 7*Q(137,750)+Q(3,5)-2*Q(56,81)==Q(10043,20250)<Q(1,2)
ratio=Q(5,3)*Q(87,35)**29/(Q(5,2)**20*Q(7,2)**7)
assert ratio==Q(7884006145722225659786915980287032625080636515894346994419761152,9420840448582813564041143840203318404746823944151401519775390625)<1
assert Q(12,25)<Q(1,2)
assert Q(1,3)+Q(1,3)+Q(3,4)*Q(2,3)==Q(7,6)
assert Q(1,2)-Q(7,6)==-Q(2,3)
assert (Q(1,2)-Q(2,3))/2==-Q(1,12)
C['refined_Jensen_log_and_block_exponent_certificates']=16
for h in range(1,301):
    n=h//12
    assert Q(n,h)<=Q(1,12)<Q(n+1,h)
    assert n==len(range(1,n+1)) and len(range(n+1,h+1))==h-n
    for meff in range(1,10):
        if n:assert Q(h*h,meff*n)>=Q(12*h,meff)
    C['exact_floor_outer_threshold_and_core_average']+=1

# Diagonal-plus-rank-one positive matrices allow large exact h/12 tests.
def diag_rank_inverse(diag,w):
    den=1+sum((x*x/d for x,d in zip(w,diag)),Q(0));assert den
    return [[(1/diag[i] if i==j else 0)-w[i]*w[j]/(diag[i]*diag[j]*den) for j in range(len(w))] for i in range(len(w))]
def diag_rank_det(diag,w):return prod(diag,start=Q(1))*(1+sum((x*x/d for x,d in zip(w,diag)),Q(0)))
for h in (1,5,11,12,13,23,24,25,36):
    n=h//12;I=list(range(n));O=list(range(n,h))
    for eta in (Q(-2,7),Q(1,7),Q(1,10**12)):
        a=abs(eta);delta=min(a,Q(1))/Q((h+1)*2**h)
        ds=[Q(1) if i<n else delta for i in range(h)];w=[ds[i]/Q(i+2) for i in range(h)]
        R=[[w[i]*w[j]+(ds[i]**2 if i==j else 0) for j in range(h)] for i in range(h)]
        signs=[(-1)**i for i in range(h)]
        ad=[ds[i]**2-eta*signs[i] for i in range(h)];ed=[ds[i]**2+a for i in range(h)]
        A=ma(R,[[eta*signs[i] if i==j else 0 for j in range(h)] for i in range(h)],-1)
        E=ma(R,ms(eye(h),a))
        wo=[w[i] for i in O];AO=take(A,O,O);EO=take(E,O,O)
        IA=diag_rank_inverse([ad[i] for i in O],wo);IE=diag_rank_inverse([ed[i] for i in O],wo)
        # Verify inverse with a vector identity rather than cubic large-matrix work.
        for X,di in [(IA,[ad[i] for i in O]),(IE,[ed[i] for i in O])]:
            xw=[sum((x*y for x,y in zip(row,wo)),Q(0)) for row in X]
            assert all(di[j]*X[i][j]+xw[i]*wo[j]==Q(i==j) for i in range(len(O)) for j in range(len(O)))
        W=take(R,I,O)
        QA=mm(mm(W,IA),tp(W)) if n else []
        QE=mm(mm(W,IE),tp(W)) if n else []
        AC=ma(take(A,I,I),QA,-1);EC=ma(take(E,I,I),QE,-1)
        DA=diag_rank_det(ad,w);DE=diag_rank_det(ed,w)
        DOA=diag_rank_det([ad[i] for i in O],wo);DOE=diag_rank_det([ed[i] for i in O],wo)
        assert DA==DOA*det(AC) and DE==DOE*det(EC)
        assert abs(DA)/DE==abs(DOA)/DOE*abs(det(AC))/det(EC)
        C['actual_floor_h_over_12_signed_Schur_ratio']+=1
        assert psd(ma(EC,ms(eye(n),a),-1))
        C['positive_core_margin_without_eigenvalue_lower_estimate']+=1
        if n:
            # For rank-one symmetric corrections the exact norm is abs(trace).
            bound=(abs(sum(QA[i][i] for i in range(n)))+abs(sum(QE[i][i] for i in range(n))))/a
            assert psd(ma(ms(EC,1+bound),AC,-1)) and psd(ma(ms(EC,1+bound),AC,1))
            C['relative_core_norm_in_paid_metric']+=1
        else:
            assert det(AC)==det(EC)==1
            C['empty_core_branch']+=1

# Exact h=12 examples where an arbitrarily small correction changes singularity.
for k in (1,2,4,8,16,32):
    e=Q(1,2**k);h=12;I=[0];O=list(range(1,h));S=[(-1)**i for i in range(h)]
    for mode in ('true_core_zero','naive_core_zero'):
        d=e*e if mode=='true_core_zero' else 2*e*e
        r00=1+e*e/(1+d) if mode=='true_core_zero' else Q(1)
        R=[[Q(0)]*h for _ in range(h)]
        for i in range(h):R[i][i]=d
        R[0][0]=r00;R[0][1]=R[1][0]=e
        assert r00*d-e*e>0
        A=ma(R,[[Q(S[i]) if i==j else 0 for j in range(h)] for i in range(h)],-1)
        Qcorr=e*e/(1+d);base=r00-1;core=base-Qcorr
        if mode=='true_core_zero':assert core==0 and base!=0 and det(A)==0
        else:assert base==0 and core!=0 and det(A)!=0
        C['small_correction_changes_singularity_counterexample']+=1

print(json.dumps({'status':'passed','exact_counts':dict(sorted(C.items())),
 'total_counted_checks':sum(C.values()),'five_quarters_certificate_ratio':str(ratio),
 'methods':['Extended Euclidean modular inversion and complete bivariate coefficient identity against exact inverse matrices',
 'Independent signed Newton reconstruction, integral-operator orientation and paid Mh scaling',
 'Exact h/12 block tests with tiny nonzero period surrogates, metric norm inequalities and singularity counterexamples'],
 'limits':['Finite exact tests are not universal Laplace/Jensen proofs.',
 'No actual periods or floating eigenvalues evaluated.',
 'Entrywise positivity is not PSD; the correction upper bound does not establish its actual size.',
 'The core precision requirement is conditional on the current certificate, not a proof of resonance or the conjecture.']},ensure_ascii=False,indent=2))
