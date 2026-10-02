# Rational independence for odd prime-power moduli

## Result

For every odd prime power M = p^k ≥ 3, the numbers

T_a = Σ_{r=1}^{M−1} sin(2πar/M) sin⁴(πr/M) cos(πr/M),

where 1 ≤ a < M/2 and gcd(a,M)=1, are linearly independent over Q.

This note proves that assertion uniformly. It makes no claim for any even modulus. Among odd moduli, it leaves open the moduli with at least two distinct prime factors. Exact counterexamples at the end show why invertibility of a band operator on the full additive space alone cannot bridge that gap.

## 1. Cotangent and additive-operator reduction

Put C_M(j)=cot(πj/(2M)) for odd j, and put D_M(j)=cot(πj/M) for j not divisible by M, with D_M(0)=0. Subscripts on D are taken modulo M.

The elementary identity

sin⁴x cos x = [2 cos x − 3 cos 3x + cos 5x]/16

and the finite sum Σ_{r=1}^{M−1}sin(πjr/M)=cot(πj/(2M)) for odd j give

32 T_a = 2[C_M(2a+1)+C_M(2a−1)] − 3[C_M(2a+3)+C_M(2a−3)] + C_M(2a+5)+C_M(2a−5).

For odd M let u be the inverse of 2 modulo M. For every odd j,

C_M(j)=2D_M(j)−D_M(uj).

This includes j≡M modulo 2M, when both sides are zero. To interpret this as an operator on a cyclotomic field, use iD_M(j) ∈ Q(ζ_M). The automorphism σ_u sends iD_M(j) to iD_M(uj). Thus the common operator 2−σ_u turns the D-stencil into the C-stencil. It is invertible: σ_u has finite order, so every eigenvalue of 2−σ_u is 2−ω for a root of unity ω and is nonzero.

On functions on Z/MZ define E f(j)=f(j+1), and define

B = 2(E+E⁻¹) − 3(E³+E⁻³) + (E⁵+E⁻⁵).

Its Laurent symbol is

w(z)=2(z+z⁻¹)−3(z³+z⁻³)+(z⁵+z⁻⁵)
    =(z−z⁻¹)⁴(z+z⁻¹)
    =z⁻⁵(z²−1)⁴(z²+1).

The desired independence is therefore equivalent to this statement:

If q:Z/MZ→Q is odd, supported on the units, and

ℒ_M(Bq):=Σ_{j mod M}(Bq)(j)D_M(j)=0,

then q=0.

Indeed assign q(2a) to be the proposed rational coefficient of T_a and q(−2a)=−q(2a), and set it to zero elsewhere. Symmetry of B gives ℒ_M(Bq)=2Σ_a q(2a)(BD_M)(2a). Multiplication by the invertible common field operator above preserves exactly these rational relations.

## 2. The one standard input: primitive cotangent independence

For every N>2 the numbers D_N(a), with a running through one representative of each pair ±a of units modulo N, are Q-linearly independent.

One standard proof uses Galois conjugates of iD_N(1). The multiplicative Fourier eigenvalues of the conjugate matrix on the odd-character part are

Σ_{a∈(Z/NZ)×} χ(a) iD_N(a) = (2Ni/π)L(1,χ)

for odd Dirichlet characters χ modulo N, up to replacement of χ by its inverse according to the Fourier convention. Each value is nonzero by Dirichlet's nonvanishing theorem. The imprimitive case causes no exception: its Euler factors at 1 have the form 1−χ*(ℓ)/ℓ and are nonzero. Hence the conjugate matrix is invertible on its odd part, proving the stated independence.

Original references:
- T. Okada, “On an extension of a theorem of S. Chowla,” Acta Arithmetica 38: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/38/44/103051/on-an-extension-of-a-theorem-of-s-chowla
- K. Wang, “On a theorem of S. Chowla,” Journal of Number Theory (1982): https://www.sciencedirect.com/science/article/pii/0022314X82900786

## 3. Cotangent relations at a prime power have fiber-constant primitive coefficients

Let M=p^k with p odd, k≥2, and L=M/p. Suppose h:Z/MZ→Q is odd and ℒ_M(h)=0.

For 1≤v≤k−1 and p∤u, the distribution identity is

D_M(p^v u) = p^(−v) Σ_{t=0}^{p^v−1} D_M(u+tM/p^v).

Every index on the right is a unit. Collecting primitive coefficients in ℒ_M(h) gives

ℒ_M(h) = Σ_{ℓ∈(Z/MZ)×} H(ℓ)D_M(ℓ),

H(ℓ)=Σ_{v=0}^{k−1}p^(−v)h(p^vℓ).

The function H is odd. Primitive cotangent independence therefore gives H(ℓ)=0 for every unit ℓ. Consequently

h(ℓ)=−Σ_{v=1}^{k−1}p^(−v)h(p^vℓ).

The right side depends only on ℓ modulo L. Therefore h is constant on each unit fiber modulo L:

h(ℓ+L)=h(ℓ) whenever p∤ℓ.

No normal-basis statement about primitive powers of roots of unity is used here.

## 4. Reciprocal-symbol trace identity

Let p be an odd positive integer, let ε_p=(−1)^((p−1)/2), and define

N_p(t)=ε_p p(1−t)² + ((7p²−p⁴)/6)t(1−t) + p⁴t.

For λ on the unit circle with w(λ)≠0,

Σ_{z^p=λ} 1/w(z) = N_p(((λ+λ⁻¹)/2)²)/w(λ).

The identity is rational in λ and hence holds wherever both sides are defined.

### Derivation

Write λ=e^{iα}, z_j=e^{iθ_j}, θ_j=(α+2πj)/p. Since w(e^{iθ})=32sin⁴θ cosθ,

1/[sin⁴θ cosθ] = secθ + cosθ/sin²θ + cosθ/sin⁴θ.

The standard odd-p distribution identity

Σ_j cscθ_j = p cscα

follows, for example, from cscθ=cot(θ/2)−cotθ and the cotangent distribution identity. Shifting θ by π/2 gives

Σ_j secθ_j = ε_p p secα.

Differentiating the cosecant distribution identity with respect to the initial angle θ in the equally spaced set θ+2πj/p gives

Σ_j cosθ_j/sin²θ_j = p² cosα/sin²α.

Using csc''θ=2csc³θ−cscθ yields

Σ_j csc³θ_j = p³csc³α − (p³−p)cscα/2.

Differentiate once more and divide by −3:

Σ_j cosθ_j/sin⁴θ_j
 = p⁴cosα/sin⁴α − (p⁴−p²)cosα/(6sin²α).

Adding the three formulas and dividing by 32 gives

Σ_j 1/w(z_j)
 = [ε_p p secα + ((7p²−p⁴)/6)cosα/sin²α + p⁴cosα/sin⁴α]/32
 = N_p(cos²α)/(32sin⁴α cosα)
 = N_p(cos²α)/w(λ).

### Nonvanishing at roots of unity of odd order

Let λ≠1 have odd order d. Then w(λ)≠0. Put t=cos²(arg λ). The expanded numerator is

N_p(t)=ε_p p + [ (5p⁴+7p²)/6 − 2ε_p p ]t
                + [ (p⁴−7p²)/6 + ε_p p ]t².

For an odd prime p:
- The coefficient of t is positive
- For p=3 the coefficient of t² is zero and N_3(t)=−3+84t
- For p≥5 the coefficient of t² is positive

If p≡1 mod4, all coefficients are positive, so N_p(t)>0 for t≥0.

If p≡3 mod4, N_p has exactly one positive root; its other root, if present, is negative. Were N_p(t)=0, the algebraic degree of t would be at most two. Since d is odd and t=(2+λ²+λ⁻²)/4, Q(t) is the maximal real subfield of Q(λ), and [Q(t):Q]=φ(d)/2 for d≥3. Thus d can only be 3 or 5 (d=1 is harmless as well).

For d=3, t=1/4 and

N_p(1/4)=[7p⁴+7p²+18ε_p p]/32 > 0.

For d=5, the two conjugates of t are (3+√5)/8 and (3−√5)/8, both positive. A rational polynomial vanishing at t must vanish at both, contradicting that N_p has only one positive root. For d=1, N_p(1)=p⁴≠0.

It follows that Σ_{z^p=λ}1/w(z)≠0 whenever λ≠1 has odd order and p is an odd prime.

## 5. Precisely defined Bloch blocks

Write M=pL, with L=p^(k−1), k≥2. Let U be the coordinate subspace of functions supported on residues not divisible by p, and let B_U be the principal restriction of B to U (apply B and then discard coordinates divisible by p).

Translation E^p preserves U. Decompose the full M-dimensional complex function space into its Bloch subspaces

V_λ={f : f(j+p)=λ f(j)},  λ^L=1.

Each V_λ has dimension p. In coordinates j=r+pt, 0≤r<p, its entries are determined by f(r), and the p×p matrix of E is a twisted cyclic shift with E^p=λI. Its eigenvalues are the p roots z of z^p=λ. For |λ|=1 it is unitary, and all normalized eigenvectors have each coordinate of squared modulus 1/p.

The intersection U∩V_λ is the coordinate subspace obtained by deleting residue r=0, of dimension p−1. If λ≠1 has odd order, none of the p roots z of λ is ±1 or ±i. Thus the full matrix B_λ is invertible, with eigenvalues w(z). Its inverse has diagonal entries

(B_λ^−1)_(r,r) = (1/p)Σ_{z^p=λ}1/w(z).

The principal-minor identity therefore gives

det(B_U|_(U∩V_λ)) = det(B_λ) · (1/p)Σ_{z^p=λ}1/w(z) ≠ 0.

Thus B_U is invertible on every nontrivial Bloch subspace. We do not need to invert the λ=1 block.

## 6. Descent and completion

Suppose q is rational, odd, unit-supported, and ℒ_M(Bq)=0. Put h=Bq. Section 3 gives h(j+L)=h(j) for unit j. Define

Δ=(I−E^L)q.

Because L is divisible by p, Δ is unit-supported. Since B commutes with E, BΔ=(I−E^L)h vanishes on units, so B_UΔ=0.

On V_λ, E^L=(E^p)^(L/p)=λ^(L/p)I. The Bloch component of Δ vanishes unless λ^(L/p)≠1. In particular Δ has no λ=1 component. By the invertibility established in Section 5, Δ=0. Hence q and h descend to functions q̄ and h̄ on Z/LZ. The descended q̄ is odd and unit-supported, and h̄=Bq̄.

The cotangent distribution identity, including its zero-sum version when u=0, gives

Σ_{t=0}^{p−1} D_M(u+tL)=pD_L(u).

Consequently

0=ℒ_M(h)=pℒ_L(h̄)=pℒ_L(Bq̄).

Induction reduces to M=p. At a prime, all nonzero residues are units, so primitive cotangent independence gives Bq=0. On the odd additive subspace B is invertible: its Fourier modes have nontrivial p-th roots z, and w(z) has no zero at any of those roots. Thus q=0 at the prime level. Reversing descent gives q=0 at every prime power, as required.

## 7. Exact failures for weaker stencils

These illustrate that an invertible additive multiplier by itself does not prove the composite-modulus result.

For M=15 put V_a=C_15(2a+1)+C_15(2a−1). Then

V_1−3V_2+V_4=0.

The allowed upper-half unit indices are 1,2,4,7, so this is a nontrivial relation within the allowed family. Equivalently,

C_15(1)−2C_15(3)−3C_15(5)+C_15(7)+C_15(9)=0.

For M=9 put W_a=C_9(2a+1)+C_9(2a−1)−C_9(2a+3)−C_9(2a−3). Then

2W_1+7W_2+2W_4=0.

Expanding reduces this to −3[C_9(1)−3C_9(3)−C_9(5)+C_9(7)]=0, which is the threefold cotangent distribution identity.

The companion checker verifies both identities by exact reduction modulo Φ_(2M), independently of numerical trigonometric evaluation. It also verifies the reciprocal-symbol identity symbolically for p=3,5,7.
