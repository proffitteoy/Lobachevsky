# Actual odd two-prime injectivity from an even multiplicative order

2026-10-02. Independently audited theorem. This proof retains the complete cotangent distribution operator and its exact face coupling.

## Theorem

Let p,r be distinct odd primes. If the multiplicative order of r modulo p is even, or the multiplicative order of p modulo r is even, then the actual local coefficient T_M is rationally injective on admitted primitive directions for

M=pr and M=2pr.

In particular this holds whenever at least one of the Legendre symbols (r/p),(p/r) is -1; it therefore holds for every pair p,r both congruent to 3 modulo 4, by quadratic reciprocity.

The condition is sufficient, not necessary. Pairs with both orders odd, such as (3,13), (5,11), and (7,37), are not settled by this theorem. Positive prime exponents beyond the squarefree case are not asserted here.

## 1. The exact face variables

Write N=pr and let V_n^- be the rational odd functions on Z/nZ. On V_N^- let B_N be cyclic convolution with

w(X)=X^-5(X^2-1)^4(X^2+1).

This operator is invertible because w has no nontrivial odd-order root as a zero. The accepted odd-modulus reduction says that an actual kernel vector is an odd unit-supported Q with

pi_U R_N B_N Q=0,
R_N=(I-P_p/p)^(-1)(I-P_r/r)^(-1).

Set H=B_NQ and f=R_NH. Then f vanishes on units. Since N=pr and f is odd, its two nonunit faces are disjoint away from their common zero, where f vanishes. Define

F_p(a)=f(pa), a mod r,
F_r(b)=f(rb), b mod p.

Let i_p:V_r^- ->V_N^- denote insertion at multiples of p:

(i_pF)(j)=F(j/p) if p|j, and zero otherwise.

Let L_rF be the r-periodic lift, (L_rF)(j)=F(j mod r). Define i_r,L_p analogously. Directly expanding the full inverse resolvent gives

H=i_pF_p+i_rF_r-(1/p)L_rF_p-(1/r)L_pF_r.             (2)

In particular the cross terms vanish for an exact reason: P_p i_rF_r=P_r i_pF_p=P_pr f=0, since each is evaluated only at the common origin. This step is specific to squarefree pr.

## 2. Canceling the Green inverse by an integral stencil

Put

G_p=B_r^(-1)F_p,  G_r=B_p^(-1)F_r.

For an odd positive integer s let S_s(Z)=1+Z+...+Z^(s-1), and define

W_s(X)=w(X^s)/w(X)
      =X^(-5(s-1)) S_s(X^2)^3 S_s(X^4).              (3)

The second identity follows from

S_s(t)(1+t^s)/(1+t)=S_s(t^2),

valid for odd s. Thus W_s is a symmetric Laurent polynomial with nonnegative integer coefficients, supported at even exponents between -5(s-1) and 5(s-1). Its total coefficient sum is s^4.

The exact cancellation is

B_N^(-1) i_p B_r = W_p(E_N) i_p.                    (4)

More explicitly, i_p B_r=w(E_N^p)i_p=w(E_N)W_p(E_N)i_p, which proves (4) without reducing an inverse modulo a prime. Also B_N^(-1)L_r=L_rB_r^(-1). Consequently (2) gives

Q=W_p(E_N)i_pG_p+W_r(E_N)i_rG_r
       -(1/p)L_rG_p-(1/r)L_pG_r.                    (5)

All rational inverses used to derive this identity are over characteristic zero. The resulting stencils have integer coefficients.

## 3. The integral coupled matrix

Restrict (5) to the p-face j=pa and multiply by p. On that face, L_rG_p becomes sigma_pG_p, where

(sigma_pG_p)(a)=G_p(pa mod r),

whereas L_pG_r is zero because it evaluates the odd function G_r at 0. Similarly restrict the r-face and multiply by r. The primitive-support requirement Q=0 on both faces is therefore the integer block system

[p A_pp-sigma_p       p A_pr          ] [G_p] = 0,
[r A_rp              r A_rr-sigma_r   ] [G_r]

where

A_ab=restriction_to_a_face W_b(E_N) i_b.             (6)

Use the standard integral odd basis e_j-e_(-j) in each face space. Every A_ab is an integer matrix. Modulo p, the matrix in (6) is block lower triangular. Its upper-left block is -sigma_p, an invertible signed permutation matrix. Hence its determinant is nonzero modulo p if and only if

r A_rr-sigma_r                                      (7)

is nonsingular over F_p.

## 4. A polynomial-degree filtration proves nonsingularity

The operator A_rr on functions on Z/pZ is a symmetric cyclic convolution. If W_r(X)=sum_s c_s X^s, its cyclic convolution coefficients are obtained from the terms r|s, with displacement s/r modulo p. Their sum is

sum_(r|s)c_s=r^3.                                   (8)

To verify (8), reduce W_r modulo X^r-1. At every nontrivial r-th root z, S_r(z^2)=0, since r is odd, whereas W_r(1)=r^4. Fourier inversion on Z/rZ therefore gives equal coefficient sums r^3 in every residue class modulo r. In particular the zero class gives (8).

Over F_p, every odd function on Z/pZ has a unique expression as a linear combination of

x, x^3, x^5, ..., x^(p-2).

A symmetric cyclic convolution preserves each odd polynomial-degree filtration. On every degree-j associated graded piece it acts by the sum of its coefficients, because translating x^j does not change its leading coefficient. It follows from (8) that r A_rr has diagonal r^4 in this ordered monomial basis. Meanwhile

sigma_r x^j=(rx)^j=r^j x^j.

Thus (7) is triangular and has exact determinant

det_(F_p)(r A_rr-sigma_r)
     =product_(j=1,3,...,p-2)(r^4-r^j).              (9)

If ord_p(r) is even, none of these factors vanishes: r^4=r^j would imply r^(4-j)=1, but 4-j is odd and cannot be divisible by an even order. Therefore (7), and then the full integer block matrix (6), has nonzero determinant modulo p. The matrix is consequently nonsingular over Q.

Hence G_p=G_r=0, so f=0, H=0, and Q=0. This proves injectivity at M=pr. Exchanging p and r proves the alternative order condition. The audited odd-to-double implication gives M=2pr.

## 5. Why this is a genuine coupling argument

The finite-field step is applied only to the integral matrix (6), after the characteristic-zero Green inverses have been canceled by (3)-(5). It does not assume B_p is invertible modulo p; indeed it need not be.

The top-right block vanishes modulo p because of its exact coefficient p, and the upper-left block reduces to the actual permutation -sigma_p. These relative coefficients are fixed by the full resolvent. Dropping the coupling or replacing the two nonunit faces by arbitrary defects would destroy this argument.

The companion checker constructs the exact integer blocks from W_p,W_r and verifies the modular determinant formula for sample prime pairs, including both covered and uncovered pairs. Its finite checks are implementation regressions; Sections 1-4 supply the uniform proof.

## Scope

This is an actual local-coefficient nonvanishing theorem for new infinite mixed-prime families. It is not the original Milnor/Lobachevsky independence conjecture, does not compute any global connection coefficient, and has no asserted CDT consequence. The original global problem remains separate.
