from jet_explore import *
from pearson_direct import ray,source_coeff

def actual_a(k,loc,d=2):
    gam=s.factorial(4*k+1)/(s.factorial(k)**12*(k+1)**(2*d))
    out=[]
    for e in (2,3,4):
        p,b=coefficients(k,e)
        poly=sum((v*(-1)**(l+1)*s.bernoulli(2*l+1,loc) for (l,),v in p.terms()),s.S.Zero)
        rat=poly-sum((val*sum((s.Rational(1,2)*((j+loc)**-2-(j+1-loc)**-2) for j in range(h)),s.S.Zero) for h,val in b.items()),s.S.Zero)
        out.append(s.cancel(gam*s.Rational((-1)**e,k**(2*e))*rat))
    return s.Matrix(out)
if __name__=='__main__':
    loc=s.Rational(1,3)
    rr=ray(1,loc);ss=ray(1,1-loc)
    print('A witness agrees',rr[:3,:3]==A.subs(kvar,1))
    from actual_ray_one_third import B
    print('B witness agrees',rr[:3,3:]==B.subs(kvar,1))
    res=actual_a(2,loc)-rr[:3,:3]*actual_a(1,loc)
    forc=(rr[:3,3:]*source_coeff(1,loc)-ss[:3,3:]*source_coeff(1,1-loc))/2
    print('paired forcing equality',res==forc)
    print('res',res)
    print('ratio',[s.cancel(res[i]/forc[i]) for i in range(3)])
