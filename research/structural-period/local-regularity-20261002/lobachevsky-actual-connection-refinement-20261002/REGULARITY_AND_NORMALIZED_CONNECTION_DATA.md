# Four-order source smoothing and normalized actual saddle connection data

2026-10-02. Sections 1–5 pass the scoped independent regularity audit. A separately scoped supplement accepts only the local source-normalization formulas (10)–(11) in Section 6. Sections 7–8 remain unreviewed discussion. This is not a proof of Milnor's rational-independence conjecture, not a saddle-good-sheet construction, and not a positive CDT margin.

## Result and dependency boundary

For every fixed M≥3, fixed original nonzero rational/integer direction q, and each fixed admitted integer d≥2, the reviewed actual high-three-moment ray has the stronger all-branches local form

    a_d(z) = A(t) + t^(5/2) B(t),     t=1−16z,

where A and B are analytic at t=0 on the selected approach branch. Every continued b_d branch is analytic in t. In particular a_d becomes **holomorphic**, not merely meromorphic, on t=u². This strengthening follows from the explicit four-order decay of the source-to-moment transfer, not from finite-order monodromy by itself. The constants in the estimates below may depend on fixed M,d and on the finite reconstruction index. No uniform-in-q or uniform-in-d estimate is claimed.

The input mathematical identities are the sourced Pearson functional and the exact ray normalizations at commit `99b8396f970dfc50841b512b34f04c749e02f72c`. The accepted local audit establishes the exact three-moment quotient, ordinary homogeneous operator at 1/16, and the all-branches scalar source form A+t^βB with β=2d−3/2. We use those conclusions, while rechecking the order of the full source block and the target restoration below. The arithmetic, original saddle asymptotics, rank-one saddle hypothesis, trace independence and scaled-value separation retain their inherited review status.

A second result explicitly normalizes the actual source half-branch. For the original source Taylor germ, its half-integer Frobenius coefficient at 1/16 is

    κ_(ξ,d) = [4 Γ(3/2−2d)/sqrt(2π)] [sin(πξ)/(πξ)]^5
            = −2^(4d−1) sqrt(2) (2d−1)!/(4d−2)! · [sin(πξ)/(πξ)]^5,
    0<ξ<1.

This eliminates an unspecified gamma connection multiplier from the local 16-to-saddle problem. It does not evaluate the remaining global saddle connection constants.

## 1. Exact state and a degree estimate before taking limits

Let h=Mk and, at any of the finitely shifted ray states, write

    m_e=h^(−2e)u_e,
    U=γ_k(m_2,m_3,m_4)^T,
    V=γ_k(v_1,...,v_(M−1),z_1,...,z_(M−1))^T,
    γ_k=(4k+1)!/[M^(8k)(k!)^12(k+1)^(2d)].

The node r in the source channels is fixed, 1≤r<M; it is not scaled with k. For N=k+O(1), J=2k+O(1),

    P_n(x)=L(x^(2n))
          =x^4[(x−M(N+1))^6(x+MJ)x^(2n)
               −(x+M(N+1))^6(x−MJ)(x+M)^(2n)].

The coefficient of x^(2n+10) is κ_n=−2M(6N+6+n−J), of size Θ(h). The polynomial is divisible by x^4. Its total degree in (x,h), with the bounded shifts regarded as constants, is at most 2n+11. Thus for every fixed n and e,

    [x^(2e)]P_n · h^(2e−2n−11)=O(1).

The source functional is

    S(x^(2n)) = Σ_r [(A_-x^(2n))(r)+r(A_-x^(2n))'(r)]v_r
                       +Σ_r r(A_-x^(2n))(r)z_r.

At a fixed node r, every source coefficient is a polynomial of degree at most seven in h: the x^4 and test powers are fixed-node factors, and the other seven factors are linear in h. Differentiation in x cannot raise that h-degree. Divide the Pearson identity by h^(2n+11). Since κ_n/h→−8, the exact normalized reconstruction is

    m_(n+5) = Σ_(e=2)^(n+4) R_(n,e)(k)m_e
                         +Σ_r [s_(n,r)(k)v_r+ŝ_(n,r)(k)z_r],
    R_(n,e)=O(1),  s_(n,r),ŝ_(n,r)=O(k^(−2n−4)).             (1)

These are rational-in-k coefficients, not merely limits on actual solutions. For each fixed d, induction in n gives the exact free-state restoration

    m_d = R_d(k)(m_2,m_3,m_4)^T + S_d(k)(v,z)^T,
    R_d(k)=O(1),   S_d(k)=O(k^−4),                            (2)

for d≥5. For d=2,3,4, R_d is the coordinate row and S_d=0. All recurrence divisions stay in J<6N+6 along the original positive-k ray. This is also why the target d may be arbitrarily large but must remain fixed during the local argument.

## 2. The full ray source block really is O(k^−4)

The degree estimate must survive both exact transfers; a mere limit B(k)→0 would not suffice.

For one N step, u_e,new is a linear combination of u_(e+l), 0≤l≤6, with coefficients binom(6,l)(−1)^l[M(N+1)]^(12−2l). In normalized m-coordinates, divide this step by h^12. Its homogeneous block is bounded and, by (1), its source block is O(k^−4). The source state itself is multiplied by a matrix of size O(h^12); its derivative off-diagonal is O(h^10), hence harmless after the same factor is removed.

For one J step, let a=M(J+1), b=M(N+1), so a/h→2, b/h→1, and D_2=2a(a−b)^6=Θ(h^7). The source first updates by

    v_new=v/(a²−r²),
    z_new=z/(a²−r²)+2rv/(a²−r²)².

Its matrix is O(h^−2). The numerator S_new(1) has coefficients O(h^7) in the new sources, hence O(h^5) in the old sources. Its contribution to u_2,new is O(h^−2), and to m_2,new is O(h^−6). After removing the raw J-step factor h^−2, that source block is O(h^−4). The formulas

    m_3,new=(a²/h²)m_2,new−h^−2 m_2,old,
    m_4,new=(a²/h²)m_3,new−h^−2 m_3,old

preserve the same bound. The homogeneous J block after removing h^−2 is bounded: Q_2=(B−D_2)/(a²−x²) has total degree at most five in (a,b,x), and x^4Q_2, divided by D_2 and the moment gauges, has exactly this raw scaling.

Compose J,J,N. The raw scalar factor is h^8. The normalization satisfies γ_(k+1)/γ_k=O(h^−8), and h^8γ_(k+1)/γ_k has a finite nonzero limit. Changing the moment gauge from Mk to M(k+1) is bounded with bounded inverse. Products of bounded blocks preserve the four-order source deficit. Therefore the exact normalized recurrence satisfies

    U_(k+1)=A(k)U_k+B(k)V_k,
    A(k)=O(1),     B(k)=O(k^−4).                            (3)

This is an entrywise rational-function estimate with M,d fixed. It keeps all source columns, including derivative channels.

## 3. Ordinary differential operators preserve a sharper valuation

Write C_ρ=t^ρ C{t}, with ρ a half-integer but not an integer; vector versions are componentwise. Powers are taken on a specified local branch. Differentiating j times sends C_ρ into C_(ρ−j). Analytic coefficient multiplication does not decrease this lower exponent.

**Ordinary-operator valuation lemma.** Let L=Σ_(j=0)^H L_j(t)D_t^j be a square matrix operator with analytic coefficients and L_H(0) invertible. Suppose a solution Y has analytic plus half-integer meromorphic form, and LY has its half-integer part in C_η. Then the half-integer part of Y belongs to C_(η+H).

Proof. The reviewed ordinary-forcing lemma already puts Y in the analytic-plus-half-integer Laurent class. If its nonzero half-integer part has least exponent ρ, then its H-th derivative has least exponent ρ−H and leading coefficient (ρ)(ρ−1)...(ρ−H+1)y_ρ. Every factor is nonzero because ρ is nonintegral. All lower derivatives have strictly larger least exponent; multiplication by the invertible L_H(0) cannot kill the displayed leading vector. Hence LY has least half-integer exponent exactly ρ−H. Thus ρ≥η+H. If the half-part is zero the conclusion is automatic. H=0 is included. ∎

Analytic homogeneous additions are allowed throughout. This lemma does not impose a vanishing initial condition on the actual moment solution.

## 4. Four-order smoothing at 1/16 on every branch

Choose any nonzero common polynomial denominator Q(k) of A(k),B(k), put H=deg Q, P=QA and R_s=QB. Because all three objects are exact rational functions, (3) gives

    deg P≤H,       deg R_s≤H−4,                             (4)

where R_s=0 if H<4. If desired, multiply Q,P,R_s by one common extra polynomial to ensure H≥4; the degree deficit remains four. The exact generating equation is

    [Q(θ−1)I−zP(θ)]U = zR_s(θ)V + Q(0)U_1z,
    θ=z D_z.                                                (5)

At z=1/16 its highest ordinary derivative matrix is invertible, by the reviewed exact determinant det(I−A_∞/16)≠0. In the t coordinate it is still an ordinary operator of order H.

For every reachable branch, each scalar value source and each parameter-derivative source is analytic plus C_β, β=2d−3/2. This is the all-solution-space source result, not just a Taylor-coefficient asymptotic. The RHS of (5) has half-part in C_(β−H+4), since R_s(θ) has order at most H−4. The boundary polynomial is analytic. The valuation lemma therefore gives

    U = U_an + U_half,           U_half ∈ C_(β+4)^3.         (6)

This statement includes arbitrary analytic homogeneous moment solutions. In particular it holds after any previous continuation, not only on the source Taylor approach. Differentiated source companions need not have exponent β individually, but equation (5) uses the scalar value/parameter-derivative source coordinates V, and their differentiations have just been charged explicitly in (4).

## 5. Every fixed-d restoration and every Euler denominator

Multiplying (2) by γ_k h^(2d) yields, exactly coefficientwise,

    γ_k u_d = h^(2d)R_d(k)U_k + h^(2d)S_d(k)V_k.            (7)

The first rational row grows O(k^(2d)); the second grows O(k^(2d−4)). For d=2,3,4 the second is zero, but the same bounds apply.

Here is the required rational-multiplier rule. If r(k) is rational and r(k)=O(k^a) for an integer a, clear a denominator q(k) of degree L. The numerator p=qr has degree at most L+a. For the generating functions f_k=r(k)g_k,

    q(θ)f=p(θ)g + a finite boundary polynomial.              (8)

At every finite nonzero z, q(θ) is ordinary of order L. If g has analytic part plus C_ρ half-part, first apply the reviewed ordinary-forcing lemma to (8): every local f lies in the analytic-plus-half-integer Laurent class, including all homogeneous Euler additions. The RHS half-part belongs to C_(ρ−L−a), and the sharpened valuation lemma now gives f_half∈C_(ρ−a). Any denominator zeros at omitted initial indices only change the finite boundary polynomial; on the legal actual ray the restoration divisions are already nonzero. This argument covers proper fractions, repeated denominator factors, arbitrary Euler kernels, and polynomial multipliers. Analytic homogeneous Euler kernels remain analytic near 1/16.

Apply (8) to the first row of (7) using (6) and a=2d, and to the second using the source exponent β and a=2d−4. Both yield the identical lower exponent

    β+4−2d = β−(2d−4) = 5/2.                              (9)

The sign a_d=−Σ_(k≥1)γ_ku_d|_(X=0)z^k is irrelevant to valuation. Thus every actual a_d branch is A+t^(5/2)B with A,B analytic. This is a lower bound on the half-part order; B may vanish to positive order or identically, and no claim B(0)≠0 is made. The X coefficient has no sources and is separately analytic on every branch, as in the accepted audit.

No condition Ξ_id(q)=0 was used. In particular this holds for every actual embedding without imposing Ξ_σ=0. Under t=u² the form is A(u²)+u^5B(u²), which is holomorphic. The conclusion includes the point over t=0; it is strictly stronger than being meromorphic on a punctured quadratic cover.

## 6. An explicit normalizing coefficient for the actual half-source

Define the source exactly as in the pinned ray:

    S_(ξ,d)(z)=Σ_(k≥0) s_k z^k,
    s_k=(4k+1)![(1−ξ)_k(1+ξ)_k]^6
         /[(k!)^12(k+1)^(2d)(1−ξ)_(2k)(1+ξ)_(2k)].

Gamma ratios, with fixed ξ∈(0,1), give

    s_k = C_ξ 16^k k^(−β−1)(1+O(k^−1)),
    C_ξ = 4/sqrt(2π) · [Γ(1−ξ)Γ(1+ξ)]^(−5)
        = 4/sqrt(2π) · [sin(πξ)/(πξ)]^5.                 (10)

For completeness, the elementary cancellation behind the constant is

    [(1−ξ)_k(1+ξ)_k]/(k!)² → [Γ(1−ξ)Γ(1+ξ)]^−1,
    [(1−ξ)_(2k)(1+ξ)_(2k)]/((2k)!)² → the same constant,
    (4k+1)!/((2k)!)² ∼ (4/sqrt(2π))16^k k^(1/2).

On the original source approach from 0, write S=A+t^βB and set κ=B(0). Let w=16z and m=2d−1, so m−β=1/2. Differentiating m times in w gives nonnegative Taylor coefficients asymptotic to C_ξ n^(−1/2). The elementary Abelian estimate Σ n^(−1/2)w^n∼sqrt(π)(1−w)^(−1/2), obtained by comparison with the rescaled gamma integral, shows

    D_w^m S ∼ C_ξ sqrt(π)t^(−1/2).

The analytic sector has bounded m-th derivative. Differentiating its known half-branch gives (−1)^mκ β(β−1)...(β−m+1)t^(−1/2). Comparing and using the gamma recurrence proves κ=C_ξΓ(−β), hence the formula at the start of this report. This argument does not infer a local expansion from coefficient asymptotics; the expansion was independently proved first.

Let φ_(ξ,d)(t)=t^β(1+Σ_(n≥1)b_n(ξ,d)t^n) be the uniquely normalized half-integer scalar Frobenius solution of the actual hypergeometric equation. Then

    E S_(ξ,d) = κ_(ξ,d) φ_(ξ,d),
    E ∂_ξS_(ξ,d) = κ'_(ξ,d) φ_(ξ,d)+κ_(ξ,d) ∂_ξφ_(ξ,d),
    κ' =5κ[π cot(πξ)−1/ξ].                               (11)

Thus at ξ=r/M the actual value and derivative components of V_half are respectively c(r)κφ and c(r)M^−1(κ′φ+κ∂_ξφ); the original fixed q remains in c(r), and c(r) is held constant during ∂_ξ.

The power-series coefficients b_n are rational functions of ξ with rational d-dependent coefficients, from the nonresonant scalar Frobenius recursion. At a fixed rational ξ, every coefficient of (11) is an algebraic linear combination of π^−5 and π^−4. This last statement concerns the local Puiseux coefficients, not values transported to another singularity.

For the canonical path to 16 avoiding the intervening saddles, source continuation is unchanged by those detours: each saddle is an ordinary point for the entire source module. For arbitrary paths that also wind 0 or 16, one must transport the source first; (11) as written normalizes the original source branch. The all-branches regularity theorem in Sections 1–5 does not depend on using this particular normalization.

## 7. What this actually fixes in the saddle connection problem

Near 16, equation (5) has exactly one pure-half-integer solution for each prescribed pure-half forcing: two such solutions differ by an ordinary homogeneous solution, which is analytic, and cannot be a nonzero pure-half function. Thus the source normalization (11), followed by exact power-series solution of (5) and exact Euler restoration (8), determines the full local vector E v_a without any free homogeneous integration constants. It also does not require the unknown real periods Ξ_σ: E v_b=0 and E v_(a,σ)=E v_(g,σ).

Fix a regular basepoint z_*, a path to a point z_16 in the local 16-disk, and a path to each saddle disk. Let F(z_2,z_1;γ) denote transport for the actual full first-order realization, including source jets, polynomial constants and Euler coordinates. Let e_16(z_16) be the pure-half local vector just constructed. With transport paths matched to the definition of T_16,

    E v_a = F(z_*,z_16;γ_16^−1)e_16(z_16).                (12)

If the inherited saddle input T_j=I+h_j⊗ℓ_j is valid, obtain local h_(j,loc),ℓ_(j,loc) with a fixed reciprocal normalization and transport them on the chosen paths. Then the unresolved numbers are exactly

    c_j = ℓ_j(E v_a),       A_ij = ℓ_i(h_j),

with the full paths in (12) retained. Equivalently a row propagated by the adjoint equation λ'=−λ A_full evaluates the same pairing at any common regular point. This is a concrete normalized boundary-value problem: local source coefficients are explicit; the remaining work is the actual cross-singularity transport or a geometric computation of its intersections.

The coefficient κ_(ξ,d) is not c_j. Substituting a source leading coefficient, a residue eigenvector, or an A_∞ eigenvector for c_j would omit this genuine connection problem. Neither the four-order smoothing theorem nor order-two monodromy supplies the missing transport.

For the established commutator family, the exact cancellation condition remains

    ℓ_i(v_a)−2εc_i = 2Σ_j n_j A_ij c_j,
    n_j∈Z, ε∈{0,1}, A_ii=0.                              (13)

For the sole B commutator, the physical original relation ℓ_B(v_a)=0 is preserved, while a second saddle i is cleared precisely if ℓ_i(v_a)=2n A_iB c_B. No membership or equality in (13) is certified here. In particular replacing the integer n by a complex coefficient would not construct an actual continuation word.

## 8. Common trace, arithmetic, and stopping boundary

Conditional on the inherited pairwise separation of the scaled nonzero registered values, a small based loop about r_j/(Q_Mα_σ) acts only on the σ component; every other component's system is ordinary there and its stem followed by its reverse gives identity. Thus nonzero-point commutator words for distinct embeddings can be executed independently, and their operators commute across components. The corresponding subgroup is a product of its component images. This does not decouple the shared zero generator, prove arbitrary global group factorization, or construct a common holomorphic pullback domain.

The original Taylor germ and its arithmetic certificates can stay fixed while paths within a proposed analytic pullback access other sheets. One must not instead re-expand a new branch at a new ordinary point and automatically inherit rational coefficients, the same prefix denominators, or the original determinant height bounds. The finite/infinite places and the map's derivative/energy budget are separate from all local regularity conclusions.

All original costs remain, including fixed-q-dependent d, D_n, Q_M, α_σ,

    B_*=max(2M,13+2d),  τ=(1−m^(−2))(2B_*+4d).

The existing two-saddle obstruction does not use the 16 value, so even genuine holomorphic quadratic lifting at 16 alone does not overcome it. Missing steps are: certify the inherited saddle hypotheses on the actual needed module, evaluate enough of (12) to settle an actual integer condition (13), realize the required sheets on a common admissible pullback, and pay all arithmetic and analytic costs. The original conjecture and the global good-sheet word remain open here.

## 9. Sources and verification scope

Pinned public inputs and hashes are recorded in PROVENANCE.json. The local source structure agrees with Beukers–Heckman, *Monodromy for the hypergeometric function nF(n−1)*, Invent. Math. 95 (1989), §2, (2.6)–(2.8) and Proposition 2.8: https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf . Only the local nonintegral-exponent statement is used; no irreducibility or global group classification is imported.

The leading constant in (10) uses the standard gamma-ratio asymptotic (https://dlmf.nist.gov/5.11.E13) and reflection identity (https://dlmf.nist.gov/5.5.E3); its algebra and the elementary Abelian step are displayed above. No external paper body is reproduced. The exact checker tests the free-state polynomial degree bounds, the source degrees and nonzero ray denominator, the source coefficient ratio, the gamma half-integer reduction, and the exponent accounting including d=2,3,4 and higher fixed d. Finite regression checks are not a substitute for the arbitrary-fixed-parameter proof in Sections 1–5. There is no numerical monodromy, lattice-relation guessing, or word scan.
