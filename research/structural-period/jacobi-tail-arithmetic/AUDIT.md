# Independent audit of the Jacobi-tail identities

Date: 2026-10-02

Reviewed manuscript: `ACTUAL_JACOBI_TAILS.md`, SHA-256
`0b99401bbfb818016bbc3b3992c2a548875ec3883d7d19cf81a43b426e80e825`.

## Verdict

Sections 3–5 are mathematically correct under their stated hypotheses. No required correction was found. The arguments establish representations and the stated obstructions, not a zero-distribution theorem, an infinite winning subsequence, or a proof of Milnor's conjecture.

## Direct checks of the proofs

- **Teichmüller extraction (3.1).** The exponent differences lie in `[-n,n]`, so `Q-1>n` eliminates every nonzero multiple of the group order. For any nonzero difference, a suitable Teichmüller unit has that power unequal to 1 modulo p; its difference from 1 is therefore invertible modulo p². The power sum consequently vanishes in the unramified ring modulo p², not merely modulo p. The formula covers `J=0` and `J=n`. The choice `Q=p²` is valid throughout `p²>T`, since `T>=8m+1>n+1`.

- **Finite-field Euler identity (4.1).** Under `Q>4m+1-e`, the t-degree is at most `Q+4m-e-1<2(Q-1)` and the least t-degree is positive. Thus only t-degree `Q-1` contributes. Writing `k=m+j-e` and using `(1+X)^Q=1+X^Q` proves the binomial congruence coefficientwise for every prime power Q, even when factorial division would be invalid. The signs yield exactly the displayed polynomial. At `Q=4m+1,e=0`, the only extra contribution is `+X^n` in the Euler expression, so the stated subtraction of `X^n` is correct.

- **Greene combination (4.4).** Greene's Definition 3.5 gives the exact prefactor `B_e C_e(-1)=(-1)^m`; hence `P_e(u)=-Q*2F1(A,B_e;C_e;-u)` after reduction for `u!=0`. Theorem 3.13 pairs the added upper `omega^s` with lower `omega^(s-1)` and supplies the outer factor `-1/Q`. Multiplying before reduction gives `D_e(s)=Q²G_e(s)`. Fourier extraction uses `(Q-1)^(-1)=-1` in characteristic p, and `u=1` supplies exactly the boundary term `(n-J+1)QH_e`. No endpoint is lost when `J=0` or `J=n`. Trivial or coinciding characters need no extra delta term because the untransformed Euler definitions hold for them, with all characters zero at 0.

- **Second unit block (5.1)–(5.3).** For `p>7m+1` and `1<=J<n`, the four unique divisible factors occur at indices `N,p-a,p-d,p-c`, each with valuation exactly one. Their order is `N<p-a<p-d<=p-c`. The valuation is therefore zero precisely on `0<=k<=N` and `p-J<=k<=p-1`, and positive between these blocks. This includes the possible coincidence `p-d=p-c` when `m=e=1`. The prefactor `c_e(J)` is a p-adic unit. The exclusion of `J=n` is necessary because the upper parameter then vanishes literally; `J=0` is outside the stated lemma as well.

The classical identity and boundary-source equation in Section 2 also pass direct coefficient-ratio inspection.

## Computational cross-checks

Both supplied checkers were rerun successfully. Their counts include 346 prime-field Euler checks, 1,384 prime-field mod-p² Fourier checks, 34,932 term-valuation checks, 106 quadratic-extension mod-p² Fourier checks, and 106 quadratic-extension Greene-tail checks. These are implementation checks, not substitutes for the proofs above.

An additional direct recomputation confirms the reported `m=7,p=137,J=16,e=0` failed lift: the actual tail is 16851, while the lifted Greene expression is 14659 modulo 18769. Their difference is 2192, or `16p`, and is nonzero modulo p². The `m=1,p=11,J=2` examples also agree with the checker.

## Limits of this audit

The strict size hypotheses, character ordering, zero-at-zero convention, and clearing of Q denominators before reduction are essential. In particular, (4.4) is only a mod-p identity and does not determine the second divisibility layer. This review verifies the specified identities and obstructions; it does not independently certify the entire literature survey or the preceding bounded-row construction.

Primary normalization source: John Greene, [Hypergeometric functions over finite fields](https://www.d.umn.edu/~jgreene/papers/Hypergeometric_Trans.pdf), Definition 3.5 and Theorem 3.13.
