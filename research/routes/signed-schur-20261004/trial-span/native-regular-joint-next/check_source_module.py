#!/usr/bin/env python3
"""One symbolic source-module certificate. No prime, rank, or Gram scan."""
import os, time, json
from pathlib import Path
import sympy as s
start=time.time()
u,t=s.symbols('u t'); z=s.sqrt(3)
Qp=1-z*u+u*u; Qm=1+z*u+u*u; H=1+u*u; R=1+u**6
K=s.QQ.algebraic_field(z)
assert s.expand(Qp*Qm*H-R)==0
res=s.resultant(Qp,Qm,u); assert res==12
# Exact Bezout coefficients; they belong to Z[1/6,sqrt(3)][u].
a,b,d=s.gcdex(Qp,Qm,u,extension=z)
assert s.expand(a*Qp+b*Qm)==1
checks=[]
for label,Q in [('plus',Qp),('minus',Qm),('paired',s.expand(Qp*Qm))]:
    quotient,rem=s.div(R,Q,u,extension=z);assert rem==0
    # Free division coordinates f=Q*h+r (deg r<d) are monic/unimodular.
    deg=s.degree(Q,u); assert s.LC(s.Poly(Q,u))==1
    for i in range(6):
        qq,rr=s.div(u**i,Q,u,extension=z)
        assert s.expand(Q*qq+rr-u**i)==0
    # The relation u^6-t reduces exactly to -(1+t) on the quotient.
    qq,rr=s.div(u**6-t,Q,u,domain=K.poly_ring(t))
    assert s.expand(rr+(1+t))==0
    domain_basis=[u**i for i in range(6-int(deg))]+[s.expand(u**i*quotient) for i in range(int(deg))]
    codomain_basis=[s.expand(Q*u**i) for i in range(6-int(deg))]+[u**i for i in range(int(deg))]
    assert sorted(int(s.degree(f,u)) for f in domain_basis)==list(range(6))
    assert sorted(int(s.degree(f,u)) for f in codomain_basis)==list(range(6))
    assert all(s.LC(s.Poly(f,u))==1 for f in domain_basis+codomain_basis)
    for i,(db,cb) in enumerate(zip(domain_basis,codomain_basis)):
        target=cb if i<6-int(deg) else (1+t)*cb
        assert s.rem(s.expand(Q*db-target),u**6-t,u,domain=K.poly_ring(t))==0
    checks.append({'source':label,'degree':int(deg),'division_relation_remainder':str(rr),'unit_entries':6-int(deg),'R_entries':int(deg),'explicit_unit_basis_identity_verified':True})
out={'ring':'Z[1/6,sqrt(3)][t]','Q_plus_Q_minus_resultant':str(res),'bezout_plus':str(a),'bezout_minus':str(b),'checks':checks,'core_affinity':sorted(os.sched_getaffinity(0)),'no_prime_or_rank_or_gram_scan':True,'seconds':time.time()-start}
Path(__file__).with_name('SOURCE_MODULE_CHECKS.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
