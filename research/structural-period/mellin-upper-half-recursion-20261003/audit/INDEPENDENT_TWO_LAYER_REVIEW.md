# Independent review of the actual upper-half two-layer recursion

Date: 2026-10-03. Verdict: **PASS** for the stated local theorem, with its explicit prime conditions and its modulo-prime remainder scope. One proof case-split clarification was incorporated during review; no theorem formula changed.

Reviewed report: `ACTUAL_UPPER_HALF_TWO_LAYER_RECURSION_ZH.md`, SHA-256 `362990d9c96e9281692233f11af957caafd532a933cc971e5494707d1e92c5d0`.

The fixed published inputs and current checkers/results are pinned in `independent_two_layer_results.json`. In particular, the prior arithmetic-integration report has SHA-256 `9b465d0fd04fc90c917c1aa0708a1480299a5f3d3933582c17bed0d13c1a0e09` and Git blob `62d1b932b066cead9a5708ae66a9a6dffce1dafc`. This review concerns the exact supplied mathematics and bytes. It makes no claim of literature-wide priority.

## 1. Scope and quantifiers

The theorem applies to the original m=0 Bezout–Mellin finite algebraic matrices A_n and internal matrices D_n, for each fixed even M>=4 and nonzero integral direction q. It preserves the original field, regularizer, period decomposition and determinants. The negative Smith statements are unconditional local matrix statements. The quotient valuation formula requires Gamma_n!=0; the inherited single-relation hypothesis guarantees this. Delta_n remains nonzero independently of that relation.

The hypotheses 2p>T_n, p>2n, and p not dividing M are sufficient. The first ensures that each positive displayed denominator contains at most one p; the third ensures unramified local extensions and makes p a uniformizer at each prime ideal above p. When W_c!=0, excluding primes dividing the nonzero integer Norm(a_c) makes the same leading coefficient a unit at every branch. This is a fixed finite bad-prime set depending only on M,q.

The further condition k>=n+J_c-1 implies L<=n. Since each J_c is fixed, it excludes only a fixed-width portion near the lower endpoint of the upper-half band as n varies. There is no hidden order-dependent bad-prime set in this condition. L=0 is a genuinely integral case and is correctly treated separately. The matrix statement also remains valid beyond the displayed cutoff, where the negative layers vanish; this does not eliminate quotient denominators arising from Delta_n's numerator.

The n'=0 convention is necessary and correct: A_0 is the actual finite (0,0) moment, while D_0 is empty with determinant 1. The theorem does not substitute a zero or an identity for A_0.

## 2. Fixed residue-class identity and the original source terms

The generating identity is exact:

W_c(z)=(1-z)^2 H_c(z)+lambda u_c(1-z).

It follows by taking residue classes modulo M in W=(t^M-1)^2(lambda G+H), using the formal power-series identity G_c=u_c/(1-z). No convergence at a negative power or a new period is needed.

If W_c is zero, evaluation after dividing the identity by 1-z forces u_c=0, then H_c=0. If W_c is nonzero, its degree is at least 1. For J_c>=2 its leading coefficient comes from H_c, whose degree is J_c-2. For J_c=1, H_c=0 and a_c=-lambda u_c. The latter case is essential: the highest Laurent coefficient for A_n then occurs at j=-1, not at a nonnegative polynomial index.

The first-layer formulas (8) and (9) retain all original sources. On a diagonal moment, the sole source pole is -lambda U_q(p)/p^2 when the upper limit reaches p. Polynomial moments contribute h_(p-1-Ms)/p^2. Off the diagonal, the difference of the two original weight-one partial sums contributes whenever p lies between their upper limits. Combining this source term with the polynomial poles gives exactly

(f_s-f_t)/[M(t-s)]

as the coefficient of p^-1 modulo the residue field. The sign in (10) is correct. No source p^-1 term can be discarded merely because the p^-2 layer is understood.

The finite Laurent model (11) is valid modulo integral matrices. For every possible pole location s in [0,2n], j=k-s lies in the retained interval. At negative j its coefficient is -lambda u_c, exactly the original partial-sum source; at nonnegative j it is the appropriate H coefficient. Terms with no pole in the matrix index range are integral and may be omitted. Comparing the diagonal p^-2 term and off-diagonal p^-1 residues leaves an integral difference entry by entry. The finite rational model is not being interpreted as a convergent integral.

## 3. Two-layer local lemma

The key unit assertions are justified explicitly, rather than assumed from generic inverse-integrality.

Split each one-variable index into high and low, and order the tensor space as high-high, the two middle spaces, and low-low. The valuation pattern before elimination is:

- high-high principal block: at least -2
- high-high to middle: at least -1
- high-high to low-low: at least 0
- each middle principal block: at least -1
- between the two middle spaces, or middle to low-low: at least 0
- low-low principal block: at least 0

For the high-high leading block, multiplication by the reversal matrices turns the coefficient sum into a_c I plus a strictly triangular combination of N^r tensor N^r. It is therefore a unit matrix over the local ring after multiplying the actual block by p^2. Its rank is exactly L^2 and its inverse has entries divisible by p^2.

The resulting correction to the middle principal block has valuation at least -1+2-1=0, so it cannot change its p^-1 layer. The two middle leading blocks remain separate modulo p. After a reversal on the high index, each is block triangular with repeated diagonal block a_c C_J|low.

The Cauchy unit claim is correct. For low indices,

L+1 <= K0-i-a <= K0 < p.

Thus every denominator M(i+a-K0) is a p-unit. Row differences and column differences are nonzero modulo p because their indices are distinct and smaller than p. The Cauchy determinant formula consequently proves that C_J|low is a unit matrix. Empty low blocks, including L=d, have determinant 1 and cause no exception.

Each middle space therefore contributes exactly L(d-L) factors of valuation -1. Its full remaining block has an inverse divisible by p. The first elimination changes low-middle couplings by entries divisible by p and low-low entries by entries divisible by p^2; the second changes the final low-low block by entries divisible by p. Therefore the final integral remainder is congruent to the original low-low principal restriction modulo the prime ideal.

All elimination coefficients used for the associated row and column operations are integral. Thus these Schur steps genuinely give local Smith-equivalent blocks and not merely a determinant heuristic. Adding any integral matrix preserves both negative layers and the stated remainder congruence, with the integral contribution retained in the low restriction.

## 4. Application to the two original matrices

The reviewed version explicitly treats L=0 first: both matrices are integral, and the remainders are the original matrices. This clarification matters because k-J_c=2n-1-L need not hold when the maximum defining L is clipped at zero. The following exact K0 identities are used only for L>0.

For D_n, d=n and J=J_c, giving K0=k-J_c=2n-1-L. For A_n, d=n+1 and J=J_c-2, giving K0=k-J_c+2=2(n+1)-1-L. Both applications have the same L and the same unit leading coefficient a_c. Their negative layers are therefore exactly

A_n: -2 with multiplicity L^2, -1 with multiplicity 2L(n+1-L)

D_n: -2 with multiplicity L^2, -1 with multiplicity 2L(n-L)

The surviving low-index restrictions are precisely the original nested constructions A_(n-L) and D_(n-L). The identification does not rely on a change of density or field, or on a different regularizer at the smaller order.

The total valuations of the two eliminated parts are -2L(n+1) and -2Ln. Their difference is -2L, so formula (6) follows with the integral remainder determinants retained. This also proves the precise inequality (7): if Gamma_(n') is a unit modulo the prime ideal, det E_A is a unit, while v(det E_D)>=0. Hence the denominator exponent is 2L+v(det E_D), at least 2L. If both smaller determinants are units, it is exactly 2L.

If the smaller Gamma vanishes modulo the prime ideal, no cancellation estimate follows from the negative layers alone. Higher remainder valuations are not identified by a modulo-prime congruence. These restrictions are stated correctly in the report. The W_c=0 case makes A_n and D_n integral, but does not imply their quotient is integral.

## 5. Comparison with the published report

Published Proposition 4.2 is the boundary Smith-retention bound. Its common-ideal consequences and capped-precision interpretation are inherited tools, not new conclusions of this packet. The new exact local calculation does not replace the all-prime accounting that bound was designed to support.

Published Proposition 5.1 already gives the internal p^-2 formula, its one-dimensional Hankel decomposition, and a warning that higher layers must retain full cross-block Schur contributions. Those features should not be relabeled as new.

The old sufficient inequality p>2M(n-1) can indeed be weakened, for the internal first-layer implication, to p not dividing M and p>2(n-1): from p dividing M(s-t), the unit M gives p dividing s-t, and the index difference is then too small to be nonzero. The unified stronger condition p>2n also covers the full matrix. The new formulation therefore reaches the actual upper-half band up to the stated fixed-width exceptions.

Absent from the supplied earlier report are the exact multiplicities of the second negative layer for this fixed regularized family, the matched A_n/D_n Laurent pole model including the source terms, and the identification of both canonical integral remainders modulo a prime ideal with the original smaller-order matrices. These are the substantive additional local statements proved here. This comparison establishes novelty relative to the supplied publication, not an external literature priority claim.

## 6. Independent bounded verification

`independent_two_layer_check.py` is self-contained apart from generic SymPy. It imports no source construction, field implementation, bound, Smith checker or remainder checker. It rebuilds the original density from its two elementary quadratic fractions, computes the Bezout regularizer with generic polynomial inversion, uses independent exact quadratic-field arithmetic, generates the source coefficients by the recurrence for R/D, and reconstructs the full and internal matrices.

Only six cases already present in the supplied finite set are recomputed; no prime or order scan is expanded:

- M=8, q=(1,-2), n=3, p=31: J_c=1, L=3, n'=0; both split prime ideals
- The same M,q,n, p=37: J_c=2, L=3, n'=0; inert prime
- The same M,q,n, p=41: L=2, n'=1; both split prime ideals
- The same M,q,n, p=47: J_c=1, L=1, n'=2; both split prime ideals
- M=8, q=(1,-1), n=3, p=29: genuinely zero W_c, integral matrices; inert prime
- The same M,q,n, p=43: nonzero class, L=2, n'=1; inert prime

Every split prime ideal is tested separately by a lifted square root. Each inert case is tested through its faithful degree-two integral representation. The independent verification checks:

- The fixed polynomial residue identity
- 1,685 entrywise Laurent-model integral differences in the five nonzero-class cases
- The actual off-diagonal source p^-1 terms, with respectively 120, 78, 30 and 30 nonzero source entries in the four q=(1,-2) cases
- Both exact negative-layer ranks with full cross-block Schur elimination modulo p^3
- 1,650 remainder residue coordinates against separately reconstructed smaller-order original matrices

All checks pass. The total remainder-coordinate count differs from the supplied checker's count because the selected set is smaller and split branches are checked separately rather than by their combined regular representation.

The supplied 34-case result files were also checked for internal numerical consistency: all 34 recorded second-layer counts individually match both formulas, and the claimed totals of 15,266 original entries and 12,232 remainder coordinates are correct. These are bounded consistency checks and do not supply the theorem's infinite quantifiers.

## 7. Previously checked finite quotient costs

The optional five-example denominator reproducer also passes. Its Gamma/Delta rational coordinates agree with the earlier independent exact reconstruction. Rebuilding the full common ideal by HNF confirms each complete quotient denominator norm. Removing only primes up to each original entry cutoff shows that, in those five examples, the entire remaining Delta norm numerator survives in the quotient denominator, with outside-cutoff common-ideal credit 1.

No factorization of the large remaining cofactors and no new original order is used. This verifies only the finite observation in Section 7; it does not prove such survival for an infinite sequence.

## 8. Remaining arithmetic gap

This theorem identifies the actual two negative layers and a useful original-family remainder. It does not bound the frequency or multiplicity of moving-prime zeros of Gamma_(n-L), does not identify remainder valuations beyond the first residue, and does not control the Delta numerator primes beyond the entry cutoff. Those moving exceptions cannot be absorbed into the fixed leading-coefficient bad-prime set.

The global denominator budget and the original rational-angle independence problem therefore remain open. The separate global analytic target is not rederived by this local audit, and no implication from the bounded examples to that all-order budget is asserted.
