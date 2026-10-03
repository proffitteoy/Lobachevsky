# Independent audit: positive-reference Gram certificate

Date: 2026-10-03. Verdict: **PASS**. The new bounds and the claimed relative asymptotic improvement are valid for the stated fixed-​M, fixed-​q, m=0 family, conditional on the inherited published construction. They do not establish a winning norm budget or Milnor rational-angle independence.

## Reviewed snapshot and provenance

Reviewed report: `POSITIVE_REFERENCE_GRAM_CERTIFICATE_ZH.md`. SHA-256: `feea4f132e6f0a1509b8e2d37cde024dfafd2166dc2907b36565f7b21e2d9a10`. Its SHA-256 and the SHA-256/Git-blob hashes of both reviewed checkers, both result JSONs and all three published source files are recorded in `independent_audit_results.json`. The independent checker verifies that none changed during the run. The published input commit is `e9b60363cec45ff4c9b6d1b6e7bf1ea6f6bda0e3`; the pinned source hashes are recorded. This audit verifies the exact supplied bytes and the mathematics.

No reviewed construction, bound, field, determinant or ideal-cost implementation is imported. The new checker constructs the tested density directly from two elementary quadratic fractions, uses its own quadratic-field arithmetic and generating-series recurrence, expands the entire transformed polynomial basis directly, and computes exact determinants and ideals. SymPy is used only for generic polynomial inversion, rational matrix operations and Hermite normal form. This is an independent bounded check, not a replacement for the general analytic proof.

## 1. Uniform density and period bounds

For an embedding represented by a primitive residue b, the quadratic angles remain primitive M-th root angles. Since M is even, the distance to an integer multiple of pi is at least 2 pi/M. On the half-plane cos(theta)>=0, the minimum of 1-2t cos(theta)+t² is sin²(theta)>=sin²(2 pi/M)>=16/M². If cos(theta)<0, the denominator is at least 1, and 1>=16/M². This includes M=4.

The embedding of u_a is sin(ab theta_0)/sin(b theta_0); consequently its absolute value is at most M/4. Thus every quadratic summand contributes at most M³/64 in absolute value and |sigma G_q|<=M³||q||_1/64. The published coefficient norm Z_* bounds |sigma Z(t)| on [0,1], uniformly in the embeddings. Multiplying proves rho<=A. Its lower bound rho>=0 uses the inherited R²S/D representation and all-embedding S>=1. Z itself need not be positive, so it is important that the proof uses |Z||G| for the upper bound.

For completeness, the claimed |Xi_sigma|<=hQ follows from |U_sigma(k)|<=MQ/4 and sum(k>=1)k^-2<2, with h=M/2. Each conjugate period is defined by its own convergent series; applying field automorphisms to an unknown period is unnecessary and would not be legitimate.

## 2. Indefinite perturbation and determinant bound

H is strictly positive definite, and the true weighted Gram matrix satisfies 0<T_sigma<=A H. In the reference metric, F=H^-1/2 T_sigma H^-1/2 has operator norm at most A. The perturbation P=lambda Xi_sigma H^-1/2 U J U^T H^-1/2 has rank at most s and norm at most lambda hQ Theta because J is orthogonal and ||H^-1/2 U||²<=tr(U^T H^-1 U).

On the kernel of P, of dimension at least N-s, ||(F-P)v||=||Fv||<=A||v||. The singular-value min-max principle therefore bounds the bottom N-s singular values by A; the remaining s are bounded by A+lambda hQ Theta. This argument is valid for indefinite E. It does not assume positivity of the algebraic matrix A^0 in other embeddings. Multiplication of all singular values, followed by restoration of det H, proves C_new exactly as stated.

At the designated embedding under the single relation Xi_q=0, A^0=T, so determinant monotonicity gives B_new. There is no unjustified assertion that other periods vanish.

## 3. Cauchy formulas and Theta

The determinant and inverse formulas are correct. The comparison |(C_n^-1)ij|<=M² |(H_1^-1)ij| follows directly after writing C_n=M^-1 H_(1/M): each of the two product ratios is at most 1, and the final denominator ratio is at most M.

The shifted Legendre expansion of H_1^-1 bounds every inverse entry by d(2n+1)rho^(2n). There are at most d^4 contributions to Theta, yielding the report's explicit M^4 d^6(2n+1)^2 rho^(4n) upper bound.

For the lower bound, all terms with i-j=k-l have positive sign, since i+k+j+l is even. In particular Theta>=(C_n^-1)ii². Stirling applied to the inverse diagonal at i nearest to n/sqrt(2) gives log(C_n^-1)ii=2n log rho+O_M(log n), proving log Theta=4n log rho+O_M(log n).

**Clarification resolved during review:** the original snapshot said only “take i/n tending to 1/sqrt(2).” The author has amended this to take a nearest integer to n/sqrt(2), which supplies the stated O(log n) error. The current pinned report contains the corrected choice.

## 4. Genuine asymptotic comparison

The Cauchy product gives log det C_n=-2(log 2)d²+O_M(d), and hence log det H_n=-4(log 2)d³+O_M(d²). The old Hadamard factor is especially simple here: N=d², so sqrt(N^N)=d^N is already an integer and the ceiling makes no difference. Its logarithm is -4(log 2)d³+d² log d+O(d²).

Because A/(MQZ_*)=M²/64 is fixed, log(B_new/B_old)=-d² log d+O_(M,q)(d²). The old and new period penalties each have logarithm 8(log rho)n²+O_(M,q)(n log n). For the old truncated binomial sum this follows by isolating its top term, whose ratio parameter grows like rho^(4n); the binomial coefficient contributes only O(n log n). Thus the two penalties differ only by O(n log n), and the claimed -r d² log d+O_(M,q)(d²) improvement in the complete certificate follows.

This improvement is genuine for the precise published B_old,C_old being compared. It does not assert that no other old-family bound could be sharper, and it does not imply that Q_new<1 eventually.

## 5. Arithmetic accounting and Pascal formulas

The derivation keeps the same field, lambda, Z_*, Gamma, Delta and exact fractional ideal I=(Gamma,Delta). For nonzero Gamma, (Gamma) is contained in I, giving |Norm Gamma|>=NI; consequently the certificate B C^(r-1)/NI uses the correct norm cost. No separate Delta bound is needed for this full-Gram certificate.

The finite-difference formulas (13) and (14) are correct. Each one-dimensional beta integral contributes M^i i! divided by the indicated arithmetic-progression denominator, and the internal mixed degrees give the stated binomial ratios after scaling. The whole integer basis change is unimodular. The product of squared internal row factors is exactly V_n. Both Gamma and Delta therefore scale by V_n, and NI scales by V_n^r. Simultaneously dividing both analytic bounds by V_n leaves the entire certificate unchanged. No free scaling gain occurs.

The finite-prime cutoff statement is consistent with the actual finite moment denominators. Outside the cutoff there is no new denominator cost; positive common factors remain legitimate credits. The report correctly makes no all-order estimate for the remaining ideal cost. This audit reproduces the complete ideal norm in the five examples, but does not separately reprove every inherited local Smith-profile theorem.

## 6. Independent exact results

The checker `independent_audit.py` and its result file `independent_audit_results.json` pass:

- Seven small rational Cauchy/inverse/rank/Theta cases, at M=4,6,8,10,12,18,30
- All five reported original-field cases: (M,n)=(8,1),(8,2),(8,3),(12,1),(12,2), q=(1,-2)
- All 450 full-matrix Pascal/Cauchy element equalities
- Both full and internal determinant identities, including n=3
- Every reported exact reference determinant, Theta, density bound, B_new and C_new
- C_new against Gamma in both real embeddings, by exact quadratic signs
- Exact joint ideal norms, exact V_n cost invariance, and all reported certificate ratios

The five log(Q_new/Q_old) values are respectively -17.6471397082, -60.4082948398, -130.0884310795, -14.7577824758, -54.4567625444. All five new certificates remain greater than 1. The conditional relation bound is verified by its general proof, not by asserting the unknown relation in these examples.

## Scope boundary

Inherited: the original all-conductor Bezout regularization, moment decomposition, hyperbola basis, Gamma/Delta nonvanishing under the stated hypotheses, and the norm-ideal criterion. New and accepted: the positive-reference determinant bounds, their genuine comparison with the recorded old bound, the explicit Cauchy/Theta estimates, and the synchronous Pascal scaling identities. The all-order finite-place estimate needed for the original conjecture remains unproved.
