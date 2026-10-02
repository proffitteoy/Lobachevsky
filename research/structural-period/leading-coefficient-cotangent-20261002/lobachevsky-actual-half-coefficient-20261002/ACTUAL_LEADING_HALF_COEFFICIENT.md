# Actual restored coefficient at order 5/2

2026-10-02. Leading-coefficient theorem and exact cyclotomic criterion, with a separately written independent audit. This computes a local Puiseux coefficient of the full target; it does not compute a connection coefficient at a different singularity or finish the original conjecture.

## 1. Result

Use the original admissible parameters: fixed M≥3, fixed original rational/integer direction q on the upper-half primitive angles, and each fixed admitted integer d≥2. Let c(r)=Σ_a q_a sin(2πar/M)/sin(2π/M). For a reachable branch write the previously proved expansion

    a_d(z)=A(t)+t^(5/2) B_d(t),    t=1−16z,

with A and B_d analytic at zero.

**Full-restoration coefficient theorem.** For every reachable branch and every d≥3,

    B_d(0)=0.                                                    (1)

Consequently every such branch has a_d=A+t^(7/2)C with A,C analytic. No assertion that C(0) is nonzero is made.

For d=2 on the original source Taylor approach, including detours around the ordinary points of the source module,

    B_2(0) = (8 sqrt(2) M^4)/(3 π^4)
               · Σ_(r=1)^(M−1) c(r) sin^4(πr/M) cos(πr/M).       (2)

Formula (2) includes the target's original minus sign, its rational Pearson restoration, the ordinary-operator leading factors, all q weights, and the c(r)/M in the parameter-derivative sources. In particular the apparent π^−5 contribution cancels exactly. A half-source coefficient κ alone would not give this answer.

There is also a path-dependent version for d=2. If the actual scalar source coordinates have leading half-coefficients η_(v,r),η_(z,r) at exponent β=5/2 on any chosen reachable branch, then

    B_2(0)=−(1/2) Σ_r r^4[5η_(v,r)+rη_(z,r)].                   (3)

No physical vanishing relation is used in (1)–(3). None is transported to another embedding. The coefficients in the estimates below are allowed to depend on fixed M,d and each finite restoration index; this is not a uniform-in-d or uniform-in-q asymptotic result.

## 2. Accepted inputs and notation

The accepted regularity and source-normalization package proves the all-branch source form analytic+t^β analytic, β=2d−3/2; the exact high-three-moment ray; ordinariness of its homogeneous operator at 1/16; and the four-order source bounds. Its original Taylor source coefficient is

    κ_(ξ,d)=4 Γ(−β)/sqrt(2π) · [sin(πξ)/(πξ)]^5,
    κ′=5κ[π cot(πξ)−1/ξ].                                     (4)

The actual source coordinates at ξ=r/M have leading coefficients c(r)κ and c(r)κ′/M. The multiplier c(r) is held fixed during ∂_ξ.

Set ε=1/k, h=Mk and m_e=h^(−2e)u_e. The normalized sequences are

    U_k=γ_k(m_2,m_3,m_4)^T,
    V_k=γ_k(v_1,…,v_(M−1),z_1,…,z_(M−1))^T.

They satisfy U_(k+1)=A(k)U_k+B(k)V_k, with

    A(k)=A_∞+O(k^−1),  B(k)=k^−4 D_4+O(k^−5).

Define the scalar row and column-valued map

    H(v,z)=Σ_r (r/M)^4(5v_r+r z_r),
    W(v,z)=(H(v,z)/2,0,0)^T.                                  (5)

The crucial result proved next is the exact leading-symbol identity

    D_4=(16 I−A_∞)W.                                          (6)

## 3. The fourth-order source is a pure x⁴ moment

At any of the bounded intermediate ray shifts N=k+O(1), J=2k+O(1), the normalized Pearson polynomial has limit

    h^(−2n−11) L(x^(2n))|_(x=hy)
       → −4 y^(2n+4) f(y²),
    f(Z)=2Z³−5Z²−12Z−1.                                     (7)

For a fixed node r, the normalized source is O(ε^(2n+4)). Its coefficient at ε⁴ is zero for n≥1. For n=0 it is

    2 H(v,z).                                                 (8)

Indeed A_−(r)=2h^7 r^4+O(h^6), and A_−(r)+rA_−′(r)=10h^7 r^4+O(h^6). Dividing by h^11 gives ε⁴ times 2(r/M)^4(5v_r+r z_r). This also directly checks the derivative-channel factor r.

At the ε⁴ symbol level, set the moments

    m_2=H/2,    m_e=0 for every e≥3.                          (9)

For n=0 the left side of (7) is 4m_2=2H, exactly (8); for n≥1 both sides vanish. Thus (9) is a particular solution of *every* limiting Pearson reconstruction equation. The free high-three-moment quotient has f as its relation, so subtracting this particular moment sequence leaves the homogeneous quotient.

More explicitly, write the exact restoration for each fixed e≥2 as

    m_e=R_e(k)(m_2,m_3,m_4)^T+S_e(k)(v,z)^T,
    R_e=R_(e,0)+O(ε),    S_e=ε⁴S_(e,4)+O(ε⁵).

The finite triangular Pearson reconstruction and (9) prove, for all fixed e,

    R_(e,0)W+S_(e,4)=δ_(e,2) H/2.                            (10)

Here R_(2,0),R_(3,0),R_(4,0) are the coordinate rows and their S rows are zero. For e≥5, (10) follows by induction through the exact limiting equations; it is not extrapolated from finite tests.

## 4. Both transfers preserve the shifted source symbol

Extract the raw common factor h^−2 for a J step and h^12 for an N step, keeping the same h=Mk during the three intermediate transfers. Their homogeneous limits, called J_0,N_0, are the duals of multiplication by (4−Z)^−1 and (1−Z)^6 in Q[Z]/(f). The source diagonal limits are 1/4 and 1 respectively, for both value and derivative coordinates.

For the J step, direct substitution into the exact reduced Geronimus formula gives source column

    (H/8,H/2,2H)^T.

The homogeneous matrix is

    J_0 = [ 0, −3, −2;
           −1,−12, −8;
           −4,−49,−32 ],

since [(y−1)^6(y+2)−(y+1)^6(y−2)−4]/(4−y²)
      =8y^4+12y².

Therefore the fourth-order source symbol is exactly

    B_(J,4)=(I/4−J_0)W.                                     (11)

For the N step use (10) in the finite expansion of y^(2e)(1−y²)^6. The particular moment sequence (9) is multiplied by the value 1 at y=0. Hence

    B_(N,4)=(I−N_0)W.                                       (12)

This is a direct polynomial-functional identity. Lower powers of ε in the diagonal matrices do not affect the coefficient at ε⁴ of the source blocks, because those blocks vanish to order four.

Composition of J,J,N yields raw homogeneous limit N_0 J_0², source diagonal limit 1/16, and source symbol

    (I/16−N_0 J_0²)W.

The original factorial normalization contributes

    lim h^8 γ_(k+1)/γ_k=256,

and the final moment-gauge change has limit I. Thus A_∞=256N_0J_0² and (6) follows. In particular the complete fourth-order source column is H times

    (−1067544,−4294416,−17273992)^T.                         (13)

The accepted determinant det(I−A_∞/16)=−1556966864 is nonzero. There is therefore no unaccounted homogeneous 16-mode in this high-three-moment equation.

## 5. Ordinary-operator normalization at the first half exponent

Let the half-part of the source vector be

    V_−(t)=t^β(v_0+O(t)).

The accepted four-order theorem gives U_−=t^(β+4)(u_0+O(t)). Clear a common denominator Q(k), of degree L and leading coefficient Q_L. Increase its degree harmlessly if necessary so L≥4. The exact equation is

    [Q(θ−1)I−zP(θ)]U=zR_s(θ)V+analytic boundary terms,
    θ=−(1−t)D_t,
    P_L=Q_L A_∞,   (R_s)_(L−4)=Q_L D_4.

At the lowest half exponent the equality reads

    (I−A_∞/16) (β+4)_(fall L) u_0
       =(D_4/16) β_(fall L−4) v_0.

Signs agree because the differential orders differ by four. All falling factors are nonzero since β is a half-integer. The ratio, for every L≥4, is

    β_(fall L−4)/(β+4)_(fall L)
       =1/[(β+1)(β+2)(β+3)(β+4)].

Using (6),

    u_0=Wv_0/[(β+1)(β+2)(β+3)(β+4)].                      (14)

This computation includes the leading z=1/16 factor and the ordinary inverse. It is unchanged by a common-denominator inflation. Analytic homogeneous solutions and finite boundary corrections cannot affect u_0.

## 6. The actual restoration cancels for every d≥3

We need not merely a valuation estimate but its coefficient version. If r(k)=r_a k^a+O(k^(a−1)), with integer a, and g_−=t^ρ(g_0+O(t)), then the coefficient of t^(ρ−a) in the rationally multiplied generating function f_k=r(k)g_k is

    (−1)^a Γ(ρ+1)/Γ(ρ−a+1) · r_a g_0.                      (15)

Clear a polynomial denominator of r and compare the highest ordinary derivatives to prove (15). It is valid for negative a as well, since the half-integer gamma arguments never hit a pole. Finite index exceptions give analytic polynomials and ordinary Euler kernels are analytic here.

The full target is minus the generating function of

    γ_k u_d=(Mk)^(2d)R_d(k)U_k+(Mk)^(2d)S_d(k)V_k.

Apply (15) with the two even integer powers 2d and 2d−4. With (14), its coefficient at exponent β+4−2d=5/2 is

    B_d(0)=−M^(2d) β_(fall 2d−4)
                 · [R_(d,0)W+S_(d,4)]v_0.                 (16)

Equivalently the common scalar is Γ(β+1)/Γ(7/2). Equation (10) now proves (1) and (3). In particular restoration does not merely preserve the lower bound: its entire candidate leading term cancels for d≥3.

This argument works for an arbitrary branch's leading source vector v_0. It therefore gives the all-branch assertion in (1), without assuming the source normalization (4) remains fixed after arbitrary windings around zero or 16.

## 7. Original-approach evaluation for d=2

For β=5/2, equation (4) becomes

    κ_(ξ,2)=−16 sqrt(2)/15 · [sin(πξ)/(πξ)]^5.

Insert η_v=c(r)κ and η_z=c(r)κ′/M into (3). Because ξ=r/M,

    5κ+ξκ′=5πξ cot(πξ)κ.

Consequently

    B_2(0)=−(5/2)Σ_r r^4c(r)πξcot(πξ)κ_(ξ,2)
           =(8 sqrt(2)M^4)/(3π^4)
              Σ_r c(r)sin^4(πr/M)cos(πr/M),

as claimed. The formulas extend regularly through ξ=1/2; the product sin^4 cos is zero there. No division by cotangent is used.

## 8. Exact cyclotomic vanishing criterion, without a normal-basis assumption

Let ζ=exp(πi/M), a primitive 2M-th root. Define the Laurent polynomial over Q

    P_(M,q)(X)=Σ_(r=1)^(M−1) Σ_a q_a
       (X^(2ar)−X^(−2ar))(X^r−X^(−r))^4(X^r+X^(−r)).        (17)

Then

    B_2(0)=sqrt(2)M^4/(12π^4)
               · P_(M,q)(ζ)/(ζ²−ζ^(−2)).                   (18)

The denominator is nonzero for M≥3. Reduce exponents modulo 2M to obtain the polynomial Pbar of degree <2M. Since Φ_(2M) is the minimal polynomial of ζ,

    B_2(0)=0   iff   Pbar mod Φ_(2M)=0 in Q[X].              (19)

This is a complete finite exact test for every specified admissible M,q. For rational q one can first clear its common denominator. No primitive-root set is asserted to be a rational normal basis. Standard polynomial remainder and rational linear algebra suffice, including composite M.

For example M=3, q_1=1 gives Σ c sin^4 cos=9/16, so

    B_2(0)=243 sqrt(2)/(2π^4) ≠0.

The supplied checker also constructs the exact rational matrix of (19) on all admitted primitive directions for specified M. Full rank in finitely many tests is only a finite result. A theorem asserting nonzero B_2(0) for *every* nonzero rational q and every M would require a proof of this matrix's uniform injectivity; none is claimed here.

## 9. Scope and remaining work

These results compute the coefficient at order 5/2, not the first nonzero half coefficient when it cancels. For d≥3 only the improved lower bound 7/2 is proved here; no claim is made that it is optimal or that the full half-part is zero. For d=2, (19) settles any specified q exactly; uniform rational injectivity remains open in this package.

A local nonzero coefficient is not the cross-saddle number ℓ_j(E_-v_a). Path-dependent transport, saddle hypotheses, integer continuation-word conditions, common pullback geometry, and all original arithmetic costs remain separate. The original conjecture and a positive CDT margin remain unproved.

The derivation uses the accepted local regularity and normalization statements and the original sourced Pearson identities. It does not upgrade the inherited global arithmetic, saddle, trace, or connection claims. PROVENANCE.json pins the exact local files read. Finite exact tests accompany, rather than replace, the all-fixed-parameter identities and induction above.
