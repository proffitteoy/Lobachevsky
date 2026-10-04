# An explicit all-prime upper, and the unresolved quadratic-height step

2026-10-04. This note does **not** obtain the required O(k²) arithmetic budget. It records a genuine sufficient, fully explicit upper for the exact projection index, to distinguish a proved but too large bound from an unproved low-height assertion. It neither excludes reference numerator primes nor changes the stripe auxiliary number.

## 1. A fully explicit upper for the exact index

Use the notation of `STRIPE_REFERENCE_LATTICE_AND_ALL_PRIME_EDGE_ZH.md`. Put

- L=Mk, D=Mk²+2k+1;
- c=2L+A+2 and d=lcm(1,…,c)²;
- n_j=M(k−j)+1 for 0≤j≤k;
- for α>0, C_n(α)=det[1/(α+r+s)]_(0≤r,s<n).

The ordinary Cauchy determinant evaluates the last quantity exactly:

C_n(α)= [∏_(r=1)^(n−1)(r!)²] / [∏_(r,s=0)^(n−1)(α+r+s)].

For integer A≥1, let

B(M,k,A)=d^D (2/(e A))^(n_0) C_(n_0)(A/2)
         × ∏_(j=1)^k { (2Mj)^(−n_j) C_(n_j)(A) }².

Then the actual all-prime projection index satisfies

                         1 ≤ δ_A ≤ B(M,k,A).               (U)

The constant e in this display is Euler's number, unrelated to the external rank 4k+2. The bound can be made rational, slightly weaker, by replacing 2/(eA) by 2/A.

### Proof

From the exact determinantal-divisor formula δ_A=det(d H_A)/g_A with the positive integer g_A≥1,

δ_A ≤ d^D det H_A.

Partition the monomial basis into its t-chains with p−q=Mj. Fischer's determinant inequality for a positive definite block matrix gives

det H_A ≤ det H_(central chain) × ∏_(j=1)^k det H_(j-th chain)^2.

For the j-th chain, a monomial is x^(Mj)t^r (or y^(Mj)t^r). Pairing two monomials on that same chain doubles the offset: b=2Mj. Integrating first along xy=t identifies the diagonal chain block with the moment Gram matrix for

w_b(t)=t^(A−1)(1−t^b)/b,  0<t<1.

Indeed its (r,s) entry is

∫_0^1 t^(A+r+s−1)(1−t^b)/b dt
=1/[(A+r+s)(A+r+s+b)].

Since 0≤w_b(t)≤t^(A−1)/b, comparison in the positive-semidefinite order, followed by determinant monotonicity, yields

det H_(j-th chain) ≤ (2Mj)^(−n_j) C_(n_j)(A).

For the central chain the weight is t^(A−1)(−log t). The elementary maximum

max_(0<t≤1) t^(A/2)(−log t)=2/(eA)

implies

det H_(central chain) ≤ (2/(eA))^(n_0) C_(n_0)(A/2).

Combining these inequalities proves (U). Every prime in δ_A is retained because the only arithmetic relaxation was g_A≥1. No integrality of H_A^(-1), projected coefficients, or a nonsaturated kernel basis was used.

### Size and why this does not solve the problem

For fixed α>0,

log C_n(α)=−(log 4)n²+O_α(n log(n+1)).

The exact chain-square sum is

Σ_(j=−k)^k n_|j|² = (2/3)M²k³+2Mk²+(M²/3+2)k+1.

Consequently (U) gives the explicit non-asymptotic expression above, and, using ψ(c)∼c,

log δ_A ≤ M²[4−(4/3)log 2]k³+o_M(k³).

For M=12 the displayed cubic coefficient is about 442.916. This is a sufficient upper, but is far too large for the desired quadratic budget. It is **not** offered as progress toward the claimed 11.82836 k² threshold. Even a hypothetical quadratic bound on δ_A alone would still leave the already identified top-row cost.

## 2. Exact two-grid formulation and what it does not prove

Set B=L+2 and Q_A(X)=∏_(j=0)^B(X+j+A). For

f(x,y)=Σ_((p,q)∈W) c_pq x^p y^q,

write its double Cauchy transform as

Σ c_pq/[(X+p+A)(Y+q+A)] = N(X,Y)/[Q_A(X)Q_A(Y)].

Then deg_X N,deg_Y N≤B and

c_pq=(-1)^(p+q) N(−p−A,−q−A)/[p!(B−p)!q!(B−q)!].

Therefore the following statements are exact:

1. Support in W is equivalent to N vanishing on the complementary points of the negative (B+1)×(B+1) grid.
2. Orthogonality to V is equivalent to N vanishing at all positive-grid points (r,s)∈V.
3. Integer coefficients c_pq require the displayed factorial divisibilities at the negative-grid points. Mere integer coefficients of N, or mere integer values there, do not supply these divisibilities.
4. A rational basis of this interpolation space is not yet an integer kernel basis, much less a saturated one.

A useful sufficient construction would consist of 4k+2 integer kernel vectors with nonzero external-coordinate determinant D_ext and a proved upper for log|D_ext|. Saturation then implies δ_A divides |D_ext|, giving δ_A≤|D_ext|. The interpolation description alone does not construct such vectors at controlled height.

## 3. Routes examined without a sufficient quadratic bound

- Clearing rational nullspace columns, Cramer determinants, and generic integer-kernel estimates give bounds of cubic or worse logarithmic size, not exp(O(k)) basis entries.
- Rodrigues integration by parts with simultaneous derivatives preserves stripe support, but the boundary factors needed at x=1 and y=1 exceed the permitted W degree when one asks them to kill every stripe test monomial. No legal full-rank W-kernel construction results from this argument.
- Splitting V into residue-square blocks makes each diagonal block a tensor of univariate Cauchy matrices. After eliminating one such block, the remaining blocks become sums of differently diagonally weighted tensor-Cauchy matrices; they are not a single Cauchy matrix to which the product determinant formula can be applied.
- The central single chain has a squared-Cauchy moment matrix. Its special determinant identities do not turn the complete stripe matrix into an ordinary Hilbert tensor and do not remove its new numerator primes.

No assertion here bounds the terminal-visible joint Fitting ideal by the required quadratic constant. The requested finite-arithmetic step remains unresolved.
