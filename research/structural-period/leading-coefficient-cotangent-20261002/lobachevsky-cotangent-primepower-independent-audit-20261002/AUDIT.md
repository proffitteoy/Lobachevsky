# Independent audit: the prime-power cotangent theorem and full distribution kernel

Date: 2026-10-02 UTC

## Verdict

**PASS. No mathematical defect was found in the uniform odd-prime-power theorem.** Its cotangent reduction, unit-fiber condition, reciprocal-symbol trace, odd-root nonvanishing, deleted Bloch determinant and induction are valid. The proof establishes rational independence of the stated local quantities for every odd prime power, assuming the classical Dirichlet nonvanishing theorem used to establish primitive cotangent independence.

The dyadic and doubling arguments in the companion family note also pass. They extend this local theorem to powers of two and doubles of odd prime powers. The newly supplied `FULL_DISTRIBUTION_KERNEL.md` passes as an exact all-modulus kernel characterization. It does **not** establish injectivity for the remaining mixed moduli.

No correction is required. Two optional simplifications are available:

1. The full Bloch determinant is exactly `det B_lambda = w(lambda)`, so the deleted determinant is `N_p(((lambda+lambda^-1)/2)^2)/p`.
2. The deleted block at `lambda=1` is also invertible, with determinant `p^3`. The original proof correctly avoids needing it.

These are local d=2 coefficient results only. This audit proves no original Clausen/Lobachevsky independence theorem, global connection coefficient, or CDT cost/margin statement. No physical Xi relation is used.

## Material reviewed

Read, without modifying:

- `../lobachevsky-cotangent-primepower-20261002/proof.md`
- `../lobachevsky-cotangent-primepower-20261002/check_exact.py`
- `../lobachevsky-cotangent-uniform-families-20261002/UNIFORM_FAMILIES_AND_OBSTRUCTION.md`
- `../lobachevsky-cotangent-uniform-families-20261002/FULL_DISTRIBUTION_KERNEL.md`
- `../lobachevsky-cotangent-uniform-families-20261002/check_distribution_kernel.py`

The audit scripts were written independently. They neither import nor run the author's checkers.

## 1. Initial reduction and classical input

For every odd integer j the finite geometric sum is `sum exp(pi*i*j*r/M) = i cot(pi*j/(2M))`, including negative j and all admissible multiples of M. The oddness of j prevents a denominator pole. Together with the verified product-to-sum identity for `sin^4 x cos x`, this gives the factor 32 in the stencil identity.

For odd M and u=2^(-1) mod M, the half-angle relation `C_M(j)=2D_M(j)-D_M(uj)` is correct even at j=0 mod M, where the stipulated D value and C value are both zero. Multiplication by i puts every quantity in Q(zeta_M). The map taking iD(j) to iD(uj) is indeed a Galois automorphism. Thus `2-sigma_u` is invertible and can be removed from a rational relation. The indexing a -> 2a gives a signed bijection between the admitted upper-half unit indices and an odd unit-supported basis.

For the standard input, applying Galois automorphisms to a relation gives the multiplicative convolution matrix on units. Its odd-character resolvents are `(2Ni/pi)L(1,chi)`, up to the harmless inverse-character convention. The identity follows by pairing residue classes in the Dirichlet series. Odd characters are nonprincipal; their L-values at 1 are nonzero. The Euler factors from imprimitive characters are nonzero because they have the form `1-chi*(ell)/ell`. This proves the primitive cotangent independence actually used, without assuming a normal basis of primitive roots of unity.

The [Okada publisher record](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/38/44/103051/on-an-extension-of-a-theorem-of-s-chowla) was independently opened and confirms the title, author, year, pages and DOI. Its download returned HTTP 403 during this audit. Accordingly, this audit does not claim a fresh full-text examination of Okada; the displayed proof from standard Dirichlet nonvanishing was audited directly.

## 2. Prime-power cotangent kernel and fiber constancy

Let M=p^k and j=p^v u, where p does not divide u. The distribution formula with p^v terms replaces D_M(j) by

`p^(-v) sum_(t=0)^(p^v-1) D_M(u+tM/p^v)`.

All right-hand indices are units. Each unit ell receives exactly the contribution `p^(-v) h(p^v ell)` from valuation v. There is no missing multiplicity or overcounting: the equation p^v ell=j has precisely p^v solutions modulo M, exactly the displayed fiber. Therefore the primitive coefficient is

`H(ell)=sum_(v=0)^(k-1) p^(-v) h(p^v ell)`.

H remains rational and odd. Primitive cotangent independence makes H identically zero on units, not merely constant or zero in aggregate. For each v>=1, `p^v(ell+M/p)=p^v ell mod M`; hence the solved expression for h(ell) is constant on unit fibers modulo M/p. This argument is specific to the prime-power situation. It does not drop mixed-prime terms from a larger distribution relation.

Independent exact checks construct the entire cotangent kernel in cyclotomic coordinates and verify the fiber property on every rational kernel basis vector at M=9,25,27,49,81,125. They also check the distribution identity at every fiber, including the zero fiber.

## 3. Reciprocal-symbol trace and its nonvanishing

The symbol factorization is correct:

`w(z)=z^(-5)(z^2-1)^4(z^2+1)`.

On the unit circle it is `32 sin^4(theta) cos(theta)`. The decomposition into secant, cos/sin^2 and cos/sin^4 terms is exact. The odd-p cosecant distribution follows from `csc(theta)=cot(theta/2)-cot(theta)`, with the second cotangent sum permuted because 2 is invertible modulo p. Shifting by pi/2 gives the stated sign `epsilon_p=(-1)^((p-1)/2)` for the secant sum. All differentiation factors are correct: the successive p, p^2, p^3, p^4 factors and the coefficient `(p^4-p^2)/6` agree.

Consequently the trace formula and the polynomial N_p in the proof are correct. The formulas are identities on the nonsingular unit-circle arcs and hence rational-function identities by continuation. The condition w(lambda)!=0 also prevents a singular summand: for odd p, a pth power of any of ±1, ±i is again among those four roots.

The root-of-unity nonvanishing argument passes. For p=3, N_3(t)=-3+84t. For p>=5 the quadratic coefficient is positive. When p=1 mod 4 all coefficients are positive. When p=3 mod 4, the constant coefficient is negative and the linear coefficient is positive, yielding exactly one positive root, and the other root, if quadratic, is negative. If lambda has odd order d, `t=(2+lambda^2+lambda^-2)/4` generates the maximal real subfield of Q(lambda), because lambda^2 is still primitive. Degree at most two leaves only d=3 or 5 among odd d>1. The stated d=3 value is correct and positive; the two d=5 conjugates are distinct and positive and therefore cannot both be roots of N_p.

An optional shorter version: every conjugate of t is strictly positive for odd d. A rational polynomial with only one positive root cannot annihilate such a t unless t is rational. This reduces directly to d=1 or 3 and removes the separate d=5 discussion. The existing proof is already valid.

## 4. Bloch block audit and determinant strengthening

For E f(j)=f(j+1) and V_lambda defined by f(j+p)=lambda f(j), the coordinate matrix has ones just above the diagonal and lambda in the lower-left corner. Thus E^p=lambda I. The p eigenvalues are exactly z^p=lambda. For unit-modulus lambda, this shift is unitary, and its normalized eigenvectors have uniform squared coordinate modulus 1/p.

Projection away from the coordinate r=0 commutes with E^p, so the principal restriction really decomposes into the indicated (p-1)-dimensional blocks. For nontrivial odd-order lambda the full block is invertible. The cofactor formula then gives precisely the claimed determinant from the inverse's diagonal entry. There is no sign, normalization or invariant-subspace problem.

A useful closed form follows directly from products over z^p=lambda, for odd p:

- `product z = lambda`
- `product (z^2-1) = lambda^2-1`
- `product (z^2+1) = lambda^2+1`

Therefore `det B_lambda = w(lambda)` and

`det(B_lambda with row/column 0 deleted) = N_p(((lambda+lambda^-1)/2)^2)/p`.

Both sides of the latter identity are Laurent polynomials, so it also holds at lambda=1 by continuation even though the full matrix is singular there. Its value is N_p(1)/p=p^3. Combined with the audited nonvanishing, this proves that the principal restriction onto residues not divisible by p is invertible for odd p and odd L; this is the full unit-supported restriction only in the prime-power setting; no lambda=1 exception is necessary. The original argument is correct and merely uses less than this stronger fact.

Independent symbolic determinant computations from explicit twisted matrices, without any quotient-ring trace, pass for p=3,5,7,9,11,13,17,19,23,31. The inclusion of p=9 also confirms that the trace algebra itself only needs p odd, not prime.

## 5. Descent

For k>=2, L=p^(k-1) is divisible by p. Consequently translating q by L preserves unit support. With Delta=(I-E^L)q, the fiber condition gives B_U Delta=0. Translation and B commute. The Bloch component of Delta is multiplied by `1-lambda^(L/p)`, so in particular its lambda=1 component is zero. The established nontrivial-block invertibility therefore forces Delta=0. The stronger determinant observation above could alternatively remove the spectral qualification entirely.

Period-L functions q and h descend compatibly with B and with oddness and unit support. The cotangent distribution is valid also in the zero fiber, whose terms cancel in opposite pairs. It gives `L_M(h)=p L_L(hbar)` with exactly the claimed factor p. At the prime base, every nonzero coordinate is a unit. The cotangent independence kills Bq, and the only zero of w on odd-order roots is 1, which is absent from the odd additive subspace. Thus q=0. Reversing the descent is immediate because a periodic lift is zero exactly when its quotient is zero.

## 6. Dyadic and doubling claims

For M=2^k, H=wQ has odd indices, all of which are units modulo 2M. Cotangent independence therefore applies exactly on the required odd coefficient space. The product wQ can vanish only on the four possible zero modes of w; Q already vanishes at all four because its exponents are even and it is anti-invariant. The injectivity of evaluation on the cyclic group algebra completes the argument. Distinct admitted upper-half a give distinct signed coefficient pairs, including when every upper-half a is admitted. No missing coprimality condition occurs.

For M=2m with m odd, the map zeta -> -zeta is a Galois automorphism of Q(zeta_(4m)): its exponent 2m+1 is a unit modulo 4m. Each rth summand has parity r, so averaging retains exactly even r and produces the original m-level polynomial at zeta^2. Among each pair u,m-u, exactly one index is odd; therefore the original upper-half units for 2m form the required signed bijection with the m-level indices. The argument proves precisely the stated inheritance of injectivity.

## 7. Full all-modulus distribution kernel

The all-N proof is valid. Each P_p is a rational contraction for the sup norm and preserves oddness, so I-P_p/p is rationally invertible. The commuting Neumann series yield exactly the sum over N-smooth integers, with absolute convergence even at exponent 1 because there are finitely many allowed primes. For s>1, factoring each n uniquely into its N-smooth and N-coprime parts proves the Dirichlet-series equality.

The passage to s=1 is justified: for s in a fixed small real neighborhood of 1, each paired residue-class series is uniformly convergent by the mean-value bound `O(k^(-s-1))`. There are finitely many pairs, and their coefficients H_s converge by dominated convergence. The cotangent expansion has the correct factor pi/(2N). Since R_N f is rational and odd, primitive cotangent independence then gives the claimed iff, not only one implication.

For odd M, the square operator `pi_U R_M B iota_U` is consequently the correct exact formulation. For N=2M, the normalization `sum H_j D_N(j)=64 T_M(q)` is correct. H has only odd-index support, P_2H=0, and every odd-prime P preserves that support, so omitting precisely the p=2 factor is justified. Omitting any of the odd-prime factors is not justified in general.

The independent check here is stronger than equality of row spaces: it verifies the exact matrix identity

`A_N = A_primitive * pi_U R_N`.

It uses eventually periodic multiplication-by-p orbits to sum R_N, without matrix inversion, and the differentiated finite-geometric-sum polynomial for cotangents, without rational-function inversion. All 69 cases N=3,...,60 and N=63,70,75,77,81,90,99,105,110,126,150 pass exactly.

## 8. Reproducible exact checks

Run from this directory:

```text
python independent_checks.py
python check_all_modulus_map.py
```

Full outputs are retained in `independent_checks.out` and `check_all_modulus_map.out`.

The first script checks:

- Direct symbolic full and deleted Bloch determinants at ten odd p values
- Equality between the original sine-product polynomial and the cotangent stencil for every upper-half index and every 3<=M<=24
- Full exact ranks of the original sine-product columns at odd prime powers M=3,5,7,9,11,13,17,25,27,49,81,125
- Full exact ranks at their selected doubles M=6,10,14,18,22,26,50,54,98,162,250
- Full exact ranks at M=4,8,16,32,64,128 with **all** upper-half indices admitted
- Entire cotangent-kernel fiber conditions and every distribution fiber at six nonprime prime powers

The second script checks 69 exact all-modulus map identities. The tests are exact regression evidence; the uniform conclusions rest on the audited proofs, not finite rank extrapolation.


## 9. Newly appended mixed-modulus counterexamples

Both counterexamples pass. At N=45 the fivefold cotangent distribution is correct, and taking the odd extension leaves the values 1,0,0 at the three unit indices 1,16,31. These are one fiber modulo 15. Thus the naive prime-power fiber implication really does fail in the claimed mixed setting.

The displayed Laurent identity for Q=4(X^2-X^-2)+5(X^4-X^-4) is exact. At every odd multiple of 105 the input indices ±2,±4 are units and distinct, while every output index ±3,±5,±7,±9 is a nonunit. Hence the uncorrected principal-unit block is singular throughout that family. This does not conflict with the optional stronger Bloch observation in Section 4: that observation concerns deleting only multiples of one p, whereas the full unit restriction at a mixed modulus deletes multiples of all its prime divisors.

An additional independent direct expansion of the ORIGINAL sine product confirms that 4*T_(105,1)+5*T_(105,2) is nonzero, without passing through the cotangent expression. The polynomial representing 64i times this value, reduced modulo Phi_210, has nonzero constant coefficient 52. The corrected primitive coefficient also detects the obstruction: (R_105 H)(1)=155605153/47829600, whereas H itself vanishes on every unit. These exact numbers are generated by `check_mixed_limits.py`, whose full output is retained in `check_mixed_limits.out`.

Thus these are valid sharp warnings about intermediate lemmas, not counterexamples to actual sin^4-weighted injectivity.
