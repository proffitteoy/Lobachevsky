#!/usr/bin/env python3
"""Five predeclared full polynomial identities; no prime/rank/determinant scan."""
import json, math, time
from functools import reduce
from pathlib import Path
import sympy as s

start=time.time()
v,t,X,Y=s.symbols('v t X Y')
alpha=s.Rational(1,6)

def vp(q,p):
    q=s.Rational(q)
    if not q:return math.inf
    a,b=abs(int(q.p)),abs(int(q.q));out=0
    while a%p==0:a//=p;out+=1
    while b%p==0:b//=p;out-=1
    return out

def mod(q,p):
    q=s.Rational(q)
    assert q.q%p
    return int(q.p)%p*pow(int(q.q)%p,-1,p)%p

def P(M,l):
    angular=sum(c*v**e[0]*(1-t)**(l-e[0]) for e,c in s.Poly(s.legendre(l,v),v).terms())
    return s.Poly(s.expand(angular*s.jacobi(M-l,2*l+1,alpha-1,2*t-1)),v,t)

def primitive(f):
    den=s.ilcm(*[c.q for c in f.coeffs()]) if len(f.coeffs())>1 else f.coeffs()[0].q
    den=int(den)
    d=den
    for p in (2,3):
        while d%p==0:d//=p
    assert d==1
    integer=s.Poly(f.as_expr()*den,*f.gens)
    content=reduce(math.gcd,[abs(int(c)) for c in integer.coeffs()])
    out=s.Poly(integer.as_expr()/content,*f.gens)
    assert all(c.q==1 for c in out.coeffs())
    assert reduce(math.gcd,[abs(int(c)) for c in out.coeffs()])==1
    return out,s.Rational(den,content),den,content

def boundary(f):
    out={}
    for (a,b),c in s.Poly(f,X,Y).terms():
        z=min(a,b);key=(a-z,b-z)
        out[key]=out.get(key,0)+c*(-1)**z
    return s.Poly.from_dict(out,(X,Y))

def correction(f):
    g=boundary(f)-f
    q,r=s.div(g,s.Poly(1+X*Y,X,Y))
    assert r.is_zero
    assert all(c.q==1 for c in g.coeffs()+q.coeffs())
    return g,q

fixtures=[
    (6,7,4,'p>M; both phi have valuation one'),
    (6,11,6,'p>M; p=5 mod6 unit-phi branch'),
    (10,19,10,'p>M; p=1 mod6 unit-phi branch'),
    (8,7,4,'p<M; both phi have valuation one'),
    (12,11,6,'p<M; both phi are units'),
]
results=[]
for M,p,l,label in fixtures:
    lp=p-1-l;d=l-lp;m=M-l;ml=m+d
    h=((1 if p%6==1 else 5)*p-1)//6
    assert l%2==0 and lp%2==0 and d>0 and d%2==0
    assert (p-1)/2<l<p and 0<=m<ml<p
    assert ml<=h or m>h
    c=s.rf(alpha+m,d)/s.rf(m+1,d)
    assert vp(c,p)==0
    # This checks the characteristic-zero negative-parameter identity first.
    exact=s.expand(s.jacobi(ml,-d,alpha-1,2*t-1)-c*(t-1)**d*s.jacobi(m,d,alpha-1,2*t-1))
    assert exact==0
    high,low=P(M,l),P(M,lp)
    assert all(vp(a,p)>=1 for a in (low-c*high).coeffs())
    assert min(vp(a,p) for a in high.coeffs())==0
    assert min(vp(a,p) for a in low.coeffs())==0
    FH,ah,denh,gh=primitive(high);FL,al,denl,gl=primitive(low)
    assert gh%p and gl%p
    A=mod((al/ah)*c,p)
    G=s.Poly((FL.as_expr()-A*FH.as_expr())/p,v,t)
    assert all(a.q==1 for a in G.coeffs())
    fH=s.Poly(s.expand(FH.as_expr().subs({v:X-Y,t:X*Y})),X,Y)
    fL=s.Poly(s.expand(FL.as_expr().subs({v:X-Y,t:X*Y})),X,Y)
    fG=s.Poly(s.expand(G.as_expr().subs({v:X-Y,t:X*Y})),X,Y)
    assert reduce(math.gcd,[abs(int(a)) for a in fH.coeffs()])==1
    assert reduce(math.gcd,[abs(int(a)) for a in fL.coeffs()])==1
    assert fL-p*fG-A*fH==s.Poly(0,X,Y)
    sectors=[]
    for label_sector,mult in [('plus',1),('minus',X**2-Y**2)]:
        H=s.Poly(mult*fH.as_expr(),X,Y);L=s.Poly(mult*fL.as_expr(),X,Y);Gxy=s.Poly(mult*fG.as_expr(),X,Y)
        gH,qH=correction(H);gL,qL=correction(L);gG,qG=correction(Gxy)
        assert gL-p*gG-A*gH==s.Poly(0,X,Y)
        assert qL-p*qG-A*qH==s.Poly(0,X,Y)
        sectors.append({'sector':label_sector,'actual_correction_and_quotient_integer':True,'exact_shear_identity':True})
    results.append({'M':M,'p':p,'l_high':l,'l_low':lp,'m_high':m,'m_low':ml,'h':h,'branch':label,
        'phi_valuations':[vp(s.rf(alpha,m)/s.factorial(m),p),vp(s.rf(alpha,ml)/s.factorial(ml),p)],
        'negative_parameter_ratio':str(c),'primitive_modp_ratio':A,
        'high_denominator':str(denh),'high_removed_scalar':str(gh),
        'low_denominator':str(denl),'low_removed_scalar':str(gl),
        'raw_full_polynomial_congruence':True,'both_raw_columns_p_primitive':True,
        'post_scalar_shear_divided_by_p_is_integer':True,'actual_sectors':sectors})

x=s.symbols('x');integral=lambda f,a,b:s.integrate(f,(x,a,b))
main1=integral(1-x/3,2,3)+integral(x/3-1,3,s.Rational(24,7))+integral(1-x/4,s.Rational(24,7),4)
main5=integral(2*x/3-1,2,s.Rational(24,11))+integral(1-x/4,s.Rational(24,11),4)
add1=integral(3*x/4-1,s.Rational(4,3),s.Rational(24,13))+integral(1-x/3,s.Rational(24,13),2)
add5_hi=integral(3*x/4-1,s.Rational(4,3),s.Rational(24,17))+integral(1-2*x/3,s.Rational(24,17),s.Rational(3,2))
add5_lo=integral(2*x/3-1,s.Rational(3,2),2)
assert (main1,main5,add1,add5_hi,add5_lo)==(s.Rational(5,21),s.Rational(16,33),s.Rational(2,13),s.Rational(1,204),s.Rational(1,12))
Cmain=main1+main5;Call=Cmain+add1+add5_hi+add5_lo
assert Cmain==s.Rational(167,231) and Call==s.Rational(98531,102102)
Codd=2+8*s.pi/(3*s.sqrt(3))-s.log(432)
report={'scope':'five predeclared algebraic identities and exact integrals; no prime/rank/determinant scan',
    'fixtures':results,'C_main':str(Cmain),'C_extension':str(Call-Cmain),'C_all':str(Call),
    'norm_saving_main':str(4*Cmain),'norm_saving_all':str(4*Call),
    'norm_saving_all_decimal':str(s.N(4*Call,40)),
    'native_upper_after_scalar_and_all_wedge':str(s.N(s.Rational('341.9304278562947')-4*Codd-4*Call,40)),
    'elapsed_seconds':time.time()-start}
Path(__file__).with_name('NATIVE_WEDGE_CHECKS.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
