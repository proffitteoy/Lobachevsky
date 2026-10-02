# Independent audit of the leading target half-branch coefficient

2026-10-02. Independent mathematical audit. This report independently derives the leading source/target symbol from the original sourced Pearson formulas. The checker imports no author or earlier-auditor helpers. It is not a global connection computation or a proof of rational independence.

## Verdict

**Accept the proposed leading-coefficient theorem.** Write the already audited local form as

    a_d(z)=A(t)+t^(5/2)B(t),    t=1−16z.

For every fixed admitted integer d≥3,

    B(0)=0.

In fact, this cancellation is valid on **every reachable branch**, not just the original source approach: it is an identity on the entire leading source space. Consequently every such branch has

    a_d(z)=A(t)+t^(7/2)C(t),    d≥3,

with A,C holomorphic at zero. No nonvanishing assertion is made for C(0).

For d=2 and the original normalized source approach,

    B(0) = [8√2 M⁴/(3π⁴)] Σ_(r=1)^(M−1) c(r)sin⁴(πr/M)cos(πr/M).

All displayed factors and signs agree with the original target convention a_d=−Σγ_ku_d|_(X=0)z^k. The derivative sources contribute indispensably through 5κ+ξκ′; c(r) is held constant under the auxiliary ξ derivative. No relation Ξ_id(q)=0, and certainly no such relation at another embedding, is used.

## 1. Inputs and boundary

The accepted input consists of:

- The original sourced Pearson identity and transfers in `../../ray-sheet-research/ray-recovery/PEARSON_SOURCE_ORIGINAL.md`
- The exact high-three-moment quotient and ordinary homogeneous operator at 1/16 in `../../local-regularity-20261002/lobachevsky-global-monodromy-20261002/EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`
- The proved all-branch local source form, four-order source deficit and target restoration bounds in `../../local-regularity-20261002/lobachevsky-actual-connection-refinement-20261002/REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`, independently accepted in `../../local-regularity-20261002/lobachevsky-quadratic-regularity-audit-20261002/INDEPENDENT_QUADRATIC_COVER_REGULARITY_AUDIT.md`

The local source normalization from those reports is

    β=2d−3/2,
    κ_(ξ,d)=4Γ(−β)/√(2π) · [sin(πξ)/(πξ)]⁵,
    κ′=5κ[πcot(πξ)−1/ξ].

Only this already accepted scalar normalization is imported for the explicit d=2 trigonometric coefficient. The new leading transfer/restoration calculation below is independent. It requires no arithmetic, saddle rank-one, global trace, or cross-saddle transport claim.

## 2. Limiting Pearson identity and the unique endpoint particular jet

Put h=Mk, ε=1/k, ξ_r=r/M, and m_e=h^(−2e)u_e. At any of the finitely shifted ray states N=k+O(1), J=2k+O(1), the normalized Pearson polynomial tends to

    y^(2n+4) P(y),
    P(y)=(y−1)⁶(y+2)−(y+1)⁶(y−2)
        =4+48y²+20y⁴−8y⁶.

At a fixed node δ=r/h=ξ_rε, put

    F_n(y)=y^(2n+4)(y−1−ε)⁶(y+2+jε).

The exact normalized source coefficients are F_n(δ)+δF_n′(δ) for v_r, and rF_n(δ) for z_r. Therefore the coefficient of ε⁴ is zero for n≥1, whereas for n=0 it is

    2 H(v,z),    H(v,z)=Σ_r ξ_r⁴(5v_r+r z_r).

The shifts only affect higher ε orders. This is a polynomial identity for arbitrary free source coordinates, not an asymptotic statement about an actual chosen solution.

Seek a pure ε⁴ particular moment jet and write its scalar coefficients as w_e. The leading Pearson equations are

    4w_(n+2)+48w_(n+3)+20w_(n+4)−8w_(n+5)
       =2H δ_(n,0).

They admit the endpoint jet

    w_2=H/2,    w_e=0 for all e≥3.

Given its first three entries, all higher entries are uniquely reconstructed, since the highest coefficient is −8. Let

    W(v,z)=(H/2,0,0)^T.

For the exact fixed-d restoration

    m_d=R_d(k)(m_2,m_3,m_4)^T+S_d(k)(v,z)^T,

write R_d,∞=lim R_d(k) and S_d,4=lim k⁴S_d(k). The exact rational degree bounds ensure these limits exist. Applying the restoration to this particular jet gives the all-d row identity

    R_d,∞ W+S_d,4=δ_(d,2) H/2.                  (1)

This is proved for every fixed d by the Pearson recurrence above, not by testing a finite collection of d.

## 3. Direct verification of the J-step symbol

Remove the common raw h^(−2) factor from a J step. Its limiting source action is multiplication by 1/4 on both v and z; the v-to-z off-diagonal has two additional powers of ε.

The limiting high-three-moment homogeneous matrix is obtained from

    D=P(2)=4,
    Q(y)=[P(y)−D]/(4−y²)=8y⁴+12y².

The direct high-moment J formula therefore gives

    J∞ = [  0,  −3,  −2;
           −1, −12,  −8;
           −4, −49, −32 ].

For clarity, the derivative-source term can be retained throughout the direct calculation. Let α=2+(j+1)ε, b=1+ε, δ=ξε,

    F(y)=y⁴(y−b)⁶(y+α),
    D=2α(α−b)⁶,    Δ=α²−δ².

The exact scaled first-moment source coefficients for one node are

    v: { [F(δ)+δF′(δ)]/Δ + 2δ²F(δ)/Δ² }/D,
    z: rF(δ)/(ΔD).

The term 2δ²F/Δ² is precisely the v-to-z contribution. It starts at ε⁶ and hence cannot affect the ε⁴ symbol. The displayed leading source coefficients are respectively 5ξ⁴/8 and rξ⁴/8. The next two moment rows follow from m_3,new=4m_2,new−m_2,old and m_4,new=4m_3,new−m_3,old at leading order. Hence the full J source symbol is

    C_J(v,z)=H(1/8,1/2,2)^T
            =(I/4−J∞)W(v,z).                  (2)

There is no missing derivative source or sign in (2).

## 4. N step and complete ray symbol

After removal of h¹², the N source action tends to the identity. Its moment action is multiplication of the test polynomial by (1−y²)⁶. On the endpoint particular jet this leaves only w_2=H/2. Thus, if N∞ is the limiting homogeneous three-moment matrix and C_N is its ε⁴ source symbol,

    N∞W+C_N=W.                                 (3)

An independent exact expansion gives

    N∞ = [ −63/16,   −473/8,    993/16;
            993/32,  5895/16,  3073/32;
           3073/64, 19431/32, 38945/64 ],

    C_N/H=(79/32,−993/64,−3073/128)^T.

The ray is J,J,N. Its raw common factor is h⁸ and

    lim h⁸ γ_(k+1)/γ_k=256.

The gauge change from Mk to M(k+1) has identity limit. Let A∞ be the homogeneous ray limit and D_4=lim k⁴B(k) the source block symbol. Equations (2)–(3) give

    A∞=256N∞J∞²,
    D_4=256[N∞J∞C_J+(1/4)N∞C_J+(1/16)C_N]
       =(16I−A∞)W.                              (4)

This composition includes both source scalar factors 1/4. Explicitly,

    A∞ = [  2135104,  26151808,  17177664;
            8588832, 105201088,  69095968;
           34547984, 423164640, 277941008 ],

    D_4(v,z)=H(−1067544,−4294416,−17273992)^T,
    det(I−A∞/16)=−1556966864.

The invertibility needed in the next section is therefore exact.

## 5. Leading coefficient of the ordinary inverse

On any reachable branch, write

    V_half=t^β(v_0+O(t)),
    U_half=t^(β+4)(u_0+O(t)).

The second lower bound is the previously audited four-order smoothing theorem. Let Q be a common denominator of A(k),B(k), of degree L≥4 and leading coefficient q_L; enlarging the denominator does not change anything. Then P=QA and R_s=QB have leading coefficients q_LA∞ at degree L and q_LD_4 at degree L−4. The exact generating equation is

    [Q(θ−1)I−zP(θ)]U=zR_s(θ)V+analytic boundary term,
    θ=−(1−t)D_t.

At the lowest half-integer order, the left and right coefficients are respectively

    q_L(−1)^L(I−A∞/16)(β+4)_(fall L) u_0,
    (q_L/16)(−1)^(L−4)D_4 β_(fall L−4) v_0.

All falling factors are nonzero because β is a half-integer. Their ratio is exactly

    β_(fall L−4)/(β+4)_(fall L)
       =1/[(β+1)(β+2)(β+3)(β+4)].

The four derivative signs cancel, and the factor 1/16 combines with the inverse of I−A∞/16. Therefore, by (4),

    u_0 = (16I−A∞)^(-1)D_4v_0 / Π_(j=1)^4(β+j)
        = Wv_0 / Π_(j=1)^4(β+j).                 (5)

This proves that no extra factor of 16 or sign arises in the ordinary inverse. Lower-degree coefficients, gauge corrections, source next coefficients and analytic homogeneous additions cannot affect this lowest half-integer coefficient.

## 6. Restoration and cancellation

The exact target restoration is

    γ_ku_d=M^(2d)[k^(2d)R_d(k)U_k+k^(2d)S_d(k)V_k].

A rational coefficient multiplier with leading symbol r_a k^a acts on a leading half-germ t^ρg_0 by

    r_a(−1)^a Γ(ρ+1)/Γ(ρ−a+1) · g_0 t^(ρ−a),

at its lowest permitted half-integer order. This follows directly by clearing the rational denominator and comparing the highest ordinary derivatives. All homogeneous Euler additions are analytic near 1/16. Lower powers of k affect only later half-integer coefficients.

Here both relevant powers 2d and 2d−4 are even. Using (5), the coefficient of t^(5/2) in γ_ku_d's generating function is

    M^(2d) Γ(β+1)/Γ(7/2) · [R_d,∞W+S_d,4]v_0.  (6)

Indeed both terms have the same factor: the first has

    (β+4)_(fall 2d) / Π_(j=1)^4(β+j),

and the second has β_(fall 2d−4); each equals Γ(β+1)/Γ(7/2). For d=2,3,4 the direct restoration source row is zero, consistently with this formula.

Apply (1), then restore the original minus sign in a_d. The result is

    B_d(0)=−δ_(d,2) M⁴ H(v_0)/2.                (7)

For d=2 the gamma ratio in (6) is one. For d≥3 the endpoint row vanishes identically before any actual q or source normalization is inserted. Thus the cancellation holds for arbitrary local source amplitudes, including amplitudes reached after continuation. This proves the stated all-branch strengthening.

## 7. Original source branch and the explicit d=2 value

On the original source approach, the leading source coordinates at ξ_r=r/M are

    (v_0)_r=c(r)κ_(ξ_r,d),
    (z_0)_r=c(r)κ′_(ξ_r,d)/M.

The derivative of the normalized Frobenius series contributes no extra leading coefficient: its constant coefficient is one, independent of ξ, and β is also independent of ξ. In particular no logarithm is generated. The multiplier c(r) is held fixed under this auxiliary derivative.

Equation (7) becomes

    B_d(0)=−δ_(d,2)/2 · Σ_r r⁴c(r)[5κ_(ξ_r,2)+ξ_rκ′_(ξ_r,2)].

At d=2,

    κ_(ξ,2)=−(16√2/15)[sin(πξ)/(πξ)]⁵,
    5κ+ξκ′=5πξcot(πξ)κ.

The 5κ and the −5κ contribution in ξκ′ cancel exactly. Substitution, together with r⁴=M⁴ξ⁴, gives

    −r⁴[5κ+ξκ′]/2
      = [8√2 M⁴/(3π⁴)] sin⁴(πξ)cos(πξ),

which proves the accepted d=2 formula. This identity also covers ξ=1/2 directly; no division by cos(πξ) is used.

## 8. Verification and limits

`check_leading_half_independent.py` passes **1,032 exact checks**, with output in `independent-check-results.json`. It starts from the Pearson polynomials, directly retains the derivative-source term in J, constructs both limiting transfer matrices, checks the full ray source vector, verifies endpoint restoration through d=80, and tests the ordinary inverse and target gamma-factor accounting. These finite regressions verify implementation only. The polynomial source identity, uniqueness of recurrence reconstruction, transfer intertwining and ordinary leading-coefficient calculation above establish the arbitrary-fixed-d claims.

No nonvanishing claim for the d=2 trigonometric sum, no nonvanishing claim for the next coefficient when d≥3, and no global good-sheet or saddle-connection claim is certified here. The original fixed-q-dependent d and all arithmetic costs remain. The only stronger local conclusion is that the t^(5/2) term cancels identically for every fixed admitted d≥3 on every reachable branch.

## 9. Review of the completed author manuscript and its cyclotomic criterion

The completed author manuscript `ACTUAL_LEADING_HALF_COEFFICIENT.md` was subsequently reviewed at SHA256

    946d792a85548ac817e18cde9e0d241bd6bf33ce1dc0a10316a9f3e3b2e2203d.

Its Sections 1–7 and 9 agree with the proof and scope above, including the all-branch d≥3 cancellation and the path-dependent d=2 formula. **Accept Section 8's exact cyclotomic vanishing criterion separately.** This does not certify uniform rational injectivity.

Indeed, let ζ=exp(πi/M). For each summand of the author's Laurent polynomial,

    ζ^(2ar)−ζ^(−2ar)=2i sin(2πar/M),
    (ζ^r−ζ^(−r))⁴=16 sin⁴(πr/M),
    ζ^r+ζ^(−r)=2 cos(πr/M),
    ζ²−ζ^(−2)=2i sin(2π/M).

Consequently

    P_(M,q)(ζ)/(ζ²−ζ^(−2))
       =32 Σ_r c(r)sin⁴(πr/M)cos(πr/M).

The factor √2M⁴/(12π⁴) therefore equals the previously proved coefficient's factor 8√2M⁴/(3π⁴) after this substitution. The denominator is nonzero: ζ²=ζ^(−2) would imply ζ⁴=1, impossible for a primitive 2M-th root with M≥3.

For rational q, P is a rational Laurent polynomial. Reducing every exponent modulo 2M gives a rational polynomial Pbar of degree less than 2M with Pbar(ζ)=P(ζ). The minimal polynomial of ζ over Q is Φ_(2M), so

    P(ζ)=0  iff  Φ_(2M) divides Pbar  iff  rem(Pbar,Φ_(2M))=0.

All other prefactors in the displayed B_2(0) formula are nonzero. This proves the author's equivalence for each specified admissible M,q, including composite M. Clearing a common denominator of q multiplies Pbar by a nonzero rational number and leaves the test unchanged. No normal-basis property or independence of the individual summands is required.

The illustrative M=3,q_1=1 computation is also correct: the two terms in the trigonometric sum each equal 9/32, giving B_2(0)=243√2/(2π⁴). Exact cyclotomic reduction independently gives

    Pbar mod Φ_6 = 18(ζ²−ζ^(−2)) mod Φ_6

when interpreted as the corresponding reduced polynomial identity. This is one regression check, not evidence of uniform injectivity. The supplemental checker verifies this identity and the exact 32 factor; the general equivalence follows from the minimal-polynomial argument above.
