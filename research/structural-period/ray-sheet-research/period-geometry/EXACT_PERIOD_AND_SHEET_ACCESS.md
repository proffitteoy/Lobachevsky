# Exact period geometry for the actual ray coefficient b

2026-10-02. Independent derivation from the displayed definition of `B_k` in the frozen ray manuscript. No frozen inputs were modified. The algebraic identities below do not depend on the manuscript's unreviewed transfer-system assertions. Conclusions invoking its four-point continuation set or simple-saddle local rank are explicitly conditional. This report does **not** establish that no accessible sheet is meromorphic at a saddle.

## Results

1. For every fixed integer `d≥1`, the actual `b` has an exact representation by one fixed rational constant-term kernel, parameter derivatives, and explicitly specified integrations. The number of kernel variables is twelve and does not grow with k or d.
2. For `d=2` and `d=3`, only derivatives of that rational period are needed. In particular these two b-functions are rational diagonals by the binomial-sum theorem. This does not let one replace a q-dependent required d by 2 or 3.
3. All nonzero interior critical values of the kernel are exactly the three algebraic rates `Λ_B,Λ_1,Λ_2`. Each value comes from a pair of nondegenerate Morse points. An explicit involution exchanges the pair and preserves the actual integration form and the initial contour.
4. `16` is not a nonzero interior critical value. Any genuine b-singularity there must be due to boundary degeneration of the period representation or an integration extension. Absence of an interior critical point does not prove trivial monodromy at `1/16`.
5. The local contribution from a given saddle changes with d by the nonzero leading factor `M^(2d−4)u^(d−2)` relative to d=2. Consequently choosing the normalization exponent d cannot, by itself, eliminate a nonzero saddle contribution. This statement is about matched Morse-cycle contributions, not an unproved identification of all global solution spaces.
6. Global access to a log-free sheet remains a homological orbit/intersection problem. The kernel and its symmetry do not compute the required intersection matrix.

## 1. Exact residue formula

Put `t=−M²j²`. At the remaining simple poles `k+1≤j≤2k`,

    D_k(−M²j²) = (−1)^k M^(2k) (j+k)!/[j(j−k−1)!],

    D'_{2k}(−M²j²)
       = (−1)^(j−1) M^(4k−2) (2k−j)!(2k+j)!/(2j²).

The coefficient of `t^−1` at infinity is the sum of the finite residues (the polynomial quotient contributes nothing). Therefore

    b_{k,d}/M^(2d+2)
      = 2(4k+1)!/[(k!)^12(k+1)^(2d)]
        · Σ_{j=k+1}^{2k} (−1)^j j^(2d−4)
              (j+k)!^6/[(j−k−1)!^6(2k−j)!(2k+j)!].       (1)

This formula includes d=1: its apparent `j^−2` is harmless since all summed j are positive. It is the signed residue sum itself, not a total-variation estimate.

A terminating hypergeometric form follows by setting `j=k+1+ℓ`. Let `D_a=a∂_a`, and define

    H_k(a)=a^(k+1) · _7F_6(
       1−k, 2k+2,2k+2,2k+2,2k+2,2k+2,2k+2;
       3k+2, 1,1,1,1,1; a).

The hypergeometric series terminates at `ℓ=k−1`. Equation (1) is equivalently

    b_{k,d}/M^(2d+2)
      = 2(−1)^(k+1)(4k+1)!(2k+1)!^6
        /[(k!)^12(k+1)^(2d)(k−1)!(3k+1)!]
        · [D_a^(2d−4)H_k(a)]_{a=1}.                   (2)

For d=1, `D_a^−2(a^j)=j^−2a^j`. No exponent j=0 occurs here.

## 2. Symmetrization and the fixed rational kernel

Write `binom(n,m)` in the polynomial/generalized sense when the upper index is negative. Define

    Q_k(a) = Σ_{j=−2k}^{2k} (−1)^j binom(4k,2k−j)
                         binom(j+k,2k+1)^6 a^j.

For `|j|≤k`, the binomial term vanishes. For negative j, the identity

    binom(k−j,2k+1) = −binom(k+j,2k+1)

in the relevant ranges shows that the coefficient at `a^j` equals that at `a^−j`. Hence `Q_k(a)=Q_k(a^−1)` and `Q_k` has no constant a-term for k≥1. For k=0 the whole polynomial is zero.

Using `(j+k)!/(j−k−1)!=(2k+1)!binom(j+k,2k+1)` and pairing ±j in (1),

    b_{k,d}/M^(2d+2)
      = (4k+1)(k+1)^(6−2d) binom(2k+1,k)^6
                           ·[D_a^(2d−4)Q_k(a)]_{a=1}. (3)

Now introduce six x-variables and six y-variables, and put

    X = ∏_{i=1}^6(1+x_i),      P = ∏_{i=1}^6x_i,

    R_a(x,y) = (aX−1)^4/(a² X P²)
                        · ∏_{i=1}^6 (1+y_i)²/y_i,

    W(x,y) = ∏_{i=1}^6(1+y_i)/P,

    C(z,a) = CT_{x,y} W(x,y)/(1−zR_a(x,y)).            (4)

The expansion convention is first as a formal z-series, then `X^−k` as a Taylor series at x=0. Each constant term is a finite coefficient extraction. Equivalently, for sufficiently small z and a near 1, choose fixed small nonzero contour radii; the rational integrand is analytic in z on a neighborhood of that contour, and integrate with measure `∏dx_i/x_i∏dy_i/y_i`.

To verify (4), the finite binomial theorem gives

    Σ_j (−1)^j binom(4k,2k−j)(aX)^j
        = (aX)^−2k(aX−1)^(4k).

Multiplying by `X^k` and extracting `[x_1^(2k+1)⋯x_6^(2k+1)]` gives exactly `Q_k(a)`. Independently,

    CT_y (1+y)·[(1+y)²/y]^k = binom(2k+1,k).

Consequently

    [z^k]C(z,a)=binom(2k+1,k)^6 Q_k(a).               (5)

With `θ=z∂_z`, the promised identity is

    b_d(z) = M^(2d+2)(4θ+1)(θ+1)^(6−2d)
                          [D_a^(2d−4)C(z,a)]_{a=1}.  (6)

For negative integer powers of `θ+1`, use the uniquely specified Taylor operator

    (θ+1)^−1 F(z)=z^−1∫_0^z F(t)dt.

For d=1, use coefficientwise `D_a^−2` on the zero-constant Laurent polynomials in (5). Formula (6) is exact for every d≥1. It is not an asymptotic manipulation.

For d=2,

    b_2=M^6(4θ+1)(θ+1)² C(z,1),                     (7)

and for d=3,

    b_3=M^8(4θ+1)[D_a² C(z,a)]_{a=1}.               (8)

Their coefficients are finite binomial sums, including polynomial factors. Thus the binomial-sum/diagonal theorem applies directly. For general d this report claims a rational period plus specified integrations, **not** automatically a rational diagonal. Arbitrary division by `(k+1)^m` is not a general rational-diagonal closure property.

Reference: Bostan–Lairez–Salvy, *Multiple binomial sums*, Theorem 3.5 and integral representations: https://arxiv.org/abs/1510.07487 . The identities (1)–(8) above are proved directly and do not rely on that theorem.

## 3. All interior nonzero critical points

Set a=1. Work on the open torus chart where every x_i, y_i, 1+x_i, 1+y_i and X−1 is nonzero. A nonzero critical point of R satisfies

    2y_i/(1+y_i)−1=0,

hence `y_i=1` for every i. The x-equations are

    [(3X+1)/(X−1)]·x_i/(1+x_i)=2.

They force all `x_i=x`. Write

    x=2/(v−1),    X=((v+1)/(v−1))^6.

The remaining equation becomes

    X=(v+2)/(v−2),

or equivalently

    (v−1)^6(v+2)−(v+1)^6(v−2)
       = −4[2v^6−5v^4−12v²−1]=0.                   (9)

Thus `u=v²` runs over the three roots of

    f(u)=2u³−5u²−12u−1.

There are exactly six such interior points, two for each u. At them,

    R = 256(v−1)^12/[(v−2)^3(v+2)]
      = 256(u−1)^6/(u−4)² = Λ(u).                  (10)

The second equality uses the critical equation. These are exactly the three saddle rates of the frozen manuscript. No approximation or guessed differential equation is used here.

### Hessian

Use coordinates `s_i=log(1+x_i)` and `t_i=log y_i`. The s-block of `Hess(log R)` is

    A I_6 + B J_6,
    A=(u−1)/2,    B=−(u−4)/4.

Its eigenvalues are `(u−1)/2` with multiplicity five and `(11−2u)/2` with multiplicity one. The t-block is `(1/2)I_6`, and mixed blocks vanish. Therefore

    det Hess(log R)=(u−1)^5(11−2u)/2^12 ≠0.          (11)

Indeed f has no root at 1 or 11/2. The density of the integration form is also nonzero at all these points. Thus each is an ordinary Morse critical point, with nonzero elementary vanishing-period amplitude.

Since none of the three Λ(u) equals 16, the possible singularity `1/16` is not explained by an interior critical point of this chart. This is a genuine geometric localization of the unresolved work, not a proof of its absence: rational periods on nonproper varieties can acquire singularities from the boundary.

## 4. Exact pair symmetry

The simultaneous involution

    ι: x_i ↦ −x_i/(1+x_i),    y_i ↦ y_i

sends `X↦X^−1` and `P↦P/X` (there are six x-variables). Direct substitution gives

    R_a∘ι=R_{a^−1},     hence R_1∘ι=R_1.

The actual measure in (4) is

    Ω = ∏_{i=1}^6 dx_i/x_i² · ∏_{i=1}^6 (1+y_i)dy_i/y_i.

Each x-factor changes by a minus sign, so six factors give `ι*Ω=Ω`. The small origin contour is carried to a homologous contour when z is sufficiently small. Thus the initial period lies in the invariant sector; continuation in z commutes with ι and remains in that sector.

At a critical point, ι sends v to −v. Accordingly the two nodes with the same critical value contribute to one invariant combination of their two local vanishing cycles. They do not give two independent arbitrary scalar log coefficients on the invariant actual period.

This symmetry alone supplies **no** parity obstruction or lower bound on that coefficient after arbitrary monodromy. The intersection pairing between invariant sums attached to different critical values remains uncomputed. In particular, an assertion that a pair of nodes forces all later log coefficients to stay nonzero would not follow from (9)–(11).

## 5. Dependence on d at a matched Morse contribution

At a critical point of R_1,

    [D_a log R_a]_{a=1}
       =4X/(X−1)−2
       =2(X+1)/(X−1)=v.                            (12)

The critical point continues analytically in a by Morse nondegeneracy. For one fixed transported Morse contribution to C, write its singular part at a=1 as

    h w^5 log w + higher vanishing order,
    w=1−z/r,    h≠0,

up to the corresponding homological multiplier. The exponent 5 is that of a twelve-variable rational resolvent at an ordinary Morse point. It can also be read off from the local model `∫ du_1⋯du_12/(w+Σu_i²)`: the first logarithmic term has order `12/2−1=5`.

At the leading singular level, `D_a` acts as `vθ`, because both differentiate the moving divisor and (12) gives its velocity. In (6), the net local derivative order is

    1+(6−2d)+(2d−4)=3.

Thus the matched contribution to b_d begins

    −240 M^(2d+2) v^(2d−4) h w² log w.              (13)

For d≥2 this follows by differentiation and, when needed, repeated Taylor integration. Relative to d=2 the leading multiplier is

    M^(2d−4)u^(d−2),                               (14)

which is nonzero at all three saddles. For d=1 the same *local matched-contribution* calculation uses the inverse transport operator of nonzero velocity v; the coefficientwise inverse in (6) fixes its initial germ. The safest global statement remains the exact identity (6), because inverse parameter integration can carry additional integration data.

Equations (13)–(14) do not prove that a nonzero initial saddle coefficient stays nonzero after arbitrary loops. They say that if the corresponding transported vanishing-cycle multiplier is nonzero, the chosen fixed d does not make its leading log disappear. Conditional on the frozen manuscript's assertion that the relevant local nonmeromorphic space is one-dimensional at each simple saddle, this identifies precisely the sole coefficient which a putative good-sheet path would need to kill.

## 6. What must still be computed for sheet access

Let γ be the transported actual period cycle and δ_{j,+},δ_{j,−} the two elementary vanishing cycles at the j-th saddle. Their symmetric combination is denoted Δ_j. Locally, Picard–Lefschetz gives a unipotent variation along Δ_j, with coefficient determined by intersection with γ; orientation conventions change an overall sign only. Since the relevant hypersurface fiber has odd complex dimension 11, local self-intersection is zero and the local variation squares to zero. The elementary Morse model justifies this locally; a global compactification is still needed to organize all boundary cycles and their relations.

A reference for the classical local theorem is SGA 7, Exposé XIV, §3.2 (transcendental Picard–Lefschetz formula). The searchable primary text is available at https://grothendiecksga.com/read/sga7/en/14-3-2.html ; no unverified global application of that theorem is made here.

The exact global question is whether the actual monodromy orbit of γ meets the kernel of the relevant functional

    γ' ↦ ⟨γ',δ_{j,+}⟩

in the invariant sector, after accounting for boundary cycles and integrations. Data still needed are:

- a compactification or a proved scalar differential system with the actual solution module identified
- a distinguished cycle basis and intersection/connection data between the three saddle pairs
- the action at `1/16`, if this is a genuine singularity of the b-module, including extensions from the prescribed integrations
- the actual initial cycle coordinates and monodromy around z=0 (and the infinity relation)

Powers of one fixed local saddle winding change γ by multiples of Δ_j and cannot themselves change that same local log coefficient. A different winding can change the relevant intersection functional. In particular z=0 must not be silently filled in for all branches: although the initial branch is Taylor there, a branch returned after a saddle loop may have nontrivial monodromy around 0. Thus even a geometric region containing no other nonzero saddle is not automatically generated by the one saddle loop. Positivity and the principal-sheet `k^−3 Λ_B^k` asymptotic do not compute these connection changes.

No recurrence guessing, numerical monodromy, or principal-sheet asymptotic has been promoted to a global sheet-invariance theorem in this report. In particular, it remains open here whether b has an accessible log-free sheet at any of the three saddle points, and whether `1/16` is an actual singularity of its minimal module.

## 7. Verification and provenance

`check_period.py` verifies the exact residue sum, polynomial-remainder definition, and constant-term/binomial formula for `1≤k≤10`, `1≤d≤6`, totaling 120 coefficient identity assertions. It also verifies (9) and the exact nondegeneracy polynomial gcd. These finite checks test the implementation; the identities were proved above for all indices.

The input definition was read from:

`/workspace/shared/lobachevsky-ray-connection-germ/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md`

The source remains under independent audit. Claims (1)–(12) here are independently algebraic or local-geometric deductions. Any statement importing the full four-point continuation set or the rank-one active local solution space is conditional on that audit. No remote writes were performed.
