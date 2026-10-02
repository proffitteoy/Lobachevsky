# Finite Fourier support of the actual universal saddle pairing

2026-10-02. Independently audited structural proof with the stated full-core dependencies. This builds on the exact universal Cauchy kernel in `UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md`. It does not assume that local exponential type 5π survives transport, and it does not compute the Fourier cutoff or any Fourier coefficient.

## Statement

Fix d≥2, one common path defining T_16, and one common path to each chosen saddle. Normalize each source-free scalar saddle image independently of the source parameter ξ. Let C_i,d(ξ) be the saddle logarithmic coefficient of E G_d(ξ,z), E=(I−T_16)/2. Use the inherited rank-one saddle theorem at its actual established scope.

Then there are a finite integer N=N(d,paths) and complex constants γ_i,n such that

    C_i,d(ξ) = Σ_{n=1}^N γ_i,n sin(2πnξ).                (1)

The finite N and coefficients are independent of M and q. They are not asserted to be rational, algebraic, nonzero, or computable by local source coefficients alone. In particular N≤2 is not claimed.

The proof has three ingredients: the already established entire 1-periodic odd dependence; an actual finite-dimensional realization with at most linear parameter growth after diagonal gauges; and a small-disk exponential bound directly from the actual Cauchy kernel.

## 1. Exactly which parameter denominators occur

Work in dimensionless x and follow the original ray k→k+1 by J,J,N. Treat the two source locations ξ and 1−ξ separately, together with their parameter derivatives.

The original J update at a=J+1 is

    v_new=v/(a²−ξ²),
    z_new=z/(a²−ξ²)+2ξ v/(a²−ξ²)².

On the ray the two a values are 2k+1 and 2k+2. Thus the only ξ-dependent denominators introduced by the ray source-to-moment block are products of powers of

    2k+1−ξ, 2k+1+ξ, 2k+2−ξ, 2k+2+ξ,                  (2)

and the same factors with ξ replaced by 1−ξ. N updates multiply the source by ((k+1)²−ξ²)^6 and its derivative. High-moment Pearson recovery divides only by a polynomial in k and has polynomial ξ coefficients. The homogeneous three-moment block itself does not depend on ξ.

It is important not to multiply all factors (2) into the moment homogeneous differential operator. Instead, for each rational multiplier r(k,ξ)=p(k,ξ)/q(k,ξ) required in the forcing, introduce an Euler auxiliary f with

    q(θ,ξ)f = p(θ,ξ)V + a finite boundary polynomial.

Its q factors are (2) and k-only factors. A sufficiently large single product q can be used for all forcing rows. The scalar restoration introduces only k-only Euler denominators and finite polynomial ξ factors. Source parameter-derivative equations are triangular extensions of the original source equations.

This gives a finite block-triangular first-order realization in the following order:

    source hypergeometric blocks and their parameter derivatives;
    Euler auxiliaries for the rational forcing multipliers;
    the ξ-independent homogeneous moment companion;
    scalar-restoration Euler auxiliaries and constants.

There is no feedback from moment/restoration blocks to the source blocks. Higher derivatives in a right-hand side are eliminated by the preceding blocks' equations, so this is a genuine finite first-order system. The leading coefficients used in that reduction are independent of ξ. All remaining off-diagonal coefficients have at most polynomial growth in ξ, uniformly on a fixed compact z-path avoiding the registered singularities.

## 2. At most linear growth after parameter-dependent gauges

Consider a scalar Euler operator of order p,

    L=Σ_{j=0}^p a_j(z,ξ)θ^j,

whose leading coefficient is independent of ξ and nonzero along the path, and whose coefficients satisfy

    deg_ξ a_j ≤ p−j.                                  (3)

Put λ=1+|ξ| and gauge its jet vector by

    (f, λ^−1 θf, ..., λ^(1−p)θ^(p−1)f).

The upper-shift companion entries are O(λ), and every bottom-row entry is also O(λ), because

    λ^(1−p) a_j λ^j = O(λ).

Changing θ to d/dz is harmless on the fixed path away from z=0.

The actual source hypergeometric operator satisfies (3): every parameter is affine in ξ, and a coefficient of θ^j in the product of p affine factors uses at most p−j parameter factors. Its leading coefficient is proportional to 1−16z, independent of ξ. The source parameter-derivative extension has an off-diagonal block of at most polynomial parameter growth. Every Euler denominator built from (2) satisfies (3) for the same reason. The homogeneous moment block is independent of ξ and may be left ungauged.

After the individual jet gauges, the off-diagonal blocks of the complete system can have larger but finite powers λ^m. Because the block graph is acyclic, choose one additional scalar polynomial gauge λ^(−b_j) for each successive block, with b_j large enough relative to its predecessors. Each off-diagonal block is then O(λ). Diagonal blocks are unchanged by these constant-in-z block gauges.

Thus the complete actual system admits a gauge, polynomially bounded with polynomially bounded inverse in λ, in which

    ||A_full(z,ξ)|| ≤ K_path (1+|ξ|)                    (4)

on the chosen compact path, for |Im ξ|≥1. No resonance denominators in ξ are inverted in this construction. Its only ξ-dependent denominators are the original rational-multiplier factors, whose leading θ coefficients are constants.

## 3. A direct exponential bound for the initial germs

It suffices to bound ξ in one vertical strip. Here is an explicit small-disk majorant, including the slightly shifted x-contours used below. Put x=δ+iη with |δ|≤δ₀<1. The actual source coefficient at x=0 is

    s_k(0)=(4k+1)!/[((2k)!)²(k+1)^(2d)] ≤ 4·16^k.

The ratio of the dimensionless rational factors satisfies

    |r_k(x)/r_k(0)|
      ≤ C_(δ₀) [ (1+δ₀+|η|)_k/k! ]^12,                 (5)
    C_(δ₀)=∏_{j≥1}(1−δ₀²/j²)^−1 <∞.

Indeed, |1−x²/j²|≤(1+|x|/j)² bounds every numerator factor. Also |1−x²/j²|≥1−δ₀²/j² bounds the reciprocal denominator product uniformly in k. Finally |x|≤δ₀+|η|. No asymptotic interchange is used.

For ρ=(16|z|)^(1/12)<1, the terms below are nonnegative, so

    |S_{x,d}(z)|
      ≤ 4 C_(δ₀) Σ_{k≥0}[ρ^k (1+δ₀+|η|)_k/k!]^12
      ≤ 4 C_(δ₀)[Σ_{k≥0}ρ^k(1+δ₀+|η|)_k/k!]^12
      = 4 C_(δ₀)(1−ρ)^−12(1+δ₀+|η|).

Thus the explicit exponential type

    τ=−12 log(1−ρ)                                      (6)

can be made arbitrarily small by shrinking the initial z-disk. Any fixed number of z derivatives is handled by a Cauchy estimate on a slightly larger small disk. Parameter derivatives are handled by a small parameter circle and the same estimate with a slightly larger δ₀<1. These operations introduce no loss beyond an arbitrarily small enlargement of τ. For the initial sources at ξ and 1−ξ throughout 0≤Re ξ≤1 and |Im ξ|≥1, the j=1 denominator is handled separately: |1−ξ²|≥|Im ξ|²≥1. For j≥2 the reciprocal product is bounded by ∏_{j≥2}(1−1/j²)^−1=2. Thus the same binomial majorant works with 1+δ₀+|η| replaced by 2+|Im ξ| and a fixed prefactor. A small enlargement of the real strip and a restriction |Im ξ|≥2 gives the derivative bounds; the remaining compact region is harmless.

For the actual G_d use its Cauchy integral. On a parameter strip a fixed distance from its vertical boundaries,

    |csc²π(iη−ξ)| ≤ C exp(−2π|η−Im ξ|).

Choose τ<2π. Inserting (6) gives

    |G_d(ξ,z)| ≤ C(1+|Im ξ|)^B exp(τ|Im ξ|).           (7)

The same estimate holds for the finitely many initial moment jets. Here is an explicit cover of the *whole* cell 0≤Re ξ≤1. Use two fixed x-contours L₀={Re x=0} and L_(1/2)={Re x=1/2}. If 1/4≤Re ξ≤3/4, L₀ stays at least 1/4 in real distance from every moving kernel pole ξ+n. If 0≤Re ξ≤1/4 or 3/4≤Re ξ≤1, L_(1/2) has that same separation. Hence its csc² kernel has the same uniform exp(−2π|η−Im ξ|) bound. The source estimate on L_(1/2) is (5) with δ₀=1/2.

Shifting L₀ to L_(1/2) crosses no fixed source pole, because S_x is analytic at x=0 and the first nonzero integer source poles are outside this strip. For 0<Re ξ<1/4 it crosses exactly the moving pole x=ξ; the difference is the explicit derivative ∂_ξ[ξ^(2d+1)(S_ξ−1)], with the sign fixed by (11) in the companion report. For 3/4<Re ξ<1 there is no moving pole between the two contours. These two representations continue to the cell edges without a contour pole. The residue term obeys the same exponential-type estimate. Thus (7) is uniform across the complete cell, not merely on an interior sub-strip. Bounded |Im ξ| is handled by holomorphy after taking E.

For any Euler auxiliary, its initial Taylor coefficient is a fixed rational-in-(k,ξ) multiplier of these source/moment coefficients. Along |Im ξ|≥1, the factors (2) are bounded away from zero by |Im ξ|. Such multipliers and a fixed number of derivatives add only polynomial factors in k and |ξ|. Shrinking the z-disk slightly absorbs the k-polynomials. Therefore every initial coordinate of the finite realization has a polynomial-times-exp(τ|Im ξ|) bound.

## 4. Fixed-path transport preserves finite exponential type

Apply Grönwall to (4) along the fixed finite paths defining E and the saddle monodromy. Undoing the polynomial gauges changes only polynomial factors. Thus all required continued scalar states satisfy

    |f(ξ,z_*)| ≤ C(1+|Im ξ|)^B exp(K|Im ξ|)            (8)

for some finite K, uniformly for 0≤Re ξ≤1. K is allowed to increase after continuation. This is exactly why the local value 5π cannot be reused without proof.

To extract C_i,d without assuming a parameter bound on an adjoint connection row, use the actual saddle variation. Its sources vanish, and the inherited rank-one theorem puts it in the fixed source-free image spanned by the chosen h_i,d. Select a regular point z_i where the scalar h_i,d(z_i) is nonzero. Then

    C_i,d(ξ) = [(T_i−I) E G_d(ξ,z_i)]/[2π i h_i,d(z_i)]

under the unit-log-mode convention. The denominator is a fixed nonzero number independent of ξ. Hence (8) gives the same finite exponential-type bound for C_i,d.

The entire extension proved in the companion report is essential here: no integer parameter poles remain after E. The estimate alone would not imply a trigonometric polynomial for a merely meromorphic periodic function.

## 5. Fourier conclusion and actual cyclotomic sampling

For an entire 1-periodic function with the bound (8), let a_n be its nth Fourier coefficient on a horizontal line. Cauchy's theorem makes a_n independent of that line. Moving the line to −i∞ for n>0 or +i∞ for n<0 gives a_n=0 whenever 2π|n|>K. Oddness removes the constant term and pairs the opposite coefficients into sine functions. This proves (1).

Use the original c(r)=s^−1Σ_a q_a sin(2πar/M). Exact finite Fourier orthogonality now gives

    c_i^scalar(q)
      = M^(2d+1)/(2s) Σ_{n=1}^N γ_i,n
            Σ_a q_a[1_{n≡a mod M}−1_{n≡−a mod M}].     (9)

All aliases are retained. If M>2N, this reduces to dependence on the original frequencies a≤N only. For a direction supported entirely above N, the displayed fixed-path forced pairings vanish and the associated 16-saddle commutator family makes no change in that direction. This is not a claim about every global word: changing the paths or inserting arbitrary additional words may change N and the coefficients.

Equation (9) does not evaluate γ_i,n, A_iB, or the original integer cancellation condition. An unspecified finite N can be larger than all relevant frequencies and so need not improve a particular conductor. The original q-dependent admitted d and every arithmetic/CDT cost remain in force.

## Review boundary

The denominator classification and the weighted parameter-degree arguments are derived directly from the original Pearson formulas and the supplied source hypergeometric equation. The proof uses their actual finite source closure and the inherited simple-saddle rank-one statement. It does not identify recurrence dimension with ODE rank. A reviewer should check the block-triangular Euler realization and uniform initial contour charts; no numerical connection value is asserted. The companion 826 exact checks verify the underlying universal-kernel normalization and source identities, but do not replace this analytic growth proof.
