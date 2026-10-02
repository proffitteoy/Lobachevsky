# Scalar leading-log coefficient and the canonical core pairing

2026-10-02. Separate normalization note. This does not change the normalization in the two kernel reports or claim a new cross-singularity value. It uses the exact homogeneous normalization in `../lobachevsky-actual-saddle-transport-20261002/ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md`, §§5,7,8.

## 1. The two quantities must not be conflated

In the universal Cauchy-kernel reports, write C_i,d^lead(ξ) for the coefficient of t_i² log t_i in E G_d(ξ,z), using the local scalar logarithmic mode with unit t_i² leading coefficient. Thus

    coefficient_(t_i² log t_i)(E a_{q,d})
       = M^(2d) Σ_r c(r) C_i,d^lead(r/M).                 (1)

This is a leading scalar logarithmic coefficient. It is not the core monodromy row value.

The transport report canonically normalizes the core image and row by

    T_i−I = hhat_i,d ⊗ ellhat_i,d,
    (hhat_i,d)_U(t_i)=v_i t_i^(2d+2)/(2d+2)!+..., 
    v_i=(1,u_i,u_i²).

Its exact scalar-restoration result is

    restored(hhat_i,d)(t_i)
       = −M^(2d)u_i^(d−2)t_i²/2 + O(t_i³).               (2)

Let c_i^core(q,d)=ellhat_i,d(E v_{a,q,d}). Comparing the scalar variation, which is 2πi times (1), with (2) gives exactly

    c_i^core(q,d)
      = −4πi u_i^(2−d) Σ_r c(r) C_i,d^lead(r/M).          (3)

The M^(2d) factors cancel. The factor u_i^(d−2) is not dropped, and the factor 2πi from logarithmic monodromy is retained. Formula (3) is invariant under none of the reciprocal rescalings unless both hhat and ellhat are changed together; the canonical scale above is required.

## 2. Extending the d-intertwiner to the universal parameter germ

The extension is coefficientwise, not inferred from the finite-conductor sampling span. For e=2,3,4 define the dimensionless universal moment coefficients

    J_{e,k}(ξ)=π/(2i)∫_{−i∞}^{i∞}
                   x^(2e+1)csc²π(x−ξ) r_k(x)dx,

initially on 0<ξ<1, and by the Bernoulli/trigamma coefficient formula elsewhere. The universal high-moment state consistent with the actual scalar relation a=−Σγ_k u_d z^k is

    U_{e,k,d}^ξ = −k^(−2e) C_{k,d} J_{e,k}(ξ).

Every ξ-source value and derivative coordinate has the same C_{k,d} normalization. Consequently, for n=2d−4 and P=(θ+1)^n,

    P U_d^ξ=U_2^ξ,
    P V_d^ξ=V_2^ξ,                                      (4)

coefficientwise for every generic complex ξ. These identities are for the actual core and source germs, not a blanket componentwise assertion for every Euler auxiliary realization. An auxiliary obtained by a d-independent coefficient multiplier T(k,ξ) obeys the same identity. For d-dependent multipliers or shifted forcing, the index must instead be checked explicitly. For example, if F_(d,k)=B_d(k)V_(d,k) and B_d(k)=((k+1)/(k+2))^(2d)B₀(k), then P F_d generally does not equal F₂: the residual factor is ((k+1)/(k+2))^n. The correctly shifted forcing does satisfy

    P(zF_d)=zF₂,

because P acts on its coefficient of z^(k+1) by (k+2)^n. The argument below uses the identities for the actual moment and source germs in (4), followed by their analytic continuation; it does not require identical auxiliary-coordinate maps. Finite boundary polynomials are carried with their actual coefficientwise values and indices; they are not silently set to zero.

The Cauchy kernel has an even functional obtained from its ξ and 1−ξ pole pair, so the original Pearson derivation and high-three-moment quotient apply at these arbitrary source locations. Source positions need not be rational for this contour identity. The same homogeneous core is used, and all these source blocks are ordinary at the saddles. Thus the local full-core rank-one statement, at the review status of the actual source closure, applies to this universal ξ-family as well as to its finite rational samples.

Analytic continuation of (4) along matched paths commutes with P and with E. The transport report proves

    P hhat_i,d=hhat_i,2

on the common source-free images. Therefore applying saddle monodromy to the universal continued germ and using the two rank-one factorizations gives

    ellhat_i,d(E U_d^ξ)=ellhat_i,2(E U_2^ξ).               (5)

No injectivity or surjectivity of P on the whole nonminimal companion space is required: its nonzero action on the single image line suffices. This argument is for each generic ξ individually, and then extends over the removable integer parameter points after E.

Combining (3)–(5) yields the matched-path scalar relation

    C_i,d^lead(ξ)=u_i^(d−2) C_i,2^lead(ξ).                (6)

Its precise dependency is the actual arbitrary-source-location Pearson closure and the full-core saddle image identification just stated. It is not justified merely by knowing (5) for a fixed finite M,q cyclic span; the universal construction above is the additional step.

## 3. Consequence for the finite Fourier statement

Subject to those full-core inputs, the finite Fourier cutoff in the companion finite-type theorem can be chosen at d=2 once and for all for the fixed paths. Define

    K_i(ξ)=−4πi C_i,2^lead(ξ)
          =Σ_{n=1}^N κ_i,n sin(2πnξ).

Then the canonically normalized actual core pairing is

    c_i^core(q,d)=Σ_r c(r)K_i(r/M)
      = M/(2s) Σ_{n=1}^N κ_i,n
                Σ_a q_a[1_{n≡a mod M}−1_{n≡−a mod M}].  (7)

N and κ are independent of the original M,q and admitted d, but depend on the fixed matched continuation paths and saddle labels. Neither N nor κ is evaluated in this note. Aliasing modulo M is kept exactly.

The original paid d is not replaced by 2 in the arithmetic/positivity/CDT argument. The d=2 family is used only as a genuinely defined analytic auxiliary to normalize the connection. Every original d-dependent cost and scalar restoration remains in force.
