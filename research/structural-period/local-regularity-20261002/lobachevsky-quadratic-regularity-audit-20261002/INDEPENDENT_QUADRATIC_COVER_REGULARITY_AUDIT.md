# Independent audit: holomorphic quadratic lifting of the actual ray at 1/16

2026-10-02. Independent local mathematical audit. This audit concerns the stronger regularity assertion in Sections 1–5 of `REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`. Section 9 below separately checks the local source normalization formulas (10)–(11). It does not certify the later global connection calculations, saddle hypotheses, trace geometry, or arithmetic/CDT claims. The reviewed manuscript SHA256 is `9fa0b5b16a1d336502ec91d071424ee25a25ec6b5e335e4312cfa5fcb1e7a699`.

## Verdict

**Accept the stronger local theorem.** For each fixed admitted integer d≥2, fixed M≥3, and fixed original direction q, every reachable branch of the actual target has

    a_d(z)=A(t)+t^(5/2)B(t),    t=1−16z,

with A and B holomorphic at zero. Thus the quadratic pullback is

    a_d((1−u²)/16)=A(u²)+u⁵B(u²),

which is holomorphic at u=0. Every reachable b_d branch is holomorphic already in t. The half-integer part has order **at least** 5/2; no assertion that B(0) is nonzero is justified or needed. In particular, the theorem does not assert that a_d itself is single-valued or holomorphic in t.

The key additional inputs, beyond the already reviewed meromorphic quadratic lifting, are genuine rational-function degree estimates: the normalized source-to-high-moment block is O(k⁻⁴), and fixed-d Pearson restoration has bounded homogeneous coefficients and O(k⁻⁴) source coefficients. Both estimates hold for free-state coefficient rows, not merely along a favored actual solution. They imply the result on every reachable branch through local ordinary-operator valuation, without selecting or canceling homogeneous integration constants.

There is no finite-index, Euler-kernel, repeated-factor, or half-integer resonance obstruction. No vanishing relation is used in this local theorem; later arguments may still use only the original designated physical relation Ξ_id(q)=0.

## 1. Exact dependency and review boundary

The previously reviewed input is the exact sourced Pearson functional and the ray normalization at public commit [99b8396f970dfc50841b512b34f04c749e02f72c](https://github.com/proffitteoy/Lobachevsky/tree/99b8396f970dfc50841b512b34f04c749e02f72c). The relevant original file is `research/structural-period/ray-sheet-research/ray-recovery/PEARSON_SOURCE_ORIGINAL.md`, SHA256 `c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b`.

The accepted base manuscript `EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`, SHA256 `2800e63f89ad847de99e6d753fabe213cf2f93a74398c47cfeded6ecd7c4d923`, and its independent full-extension audit establish:

1. The finite-parameter high-three-moment quotient is exact, including all source columns
2. The normalized recurrence is rational in k and has homogeneous limit A∞ with det(I−A∞/16)=−1556966864
3. Each scalar value source and parameter-derivative source, on every continuation branch, lies in O+t^βO, β=2d−3/2
4. Ordinary forcing and Euler restoration place every target in the class O+t^(1/2)O[t⁻¹], with no integer poles and no logarithms

Here O denotes convergent analytic germs at t=0. The current audit rederives the stronger source degree and restoration bounds and supplies the exact valuation refinement. It uses the accepted all-branch local source theorem, rather than trying to infer that theorem from coefficient asymptotics or finite tests.

The source theorem's local ingredient was rechecked against [Beukers–Heckman, §2](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf) and the [DLMF hypergeometric differential equation](https://dlmf.nist.gov/16.8). Its scalar exponents at 1 are 0,1,…,p−2,β, with β nonintegral. The accepted direct residue computation gives rank one and nonzero residue eigenvalue β−p+1=−33/2. Hence the analytic sector has no logarithms; the single nonintegral sector has exponent β. This local argument requires no irreducibility, and repeated/canceled hypergeometric parameters do not defeat it. Since β is independent of ξ=r/M, differentiating in ξ also creates no logarithm.

The audit does not replace the reconstructed ray source's provenance with an unavailable original-byte assertion, and does not import its unreviewed arithmetic or saddle claims.

## 2. Independent all-parameter Pearson degree argument

Set h=Mk, ε=1/k, m_e=h⁻²ᵉu_e. At an intermediate ray state N=k and J=2k+j, j=0,1,2, the exactly normalized Pearson polynomial is

    h^(−2n−11) P_n(hy)
      = y⁴[(y−1−ε)⁶(y+2+jε)y²ⁿ
             −(y+1+ε)⁶(y−2−jε)(y+ε)²ⁿ].

Its coefficient of y^(2n+10) is exactly

    κ_n/h = −8−2(6+n−j)ε.

Thus the coefficient is a unit in the ring of convergent functions of ε near zero, for each fixed n. All other normalized coefficients are polynomial in ε and bounded there. The factor y⁴ excludes u_0 and u_1 identically. Solving for m_(n+5) therefore has bounded homogeneous coefficients in the previous high moments.

For a fixed source node r, let ξ=r/M and δ=r/h=ξε. Write

    F_n(y)=y^(2n+4)(y−1−ε)⁶(y+2+jε).

After the same division by h^(2n+11), the source coefficients are exactly

    v_r coefficient: [F_n(y)+y F_n′(y)] at y=δ,
    z_r coefficient: r F_n(δ).

Both are divisible by ε^(2n+4), for every n≥0. More explicitly, the first expression equals

    δ^(2n+4) [(2n+5)(δ−1−ε)⁶(δ+2+jε)
       +6δ(δ−1−ε)⁵(δ+2+jε)+δ(δ−1−ε)⁶].

This is an identity, not a sampled degree estimate. Division by κ_n/h leaves the O(k^(−2n−4)) source order unchanged. For any fixed target d≥5, induction through the finitely many required Pearson equations yields

    m_d=R_d(k)(m_2,m_3,m_4)^T+S_d(k)(v,z)^T,
    R_d(k)=O(1),    S_d(k)=O(k⁻⁴).

The initial three rows have R_d a coordinate vector and S_d=0. Products and finite sums of bounded rational coefficients preserve O(k⁻⁴), so the induction is valid for arbitrarily large fixed d. It is not an estimate uniform as d grows with k.

## 3. The four-order deficit survives both transfers

This is essential: B(k)→0 alone would not establish the claimed final exponent.

For the N step, after extracting the common raw factor h¹² from the complete normalized state, the moment block is a bounded combination of finitely many m_(e+l), 0≤l≤6. The preceding Pearson reconstruction makes its source row O(k⁻⁴). The source value multiplier is (b²−r²)⁶/h¹²=O(1); its derivative off-diagonal is −12r(b²−r²)⁵/h¹²=O(k⁻²). Thus the complete scaled block matrix has bounded diagonal blocks and O(k⁻⁴) source-to-moment block.

For a J step, a=M(J+1), b=M(N+1), D₂=2a(a−b)⁶. Extract the common raw factor h⁻² from the complete normalized state. The source denominators (a²−r²)/h² have limit four, and D₂/h⁷ has limit four. The new-source contribution to S_new(1) is O(h⁵) in old-source coordinates, since the original source coefficients are O(h⁷) and the source transfer is O(h⁻²). After division by D₂, the u_2 moment gauge h⁻⁴, and removal of the raw h⁻² factor, its order is O(h⁻⁴). The u_3 and u_4 formulas preserve this. The source updates' derivative off-diagonal is likewise bounded, and in fact gains two powers after extraction of the raw factor.

Equivalently, in ε coordinates each scaled transfer has the exact block form

    [ bounded    ε⁴·bounded ]
    [    0          bounded ],

with rational functions regular at ε=0. Products preserve this form. The J,J,N product has raw scalar h⁸. Multiplication by γ_(k+1)/γ_k cancels it up to a rational factor regular and nonzero at ε=0, for every fixed d. The final change from h=Mk to M(k+1) is also regular and invertible there. Consequently the normalized exact ray has

    U_(k+1)=A(k)U_k+B(k)V_k,
    A(k)=O(1),    B(k)=O(k⁻⁴).

All value and derivative source channels are included. Nothing here depends on a chosen q, on cancellation of its sources, or on an actual solution's asymptotics.

## 4. Why the ordinary inverse restores its full differential order

For a nonzero vector half-integer Laurent germ Y_−, write ν(Y_−) for its least exponent. It is finite and belongs to 1/2+Z. Let

    L=Σ_(j=0)^H L_j(t)D_t^j,

with analytic coefficients and L_H(0) invertible. Then

    ν(LY_−)=ν(Y_−)−H.

Indeed, if the first coefficient is y_ρ at exponent ρ, the coefficient at exponent ρ−H is

    L_H(0) ρ(ρ−1)⋯(ρ−H+1)y_ρ.

Every scalar factor is nonzero because ρ is not an integer. The invertible matrix cannot kill the leading vector. Lower derivative terms, higher Taylor coefficients of L_H, and later coefficients of Y_− all have strictly larger exponents. There is no cancellation at the leading order. This includes H=0.

Thus if a solution is in O+t^(1/2)O[t⁻¹] and the forcing has half-part in t^ηO, its half-part lies in t^(η+H)O. Arbitrary analytic homogeneous solutions are allowed. If the half-part is zero, all lower-bound conclusions remain true.

It is important not to apply this argument directly to an unknown arbitrary multivalued germ. The analytic-plus-half-Laurent class must first be established. The accepted ordinary-forcing lemma supplies precisely this: analytic forcing has analytic primitives, and half-integer Laurent primitives cannot encounter exponent −1. Converting an ordinary higher-order equation to first order and using an analytic fundamental matrix proves the class for every solution. This also excludes integer-exponent poles. Mere order-two monodromy or meromorphic quadratic lifting alone would not exclude such poles.

## 5. Application to the full three-moment equation

Choose any nonzero common denominator Q for A and B, with H=deg Q; set P=QA, R_s=QB. Since these are exact rational functions, the infinity estimates imply

    deg P≤H,    deg R_s≤H−4.

If H<4, the second assertion means R_s=0. One may harmlessly multiply the common denominator by a polynomial to arrange H≥4; the four-degree deficit persists.

The exact generating equation is

    [Q(θ−1)I−zP(θ)]U=zR_s(θ)V+Q(0)U_1z,
    θ=zD_z.

Its top ordinary-derivative coefficient is z^H Q_H(I−zA∞), invertible at z=1/16. In the coordinate t=1−16z, θ=−(1−t)D_t, whose derivative coefficient is nonzero at t=0. Thus the equation is ordinary of order H in either coordinate.

On any reachable branch, V has half-part in t^βO, β=2d−3/2. Differentiation by a polynomial in θ of degree at most H−4 lowers the half-order by at most H−4. The forcing therefore has half-part in t^(β−H+4)O; its remaining part, including the boundary polynomial, is analytic. Section 4 now gives

    U_half ∈ t^(β+4)O³.

No radial asymptotic estimate, selected integration constant, or cancellation of an actual homogeneous moment mode was used. This conclusion holds for every branch obtained after any admissible prior continuation.

## 6. Rational coefficient multipliers: all exceptional cases addressed

Suppose f_k=r(k)g_k beyond finitely many indices, where r is rational. Write r=p/q, deg q=L, and deg p≤L+a; equivalently r(k)=O(k^a), with a any integral bound. Then

    q(θ)f=p(θ)g+P_0(z),

for a polynomial P_0 accounting for finite initial exceptions. If p=0 the resulting f differs from zero by a polynomial and the claim is immediate. Otherwise q(θ) is ordinary at every finite nonzero z; its leading coefficient is q_L z^L.

First invoke ordinary forcing to obtain f∈O+t^(1/2)O[t⁻¹]. If g_half∈t^ρO, then the right side has half-part in t^(ρ−L−a)O. Section 4 gives

    f_half ∈ t^(ρ−a)O.

This proves the needed multiplier rule, including negative a and proper fractions. Specific possible obstructions have the following answers:

- **Repeated Euler roots.** Homogeneous solutions can contain z^λ(log z)^j. Each is analytic on a small disk around 1/16 after choosing a local logarithm; their monodromy around zero is irrelevant to local regularity here
- **Homogeneous integration constants.** Every homogeneous Euler solution is locally analytic at 1/16, so no such constant can supply a negative half-power or an integer pole
- **Positive-integer roots of q.** A finite number of exceptional coefficient indices gives only a finite polynomial correction. If a rational formula is actually undefined at an exceptional index, the relation must be stated beyond that index or after cancellation, rather than evaluated there
- **Noninteger or negative roots of q.** These are index-space roots. They do not create a singular point of q(θ) at 1/16
- **Half-integer resonance.** All integrations and highest-derivative factors involve a half-integer shifted by an integer, so no zero denominator or logarithmic resonance occurs
- **Common-denominator inflation.** Enlarging q raises numerator and denominator degrees equally and leaves the difference and final exponent bound unchanged

For the physical Pearson restoration there are no exceptional positive-k divisions in the first place. On N=k,J=2k+j,

    κ_n=−2M(4k+6+n−j),    k≥1, n≥0, j∈{0,1,2},

which never vanishes. In a J step, a−b=M(k+j)>0, and a≥3M>r for the steps under consideration. Therefore D₂ and a²−r² are nonzero. The gauge is evaluated only for k≥1. Denominator zeros outside the actual positive-k ray are not silently used as actual recurrence steps.

## 7. Actual restoration, all branches, and fixed-parameter scope

The exact free-state identity is

    γ_k u_d=(Mk)^(2d)R_d(k)U_k+(Mk)^(2d)S_d(k)V_k.

The first rational row is O(k^(2d)), while the second is O(k^(2d−4)). Apply Section 6 entrywise. From U_half order at least β+4, the first row has half-order at least β+4−2d=5/2. From V_half order at least β, the second has half-order at least β−(2d−4)=5/2. For d=2,3,4 the second row is zero and the first estimate still applies exactly. This proves the stated a_d form, with its original normalization and sign unchanged.

The X coefficient has no sources. The ordinary moment equation and every Euler restoration then have analytic forcing and analytic homogeneous solutions. This proves the separate all-branch analyticity of b_d.

Identities of analytic germs continue along every path on which the actual joint system is continued. At the endpoint near 1/16, the source theorem applies to its entire local solution space, and all remaining arguments concern arbitrary local solutions of ordinary equations. Therefore the conclusion is not confined to the original Taylor approach or to paths avoiding earlier saddle monodromy. The same proof applies after any coefficient embedding. It does not transport the equation Ξ_id(q)=0 to other embeddings.

The smallest allowed parameters M=3 and d=2 cause no resonance. Even-M nodes ξ=1/2 and other hypergeometric parameter coincidences cause no difficulty; the local source argument is independent of irreducibility. Vanishing individual c(r), vanishing combinations, and even an identically zero half-part only improve the bound.

All growth estimates are for fixed M,d and finitely many reconstruction indices. Their constants need not be uniform in q, d, M, path, or sheet. The original choice of sufficiently large d after fixing q is retained. This theorem does not address the low-moment d=1 sector.

## 8. Reproducible checks and exact stopping boundary

`check_quadratic_regularity_independent.py` is a fresh implementation importing no author or prior-auditor helpers. It passes 453 exact checks (411 regularity checks and 42 supplemental normalization checks), recorded in `independent-check-results.json`. These include normalized Pearson identities, fixed-node source ε-divisibility, J quotient and unit denominators, an independently reconstructed A∞ determinant, first positive-k ray cases, d=2,3,4 and larger fixed values, and half-integer nonresonance checks. The written identities and induction above prove the arbitrary-parameter claims; finite examples are not their proof.

The upgraded result removes possible poles over the 16 value after quadratic lifting. It does not find an actual saddle-good-sheet word, evaluate cross-saddle connection constants, prove the inherited rank-one saddle hypotheses, construct a common pullback domain, prove scaled-value separation or trace independence, or improve any arithmetic cost. In particular the original costs D_n, Q_M, α_σ, B_*=max(2M,13+2d), and τ=(1−m⁻²)(2B_*+4d) remain. The existing obstruction based on two saddle values outside the 16 cluster is unchanged. No proof of Milnor's rational-independence conjecture or positive CDT margin is claimed.


## 9. Separately checked supplement: local source normalization only

The local normalization assertions (10)–(11) are also correct. This supplement does not evaluate a cross-saddle connection coefficient or enlarge the global review boundary of Section 8.

Let G_ξ=Γ(1−ξ)Γ(1+ξ). For fixed 0<ξ<1, define

    P_k=[(1−ξ)_k(1+ξ)_k]/(k!)².

The [gamma-ratio asymptotic](https://dlmf.nist.gov/5.11.E13) gives P_k=G_ξ⁻¹(1+O(k⁻¹)). Therefore the exact source coefficient is

    s_k=[(4k+1)!/((2k)!)²] · [P_k⁶/P_(2k)] · (k+1)^(−2d).

Stirling's formula for the central binomial coefficient yields

    (4k+1)!/((2k)!)²
       = [4/sqrt(2π)]16^k k^(1/2)(1+O(k⁻¹)).

Consequently s_k/16^k=C_ξ k^(−β−1)(1+O(k⁻¹)), with

    C_ξ=[4/sqrt(2π)]G_ξ⁻⁵,
    β=2d−3/2.

The [gamma reflection and recurrence identities](https://dlmf.nist.gov/5.5) give G_ξ=πξ/sin(πξ), with no missing extra ξ or 2 factor.

For clarity, write F(w)=S_(ξ,d)(w/16), so differentiation below is with respect to w and introduces no missing factor of 16. Let m=2d−1. The coefficient of w^n in D_w^m F is

    [(n+m)!/n!] · [s_(n+m)/16^(n+m)]
       ∼ C_ξ n^(m−β−1)=C_ξ n^(−1/2).

These coefficients are nonnegative. In fact the following Abelian step needs only their asymptotic: putting w=e^(−u),

    u^(1/2) Σ_(n≥1)n^(−1/2)e^(−un)
       = u Σ_(n≥1)(un)^(−1/2)e^(−un)
       → ∫_0^∞ x^(−1/2)e^(−x)dx=sqrt(π).

The improper Riemann sum converges by splitting at a small positive lower cutoff and a large upper cutoff and bounding the two tails by their integrals. An asymptotically equivalent coefficient sequence gives the same limit by a fixed-tail squeeze; finite initial terms vanish after multiplication by u^(1/2). Since u∼1−w, the claimed Abelian asymptotic follows.

The independently known local expansion is F=A(t)+t^β B(t), t=1−w. Its analytic part has bounded m-th derivative. If κ=B(0), the only term of order t⁻¹ᐟ² is

    (−1)^m κ β(β−1)⋯(β−m+1)t⁻¹ᐟ².

The next half-integer terms tend to zero. Comparing with the Abelian coefficient gives

    (−1)^m κ β(β−1)⋯(β−m+1)=C_ξ sqrt(π).

Gamma recurrence gives the exact identity

    Γ(−β)(−1)^mβ(β−1)⋯(β−m+1)
      =Γ(m−β)=Γ(1/2)=sqrt(π).

Thus κ=C_ξΓ(−β), as asserted. In particular

    κ=−2^(4d−1)sqrt(2) (2d−1)!/(4d−2)!
          ·[sin(πξ)/(πξ)]⁵.

The negative sign is correct for every integral d≥2. This is a derived leading coefficient of an already proved convergent local expansion, not an inference of a full expansion from a leading coefficient asymptotic.

The normalized pure-half scalar Frobenius solution φ=t^β(1+…) is unique. The constant exponent β and holomorphic parameter dependence imply

    E S=κφ,
    E ∂_ξ S=κ′φ+κ∂_ξφ,
    κ′=5κ[πcot(πξ)−1/ξ].

The actual source coordinates must retain the factors c(r) and c(r)/M respectively at ξ=r/M, with c(r) held fixed under parameter differentiation. The manuscript now does so. At rational ξ, the Frobenius coefficients and their ξ derivatives are rational functions of rational parameters, while sin(πξ) and cot(πξ) are algebraic. Accordingly the displayed local coefficients are algebraic linear combinations of π⁻⁵ and π⁻⁴. This arithmetic statement is about local coefficients, not their transported values at another singularity.

The formula is normalized for the original scalar source Taylor branch and positive real local t, or its source-trivial saddle detours. It is not asserted unchanged after arbitrary loops around zero or 16. All-branch target regularity in Sections 1–7 is independent of this one-branch normalizing convention.
