# Actual universal Cauchy kernel and a periodicity constraint on the forced saddle pairing

2026-10-02. Independently audited derivation. This supplies an exact scalar integral for the actual family and a nonlocal functional constraint on its still-unknown saddle connection. It does not evaluate the connection constant or certify an integer commutator cancellation.

## 1. Principal results

For every fixed original d≥2, there is a single meromorphic-parameter function G_d(ξ,z), independent of M and q, such that the original continuous ray is

    g_{q,d}(z) = M^(2d) Σ_{r=1}^{M−1} c(r) G_d(r/M,z).

It is explicitly a Barnes/Cauchy integral of the actual source S, not a transport-matrix definition:

    G_d(ξ,z) = π/(2i) ∫_{−i∞}^{i∞}
                 x^(2d+1) csc²π(x−ξ) [S_{x,d}(z)−1] dx.       (1)

The initial integral is meant for 0<ξ<1 and sufficiently small |z|. Formula (5) below specifies its meromorphic continuation in ξ without relying on a noncompact-contour interchange.

Let E=(I−T_16)/2 with a fixed common z-path, and put H_d(ξ,z)=E G_d(ξ,z). Then

    H_d(ξ+1,z)−H_d(ξ,z) = ∂_ξ[ξ^(2d+1) E S_{ξ,d}(z)],       (2)
    H_d(1−ξ,z) = −H_d(ξ,z).

H_d is entire in ξ. At any saddle, normalize the logarithmic coefficient using the common source-free scalar mode. The coefficient C_i(ξ) of the continued H_d is then an entire function satisfying

    C_i(ξ+1)=C_i(ξ),             C_i(1−ξ)=−C_i(ξ).            (3)

In particular C_i is odd and 1-periodic. With the same normalization of the actual saddle functional,

    c_i(q) = M^(2d) Σ_r c(r) C_i(r/M).                       (4)

This is a genuine constraint on the actual forced pairing, including i=B. It does not bound the Fourier support of C_i. Such a bound cannot be obtained by assigning the local source's exponential type 5π to its transported scalar solution.

A second exact result identifies a concrete obstruction to computing (4) by simply placing E under (1): the proposed leading-coefficient integral diverges exponentially, with no upper/lower cancellation, for actual lowest Fourier frequency 1 or 2. Section 6 gives the precise constants.

## 2. Exact coefficient specification and normalization

Use dimensionless t and put

    R_{k,d}(t) = t^d ∏_{j=1}^k(t+j²)^6 / ∏_{j=1}^{2k}(t+j²)
               = P_{k,d}(t) + Σ_{j=k+1}^{2k} β_{k,d,j}/(t+j²),
    P_{k,d}(t)=Σ_e p_{k,d,e} t^e,
    C_{k,d}=(4k+1)!/[(k!)^12(k+1)^(2d)],
    ε=(−1)^(d+1).

Here P and β are exact rational polynomial-division data. Define

    Ψ_j(ξ) = [ψ₁(j+ξ)−ψ₁(j+1−ξ)]/2,

where ψ₁ is the trigamma function. Direct contour evaluation gives the following coefficientwise identity for (1):

    [z^k]G_d(ξ,z)
      = ε C_{k,d} { Σ_e p_{k,d,e}(−1)^(e+1)B_{2e+1}(ξ)
                    + Σ_j β_{k,d,j} Ψ_j(ξ) },   k≥1.        (5)

Its z-constant is zero. All parameter poles are at integers and are at most double.

Let

    B_d(z)=b_d(z)/M^(2d+2),
    A_d(ξ,z)=G_d(ξ,z)−Ψ_0(ξ)B_d(z).

Since c(M−r)=−c(r), Ψ_0 may be replaced by ψ₁ in a sum against c. The original period and formal-period coefficient give, exactly,

    Ξ_q=M^−2 Σ_r c(r)ψ₁(r/M),
    a_{q,d}(z)=M^(2d) Σ_r c(r)A_d(r/M,z).                   (6)

The coefficients of A_d are rational functions in ξ, because

    Ψ_0(ξ)−Ψ_j(ξ)
      = (1/2) Σ_{n=0}^{j−1}[(n+ξ)^−2−(n+1−ξ)^−2].       (7)

Thus (6) is also an independent universal-parameter realization of the actual algebraic Taylor coefficients, and no extra period relation has been assumed. In particular E A_d=E G_d, since the inherited exact theorem gives E B_d=0 on every branch.

## 3. Derivation of the actual Cauchy integral

Write s=sin(2π/M) and

    ℋ_q(x)=Σ_a q_a sin((M−2a)πx)/sin(Mπx).

Both sides of the following identity are 1-periodic, have the same poles and residues, and vanish at either imaginary end:

    ℋ_q(x)=−(s/M)Σ_{r=1}^{M−1} c(r)cot π(x−r/M),
    ℋ'_q(x)=(sπ/M)Σ_r c(r)csc²π(x−r/M).                  (8)

For example, the residue of ℋ at x=r/M is −s c(r)/(Mπ). The remaining entire periodic difference vanishes by expressing both sides as rational functions of exp(2πix), so no unexplained entire periodic ambiguity is left.

Rotate the original real y integral only as a change of variable x=iy/M; no contour deformation through poles is involved. The exact result is

    g_{q,d}(z)=M^(2d+1)/(2is) ∫_{−i∞}^{i∞}
                    x^(2d+1) ℋ'_q(x)[S_{x,d}(z)−1] dx.   (9)

The sign ε from the original definition cancels the i-powers from this substitution. Substituting (8) gives (1) and the first displayed identity. On a sufficiently small z-disk, coefficientwise integration and summation are justified by the original continuous-moment exponential bound. Alternatively (5) and the original functional definitions verify the identity as an actual convergent Taylor germ.

For completeness, the two elementary contour evaluations underlying (5) are

    π/(2i) ∫_{−i∞}^{i∞} x^(2e+1)csc²π(x−ξ)dx
       = B_{2e+1}(ξ),

    π/(2i) ∫_{−i∞}^{i∞} [x/(j²−x²)]csc²π(x−ξ)dx
       = −Ψ_j(ξ),    j≥1.                              (10)

The first follows by the absolutely convergent Fourier expansion at the two imaginary ends and the Fourier series of an odd Bernoulli polynomial (with the ordinary limiting interpretation for B₁). For the second, close through the right half-plane. The clockwise contour collects the double poles ξ+n, n≥0, and the simple pole j; the vertical boundary tends to zero. The residue sum is

    −(1/2)Σ_{n≥0}[(j−n−ξ)^−2+(j+n+ξ)^−2]
         +(π²/2)csc²πξ = −Ψ_j(ξ).

Since x^(2d)r_{k,2k}(x)=(-1)^d R_{k,d}(-x²), (10) gives (5), including all signs.

## 4. The exact ξ-shift and reflection identities

The standard identities

    B_m(ξ+1)−B_m(ξ)=m ξ^(m−1),
    Ψ_j(ξ+1)−Ψ_j(ξ)=−(j²+ξ²)/(j²−ξ²)²

applied to (5) prove, coefficient by coefficient,

    G_d(ξ+1,z)−G_d(ξ,z)
        = ∂_ξ{ξ^(2d+1)[S_{ξ,d}(z)−1]}.                 (11)

This is also the residue acquired when the moving csc² pole crosses the vertical contour. The coefficient proof fixes the analytic-continuation convention and avoids calling the pointwise periodic integrand a globally periodic analytic parameter function.

Bernoulli reflection and Ψ_j(1−ξ)=−Ψ_j(ξ) give

    G_d(1−ξ,z)=−G_d(ξ,z).                               (12)

Equations (11)–(12) continue along a common z-path avoiding the registered points. Sources S_ξ are ordinary at all three saddles on every branch. Applying E gives (2), since E kills the constant term. Differentiation in ξ commutes with this continuation on compact parameter sets away from the temporary integer poles; Section 5 removes those poles after E.

## 5. Entire parameter continuation and actual saddle periodicity

Fix an integer N. In (5), a pole of Ψ_j at ξ=N can occur only when j≤|N| or j≤N−1, as appropriate to the sign of N. Since j≥k+1, only finitely many coefficients k can have a pole at that fixed N. Consequently the entire principal part in ξ is a finite polynomial in z. It has no monodromy around 16 and E annihilates it.

This is a statement about the complete parameter principal part, not just its leading Taylor coefficient. Normal convergence of the initial germs on compact parameter sets away from the integers follows from (1), (11), and the actual source series. A small circle around N then yields the meromorphic extension and its finite polynomial principal part. Along a common z-continuation path, the moment homogeneous operator is independent of ξ, while the source module is meromorphic in ξ with precisely these integer coefficient poles. Parameter-dependent ordinary continuation preserves holomorphy away from those poles. The Laurent principal part continues as the same polynomial. Therefore H_d=E G_d extends holomorphically across every integer and is entire in ξ.

The identical finite-polynomial argument shows E S_ξ is entire in ξ. More strongly, for N≠0 it vanishes at least to order five at ξ=N: for k≥|N| the source coefficient has a numerator zero of order six and a denominator zero of order one; the finitely many smaller k contribute only a polynomial in z, which E kills. This is a coefficientwise statement and survives all common z-continuations.

Now choose fixed paths from a regular basepoint to the 16-disk and to a saddle disk. Normalize the common source-free scalar saddle mode so that its logarithmic coefficient function begins t_i², where t_i=1−z/r_i. Use the inherited simple-saddle rank-one statement at exactly its established scope. Define C_i(ξ) to be the coefficient of this mode in the continued H_d. No recurrence-coordinate count is being identified with ODE rank.

Apply the saddle logarithmic coefficient functional to (2). The right-hand side is analytic at that saddle, because S_ξ and all its parameter derivatives belong to a module ordinary there. Hence it has zero saddle logarithm. This proves C_i(ξ+1)=C_i(ξ). Applying the functional to (12) proves C_i(1−ξ)=−C_i(ξ). Holomorphic parameter dependence proves C_i entire. These are (3).

The same source-free normalization works for every sampled ξ: the homogeneous moment system and scalar restoration do not depend on source locations. Formula (6), E B_d=0, and linearity give (4). In particular the forced original c_B is a cyclotomic sampling of one fixed entire odd 1-periodic function.

This result is path-specific, as a connection coefficient must be. The same paths are used in every parameter and every displayed identity. It neither identifies the canonical path with an arbitrary word involving 0 nor fills 0 in on other branches.

## 6. A precise actual obstruction to the naive half-contour interchange

Let β=2d−3/2. The accepted normalized source coefficient is

    κ_(ξ,d)=4 Γ(−β)/sqrt(2π) · [sin(πξ)/(πξ)]^5.

At ξ=iη, η→+∞, this is exactly

    κ_(iη,d)= Γ(−β)/(8π^5 sqrt(2π))
               ·η^−5 exp(5πη)(1+O(exp(−2πη))).           (13)

For one csc² kernel,

    csc²π(iη−ξ)=−4 exp(−2πη−2πiξ)(1+O(exp(−2πη))),

so its proposed t^β coefficient integrand in (1) has exponential size η^(2d−4)exp(3πη).

For the actual combined q, let a_* be its first nonzero positive original Fourier frequency and let q_* be that coefficient. The exact sine quotient gives

    ℋ_q(iη)=q_* exp(−2πa_*η)(1+o(1)),
    d/dη ℋ_q(iη)=−2πa_*q_* exp(−2πa_*η)(1+o(1)).

The proposed scalar t^β coefficient, after putting κ under the original real integral, has tail integrand

    ε M^(2d+1) a_* q_* Γ(−β)/(4π^4 s sqrt(2π))
        ·η^(2d−4)exp((5−2a_*)πη)(1+o(1)).               (14)

Every displayed constant is nonzero. The two imaginary ends add: x^(2d+1)ℋ'_q(x)κ_x is even. For a real original direction the tail has a fixed nonzero sign. Thus the naive improper integral genuinely diverges for a_*=1 or 2; the issue is not merely a failure of an absolute-value estimate. It converges at infinity when a_*≥3.

In the convergent endpoint sector, the inherited endpoint coefficient asymptotic and the established local half-germ identify the corresponding convergent integral with the actual t^β coefficient. This validates that particular local coefficient. It does not prove that the full half-function integral can be continued to B while retaining the undeformed imaginary contour. Even in that sector, no conclusion C_B=0 follows without controlling the continuation and any contributions from infinity.

This obstruction is internal to the actual system. For first frequency 1 or 2, the original parameter integral already creates the known continuous saddle singularity even though each fixed-ξ source S_ξ is ordinary at that point. Treating all fixed-ξ source integrands as ordinary therefore cannot establish ordinary behavior of their noncompact integral.

## 7. A normalized Meijer-G description of the source jump

This optional formula makes the inner source continuation completely explicit. Put w=16z, let A,B be the displayed source hypergeometric parameter lists, append 1 to B to obtain a list D of the same length p, and set

    h_ξ(s)= ∏_{a∈A} Γ(a+s)/Γ(a) · ∏_{b∈D} Γ(b)/Γ(b+s).

Equivalently, directly from the actual source coefficient,

    h_ξ(s)= Γ(4s+2) Γ(s+1−ξ)^6 Γ(s+1+ξ)^6
          /[16^s Γ(s+1)^12 (s+1)^(2d)
             Γ(2s+1−ξ) Γ(2s+1+ξ)
             (Γ(1−ξ)Γ(1+ξ))^5].                        (15)

At s=k, h_ξ(k)=[z^k]S_ξ/16^k. For |Re ξ|<1 define

    ρ_ξ(r)=1/(2π i r) ∫_{c−i∞}^{c+i∞} h_ξ(s)r^(−s)ds,

with a vertical line to the right of the numerator poles. This is the corresponding normalized G_(p,p)^(p,0) density on 0<r<1. Its moments are h_ξ(k), and

    S_ξ(w/16)=∫_0^1 ρ_ξ(r)/(1−wr)dr.                   (16)

One direct justification, avoiding restrictions caused by unfavorable parameter pairings, shifts every denominator parameter by one sufficiently large positive integer L. The resulting moment ratios are products of convergent beta moments. Apply ∏_{b∈D}(b−1−r∂_r)_L/(b)_L to their product density. Endpoint orders show that no endpoint delta terms are created: the final exponent at r=1 is β>0, and the lower endpoint remains integrable because all numerator real parts are positive. This proves (16) and then the Mellin formula (15).

The resolvent jump is

    S_ξ((w+i0)/16)−S_ξ((w−i0)/16)
       = 2π i ρ_ξ(1/w)/w,                  w>1.        (17)

Because β is a half-integer and the source has exactly one nonintegral local sector, continue ρ from r<1 to r>1 below r=1. With that branch convention,

    E S_ξ(w/16)= iπ ρ_ξ^lower(1/w)/w.                  (18)

The opposite continuation uses the opposite sign. The normalization follows from

    ρ_ξ(r) ∼ C_ξ(1−r)^β/Γ(β+1),
    C_ξ=4/sqrt(2π)·[sin(πξ)/(πξ)]^5,

and Γ(−β)Γ(β+1)=−π/sin(πβ). Formula (18) is an exact source-half solution, not the saddle pairing c_B. Inserting (18) under (1) without accounting for Section 6 would be invalid for the original low-frequency directions.

The standard gamma-contour conventions were checked against NIST DLMF §§16.5 and 16.17, https://dlmf.nist.gov/16.5 and https://dlmf.nist.gov/16.17. The moment and jump formulas here are derived from the actual coefficient ratio, not imported as a global theorem about the coupled moment extension.

## 8. What remains unproved

No value or nonzero/zero test for C_B(ξ), A_iB, or an integer word cancellation has been certified. The new global information is the exact universal kernel and the entire odd periodic dependence of its actual saddle pairing. Proving a finite exponential-type bound after matched z-transport, computing the associated periodic Fourier coefficients, or controlling the deformed noncompact contour could strengthen it. Local type 5π alone does not do so.

All original q-dependent d costs, source derivative channels, polynomial boundary coordinates, Euler restoration coordinates, and the single physical condition Ξ_id(q)=0 remain unchanged. No condition Ξ_σ=0 for other embeddings is used. No compact pure Picard–Lefschetz intersection computation for b has been substituted for the mixed/source extension of a.
