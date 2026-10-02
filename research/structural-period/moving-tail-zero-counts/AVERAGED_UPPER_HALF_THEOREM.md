# Actual incomplete Jacobi tails: a prime-uniform recurrence bound and a weighted averaged theorem

2026-10-02. Status: proof submitted for independent review. The input is the exact cutoff and full content decomposition in the reviewed bounded-row and Jacobi-tail packages. No input files or remote repository were modified.

## 1. The claimed result and its exact scope

Fix an even integer M >= 6. Put h=M/2, r=phi(M)/2 and, for every m>=1,

    T_m=4hm+r,
    J_m(k)=max(0,ceil((k-r)/h)-m),
    f_e(m,p)=sum_{j=J_m(p)}^{3m} binom(3m,j)binom(4m+j-e,3m),  e=0,1.

For X>=2 define the nonnegative log-weighted counts

    Z_e(X)=sum_{m<=X} sum_{T_m/2<p<=T_m, p prime, p not dividing M}
                     1_{p divides f_e(m,p)} log p.

**Theorem A (weighted average).**

    Z_0(X)+Z_1(X)=O_M(X^(7/4)).                                  (1)

In particular, for tau_p(u)=min(v_p(u),2),

    sum_{m<=X} sum_{T_m/2<p<=T_m, p not dividing M}
       |tau_p(f_1(m,p))-tau_p(f_0(m,p))| log p = O_M(X^(7/4)).      (2)

Thus the second p-adic layer is included, without identifying it through an invalid mod-p² lift: each truncated valuation is at most twice its mod-p zero indicator. Replacing f_1 by 7f_1 changes (2) by a bounded quantity, because the single prime 7 appears in this moving upper-half interval for only finitely many m.

**Theorem B (prime-uniform swapped count).** For every sufficiently large prime p not dividing M, the number of m in the actual upper-half interval for p for which p divides f_e(m,p) is O_M(p/log p), uniformly in p. This follows from the same proof with logarithmic gap size. The power-saving average in (1) is stronger than what results from summing this primewise bound.

These statements concern an average over the actual m,p pairs, not a fixed-m estimate or an asymptotic density formula. They do not prove a probability 1/p law, a favorable sign, a winning order, or an infinite winning subsequence.

### Consequence for the reviewed arithmetic budget

For fixed direction q with U_q(1)!=0, outside the fixed primes dividing M, 7, or N(U_q(1)), the upper-half part of the actual denominator difference is

    F_top(m)=r sum_{T_m/2<p<=T_m}
       [tau_p(7f_1(m,p))-tau_p(f_0(m,p))] log p.

At the finite exceptional primes retain the actual all-branch denominator formula. Their contribution to the double sum over m is bounded. Consequently,

    sum_{m<=X}|F_top(m)|=O_{M,q}(X^(7/4)).                       (3)

If U_q(1)=0, this upper-half denominator contribution is identically zero. This uses no inference from q!=0 to U_q(1)!=0.

No primes dividing A or Z are discarded in this denominator statement. Those normalizer exceptions remain in the genuine numerator factor G_1/G_0. The full identity is still

    log[N(C_1)/N(C_0)]
      = log[N(G_1)/N(G_0)] + F_top(m) + F_lower(m) + R_m,
    |R_m| <= 2r(floor(sqrt(T_m))+omega(M))log T_m.

Here F_lower contains sqrt(T_m)<p<=T_m/2 with every residue-field branch and all circular weights. Neither F_lower nor G_1/G_0 is bounded by (1)-(3). The factor r in F_top sums every conjugate branch. Archimedean conjugate costs are unchanged and remain in the original absolute budget.

The reviewed signed full-budget new/old ratio remains

    [7s_*/(3m)](7/2)^(r-1) [N(C_0)/N(C_1)](1+o(1)).

Accordingly the row comparison still requires the entire content logarithm to exceed

    -log m + log[(7s_*/3)(7/2)^(r-1)] + o(1).

Neither the all-conjugate factor (7/2)^(r-1) nor any original absolute analytic cost is waived by (3).

For each epsilon>0, (3) implies

    #{m<=X: |F_top(m)|>epsilon m}=O_{M,q,epsilon}(X^(3/4)).        (4)

So F_top(m)/m tends to zero in natural density. Exceptional subsequences remain possible. This is not a no-go theorem for the original conjecture, or even for a rare successful content certificate. It also does not reach the -log m row-comparison threshold.

## 2. Reverse the finite sum without changing the cutoff

For a fixed prime p put

    a=a_p=ceil((p-r)/h).

The actual pairs m,p satisfy

    m in I_p(X) = [max(1,ceil((p-r)/(4h))),
                   min(X,ceil((2p-r)/(4h))-1)] intersect Z.      (5)

The strict upper endpoint in (5) comes from p>T_m/2; equality is not included. For all sufficiently large p, this interval satisfies m<a<=4m and has length O_M(p). Set k=m+j. The exact summand becomes

    t_e(m,k)=(3m+k-e)!/[(k-m)!(4m-k)!(k-e)!],
    f_e(m,a)=sum_{k>=a} t_e(m,k),                               (6)

where t_e has support m<=k<=4m. The original f_e(m,p) is f_e(m,a_p). All sums in (6) are finite.

Write a=(p+s-r)/h, where 0<=s<h is selected by p+s-r=0 modulo h. On each reduced residue class of p modulo h,

    a modulo p = kappa=(s-r)/h                                 (7)

is a fixed rational number. There are finitely many kappas. They satisfy kappa!=0 and kappa!=1: kappa=0 would force h|p, and kappa=1 would require s=h+r, impossible. Fixed small primes are harmless in all asserted bounds.

## 3. Exact order-two telescoping, including its boundary

The complete integer polynomial certificates are in telescoper_e0.json and telescoper_e1.json. Each gives three P_{e,i}(m) and a polynomial Q_e(m,k) of k-degree 6. They were produced by a 9-by-10 polynomial linear system, not by fitting numerical sequence values. Their defining identity, verified coefficientwise over Z[m,k], is

    (3m+k+1-e)(4m-k+8)Q_e(m,k+1) -(k-m)(k-e)Q_e(m,k)
      = sum_{i=0}^2 P_{e,i}(m)
          (3m+k+1-e)_(3i) (k-m)_(falling i)
          (4m-k+4i+1)_(8-4i).                               (8)

Here rising and falling factorials are explicitly finite products, including the empty product 1. Define

    D_8(m,k)=prod_{v=1}^8(4m-k+v),
    R_e(m,k)=(k-m)(k-e)Q_e(m,k)/D_8(m,k).

The telescoping term is most safely defined after canceling factorials:

    G_e(m,k)=Q_e(m,k)(3m+k-e)! /
             [(k-m-1)!(4m-k+8)!(k-e-1)!].                    (9)

As usual inverse factorials with a negative integer argument are zero. Thus G has finite support m+1<=k<=4m+8. This definition handles the apparent poles of R at shifted upper support endpoints. Equation (8) gives, including those endpoints,

    sum_{i=0}^2 P_{e,i}(m)t_e(m+i,k)
       =G_e(m,k+1)-G_e(m,k).

Summing k>=a yields the exact rational-integer identity

    sum_{i=0}^2 P_{e,i}(m)f_e(m+i,a)
       =-R_e(m,a)t_e(m,a).                                 (10)

No homogeneous-completion assumption has been made: the actual moving-cutoff source is retained.

For e=0, the P polynomials have degree 11; for e=1 they have degree 12. For both e their respective leading coefficients are

    (-515980800, -222902511200, 515980800).

Also deg_m Q_0=17, deg_m Q_1=18, and both leading m coefficients are the nonzero constant 125605249142400, independent of k. These exact facts follow directly from the certificate files.

The boundary quotient is

    t_e(m+1,a)/t_e(m,a)
       =g_e(m,a)
       =(a-m)prod_{v=1}^3(3m+a+v-e)/prod_{v=1}^4(4m-a+v).     (11)

## 4. A fixed rational transfer matrix and a nonzero actual state

Put

    B_e(m,a)=-R_e(m,a)/P_{e,2}(m),
    b_e(m,a)=B_e(m,a)t_e(m,a),
    rho_e(m,a)=B_e(m+1,a)g_e(m,a)/B_e(m,a),
    v_e(m,a)=(f_e(m,a), f_e(m+1,a), b_e(m,a))^t.

Then (10)-(11) give

    v_e(m+1,a)=A_e(m,a)v_e(m,a),
    A_e(m,a) = [[0,1,0],
                [-P_{e,0}/P_{e,2},-P_{e,1}/P_{e,2},1],
                [0,0,rho_e(m,a)]].                         (12)

After reduction modulo p, (7) replaces A_e(m,a_p) by the fixed rational matrix A_{e,kappa}(m)=A_e(m,kappa). Coefficient denominators introduce only a fixed finite set of primes.

For kappa!=e, B_e(m,kappa) is a nonzero rational function and is a nonzero constant times m^(-1)(1+O(1/m)). Therefore

    lim_{m->infinity} A_{e,kappa}(m)
      =A_inf=[[0,1,0],[1,186623/432,1],[0,0,-27/256]].         (13)

The eigenvalues are

    lambda_1=432, lambda_2=-1/432, lambda_3=-27/256.           (14)

They are distinct and all are visible through the first coordinate. Indeed eigenvectors may be chosen as (1,lambda_i,0)^t for i=1,2, and

    (1,lambda_3,lambda_3^2-(186623/432)lambda_3-1)^t

for i=3; the last coordinate is nonzero.

It remains essential to establish that the actual state is nonzero modulo p. On I_p(X),

    m <= p/(2h)+O_M(1),  a=p/h+O_M(1),
    3m+a-e <= 5p/(2h)+O_M(1) <=5p/6+O_M(1)<p.

All denominator factorial arguments in t_e(m,a) lie in [0,p-1] too. Hence t_e(m,a) is a p-adic unit for sufficiently large p. The rational function B_e(m,kappa) has a fixed nonzero numerator. After excluding its O_M(1) zero/pole residue positions and a fixed finite set of primes, b_e(m,a) is nonzero modulo p. Thus v_e(m,a) cannot be the zero state, independently of what the two tail values happen to be. This is the step that an arbitrary recurrence or positivity statement would not supply.

The interval in (5) lies within [1,p-1] for sufficiently large p, so its starting positions are distinct residues. Endpoint margins of a fixed number of positions are harmless.

## 5. Uniform short-gap determinant lemma, with certified coefficient size

We supply the full elementary argument instead of invoking Weil, Deligne, a fixed-degree family that has not been constructed, or a heuristic random-residue law.

Fix one of the finitely many matrices A=A_{e,kappa}. Choose a common denominator representation

    A(x)=N(x)/D(x),

where D is a nonzero integer polynomial, N is a 3-by-3 integer polynomial matrix, deg D=d, and deg N_ij<=d. The latter follows because A has a finite limit at infinity. If d_0 is the leading coefficient of D, the leading matrix coefficient of N is d_0 A_inf.

For j>=0 let

    Phi_j(x)=A(x+j-1)...A(x),  Phi_0=I,
    ell=(1,0,0).

For 1<=a<b<=H consider

    Delta_{a,b}(x)=det[ell; ell Phi_{2a}(x); ell Phi_{2b}(x)].

Its limit is det[ell; ell A_inf^(2a); ell A_inf^(2b)]. Diagonalizing (13) shows that this is a fixed nonzero rational factor times

    det[[1,1,1],
        [mu_1^a,mu_2^a,mu_3^a],
        [mu_1^b,mu_2^b,mu_3^b]],
    (mu_1,mu_2,mu_3)=(432^2,432^-2,(27/256)^2).              (15)

These are distinct positive real numbers. If (15) were zero, a nonzero polynomial c_0+c_1 X^a+c_2 X^b would have three distinct positive roots, contradicting Descartes' rule of signs. Thus the determinant is nonzero over Q for every a,b.

This real-variable argument alone says nothing about reduction modulo p. To make that reduction uniform, define the explicit integer polynomial

    F_{a,b}(x)=
      [prod_{j=0}^{2a-1}D(x+j)] [prod_{j=0}^{2b-1}D(x+j)]
      Delta_{a,b}(x).                                      (16)

Multiplying the corresponding rows shows directly that F is an integer polynomial of degree at most 2d(a+b)<=4dH. Its coefficient at degree 2d(a+b) is the nonzero integer

    c_{a,b}=d_0^(2a+2b) det[ell;ell A_inf^(2a);ell A_inf^(2b)]. (17)

In particular it is a certified nonzero coefficient, not a generic coefficient-height assertion. Let K=max(1,||A_inf||_infinity), where ||.||_infinity is the standard induced maximum-row-sum matrix norm. The determinant expansion gives

    1 <= |c_{a,b}| <= 6 (max(1,|d_0|) K)^(2a+2b),
    log|c_{a,b}| <= log6+4H log(max(1,|d_0|)K)=O_M(H).       (18)

Lower polynomial coefficients may have log-height O(H log H); the proof does not require them to be smaller.

Let E_0 be a fixed nonzero integer divisible by all rational coefficient-denominator primes and by the leading coefficients of every chosen D and every numerator and denominator of B_e(m,kappa) after clearing rational coefficients. Thus no prime outside E_0 makes one of those polynomials identically zero modulo p. Let E_H be a nonzero integer containing E_0 and the product of every c_{a,b} for the finitely many (e,kappa) and 1<=a<b<=H. Then

    log|E_H|=O_M(H^3),
    sum_{p|E_H}log p <= log|E_H|=O_M(H^3).                 (19)

For p not dividing E_H every F_{a,b} is nonzero modulo p and has at most O_M(H) roots. This explicitly handles primes where the determinant would otherwise reduce identically to zero.

Partition each parity class of I_p(X) into blocks of H consecutive parity positions. Discard any block whose real span meets a zero/pole residue of D or B, and discard the fixed endpoint margins. There are O_M(1) singular positions, so this costs O_M(H) positions. Transfers within a remaining block are well-defined and each starting state is nonzero.

If a remaining block has z zeros of f_e, each of its first z-2 zeros is the start of a triple of successive zeros with parity gaps a,b satisfying 1<=a<b<=H. The three evaluation rows kill the same nonzero state, so Delta_{a,b}(m)=0 and therefore F_{a,b}(m)=0. Charge each such starting position once. Across all blocks there are O(H^2) gap patterns, each with O_M(H) possible starting residues. At most two zeros per block remain uncharged. Hence

    N_{e,p}(X) := #{m in I_p(X):p divides f_e(m,a_p)}
        <= C_M(p/H+H^3),                 p not dividing E_H. (20)

This proves a concrete zero bound; it is not only a representation.

For Theorem B, choose H=c_M log p with sufficiently small fixed c_M>0. Equation (18) makes every nonzero |c_{a,b}|<p for large p, so none can be divisible by p. Fixed exceptional primes have already been removed. Formula (20) gives O_M(p/log p).

## 6. Sum over primes and retain log p

Fix a dyadic block P<p<=2P and take H=max(2,floor(P^(1/4))). For good primes, (20) and the elementary Chebyshev bound theta(2P)=sum_{p<=2P}log p=O(P) give

    sum_{P<p<=2P, p not dividing E_H} N_{e,p}(X)log p
      =O_M(P^2/H + P H^3).

For bad primes use only the trivial N_{e,p}(X)=O_M(P), together with (19):

    sum_{P<p<=2P, p dividing E_H} N_{e,p}(X)log p
      <= O_M(P) sum_{p|E_H}log p = O_M(P H^3).

Thus the whole dyadic block contributes O_M(P^(7/4)). Reversing the finite m,p sum is exact; its largest p is at most 4hX+r. A geometric sum over dyadic blocks proves (1). The elementary bound

    |tau_p(u)-tau_p(v)| <= 2(1_{p|u}+1_{p|v})

proves (2), and the reviewed all-branch denominator identity proves (3). Markov's inequality on dyadic m intervals proves (4).

## 7. The explicit conductor-12 test

For M=12, h=6,r=2, the two residue classes give

    p=1 mod6: a=(p-1)/6, kappa=-1/6;
    p=5 mod6: a=(p+1)/6, kappa=+1/6.

The interval is precisely

    ceil((p-2)/24) <= m <= ceil((2p-2)/24)-1.

Both rational matrices therefore come from the same exact telescopers with a=+/-1/6, and both have the same limiting eigenvalues (14). The previously reviewed examples m=7,p=137 and m=24,p=359 still have opposite local signs. The present averaged theorem is compatible with both; it does not select a sign or erase either example. A finite numerical scan is used only to replay identities and implementation details.

## 8. What did not work, and what is still unproved

1. Lucas/Kummer information alone controls valuations of individual summands, not cancellation in their sum. Here it is used only to certify that the actual boundary source is a unit. For M>=6 no carry occurs in that boundary factorial ratio throughout the upper-half interval.
2. Complete matched hypergeometric sums still have the previously proved second unit block. This proof never completes the incomplete tail.
3. The inhomogeneous cutoff is retained exactly in (10) and is essential to prove that the actual state is nonzero. Its contribution is not set to zero or inferred from ordinarity.
4. The finite-field Greene representation is not lifted to mod p². Second-layer truncated valuations are bounded by their first-layer supports; deeper exact valuations are not claimed.
5. Treating m as a parameter in an interpolating polynomial of degree O(p), or the long cutoff as a fixed-complexity trace function, would not give the needed estimate. The new bounded-order rational transfer matrix is constructed explicitly. The only growing polynomials used in root counting have certified degree O(H), and their bad-prime leading coefficients are charged in (19).
6. The unproved remaining estimate is still a bound at the appropriate signed scale for

       log[N(G_1)/N(G_0)] + F_lower(m) + R_m + F_top(m),

   sufficient to exceed -log m plus the fixed row-comparison constant, and then any stronger gain required by the full absolute analytic budget. Formula (3) supplies no sign and cannot pay those other costs.
7. M=4 is excluded from Theorems A-B: it has a positive-length cell of forced divisibility of both raw tails. An optional normalized-layer extension is recorded separately in the early report and is not needed for the theorem reviewed here.

## 9. Primary-source checks and verification

- Doron Zeilberger, “A fast algorithm for proving terminating hypergeometric identities,” Discrete Mathematics 80 (1990), 207-211, especially the rational telescoping identity on pp.208-209: https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y1990_p207.pdf . This supplies the established method; every certificate used here is given and directly checked, so no unverified existence or minimal-order claim is imported.
- M. Z. Garaev, F. Luca and I. E. Shparlinski, “Exponential sums and congruences with factorials,” original paper: https://arxiv.org/pdf/math/0403424 . Its factorial-congruence bounds are not applied to this incomplete family. The present gap/root argument and bad-prime charge are proved above rather than asserted as a corollary of that paper.
- John Greene, “Hypergeometric functions over finite fields,” original paper: https://www.d.umn.edu/~jgreene/papers/Hypergeometric_Trans.pdf . The earlier representation remains valid only at its stated reduction level. No zero-density theorem is attributed to it.

All three primary sources were opened and inspected for this pass. No Weil/Deligne estimate is invoked. The only prime-distribution input is the elementary Chebyshev upper bound, for which a proof follows from log binom(2n,n)<=2n log2: theta(2n)-theta(n)<=2n log2; dyadic summation gives theta(x)=O(x).

The script check_telescoper.py proves (8) by exact polynomial expansion over Z[m,k] and verifies 1,386 integer-tail instances of (10), 1,220 exact boundary-ratio checks, and 10 source-limit specializations. The companion modular checker passed 50,334 boundary-unit checks, 50,056 state transitions, 27,068 exact interval checks, 25,167 p² support-dominance checks, 4,284 finite transfer checks, 105 limiting determinants, and both reviewed opposite-sign examples. The asymptotic counting result rests on Sections 2-6, not on the finite replay.
