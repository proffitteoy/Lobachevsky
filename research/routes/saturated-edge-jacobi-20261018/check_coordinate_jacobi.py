#!/usr/bin/env python3
"""Exact checks for CROSS_AND_COORDINATE_JACOBI_ZH.md. Python 3 standard library only.

Run:
  python3 check_coordinate_jacobi.py --output coordinate_jacobi_checks.json

Every algebraic comparison below uses Fraction, integer arithmetic, or the
quadratic field Q(sqrt(3)). Decimal constants are illustrative evaluations of
proved formulas; these finite checks are not asymptotic proofs.
"""
from __future__ import annotations
import argparse
from fractions import Fraction as Q
from math import comb, factorial, gcd, lgamma, log, prod, sqrt
from functools import lru_cache
from pathlib import Path
import json
import time

COUNTS = {}

def check(label, assertion):
    if not assertion:
        raise AssertionError(label)
    COUNTS[label] = COUNTS.get(label, 0) + 1

def beta_int(a, b):
    assert a >= 0 and b >= 0
    return Q(factorial(a)*factorial(b), factorial(a+b+1))

def jacobi(j, alpha, beta):
    return tuple((-1)**(j-k)*comb(j+alpha,j-k)*comb(j+alpha+beta+k,k)
                 for k in range(j+1))

def hnorm(j, alpha, beta):
    return Q(factorial(j+alpha)*factorial(j+beta),
             (2*j+alpha+beta+1)*factorial(j)*factorial(j+alpha+beta))

def jinner(p, q, alpha, beta):
    return sum((Q(a*b)*beta_int(i+j+alpha,beta)
                for i,a in enumerate(p) for j,b in enumerate(q)), Q(0))

def expcoef(m,k,alpha,beta):
    aa=alpha+beta
    return Q((2*k+aa+1)*factorial(m)*factorial(m+alpha)*factorial(k+aa),
             factorial(m-k)*factorial(m+k+aa+1)*factorial(k+alpha))

def jacobi_clear(d, aa, width):
    assert d >= width >= 1
    return (factorial(width-1)*comb(2*d+aa,d)
            *prod(2*d+aa+h for h in range(1,2*width-1))
            *prod(d+j+aa-q for j in range(width) for q in range(width-1)))

def polyproj(m,d,alpha,beta):
    out=[Q(0)]*d
    for k in range(d):
        coeff=jinner([0]*m+[1],jacobi(k,alpha,beta),alpha,beta)/hnorm(k,alpha,beta)
        for j,v in enumerate(jacobi(k,alpha,beta)):
            out[j]+=coeff*v
    return out

def det_fraction(mat):
    a=[[Q(v) for v in row] for row in mat]
    ans=Q(1)
    for j in range(len(a)):
        k=next((k for k in range(j,len(a)) if a[k][j]),None)
        if k is None: return Q(0)
        if k!=j: a[j],a[k]=a[k],a[j]; ans=-ans
        pivot=a[j][j]; ans*=pivot
        for i in range(j+1,len(a)):
            fac=a[i][j]/pivot
            for k in range(j+1,len(a)):
                a[i][k]-=fac*a[j][k]
            a[i][j]=Q(0)
    return ans

def jacobi_tests():
    for alpha,beta in [(0,0),(1,0),(0,2),(1,1),(3,2),(5,4),(9,8)]:
        polys=[jacobi(j,alpha,beta) for j in range(6)]
        for i in range(6):
            for j in range(6):
                check("jacobi_orthogonality",
                      jinner(polys[i],polys[j],alpha,beta)==
                      (hnorm(i,alpha,beta) if i==j else 0))
            for k,c in enumerate(polys[i]):
                hh=Q(c)/hnorm(i,alpha,beta)
                target=(2*i+alpha+beta+1)*(-1)**(i-k)*comb(i,k)*comb(i+alpha+beta+k,alpha+k)
                check("jacobi_integral_inverse_coefficient",hh==target)
        for d in range(1,5):
            inv=[[sum((Q(polys[j][i] if i<=j else 0)*
                       (polys[j][k] if k<=j else 0)/hnorm(j,alpha,beta)
                       for j in range(d)),Q(0)) for k in range(d)] for i in range(d)]
            hh=[[beta_int(i+k+alpha,beta) for k in range(d)] for i in range(d)]
            for i in range(d):
                for k in range(d):
                    check("jacobi_inverse_integer",inv[i][k].denominator==1)
                    check("jacobi_inverse_product",
                          sum(hh[i][j]*inv[j][k] for j in range(d))==int(i==k))
        for m in range(8):
            for k in range(m+1):
                actual=jinner([0]*m+[1],jacobi(k,alpha,beta),alpha,beta)/hnorm(k,alpha,beta)
                check("jacobi_expansion_independent_beta_moment",
                      actual==expcoef(m,k,alpha,beta))
    for width in range(1,6):
        for d in range(width,width+3):
            for alpha,beta in [(0,0),(1,2),(3,2),(11,8)]:
                ll=jacobi_clear(d,alpha+beta,width)
                for m in range(d,d+width):
                    p=polyproj(m,d,alpha,beta)
                    for coeff in p:
                        check("jacobi_fixed_width_projection_integral",
                              (ll*coeff).denominator==1)
    # Actual N12 internal widths, with n=19: c=6 gives 19/11,
    # and the improved c=1 gives 9/1.
    for d,alpha,beta,width in [(19,39,38,19),(19,0,0,11),
                               (19,39,38,9),(19,0,0,1)]:
        ll=jacobi_clear(d,alpha+beta,width)
        for m in range(d,d+width):
            tail=[Q(0)]*(m+1)
            for k in range(d,m+1):
                c=expcoef(m,k,alpha,beta)
                for j,v in enumerate(jacobi(k,alpha,beta)):
                    tail[j]+=c*v
            for coeff in tail:
                check("n12_actual_width_tail_integral",(ll*coeff).denominator==1)

def lower_set_tests():
    shapes=[
        [(i,j) for i in range(3) for j in range(3) if min(i,j)<1],
        [(i,j) for i in range(4) for j in range(4) if min(i,j)<2],
        [(i,j) for i in range(4) for j in range(4) if i+j<=3],
    ]
    for inds in shapes:
        n=len(inds)
        vecs=[]
        for i,j in inds:
            pi=jacobi(i,0,0); pj=jacobi(j,0,0)
            vecs.append([(pi[a] if a<=i else 0)*(pj[b] if b<=j else 0) for a,b in inds])
        inv=[[sum((2*i+1)*(2*j+1)*vecs[z][a]*vecs[z][b]
                  for z,(i,j) in enumerate(inds)) for b in range(n)] for a in range(n)]
        hh=[[Q(1,(i+k+1)*(j+l+1)) for k,l in inds] for i,j in inds]
        for a in range(n):
            for b in range(n):
                check("lower_set_integral_inverse_identity",
                      sum(hh[a][z]*inv[z][b] for z in range(n))==int(a==b))
    # Orthogonality independently checks the exact cross projection identity.
    for h,l in [(3,1),(4,2),(6,3)]:
        inds=[(i,j) for i in range(h) for j in range(h) if min(i,j)<l]
        for mm,nn in [(h,l),(l,h),(h+1,l-1),(l-1,h+2),(h+2,h+1)]:
            pxh=polyproj(mm,h,0,0); pxl=polyproj(mm,l,0,0)
            pyh=polyproj(nn,h,0,0); pyl=polyproj(nn,l,0,0)
            cp={}
            for i in range(h):
                for j in range(h):
                    val=(pxh[i]*(pyl[j] if j<l else 0)
                         +(pxl[i] if i<l else 0)*pyh[j]
                         -(pxl[i] if i<l else 0)*(pyl[j] if j<l else 0))
                    if val: cp[i,j]=val
            check("cross_projection_support",all(z in inds for z in cp))
            for i,j in inds:
                moment=sum(c*Q(1,(a+i+1)*(b+j+1)) for (a,b),c in cp.items())
                check("cross_projection_orthogonality",
                      moment==Q(1,(mm+i+1)*(nn+j+1)))

def beta_reference_entry(m,p,q):
    factors=[p+2*j for j in range(2*m+1)]
    pp=prod(factors)
    cc=2**(2*m)*factorial(2*m)
    if p==q:
        return Q(cc,pp)*sum((Q(1,z) for z in factors),Q(0))
    qq=prod(q+2*j for j in range(2*m+1))
    return Q(cc*(pp-qq),(p-q)*pp*qq)

def beta_reference_tests():
    for m in range(5):
        for p in range(1,13):
            for q in range(1,13):
                expanded=sum((Q((-1)**j*comb(2*m,j),(p+2*j)*(q+2*j))
                              for j in range(2*m+1)),Q(0))
                check("moving_beta_divided_difference",
                      beta_reference_entry(m,p,q)==expanded)
    h11=beta_reference_entry(1,5,5)
    check("moving_beta_new_primes_scalar",h11==Q(1144,99225))
    projection=beta_reference_entry(1,6,6)/h11
    check("moving_beta_actual_projection_new_primes",projection==Q(20727,36608))
    inds=[(i,j) for i in range(2) for j in range(2)]
    hh=[[beta_reference_entry(1,5+i+k,5+j+l) for k,l in inds] for i,j in inds]
    dd=det_fraction(hh)
    check("moving_beta_four_dimensional_determinant",
          dd==Q(293090394259,34086412877897318400000000))
    check("moving_beta_determinant_numerator_factorization",
          prod([13,17,37,59,353,1721])==dd.numerator)
    return {"scalar_reference":str(h11),"scalar_projection_t":str(projection),
            "d2_reference_determinant":str(dd),
            "d2_numerator_primes":[13,17,37,59,353,1721]}

# Exact Q(sqrt(3)), enough for the N12 data.
Z=(Q(0),Q(0)); ONE=(Q(1),Q(0))
def kk(a=0,b=0): return (Q(a),Q(b))
def kadd(x,y): return (x[0]+y[0],x[1]+y[1])
def kneg(x): return (-x[0],-x[1])
def kmul(x,y): return (x[0]*y[0]+3*x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def kscale(x,a): return (x[0]*a,x[1]*a)
def ptrim(p):
    p=list(p)
    while len(p)>1 and p[-1]==Z: p.pop()
    return p
def padd(p,q):
    r=[Z]*max(len(p),len(q))
    for i in range(len(r)):
        r[i]=kadd(p[i] if i<len(p) else Z,q[i] if i<len(q) else Z)
    return ptrim(r)
def pscale(p,a): return ptrim([kscale(v,a) for v in p])
def pmul(p,q):
    r=[Z]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q):
            r[i+j]=kadd(r[i+j],kmul(a,b))
    return ptrim(r)
def ppow(p,k):
    r=[ONE]
    while k:
        if k%2: r=pmul(r,p)
        p=pmul(p,p); k//=2
    return r
D=[kk(1),Z,kk(-1),Z,kk(1)]
R=[kk(-1),kk(0,3),kk(-1)]
S=[kk(5),kk(0,3),kk(-4),kk(0,-3),kk(3)]
W=pmul(D,S)
def prem(p):
    r=ptrim(p)
    while len(r)>4:
        shift=len(r)-5; cc=r[-1]
        for j,dj in enumerate(D):
            r[shift+j]=kadd(r[shift+j],kneg(kmul(cc,dj)))
        r=ptrim(r)
    return r
def pquotient_D(p):
    p=ptrim(p); out=[Z]*max(1,len(p)-4)
    while len(p)>4:
        shift=len(p)-5; cc=p[-1]; out[shift]=cc
        for j,dj in enumerate(D):
            p[shift+j]=kadd(p[shift+j],kneg(kmul(cc,dj)))
        p=ptrim(p)
    check("n12_polynomial_division_no_remainder",all(x==Z for x in p))
    return ptrim(out)
def rbm(b,m):
    return prem(pmul(R,pmul(ppow([Z,ONE,Z,kk(-1)],b),
                             ppow([Z,Z,ONE,ONE],m))))
def p_one_minus(p):
    out=[Z]*len(p)
    for k,c in enumerate(p):
        for j in range(k+1):
            out[j]=kadd(out[j],kscale(c,(-1)**j*comb(k,j)))
    return ptrim(out)

def bvadd_term(poly,key,value):
    poly[key]=kadd(poly.get(key,Z),value)
    if poly[key]==Z: del poly[key]
def bvmul(p,q):
    out={}
    for (i,j),a in p.items():
        for (k,l),b in q.items():
            bvadd_term(out,(i+k,j+l),kmul(a,b))
    return out
def bv_t(p): return {(i,i):c for i,c in enumerate(p) if c!=Z}
def bv_u_pow(k):
    assert k>=0
    return {(j,j):kk((-1)**j*comb(k,j)) for j in range(k+1)}
def bv_xone_pow(k):
    return {(j,0):kk((-1)**j*comb(k,j)) for j in range(k+1)}
def bv_integral(p):
    out=Z
    for (i,j),c in p.items(): out=kadd(out,kscale(c,Q(1,(i+1)*(j+1))))
    return out

def original_internal(b,m,i,j,k,l,c=6):
    out=bv_t(W)
    for p in [{(2*b+2*c,2*b):ONE},bv_u_pow(2*m+i+k-j-l),bv_xone_pow(j+l)]:
        out=bvmul(out,p)
    return bv_integral(out)

def coordinate_internal(b,m,i,j,k,l,c=6):
    wu=p_one_minus(W); out=Z
    for a,cc in enumerate(wu):
        for h in range(2*c): # (1-uv)^(2c-1)
            fac=(-1)**h*comb(2*c-1,h)
            rat=beta_int(2*m+1+i+k+a+h,2*b)*Q(1,j+l+h+1)
            out=kadd(out,kscale(cc,fac*rat))
    return out

def original_source(b,m,i,j,ell,axis,c=6):
    zz=pmul(rbm(b,m),S)
    ex=(2*b+c+(12*ell if axis=="x" else 0),
        2*b+(12*ell if axis=="y" else 0))
    out=bv_t(zz)
    for p in [{ex:ONE},bv_u_pow(2*m+i-j),bv_xone_pow(j)]:
        out=bvmul(out,p)
    return out,bv_integral(out)

def coordinate_source(b,m,i,j,ell,axis,c=6):
    zz=pmul(rbm(b,m),S)
    if axis=="x":
        zu=p_one_minus(zz); e=12*ell+c-1; out=Z
        for a,cc in enumerate(zu):
            for h in range(e+1):
                rat=beta_int(2*m+1+i+a+h,2*b)*Q(1,j+h+1)
                out=kadd(out,kscale(cc,(-1)**h*comb(e,h)*rat))
        return out
    # Integrate v exactly by z=1-uv before the remaining beta integral.
    e=c-1-12*ell
    aa=2*m+i-j
    out=Z
    for k,cc in enumerate(zz):
        tt=2*b+12*ell+k
        for h in range(j+1):
            power=e+h+1
            assert power!=0, "selected checks deliberately avoid log case"
            rat=(beta_int(tt,aa)-beta_int(tt+power,aa))/power
            out=kadd(out,kscale(cc,(-1)**h*comb(j,h)*rat))
    return out

def coordinate_tests():
    check("n12_bezout",prem(pmul(R,S))==[kk(24)])
    for b in range(5):
        for m in range(5):
            rr=rbm(b,m)
            restore=pmul(rr,pmul([Z]*b+[ONE],ppow([ONE,kk(-1)],m)))
            check("n12_moving_R_exact_residue",prem(restore)==prem(R))
            check("n12_moving_R_integer_coefficients",
                  all(c.denominator==1 for pair in rr for c in pair))
            if b==m:
                check("n12_diagonal_residue_short_formula",
                      rr==prem(pmul(R,ppow([Z,ONE,ONE],m))))
            nn=pmul(pmul(rr,rr),S)
            nn=pmul(nn,pmul([Z]*(2*b)+[ONE],ppow([ONE,kk(-1)],2*m)))
            aa=pquotient_D(padd(nn,pscale(R,-24)))
            check("n12_boundary_finite_part_degree",len(aa)-1<=2*b+2*m+6)
    for x,y in [(Q(1,2),Q(1,3)),(Q(2,3),Q(3,5)),(Q(5,7),Q(7,11))]:
        u=1-x*y; v=(1-x)/u
        check("coordinate_exact_inverse_x",1-u*v==x)
        check("coordinate_exact_inverse_y",(1-u)/(1-u*v)==y)
        # det d(x,y)/d(u,v) = -u/(1-uv).
        dxdu=-v; dxdv=-u
        dydu=(v-1)/(1-u*v)**2; dydv=u*(1-u)/(1-u*v)**2
        check("coordinate_exact_jacobian",dxdu*dydv-dxdv*dydu==-u/(1-u*v))
    for c in [1,6]:
        for b,m in [(0,0),(0,1),(1,1),(2,2)]:
            dv=min(m+1,3); du=2
            inds=[(i,j) for i in range(du) for j in range(dv)]
            for i,j in inds:
                for k,l in inds:
                    check("coordinate_internal_independent_exact_integrals",
                          original_internal(b,m,i,j,k,l,c)==coordinate_internal(b,m,i,j,k,l,c))
            for i,j in inds:
                for ell in range(3):
                    for axis in ["x","y"]:
                        poly,orig=original_source(b,m,i,j,ell,axis,c)
                        coord=coordinate_source(b,m,i,j,ell,axis,c)
                        check("coordinate_source_independent_exact_integrals",orig==coord)
                        maxima=[max(ex[k] for ex in poly) for k in range(2)]
                        hi=2*b+2*m+du+12*ell+12
                        lo=2*b+2*m+du+12
                        check("coordinate_source_high_low_degrees",
                              max(maxima)<=hi and min(maxima)<=lo)
    # The H-reference source is polynomial and fully internal for these actual
    # n=48 source columns; verify their coefficient projection by exact moments
    # on a smaller analogous polynomial independently above.
    n=48
    zz=pmul(rbm(n,n),S); zzdeg=len(zz)-1
    free=[ell for ell in range(n+1) if 12*ell+5+zzdeg<n and 12*ell+5<n]
    check("coordinate_free_x_source_actual_count",
          free==list(range(max(0,(n-6-zzdeg)//12+1))))
    return {"sample_n48_free_x_source_indices":free,
            "n48_R_times_S_degree":zzdeg}

def scalar_diagnostics():
    # Formula (9.2) is checked against the exact finite additive image.
    for c in range(1,9):
        for a,b in [(1,0),(0,1),(2,3),(-5,7),(4,2)]:
            image_set={((a*x+3*b*y)%c,(b*x+a*y)%c)
                       for x in range(c) for y in range(c)}
            nn=c*c//gcd(c*c,c*a,c*b,a*a-3*b*b)
            check("quadratic_denominator_ideal_image_check",len(image_set)==nn)
    # Exact scalar recurrence; selected diagnostics have no asymptotic force.
    aa=[kk(29),kk(0,-99),kk(140),kk(0,-21),kk(3)]
    tt=[Z,Z,ONE,Z,kk(-1)]
    tt2=pmul(tt,tt)
    correction=pscale(pmul(R,padd(D,[kk(-2)])),24)
    selected={1,2,5,10,20,50,100,200}
    values={}
    for m in range(1,201):
        aa=padd(pmul(tt2,aa),correction)
        if m in selected:
            val=Z
            for k,cc in enumerate(aa):
                val=kadd(val,kscale(cc,Q(1,(k+1)**2)))
            cc=val[0].denominator*val[1].denominator//gcd(val[0].denominator,val[1].denominator)
            x=int(val[0]*cc); y=int(val[1]*cc)
            dd=cc*cc//gcd(cc*cc,cc*x,cc*y,x*x-3*y*y)
            values[str(m)]={"log_denominator_ideal_norm_per_m":log(dd)/m,
                            "coefficient_degree":len(aa)-1}
    return values

def hardy_tail_checks():
    # Jacobi differential equation, checked coefficient by coefficient.
    # This independently certifies the derivative-energy diagonalization
    # used in the all-degree Hardy argument.
    for aa,bb in [(3,2),(5,4),(9,8),(39,38)]:
        for jj in range(9):
            pp=jacobi(jj,aa,bb)
            out=[0]*(jj+1)
            for k,cc in enumerate(pp):
                out[k]+=jj*(jj+aa+bb+1)*cc
                if k>=1:
                    out[k-1]+=(aa+1)*k*cc
                    out[k]-=(aa+bb+2)*k*cc
                if k>=2:
                    out[k-1]+=k*(k-1)*cc
                    out[k]-=k*(k-1)*cc
            for cc in out:
                check("jacobi_differential_equation_exact",cc==0)
    for nn in range(1,9):
        aa=2*nn+1; bb=2*nn
        for pp in [jacobi(nn-1,aa,bb),tuple((-1)**j*(j+1) for j in range(nn))]:
            deriv=tuple((j+1)*pp[j+1] for j in range(len(pp)-1))
            ii=jinner(pp,pp,aa,bb)
            jj=jinner(pp,pp,aa+1,bb-1)
            cross=jinner(pp,deriv,aa+1,bb)
            check("hardy_integration_by_parts_exact",bb*jj==(aa+1)*ii+2*cross)
            energy=jinner(deriv,deriv,aa+1,bb+1)
            kval=(nn-1)*(5*nn+1)
            check("hardy_derivative_energy_bound",energy<=kval*ii)
            # (3-sqrt(5))/6 > 1/8, a convenient exact rational check.
            check("hardy_uniform_moving_gap",
                  8*jinner(pp,pp,aa,bb+1)>=ii)
    polynomial=[16,-59,94,-51,9]
    bernstein=[sum((Q(polynomial[j])*Q(comb(k,j),comb(4,j))
                   for j in range(k+1)),Q(0)) for k in range(5)]
    check("n12_S_lower_bound_Bernstein_identity",
          bernstein==[Q(16),Q(5,4),Q(13,6),Q(6),Q(9)])
    check("n12_S_lower_bound_positive_certificate",all(q>0 for q in bernstein))

@lru_cache(maxsize=None)
def lcm_to(n):
    ans=1
    for j in range(2,n+1):
        ans=ans*j//gcd(ans,j)
    return ans

def shared_lcm_checks():
    """Targeted checks of the newly changed full row-times-column clearing.

    Test every coefficient index up to the finite-part degree for boundary
    rows/columns at the free-source transition and both extreme indices.
    Also test every possible finite harmonic denominator, including exact
    squares and repeated prime factors. The half-period uses the same
    denominators after its already-proved fixed and dyadic factors.
    """
    offset=32
    for hh,ww in [(12,8),(6,12)]:
        for nn in [24,48]:
            zz=ww-1
            last_free=(nn-zz-1)//hh
            indices=sorted({1,max(1,last_free),min(nn,last_free+1),nn//2,nn})
            boundary=[("constant",0)]+[(axis,j) for axis in ["x","y"] for j in indices]
            rows={}
            cols={}
            for axis,j in boundary:
                rows[axis,j]=(lcm_to((4+hh)*nn+hh*j+offset)
                              *lcm_to(5*nn+offset))
                free=axis in ["constant","x"] and hh*j+zz<nn
                cols[axis,j]=(1 if free else
                              lcm_to(5*nn+hh*j+offset)*lcm_to(5*nn+offset))
            for axis_i,ii in boundary:
                for axis_j,jj in boundary:
                    pp=hh*((ii if axis_i=="x" else 0)+(jj if axis_j=="x" else 0))
                    qq=hh*((ii if axis_i=="y" else 0)+(jj if axis_j=="y" else 0))
                    clearer=rows[axis_i,ii]*cols[axis_j,jj]
                    for kk0 in range(4*nn+ww-1):
                        dd1=kk0+pp+1; dd2=kk0+qq+1
                        ok=clearer%(dd1*dd2)==0
                        check("shared_lcm_boundary_monomial_denominators",ok)
                        if gcd(dd1,dd2)>1:
                            check("shared_lcm_repeated_prime_multiplicity",ok)
                    if pp==qq:
                        for dd in range(1,pp+1):
                            check("shared_lcm_period_diagonal_squares",
                                  clearer%(dd*dd)==0)
                    else:
                        difference=abs(pp-qq)//hh
                        # The fixed factor hh is included in c_q.
                        for dd in range(1,max(pp,qq)+1):
                            check("shared_lcm_period_difference_denominators",
                                  clearer%(difference*dd)==0)

def constants():
    f=lambda x,y:(x+y)*log(x+y)-x*log(x)-y*log(y)
    kappa=4*2*8*log(2)+2.851906940421560656
    # Antiderivative of F(x,tau) in x.
    def int_f(lo,hi,tau):
        def prim(x):
            return ((x+tau)**2*log(x+tau)/2-(x+tau)**2/4
                    -x*x*log(x)/2+x*x/4-x*tau*log(tau))
        return prim(hi)-prim(lo)
    icross=int_f(1,13,1)
    across=4*2*(24+1)+kappa*1*25+2*2*8*icross
    arect=4*2*25+kappa*13**2
    internal_old=2*(19*f(1,5)+22*log(2))+2*log(14)
    internal=2*(9*f(1,5)+2*log(2))+2*log(14)
    boundary_old=Q(2285,12)
    boundary=Q(681,4)
    rate=8*log(2)-2*log(2+sqrt(3))
    a0=(3-sqrt(5))/8
    theta=(sqrt(14)-sqrt(a0))/(sqrt(14)+sqrt(a0))
    result={"cross_tau1_certificate":across,
            "containing_rectangle_h13_certificate":arect,
            "cross_saving":arect-across,
            "coordinate_boundary_certificate_exact":str(boundary),
            "coordinate_top_shared_lcm_certificate_exact":"108",
            "coordinate_source_lcm_certificate_exact":"249/4",
            "coordinate_boundary_independent_rows_exact":str(boundary_old),
            "coordinate_shared_row_saving_exact":str(boundary_old-boundary),
            "coordinate_internal_certificate":internal,
            "coordinate_internal_certificate_c6":internal_old,
            "coordinate_c1_saving_over_c6":internal_old-internal,
            "coordinate_total_certificate_c6":float(boundary_old)+internal_old,
            "coordinate_total_certificate_c6_shared_rows":float(boundary)+internal_old,
            "coordinate_total_certificate_independent_rows":float(boundary_old)+internal,
            "coordinate_total_certificate":float(boundary)+internal,
            "coordinate_weight_sup_decay":rate,
            "boundary_gram_added_decay":4*log(2),
            "coordinate_decay_with_boundary_gram":rate+4*log(2),
            "coordinate_net_with_boundary_gram":float(boundary)+internal-rate-4*log(2)}
    # The two gains are alternative valid estimates, not added together.
    result["coordinate_uniform_Q_gap_lower_bound"]=a0
    result["coordinate_inverse_chebyshev_ratio"]=theta
    result["coordinate_low_x_tail_added_decay"]=log(1/theta)/108
    result["coordinate_decay_with_low_x_tail"]=rate+log(1/theta)/108
    return result

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",default=str(Path(__file__).with_name("coordinate_jacobi_checks.json")))
    ap.add_argument("--shared-lcm-only",action="store_true",
                    help="Run only the new row/column-sharing checks and update existing JSON.")
    args=ap.parse_args()
    start=time.monotonic()
    if args.shared_lcm_only:
        out=Path(args.output)
        result=json.loads(out.read_text())
        shared_lcm_checks()
        result["check_counts"]={k:v for k,v in result["check_counts"].items()
                                if not k.startswith("shared_lcm_")}
        result["check_counts"].update(COUNTS)
        result["total_checks"]=sum(result["check_counts"].values())
        result["formula_constant_evaluations"]=constants()
        result["shared_lcm_followup"]={
            "status":"passed","checks":sum(COUNTS.values()),
            "elapsed_seconds":round(time.monotonic()-start,3),
            "scope":"Only the newly changed full row-times-column denominator allocation; "
                    "previous exact checks were not rerun."}
        out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
        print(json.dumps({"status":"passed","followup_checks":sum(COUNTS.values()),
                          "total_recorded_checks":result["total_checks"],
                          "elapsed_seconds":result["shared_lcm_followup"]["elapsed_seconds"],
                          "output":str(out)},ensure_ascii=False))
        return
    jacobi_tests()
    lower_set_tests()
    beta_values=beta_reference_tests()
    coord_values=coordinate_tests()
    scalars=scalar_diagnostics()
    hardy_tail_checks()
    shared_lcm_checks()
    result={"status":"passed","arithmetic":"exact integer, Fraction, Q(sqrt(3))",
            "check_counts":COUNTS,"total_checks":sum(COUNTS.values()),
            "beta_reference_examples":beta_values,
            "coordinate_examples":coord_values,
            "scalar_finite_diagnostics":scalars,
            "formula_constant_evaluations":constants(),
            "elapsed_seconds":round(time.monotonic()-start,3),
            "scope":"Finite exact verification of stated algebraic identities and examples. "
                    "The asymptotic estimates are proved in CROSS_AND_COORDINATE_JACOBI_ZH.md, not by these samples. "
                    "No unconditional proof of the conjecture is claimed."}
    out=Path(args.output)
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print(json.dumps({"status":result["status"],"total_checks":result["total_checks"],
                      "elapsed_seconds":result["elapsed_seconds"],"output":str(out)},ensure_ascii=False))
if __name__=="__main__": main()

