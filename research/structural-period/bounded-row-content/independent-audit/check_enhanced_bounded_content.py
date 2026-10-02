#!/usr/bin/env python3
"""Pinned original replay plus exact localized HNF matrix comparisons.
These finite checks are not asymptotic results. No source package is mutated.
"""
from pathlib import Path
import hashlib
p=Path(__file__).with_name('replay_check_bounded_content.py')
s=p.read_text()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='eeb93f52f3d829b374933222503dab891b9897b6c2ea40ccaa762f8f791a6843'
s=s.replace("counts={'coefficient",'''def local_scaled_lattice(C,P):
    # Here P*C is p-integral and the localized lattice contains P*O_K.
    # Reducing its entire integral-basis matrix modulo P and adjoining P*I
    # retains precisely the full p-primary ideal, including every branch.
    D=(P*C).applyfunc(lambda x: int(x.p)*pow(int(x.q),-1,P)%P)
    return hnf(sp.Matrix.hstack(P*sp.eye(C.rows),D))

counts={'enhanced_global_decomposition_hnf_matrix_equalities':0,
        'enhanced_actual_content_hnf_matrix_equalities':0,
        'enhanced_actual_denominator_hnf_matrix_equalities':0,
        'enhanced_upper_half_scalar_ideal_matrix_equalities':0,
        'coefficient''')
s=s.replace("den0=F(1/K.ideal(K.one,B0).det());den1=F(1/K.ideal(K.one,B1).det())", "DI0=K.ideal(K.one,B0);DI1=K.ideal(K.one,B1)\n        den0=F(1/DI0.det());den1=F(1/DI1.det())")
s=s.replace("def numerator_content_norm(Ai,Bi):", "numerator_ideals=[]\n        def numerator_content_norm(Ai,Bi):")
s=s.replace("if Bi==K.zero:return F(Ai**K.r)", "if Bi==K.zero:\n                numerator_ideals.append(sp.eye(K.r)*Ai)\n                return F(Ai**K.r)")
s=s.replace("return F(abs(G.det()))", "numerator_ideals.append(G)\n            return F(abs(G.det()))")
s=s.replace("assert Nratio==G1/G0*denratio", "assert Nratio==G1/G0*denratio\n        for C,NI,DI in zip([C0,C1],numerator_ideals,[DI0,DI1]):\n            product=hnf(sp.Matrix.hstack(*(K.multiplication(tuple(F(x) for x in NI[:,j]))*DI for j in range(K.r))))\n            assert product==C\n            counts['enhanced_global_decomposition_hnf_matrix_equalities']+=1")
s=s.replace("# HNF encodes every split/inert branch, not just coordinate gcd.",'''for i,DI in enumerate([DI0,DI1]):
                assert local_scaled_lattice(DI,P)==ideals[i]
                counts['enhanced_actual_denominator_hnf_matrix_equalities']+=1
            # HNF encodes every split/inert branch, not just coordinate gcd.''')
s=s.replace("if (A*Z)%p!=0:\n                assert",'''if (A*Z)%p!=0:
                for i,C in enumerate([C0,C1]):
                    assert local_scaled_lattice(C,P)==ideals[i]
                    counts['enhanced_actual_content_hnf_matrix_equalities']+=1
                assert''')
s=s.replace("assert valuation(denratio,p)==expected\n                counts",'''assert valuation(denratio,p)==expected
                for i,L in enumerate([L0,L1]):
                    exponent_i=2 if NU1==0 else min(valuation(L[J(p)],p),2)
                    assert ideals[i]==p**exponent_i*sp.eye(K.r)
                    counts['enhanced_upper_half_scalar_ideal_matrix_equalities']+=1
                counts''')
s=s.replace("with_name('exact-checks.json')", "with_name('enhanced-checks.json')")
exec(compile(s,str(p),'exec'),{'__name__':'__main__','__file__':str(__file__)})
