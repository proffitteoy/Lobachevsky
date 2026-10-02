# Independent audit: original full-state half-vector injectivity

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

2026-10-02. Independent mathematical audit.

## Verdict

**Accept the mathematical claim for every M ≥ 3 and every fixed admitted integer d ≥ 2.** On the original normalized source approach, the map from q to the leading half-coefficients of the scalar value-source coordinates is injective. Hence the actual source-retaining full-state vector E v_a is nonzero whenever q is nonzero.

One notational qualification is important: the numerical vector (c(r)κ_(r/M,d)) is obtained by **source projection followed by coefficient extraction at t^β**, where β = 2d − 3/2. It is not literally the coordinate projection of a full-state vector evaluated at an arbitrary regular point, nor necessarily the leading coefficient of the entire first-order jet state. With this interpretation, the reviewed note has no mathematical gap.

This conclusion is fully compatible with the restored scalar coefficient at order 5/2 vanishing identically for d ≥ 3. It proves neither scalar coefficient injectivity, scalar half-germ injectivity, a nonzero saddle pairing, nor nonvanishing of the original periods.

## 1. Inputs actually used

The principal reviewed note is `../lobachevsky-exact-coupling-20261002/FULL_STATE_HALF_INJECTIVITY.md`, SHA256 `0a6cdbcbffd96582aadeb710303176a1ca4216f657841b64a648a0b908d994f1`.

The accepted source-normalization input is `../../local-regularity-20261002/lobachevsky-actual-connection-refinement-20261002/REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`, especially Sections 6–7. Its normalization was separately checked in Section 9 of `../../local-regularity-20261002/lobachevsky-quadratic-regularity-audit-20261002/INDEPENDENT_QUADRATIC_COVER_REGULARITY_AUDIT.md`.

For the exact link to the source-retaining realization, Section 5 of `../../local-regularity-20261002/lobachevsky-full-extension-audit-20261002/INDEPENDENT_FULL_EXTENSION_AUDIT.md` identifies the actual scalar value-source germ as c(r)(S_(ξ,d)−1), and the derivative-source germ as c(r)M^−1 ∂_ξS_(ξ,d), at ξ = r/M. Its Section 8 identifies E = (I−T_16)/2 on the full realization. Section 7 of the normalization report gives the matched-path transport formula for E v_a.

The restored scalar cancellation is imported from the separately accepted `../../leading-coefficient-cotangent-20261002/lobachevsky-actual-half-coefficient-20261002/ACTUAL_LEADING_HALF_COEFFICIENT.md`, Sections 5–6. It is not needed to prove source injectivity; it is needed only to check compatibility and scope.

This audit does not independently reprove every predecessor source/regularity theorem. It verifies the proposed consequence from those accepted inputs, including the exact source projection and the distinction between local source coefficients and the full state.

## 2. Which source projection is meant

Fix M and d. Put t = 1−16z and β = 2d−3/2. Let

    φ_(ξ,d)(t) = t^β(1 + O(t))

be the accepted normalized pure-half scalar source solution on the original source approach. In the full source-retaining realization, source evolution is a closed quotient: moments and restored target coordinates do not feed back into the source equations. Projection onto the source block therefore intertwines continuation and local monodromy. After choosing the same approach path on both sides,

    Π_src E_full = E_src Π_src.

Here E_full = (I−T_16,full)/2, and E_src is the corresponding source projector. This identity also follows directly by projecting the two terms of (I−T)/2. Taking the scalar value coordinate in each source companion block gives

    Π_value e_16(t) = (c(r)κ_(r/M,d) φ_(r/M,d)(t))_(1≤r<M),       (1)

where e_16 is the local pure-half full solution belonging to E v_a. Indeed the actual value source is c(r)(S_(r/M,d)−1), the constant −c(r) is analytic and killed by E, and the accepted normalization is E S_(ξ,d) = κ_(ξ,d)φ_(ξ,d). No reconstruction row, target minus sign, derivative-source factor, or homogeneous integration constant modifies the value-source quotient.

In particular the correct numerical coefficient map is

    L(e_16) := [t^β] Π_value e_16
             = (c(r)κ_(r/M,d))_(1≤r<M).                       (2)

The source derivative coordinate is c(r)κ′_(r/M,d)/M at the same order, but is not needed for this injectivity proof. The c(r) multiplier is held fixed under the auxiliary ξ derivative, exactly as in the accepted normalization.

If v_a is represented at a regular basepoint z_*, first transport to a regular point z_16 in the chosen local disk, use its unique local solution germ, and then apply L. In the accepted notation,

    E v_a = F(z_*,z_16;γ_16^−1) e_16(z_16).                  (3)

Transport is invertible. A zero full state at a regular point produces the zero solution germ by uniqueness of the first-order system. Thus a nonzero value of (2) forces e_16, e_16(z_16), and E v_a all to be nonzero. This argument does not assume that each individual scalar coordinate is nonzero at every regular point.

The statement concerns the specified full realization retaining all actual source channels. It must not be silently transferred to an arbitrary scalar minimal realization or a quotient that forgets the source coordinates.

## 3. Every diagonal normalization factor is nonzero

The accepted factor is

    κ_(ξ,d) = 4Γ(−β)/sqrt(2π) · [sin(πξ)/(πξ)]^5.

For 1 ≤ r < M, ξ = r/M lies strictly between zero and one, so sin(πξ)/(πξ) > 0. For integer d ≥ 2, −β = 3/2−2d is a nonintegral half-integer. Gamma has no pole or zero there. More explicitly,

    κ_(ξ,d) = −2^(4d−1)sqrt(2) (2d−1)!/(4d−2)!
                 · [sin(πξ)/(πξ)]^5,                         (4)

which is strictly negative. Thus diag(κ_(r/M,d)) is invertible. The midpoint r = M/2 for even M causes no exception: κ_(1/2,d) is nonzero, although c(M/2) is always zero for the admitted integer Fourier modes.

The normalizing denominator sin(2π/M) is nonzero for M ≥ 3. No arithmetic property of M beyond this bound is used.

## 4. Complete discrete sine orthogonality

Let A_M = {a ∈ Z : 1 ≤ a < M/2}. Extend q by zero from the upper-half primitive indices to A_M, if necessary, and define

    c(r) = [1/sin(2π/M)] Σ_(a∈A_M) q_a sin(2πar/M).

For a,b ∈ A_M, product-to-sum gives

    Σ_(r=1)^(M−1) sin(2πar/M)sin(2πbr/M) = (M/2)δ_ab.        (5)

For completeness, the full sum Σ_(r=0)^(M−1) cos(2πnr/M) is M when M divides n and zero otherwise. The r = 0 sine contribution vanishes. In the product-to-sum formula, a−b is divisible by M exactly when a=b; meanwhile 0 < a+b < M, so a+b is never divisible by M. These facts prove (5), without any primitivity condition on a or b.

Consequently there is an explicit left inverse:

    q_a = [2 sin(2π/M)/M]
              Σ_(r=1)^(M−1) c(r)sin(2πar/M)
        = [2 sin(2π/M)/M]
              Σ_(r=1)^(M−1) [η_(v,r)/κ_(r/M,d)]sin(2πar/M), (6)

where η_(v,r) = c(r)κ_(r/M,d). Hence q ↦ η_v is injective over C, and therefore over R and Q and on every primitive-support subspace. Together with Section 2, this proves q ↦ E v_a is injective in the specified fixed-(M,d) full realization.

The strict upper-half restriction matters: including both a and M−a introduces opposite sine columns, and including a=M/2 for even M introduces a zero column. The reviewed statement excludes both defects correctly.

Fixing d is also essential to the meaning of a single linear map. The original application may choose an admitted d after q; the pointwise nonvanishing conclusion remains valid at that chosen fixed d. No quantitative estimate uniform as d or M varies is asserted.

## 5. Source order is not the entire full-state or scalar order

Equation (2) extracts the coefficient at β in the undifferentiated value-source coordinates. For nonzero q, the value-source vector has exact half-order β because at least one coefficient in (2) is nonzero. This statement is coordinate-specific.

- First-order source companion states include derivatives. A j-th ordinary derivative of a nonzero t^β term has order β−j, with a nonzero falling-factor multiplier. Such a full jet state generally has a different earliest half-order
- The high-three-moment coordinates have the accepted lower half-order β+4
- Rational target restoration can lower these exponents. Its a priori scalar lower order is β+4−2d = 5/2, and the coefficient at 5/2 cancels identically for every d ≥ 3
- After that cancellation, the accepted scalar conclusion is only a_d = A+t^(7/2)C for d ≥ 3. C(0) need not be nonzero. The scalar's actual first nonzero half-exponent was not established by that theorem

For example β=9/2 at d=3 and β=13/2 at d=4, while the improved scalar lower bound is 7/2. Therefore β must not be called the leading exponent of the entire restored scalar, and a source coefficient cannot be identified with the scalar coefficient at 5/2 or 7/2. The accepted bounds allow a restored scalar half-term earlier than β, but do not by themselves establish that such a term actually occurs.

There is no contradiction between an injective vector of independent source coordinates and a scalar linear functional of those coordinates vanishing. The all-d source argument remains valid when the particular restored scalar coefficient is identically zero.

## 6. Path and global boundaries

The displayed κ formula is tied to the original source Taylor approach, including detours around saddles that are ordinary for the source module. It is not asserted unchanged after arbitrary windings about source-singular points 0 or 16. The proof here neither needs nor supplies a branch-independent leading normalization.

The nonzero full vector E v_a still has to be paired with transported saddle covectors. Nonzero E v_a does not imply

    ℓ_j(E v_a) ≠ 0.

It does not evaluate any such pairing or settle the integer continuation-word conditions. It also supplies no implication between a physical period relation Ξ_id(q)=0 and a kernel of the source coefficient map. No nonvanishing or independence of Ξ values, no global good-sheet construction, and no all-branch coefficient-injectivity theorem follows.

## 7. Reproducible exact checks

`check_full_half_vector_independent.py` is a new standalone checker that imports no author or earlier-auditor helpers. It verifies finite sine Gram identities by integer polynomial reduction modulo Φ_M, not floating-point trigonometry; checks the gamma half-integer factor by exact rational recurrence; and checks the exponent distinctions. Output is recorded in `independent-check-results.json`.

These finite checks are regression evidence only. Sections 2–4 give the complete arbitrary-M, arbitrary-fixed-d proof. `../SOURCE_PROVENANCE.json` records the exact reviewed file hashes and audit scope.
