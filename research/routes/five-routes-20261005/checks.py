#!/usr/bin/env python3
"""五路线续推的精确核验。Python 3.10+，需要 SymPy。

固定输入：proffitteoy/Lobachevsky @ 995355a9c74885918bfaeea7ea8a495dbc952b1f。
融合端点和误差例程按该仓库 fusion_check.py 的有限公式重新实现；
没有增加其 m=1,...,6 的阶数，没有对整数混合系数作扩大扫描。
本程序的有限检查不替代 REPORT_ZH.md 中的全参数证明。
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, gcd, lcm, log
from pathlib import Path
import json
import platform
import sympy as sp

ROOT = Path(__file__).resolve().parent
COMMIT = "995355a9c74885918bfaeea7ea8a495dbc952b1f"

@dataclass(frozen=True)
class Quad:
    a: F = F(0)
    b: F = F(0)
    def __add__(self, other):
        if not isinstance(other, Quad): other = Quad(F(other))
        return Quad(self.a + other.a, self.b + other.b)
    __radd__ = __add__
    def __neg__(self): return Quad(-self.a, -self.b)
    def __sub__(self, other): return self + (-other if isinstance(other, Quad) else -F(other))
    def __rsub__(self, other): return -self + other
    def __mul__(self, other):
        if not isinstance(other, Quad): other = Quad(F(other))
        return Quad(self.a*other.a + 3*self.b*other.b, self.a*other.b + self.b*other.a)
    __rmul__ = __mul__
    def __truediv__(self, other):
        if not isinstance(other, Quad): other = Quad(F(other))
        z = other.norm()
        if z == 0: raise ZeroDivisionError("零数域元素")
        return self * Quad(other.a/z, -other.b/z)
    def norm(self): return self.a*self.a - 3*self.b*self.b
    def data(self): return {"a":str(self.a), "b":str(self.b)}
    def numerator(self):
        D = lcm(self.a.denominator, self.b.denominator)
        return int(D*self.a), int(D*self.b), D
    def den_norm(self):
        A,B,D = self.numerator()
        if A == B == 0: return 1
        s1 = gcd(abs(A),abs(B)); s2 = abs(A*A-3*B*B)//s1
        return (D//gcd(D,s1))*(D//gcd(D,s2))
    def expr(self):
        return sp.Rational(self.a.numerator,self.a.denominator) + sp.sqrt(3)*sp.Rational(self.b.numerator,self.b.denominator)

ZERO = Quad()
ONE = Quad(F(1))
U12 = [Quad(F(a),F(b)) for a,b in [(0,0),(1,0),(0,1),(2,0),(0,1),(1,0),(0,0),(-1,0),(0,-1),(-2,0),(0,-1),(-1,0)]]

def logf(x):
    x = F(x)
    if x <= 0: raise ValueError("对数参数应为正")
    return log(x.numerator)-log(x.denominator)

@lru_cache(None)
def weights(m):
    return tuple(comb(3*m,j)*comb(4*m+j,3*m) for j in range(3*m+1))

def rod(m,q):
    ws = weights(m); acc = ZERO; parts = {}
    indices = {6*(m+j)+2 for j in range(3*m+1)}
    for k in range(1,24*m+3):
        acc += (q[0]*U12[k%12] + q[1]*U12[(5*k)%12])*F(1,k*k)
        if k in indices: parts[k] = acc
    return sum((ws[j]*parts[6*(m+j)+2] for j in range(3*m+1)),ZERO)/sum(ws)

@lru_cache(None)
def rod_delta(m):
    n=3*m; h=6; r=2; A=sum(weights(m)); total=F(0)
    for k in range(r+1,r+h+1):
        if k%h==0: continue
        s=F(k,h); p=F(1); dp=F(0); Sn=F(1,2**n); Tn=F(0)
        for j in range(1,n+1):
            dp=((j-s)*dp-p)/j; p=p*(j-s)/j
            wt=F(2**j,2**n); Sn+=wt*abs(p); Tn+=wt*abs(dp)
        beta=F(factorial(n)); HH=F(0)
        for j in range(n+1): beta/=m+s+j; HH+=1/(m+s+j)
        total+=beta*(Sn*HH+Tn)
    return F(12,4*h*h*A)*total

@lru_cache(None)
def apery_sequence(A,B,ell,N):
    u=[1,ell]; v=[F(0),F(1)]
    for n in range(1,N):
        den=(n+1)**2; num=(A*n*(n+1)+ell)*u[n]-B*n*n*u[n-1]
        assert num%den==0
        u.append(num//den)
        v.append(((A*n*(n+1)+ell)*v[n]-B*n*n*v[n-1])/den)
    return u,v

def apery_error(u,v,n,A,B,ell,R):
    assert F(u[n+1],u[n])>=R and R*R>B
    qa=F(A)-F(B,R)-R; qb=A-2*R; qc=ell-R
    assert qa>0 and 2*qa*n+qb>=0 and qa*n*n+qb*n+qc>=0
    for k in range(n,min(len(u)-1,n+5)):
        assert v[k+1]*u[k]-v[k]*u[k+1]==F(B**k,(k+1)**2)
    return F(B**n,(n+1)**2*u[n]*u[n+1])/(1-F(B,R*R))

def apery(m,q):
    nc,ne=4*m,12*m
    uc,vc=apery_sequence(10,9,3,nc+2); ue,ve=apery_sequence(12,32,4,ne+2)
    ec=apery_error(uc,vc,nc,10,9,3,6); ee=apery_error(ue,ve,ne,12,32,4,7)
    ca=F(8,3)*(q[0]+q[1]); cb=F(3,4)*(q[0]-q[1])
    return Quad(ca*ve[ne]/ue[ne],cb*vc[nc]/uc[nc]),abs(ca)*ee+F(7,4)*abs(cb)*ec

def certificate(z,err,q):
    return z.den_norm()*err*(6*sum(abs(x) for x in q)+err)

def fusion_all_integer():
    rows=[]
    for q in [(1,-2),(1,-1),(2,-3)]:
        for m in range(1,7):
            br=rod(m,q); er=sum(abs(x) for x in q)*rod_delta(m)
            ba,ea=apery(m,q)
            D=lcm(br.a.denominator,br.b.denominator,ba.a.denominator,ba.b.denominator)
            A,B,C,E = (int(D*z) for z in (br.a,br.b,ba.a,ba.b))
            resultant=C*B-E*A
            g=gcd(D,abs(resultant))
            lower_den=D//g
            emin=min(er,ea); lower_cert=lower_den*emin*(6*sum(abs(x) for x in q)+emin)
            cr=certificate(br,er,q); ca=certificate(ba,ea,q)
            rows.append({"q":q,"m":m,"n_C":4*m,"n_E":12*m,"rodrigues":br.data(),"apery":ba.data(),
                         "rodrigues_error":str(er),"apery_error":str(ea),"common_D":str(D),
                         "resultant":str(resultant),"gcd_D_resultant":str(g),
                         "all_integer_denominator_lower_bound":str(lower_den),
                         "all_integer_certificate_lower_bound":str(lower_cert),
                         "log_lower_bound":logf(lower_cert),"log_R":logf(cr),"log_A":logf(ca),
                         "rules_out_certificate_below_one_for_all_integer_t":lower_cert>=1,
                         "resultant_nonzero":resultant!=0})
            # 只对两个端点和两个固定远端参数交叉检查；全整数结论由证明给出。
            for t in [0,1,10**6,-10**6]:
                z=ba+t*(br-ba); err=abs(t)*er+abs(1-t)*ea
                assert z.den_norm()>=lower_den
                assert certificate(z,err,q)>=lower_cert
    return rows

def fusion_all_directions():
    """六个固定旧阶数；下界同时覆盖 sd != 0 的全部整数 q 和全部整数 t。"""
    rows=[]
    for m in range(1,7):
        br=rod(m,(1,0)); ba,_=apery(m,(1,0))
        _,es=apery(m,(1,1)); _,ed=apery(m,(1,-1))
        k_s,k_d=es/2,ed/2
        c=min(rod_delta(m),k_s,k_d)
        D=lcm(br.a.denominator,br.b.denominator,ba.a.denominator,ba.b.denominator)
        aR,bR,aA,bA=(int(D*z) for z in (br.a,br.b,ba.a,ba.b))
        result=aA*bR-bA*aR; assert result!=0
        g=gcd(D,abs(result)); lower=F(D,g)*c*(6+c)
        assert lower>1
        rows.append({"m":m,"n_C":4*m,"n_E":12*m,"D0":str(D),"basis_resultant":str(result),
                     "gcd_D0_resultant":str(g),"c_m":str(c),"lower_bound_all_q_all_integer_t":str(lower),
                     "log_lower_bound":logf(lower),"strictly_above_one":True,
                     "scope":"all integer q with (q1+q5)(q1-q5) != 0; all integer t; fixed orders"})
        for q in [(1,-2),(2,-3),(37,18),(10**6+1,-10**6)]:
            s,d=q[0]+q[1],q[0]-q[1]; Q=abs(q[0])+abs(q[1])
            assert max(abs(s),abs(d))==Q and abs(s*d)<=Q*Q
            r=rod(m,q); a,ea=apery(m,q); er=Q*rod_delta(m)
            assert r==Quad(br.a*s,br.b*d) and a==Quad(ba.a*s,ba.b*d)
            for t in [0,1,-10**6,10**6]:
                z=a+t*(r-a); e=abs(t)*er+abs(1-t)*ea
                assert certificate(z,e,q)>=lower
    return rows

def chi4(p): return 1 if p%4==1 else -1

def coupling():
    rows=[]
    for p,r in [(11,13),(11,17),(11,19),(11,23),(13,17),(13,19)]:
        kp=int(sp.n_order((chi4(p)*p)%r,r)); kr=int(sp.n_order((chi4(r)*r)%p,p))
        delta=F(p+r-1,(p-1)*(r-1))
        beta=2*delta+5*(F(p**(kp-1),p**kp-1)+F(r**(kr-1),r**kr-1))
        beta2=2*delta+5*(F(p,p*p-1)+F(r,r*r-1))
        rows.append({"p":p,"r":r,"orders":[kp,kr],"old_7delta":str(7*delta),
                     "new_beta":str(beta),"new_beta_float":float(beta),
                     "simple_beta2":str(beta2),"simple_beta2_float":float(beta2),"passes":beta<1})
        assert kp>=2 and kr>=2 and beta<=beta2
        # 检验分类只需一个周期，不扫描逼近阶数；这里只选原先未覆盖的六对。
        N=4*p*r; m=p*r
        bad=lambda c:gcd((4*c-1)%N,p*r)>1 and gcd((4*c+1)%N,p*r)>1
        for u in range(1,N,2):
            if u%p and u%r: continue
            if u%4==1: c=(u-1)//4
            else: c=(u-3)//4
            touches_bad=bad(c%m) or bad((c+1)%m)
            if u%p==0 and u%r==0:
                assert not touches_bad
            elif u%p==0:
                assert touches_bad==((chi4(u)*u-2)%r==0)
            elif u%r==0:
                assert touches_bad==((chi4(u)*u-2)%p==0)
        # 实际一维周期的几何级数主项逐相位核验。
        for p0,r0,L in [(p,r,kp),(r,p,kr)]:
            a=chi4(p0)*p0%r0
            for y in range(1,r0):
                subtotal=sum((F(1,p0**i) for i in range(1,L+1) if pow(a,i,r0)*y%r0==2),F(0))
                assert subtotal/(1-F(1,p0**L))<=F(p0**(L-1),p0**L-1)
    return rows

def rodrigues_band():
    rows=[]
    for m in range(1,7):
        T=24*m+2; primes=list(sp.primerange(T//2+1,T+1)); p1=[]; p2=[]
        for p in primes:
            a=(p-2+5)//6
            tail=sum(weights(m)[max(0,a-m):])
            if tail%p==0: p1.append(int(p))
            if tail%(p*p)==0: p2.append(int(p))
        rows.append({"m":m,"band_primes":[int(p) for p in primes],"tail_zero_mod_p":p1,"tail_zero_mod_p2":p2})
    return {"asymptotic_min_prime_log_mass":1-log(2)/4,
            "asymptotic_min_prime_square_log_mass":1-log(2)/2,"fixed_existing_orders":rows}

def det_quad(A):
    n=len(A)
    if any(len(row)!=n for row in A): raise ValueError("需方阵")
    B=[row[:] for row in A]; ans=ONE
    for j in range(n):
        pivot=next((i for i in range(j,n) if B[i][j]!=ZERO),None)
        if pivot is None: return ZERO
        if pivot!=j: B[pivot],B[j]=B[j],B[pivot]; ans=-ans
        a=B[j][j]; ans*=a
        for i in range(j+1,n):
            z=B[i][j]/a
            if z==ZERO: continue
            for k in range(j+1,n): B[i][k]-=z*B[j][k]
            B[i][j]=ZERO
    return ans

def qfromexpr(x):
    x=sp.expand(x); a=x.coeff(sp.sqrt(3),0); b=x.coeff(sp.sqrt(3),1)
    assert sp.expand(x-a-b*sp.sqrt(3))==0
    return Quad(F(int(a.p),int(a.q)),F(int(b.p),int(b.q)))

def poly_q(poly,t):
    poly=sp.Poly(poly,t,extension=sp.sqrt(3))
    return {int(k[0]):qfromexpr(v) for k,v in poly.terms()}

def poly_integral2(poly,t,a,b):
    return sum((c*F(1,(a+k+1)*(b+k+1)) for k,c in poly_q(poly,t).items()),ZERO)

def mellin_small_prime_witness():
    t=sp.symbols('t'); rt=sp.sqrt(3); M=12
    R=-1+3*rt*t-t*t; D=t**4-t*t+1
    S=2+3*rt*t-t*t-3*rt*t**3+3*D; lam=24
    HH,rem=sp.div(sp.expand(R*S-lam),D,t,extension=rt); assert rem==0
    P=sp.expand(R*HH)
    W,rem=sp.div(sp.expand((t**M-1)**2*R**2*S),D,t,extension=rt); assert rem==0
    # 固定 n=1 的原 m=0 商，未采用饱和内部。
    @lru_cache(None)
    def moment(a,b):
        assert a%M==0 and b%M==0
        z=poly_integral2(P,t,a,b)
        if a==b:
            quotient,rem=sp.div(sp.expand(R*(t**a-1)),D,t,extension=rt); assert rem==0
            z+=lam*poly_integral2(quotient,t,0,0)
        else:
            quotient,rem=sp.div(sp.expand(R*(t**b-t**a)),D,t,extension=rt); assert rem==0
            z+=lam*sum((c*F(1,(a-b)*(k+1)) for k,c in poly_q(quotient,t).items()),ZERO)
        return z
    basis=[(0,0),(M,0),(0,M),(M,M)]
    AA=[[moment(a+c,b+d) for c,d in basis] for a,b in basis]
    gam=det_quad(AA); delt=poly_integral2(W,t,0,0); quotient=gam/delt
    # 与内部 (t^M-1) 的三项矩恒等式核对。
    assert delt==moment(2*M,2*M)-2*moment(M,M)+moment(0,0)
    ga=sp.Matrix([[v.expr() for v in row] for row in AA]).det(method='domain-ge')
    assert sp.simplify(ga-gam.expr())==0
    # 实际所有显示分母的安全界：边界和内部 moment 的最大积分分母指标。
    cutoff=max(2*M+int(sp.degree(P,t))+1,int(sp.degree(W,t))+1)
    # 无需分解这个大整数：两个有理范数互素可充分排除任何共同素理想。
    num=abs(delt.norm().numerator)
    smooth_product=1
    for p in sp.primerange(2,cutoff+1): smooth_product*=int(p)
    assert gcd(num,smooth_product)==1
    assert gcd(num,abs(gam.norm().numerator))==1
    assert gcd(num,gam.a.denominator*gam.b.denominator*delt.a.denominator*delt.b.denominator)==1
    assert quotient.den_norm()%num==0
    remaining=quotient.den_norm()//num
    for p in sp.primerange(2,cutoff+1):
        while remaining%p==0: remaining//=int(p)
    assert remaining==1
    return {"q":[1,-2],"n":1,"filter_m":0,"original_Mellin_not_saturated":True,
            "R":str(R),"D":str(D),"S":str(S),"W_degree":int(sp.degree(W,t)),"cutoff":cutoff,
            "Gamma":gam.data(),"Delta":delt.data(),"b":quotient.data(),
            "b_denominator_norm":str(quotient.den_norm()),
            "outside_cutoff_denominator_norm_exact":str(num),
            "log_outside_cutoff_denominator_norm":log(num),
            "gcd_with_Gamma_norm_numerator":1,"gcd_with_primes_at_most_cutoff":1,
            "factorization_required":False,
            "regularizer_scope":"same explicit R,D,S as method-fusion report section 4; original M-step internal, n=1"}

def saturated_rate():
    # 证明本身给出精确代数常数；这里只把展示用小数和符号检查放在一起。
    import mpmath as mp
    mp.mp.dps=80
    roots=[mp.e**(1j*mp.pi*j/6) for j in (1,5,7,11)]
    rhos=[]
    for z in roots:
        a=2*z-1; candidates=[a+mp.sqrt(a*a-1),a-mp.sqrt(a*a-1)]
        rhos.append(max(abs(v) for v in candidates))
    rho=min(rhos); C=24*mp.log(rho)
    rt=sp.sqrt(3)
    ellipse=sp.simplify((rt-1)**2/(sp.Rational(29,20)**2)+1/(sp.Rational(21,20)**2)-1)
    # 对 sqrt3 使用可验证的有理上界，认证最近极点在 rho=5/2 的椭圆外。
    assert sp.Rational(26,15)**2>3
    lower=sp.simplify(ellipse.subs(rt,sp.Rational(26,15)))
    assert lower>0
    n,M,c=sp.symbols('n M c',integer=True,positive=True)
    degsum=sp.expand((2*n+1)*(M*n+c)-M*n*(n+1))
    assert sp.expand(degsum-(M*n*n+2*c*n+c))==0
    x,w=sp.symbols('x w')
    # Poisson/Chebyshev 核的有理恒等式。
    a=(w+1/w)/2; sq=(w-1/w)/2
    kernel=(1-1/w**2)/(1-2*x/w+1/w**2)/sq
    assert sp.simplify(kernel-1/(a-x))==0
    trace_bound=2*F(29575)*(F(2,5)**14)/(1-F(2,5)**24)
    assert trace_bound<1
    finite_certificates=[]
    for nn in (1,2):
        bn=F(29575)**(2*nn+1)*F(2,5)**(24*nn*nn+28*nn+14)
        cn=433**(2*nn+1)
        finite_certificates.append({"n":nn,"B_n":str(bn),"C_n":str(cn),"log_Bn_Cn":logf(bn*cn)})
    return {"M":12,"q":[1,-2],"rho_star":str(rho),"new_guaranteed_quadratic_rate":str(C),
            "old_inherited_rate":str(4*mp.log(2)+16*mp.catalan/mp.pi),
            "safe_rational_rho":"5/2","safe_rate":str(24*mp.log(mp.mpf(5)/2)),
            "ellipse_outside_exact":str(ellipse),"ellipse_rational_lower_bound":str(lower),
            "degree_sum_identity":str(degsum),"all_embedding_Schur_trace_bound":str(trace_bound),
            "trace_bound_float":float(trace_bound),"all_embedding_Schur_trace_strictly_below_one":True,
            "explicit_rational_B_n":"29575^(2n+1) * (2/5)^(24n^2+28n+14)",
            "explicit_rational_C_n":"433^(2n+1)","finite_rational_formula_checks":finite_certificates,
            "this_is_a_guaranteed_rate_not_an_exact_asymptotic":True}

def main():
    results={"commit":COMMIT,"python":platform.python_version(),"sympy":sp.__version__}
    for key,fun in [("route2_coupling",coupling),("route4_saturated_rate",saturated_rate),
                    ("route5_all_integer_fusion",fusion_all_integer),("route5_all_directions",fusion_all_directions),("route3_prime_band",rodrigues_band),
                    ("route1_mellin",mellin_small_prime_witness)]:
        print('checking',key,flush=True); results[key]=fun()
    results["all_assertions_passed"]=True
    (ROOT/'results.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('saved results.json',flush=True)

if __name__=='__main__': main()
