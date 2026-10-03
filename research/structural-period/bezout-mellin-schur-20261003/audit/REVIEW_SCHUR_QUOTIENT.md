# Independent audit: Schur quotient refinements

Date: 2026-10-03. Verdict: **PASS** for the formulas below and the five exact test cases. This is a separate corollary review; it does not silently replace the positive-reference Gram report. Reviewed corollary: `SCHUR_QUOTIENT_CERTIFICATE_ZH.md`, SHA-256 `a14de8c1fa549ed582360398269025bc37bd7acb578a15e1f56ce94ec4523d12`.

The three improvements below preserve the original normalized auxiliary number b=Gamma/Delta, its true denominator ideal, and the original single-relation hypothesis. They do not prove the all-order arithmetic bound still needed for a contradiction.

## 1. Schur complement and exact arithmetic cost

Let P be the unimodular hyperbola basis matrix, with boundary order 1,X,...,X^n,Y,...,Y^n, and internal block (XY-1)X^iY^j. Write Htilde=P H P^T, and let S_H be its positive boundary Schur complement. Set T=U^T H^-1 U and s=2n+1.

The identity P U=[R;0], where R is the boundary permutation matrix, implies

S_H^-1 = R T R^T,
det S_H=1/det T,
tr(S_H^-1)=Theta.

The internal Gram block D_sigma is algebraic and positive definite in every real embedding; the unknown period perturbation is supported only on the boundary. Therefore the algebraic quotient satisfies

sigma(b)=det(S_true,sigma-lambda Xi_sigma J_boundary),

where S_true,sigma is the Schur complement of the true positive Gram matrix. No period is assumed zero in the other embeddings. For a positive block matrix G, v^T S_G v is the minimum over the internal coordinates of the full quadratic form. This variational formula shows that G<=A Htilde implies S_G<=A S_H.

At the designated embedding under Xi_q=0, the relation bound is consequently

B_b=A^s/det T.

The exact denominator ideal of b is d(b)=(Delta)/(Gamma,Delta). Prime by prime, its valuation is v(Delta)-min(v(Gamma),v(Delta))=max(0,-v(b)). Thus

N d(b)=|Norm Delta|/N(Gamma,Delta).

This accounts for every normalizer prime, including primes dividing the numerator of Delta. Replacing this quantity by a visible row LCM, by the denominator of Delta alone, or by 1/NI would be invalid. None of these replacements is made here.

## 2. Trace-based quotient bound and pointwise improvement

Congruence by S_H^-1/2 gives the valid, conservative bound

C_b,trace=(A+c0 Theta)^s/det T, with c0=lambda hQ.

The complete quotient certificate is N d(b) B_b C_b,trace^(r-1). Its ratio to the full positive-Gram certificate is exactly

|Norm Delta|/[A^(r n²) det(Htilde_internal)^r].

The true internal blocks obey 0<D_sigma<=A Htilde_internal, so this ratio is at most 1 in every case. This is an actual pointwise improvement of the complete certificate, not an unpaid normalization trick. The explicit density-height power moves to s=O(n) factors in the quotient analytic bounds, while all arithmetic normalization costs remain in N d(b).

## 3. Stronger determinant-shift bound

Let S=S_true,sigma>0 and c=lambda Xi_sigma. J_boundary is a symmetric orthogonal permutation, so

-(S+|c|I)<=S-cJ_boundary<=S+|c|I.

For completeness, any real symmetric X and positive definite B with -B<=X<=B satisfy |det X|<=det B: all eigenvalues of B^-1/2 X B^-1/2 lie in [-1,1]. Apply this with X=S-cJ_boundary and B=S+|c|I, then use |c|<=c0 and S<=A S_H. This proves

C_b,det=det(A S_H+c0 I)
       =det(A I+c0 T)/det T.

This rational bound is no larger than C_b,trace, because every eigenvalue of T is at most tr T=Theta. It is a stronger bound among those under review; there is no claim here that it is globally optimal among all possible analytic bounds.

The determinant proof handles indefinite J and both signs of the conjugate period. No eigenvalue positivity of the algebraic boundary Schur complement is assumed.

## 4. Elementary boundary-Hadamard bound

Schur complementation gives 0<S_H<=H_boundary. The diagonal of H_boundary is 1 and 1/(2Mj+1), twice for each j=1,...,n. Hence determinant monotonicity and Hadamard yield

C_b,det <= C_b,cheap
          =(A+c0) product_(j=1)^n[c0+A/(2Mj+1)]².

Since c0>0 is fixed for fixed M,q,

log C_b,cheap=s log c0+O_(M,q)(log n).

Indeed the remaining sum is twice sum log(1+A/[c0(2Mj+1)]), bounded by a constant times the harmonic sum. Thus the cheap bound has logarithm O_(M,q)(n), while B_b still retains the full exact determinant det T in its denominator. The cheap bound need not be no larger than the trace bound at every small n; the exact determinant-shift bound is no larger than either. Use C_b,det when claiming a pointwise improvement chain.

The resulting unresolved arithmetic inequality has the clean exact form

log N d(b) + s log A - log det T + (r-1) log C_b,det < 0

along a suitable infinite subsequence, or its limit tending to minus infinity. The analytic improvements alone establish no upper bound of the required strength for log N d(b).

## 5. Independent exact verification

`check_schur_corollary.py` imports only this auditor's `independent_audit.py`, not any author implementation. It reconstructs the five original-field examples and independently checks:

- The full Schur inverse identity, including the boundary permutation
- det H = det(H_internal) det S_H
- Strict positivity in both real embeddings of D_sigma and A H_internal-D_sigma by exact LDL pivots
- The true denominator ideal norm, compared with an independent Smith-invariant computation from multiplication by b
- The exact quotient/full-certificate ratio
- The trace, determinant-shift, and boundary-Hadamard comparisons
- C_b,det against b in both real embeddings, using exact signs

The determinant-shift certificate logs, in order (8,1),(8,2),(8,3),(12,1),(12,2), are

255.2442216231; 920.9779732803; 2317.3880867309; 419.9193277903; 1523.6965494388.

All five certificates remain greater than 1. The test output is `schur_corollary_audit_results.json`. Its original-family inputs, the standalone corollary, the supplied Schur checkers, and their outputs are all pinned by SHA-256 and Git blob hashes. The independent exact outputs also match the supplied determinant-shift result file in every compared rational value.


## 6. Jacobi determinant identity and quadratic decay: PASS

The new Section 5 of the pinned corollary is correct. With alpha=1/M, define rising products (a)_n. The Rodrigues polynomial expands as

p_n(X)=sum_(k=0)^n [(-1)^(n-k) binom(n,k) (alpha+k)_n X^k]/(alpha+n)_n.

It is monic. Integration by parts proves orthogonality for weight X^(alpha-1); the endpoint terms vanish for alpha>0. Direct differentiation at X=1 gives p_n(1)=n!/(alpha+n)_n and p_n'(1)=n(n+alpha)p_n(1). The repeated-Christoffel determinant identity produces the factor 2n+alpha+1 in the endpoint Wronskian. This cancels the final factor in (alpha+n+1)_(n+1), giving precisely

R_n=n!(n+1)!/[(alpha+n)_n(alpha+n+1)_n].

The factor 1/M in the original measure cancels in the Gram determinant ratio. There is no missing normalization or factorial.

The pointwise inequalities (1-X)^2(1-Y)^2<=(1-XY)^2<=1 give valid positive-matrix comparisons on the internal monomial space. Their determinant powers are correct: det(J_n tensor J_n)=(det J_n)^(2n). Together with det(H_internal)=det(H)det T, this proves both rational bounds (11).

The asymptotic linear term deserves attention and is also correct. The usual Hilbert product gives

log det H_1,[n]=-2(log 2)n^2+n log(2 pi)+O(log n).

For fixed alpha>0, comparing denominators term by term changes this by

(1-alpha) sum_(i,j<n)1/(i+j+1)+O_alpha(sum_(i,j<n)1/(i+j+1)^2)
=2(1-alpha)n log 2+O_alpha(log n).

The measure factor M^-n then gives k_M=log(2 pi/M)+2(1-1/M)log 2 exactly as stated. This explicit linear term avoids taking an unjustified difference of unrelated O(n) errors at adjacent sizes.

The rising-product formula and Stirling give log R_n=-4n log 2+2 log n+O_M(1). Therefore the upper sandwich has logarithm 12(log 2)n^2+O_M(n log n), and the lower sandwich has logarithm 4(log 2)n^2+O_M(n log n). Hence log B_s<=-4(log 2)n^2+O_(M,q)(n log n).

The stated sufficient arithmetic threshold is consequently valid: an infinite subsequence with log N d_K(b_n)<=(4 log 2-epsilon)n^2, for fixed epsilon>0, forces the complete certificate to tend to zero. The relation bound supplies the negative quadratic term and the other-embedding bound contributes only O(n). The threshold remains an additional unproved arithmetic proposition; none of these reference calculations estimates N d_K(b_n).

Independent exact checks now additionally verify, on seven bounded rational reference cases and all five original field cases, the Rodrigues coefficients, orthogonality, both endpoint identities, the Christoffel Wronskian, the exact Jacobi determinant ratio, both internal Loewner inequalities by positive rational LDL pivots, and the resulting determinant sandwich. These checks import no author bound implementation.
