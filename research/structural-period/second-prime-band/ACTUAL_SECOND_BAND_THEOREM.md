# Actual two-cutoff denominator differences in the second prime band

2026-10-02. Status: independently reviewed; the corrected theorem and confluent lemma passed the separate mathematical audit. Input: the independently reviewed upper-half theorem and polynomial certificates published at Lobachevsky commit `ab5e8b301e9723e39e7c3a5df06c6c931c08c9b4`, and the reviewed bounded-row-content and Jacobi-tail arithmetic packages. No claim about the original Milnor conjecture is made.

## 1. Result, weights, and exact scope

Fix an even integer M>=10 and an integer direction q. Put h=M/2, r=phi(M)/2, T_m=4hm+r, and

    a_t(p)=ceil((tp-r)/h),  t=1,2,
    f_e(m,a)=sum_{j=max(0,a-m)}^{3m} binom(3m,j)binom(4m+j-e,3m), e=0,1.

Let K=Q(zeta_M+zeta_M^-1), and retain the original circular weights U_q(t). Set

    A=4U_q(1), B=U_q(2),
    W_e(m,p)=A f_e(m,a_1(p))+B f_e(m,a_2(p)).

For a prime ideal P above p not dividing M, use the unramified normalization v_P(p)=1 and tau_P(z)=min(v_P(z),2), including tau_P(0)=2. Define the actual nonnegative weighted denominator-difference cost

    D_2(X)=sum_{m<=X} sum_{T_m/3<p<=T_m/2, p prime, p not dividing M}
             sum_{P|p} |tau_P(7W_1(m,p))-tau_P(W_0(m,p))| log N(P).

**Theorem (independently reviewed).** For fixed M and q,

    D_2(X)=O_(M,q)(X^(9/5)).                                      (1)

If exactly one of A,B is nonzero, the sharper exponent 7/4 is valid. If both vanish, D_2(X)=0 identically. More explicitly, let

    Delta_q=product_{C in {A,B}, C!=0} |N_(K/Q)(C)|,
    E_q(X)=sum_{p|Delta_q, p<=2hX+r/2} min(X,p) log p,

with empty product 1. There is a constant depending only on M such that

    D_2(X)<=C_M [X^(9/5)+E_q(X)].                                (2)

For a single nonzero weight replace 9/5 by 7/4. In particular,

    E_q(X)<=min(X log Delta_q, sum_{p|Delta_q}p log p).

Thus coefficient-norm exceptions and their q-dependent cost are explicit, not silently discarded. A potentially stronger branchwise normalization is unnecessary for (1)-(2).

Provided (A,B)!=(0,0), for each sufficiently large prime outside the fixed coefficient-norm exceptions, in each residue-field branch, the zero count of each W_e in the swapped actual interval is O_M(p/log p). This is a statement about the actual two-cutoff combination; the two individual tail zero counts would not control cancellations in it.

### Why this is the actual denominator difference

In this band floor(T_m/p)=2 and p^2>T_m (indeed the band primes are at least 7 for M>=10, m>=1). The reviewed exact local sums are

    S_0=U_q(p)f_0(m,a_1)+U_q(2p)f_0(m,a_2)/4,
    S_1=7[U_q(p)f_1(m,a_1)+U_q(2p)f_1(m,a_2)/4].

For p not dividing M,

    U_q(pt)=u_p sigma_p(U_q(t)),
    u_p=(zeta_M^p-zeta_M^-p)/(zeta_M-zeta_M^-1) in O_K^*.

Therefore S_0=u_p sigma_p(W_0)/4 and S_1=7u_p sigma_p(W_1)/4. The integer tails are fixed by sigma_p; the factor 4 and u_p are units. The Galois automorphism permutes primes above p preserving residue degrees, so the all-branch absolute sum in D_2 is exactly the corresponding sum for the actual S_i. In particular no branch or circular coefficient has been omitted.

Let F_2(m) be the signed second-band term in the reviewed denominator decomposition. Then

    sum_{m<=X}|F_2(m)|<=D_2(X)=O_(M,q)(X^(9/5)).                  (3)

This concerns true denominators even when p divides the normalizers A_old or Z_old; their genuine numerator cancellation remains in G_1/G_0. The letter A used for the circular coefficient above is not the old normalizer A_old.

If A=B=0 then S_0=S_1=0 exactly, so both truncated valuations equal 2 and their difference is zero. An unweighted zero count would be maximal in this case and is not the theorem. If exactly one weight is nonzero, only its own cutoff is retained. An actual nonzero-direction example is M=18 with coefficients (1,-1,1) indexed by a=(1,5,7): both U_q(1) and U_q(2) vanish. Indeed theta=zeta_18+zeta_18^-1 satisfies theta^3-3theta-1=0, and the corresponding sine-ratio polynomials reduce to zero for t=1,2. Thus the both-zero case is not merely the formally excluded zero direction; a universal raw W_e zero-count claim really is false.

## 2. Exact swapped interval and both boundary units

Reversing the finite m,p sum gives precisely

    I_p(X)=[max(1,ceil((2p-r)/(4h))),
            min(X,ceil((3p-r)/(4h))-1)] intersect Z.             (4)

The lower endpoint includes 2p=T_m; the upper endpoint excludes 3p=T_m. No equality has changed sides. For sufficiently large p, every m in (4) satisfies

    m<a_1<a_2<=4m,
    m<=3p/(4h)+O_M(1),  a_t=tp/h+O_M(1).

The inequalities a_t<=4m follow already from 2p<=T_m. The strict lower-cutoff inequalities follow with a positive linear margin. For e=0,1, the exact boundary term is

    t_e(m,a)=(3m+a-e)!/[(a-m)!(4m-a)!(a-e)!].                   (5)

For both actual a_t, all arguments are nonnegative, and the largest numerator argument satisfies

    3m+a_t-e<=17p/(4h)+O_M(1)<=17p/20+O_M(1)<p.                (6)

Each denominator argument is no larger than the numerator argument. Thus both t_e(m,a_t) are p-adic units, uniformly once p exceeds an M-dependent constant. The full interval lies within [1,p-1], so distinct positions are distinct residues modulo p. Any bounded endpoint margins needed for shifted recurrences cost only O_M(1) positions.

For each reduced residue class of p modulo h, choose 0<=s_t<h with tp+s_t-r=0 modulo h. Then

    a_t=(tp+s_t-r)/h,  a_t mod p=kappa_t=(s_t-r)/h.             (7)

The two rational parameters are fixed on the residue class. They obey kappa_t!=0,1 and kappa_1!=kappa_2: kappa_t=0 would force h|tp, impossible for t=1,2 and h>=5; kappa_t=1 would require s_t=h+r; equality of the two kappas would force h|p. Here p is coprime to h. Equation (7) is reduction of rational functions, not an approximation of actual cutoffs by bounded real numbers.

## 3. Inherited exact recurrence and the two-source state

The two supplied polynomial certificates define P_(e,0),P_(e,1),P_(e,2) and Q_e(m,a). Put

    R_e(m,a)=(a-m)(a-e)Q_e(m,a)/prod_{v=1}^8(4m-a+v),
    B_e(m,a)=-R_e(m,a)/P_(e,2)(m),
    g_e(m,a)=(a-m)prod_{v=1}^3(3m+a+v-e)/prod_{v=1}^4(4m-a+v).

The reviewed all-order identities, including support endpoints after factorial cancellation, are

    sum_{i=0}^2 P_(e,i)(m) f_e(m+i,a)=-R_e(m,a)t_e(m,a),
    t_e(m+1,a)/t_e(m,a)=g_e(m,a).                              (8)

The actual cutoffs remain fixed while m advances in (8); this is exactly what the swapped prime interval requires. Let

    u_e=-P_(e,0)/P_(e,2), v_e=-P_(e,1)/P_(e,2),
    rho_(e,t)(m)=B_e(m+1,a_t)g_e(m,a_t)/B_e(m,a_t).

The state

    V_e(m)=(W_e(m),W_e(m+1),A B_e(m,a_1)t_e(m,a_1),
                                  B B_e(m,a_2)t_e(m,a_2))^T

satisfies the exact rational recurrence V_e(m+1)=A_e(m)V_e(m), with

    A_e(m)=[[0,1,0,0],
            [u_e(m),v_e(m),1,1],
            [0,0,rho_(e,1)(m),0],
            [0,0,0,rho_(e,2)(m)]].                            (9)

After reduction modulo p, replace each a_t by kappa_t. There are finitely many resulting rational matrices for fixed M.

The certificate leading terms give, identically for unrestricted a,

    B_e(m,a)=(2921161/786432)(a-e)m^-1(1+O(1/m)),
    u_e(m)=1+O(1/m), v_e(m)=186623/432+O(1/m).

Expanding the explicit boundary ratio gives

    g_e(m,a)=lambda[1+(a-e-1/2)/m+O(m^-2)], lambda=-27/256.

Since B_e(m+1,a)/B_e(m,a)=1-1/m+O(m^-2),

    rho_(e,t)(m)=lambda[1+beta_t/m+O(m^-2)],
    beta_t=kappa_t-e-3/2, beta_2-beta_1=kappa_2-kappa_1!=0.      (10)

These are Laurent expansions of specialized rational matrices in characteristic zero. They are used to certify polynomial coefficients; they are not assertions that matrices evaluated at actual finite-field points approximate real limiting matrices.

Choose a fixed integer E_0(M) containing the primes from all rational coefficient denominators, and the leading coefficients of denominators and of the numerators and denominators of the B_e(m,kappa_t). Outside E_0 none of these fixed polynomials becomes identically zero modulo p. They have only O_M(1) zero/pole residue positions.

Outside those positions, and outside primes dividing Delta_q, a nonzero coefficient A or B is a unit at every branch. Combined with (6), its source coordinate is nonzero. Thus the actual V_e is nonzero in every residue field, regardless of cancellation in either observed W value. In the two-weight case both source coordinates are nonzero. We do not infer nonzero states from recurrence invertibility or positivity.

If only one weight is nonzero, delete the absent source coordinate. The resulting three-state matrix has limiting eigenvalues 432,-1/432,-27/256, exactly as in the reviewed upper-half proof, and the now-verified unit source proves its applicability on (4).

## 4. A confluent determinant with a certified nonzero coefficient

Fix one of the rational four-state matrices A(x) in (9), and put ell=(1,0,0,0), Phi_j(x)=A(x+j-1)...A(x), Phi_0=I. Write

    r_+=432, r_-=-1/432, v=186623/432,
    P(z)=z^2-vz-1, D=r_+-r_-, lambda=-27/256,
    mu_1=r_+^2, mu_2=r_-^2, mu_3=lambda^2.

The two homogeneous roots and lambda are distinct; P(lambda)!=0. For 1<=a<b<c<=H define

    Delta_(a,b,c)(x)=det[ell;ell Phi_(2a)(x);ell Phi_(2b)(x);ell Phi_(2c)(x)].

Its constant term at infinity is zero: the two limiting source eigenvalues coincide. Its first Laurent coefficient, however, is

    L_(a,b,c)= -2(beta_2-beta_1)/(D P(lambda)^2)
        det[[mu_1^k,mu_2^k,mu_3^k,k mu_3^k]_(k=0,a,b,c)].     (11)

In particular Delta=L/x+O(x^-2), with L!=0 for every gap pattern.

Here is a derivation that includes arbitrary first-order variations of u_e,v_e. Put C=A(infinity), and A(x)=C+C_1/x+O(x^-2). For fixed j,

    Phi_j=C^j+x^-1 sum_{i=0}^{j-1} C^(j-1-i) C_1 C^i+O(x^-2).

Use the constant eigenbasis whose columns are

    (1,r_+,0,0)^T, (1,r_-,0,0)^T,
    (1,lambda,P(lambda),0)^T, (1,lambda,0,P(lambda))^T.

Its determinant is -D P(lambda)^2. In this basis the last two observed columns agree to order zero. Subtract the third from the fourth. At order x^-1, the source difference has observed output

    (beta_2-beta_1) j lambda^j
       plus a fixed linear combination of r_+^j,r_-^j,lambda^j.

Indeed the difference of the two source eigenvectors has its first two coordinates zero, so the first-order changes of u_e,v_e disappear. Its source image under C_1 has total source coordinate lambda P(lambda)(beta_2-beta_1). Projection onto the observable lambda mode, whose output is total source/P(lambda), contributes lambda(beta_2-beta_1). Summing j resonant terms gives j lambda^j(beta_2-beta_1); the nonresonant geometric sums lie in the displayed three-column span. Removing that span in the determinant and dividing by the eigenbasis determinant yields (11); j=2k supplies the factor 2.

For nonvanishing, a zero confluent determinant would produce a nonzero polynomial with at most four monomials of degrees 0,a,b,c, vanishing at the distinct positive nodes mu_1,mu_2,mu_3 and having a double root at mu_3. This is four positive roots counted with multiplicity, impossible for four nonzero monomials by Descartes' rule (or induction using Rolle after removing the least monomial). Thus no assumption about distinct source eigenvalues is made.

Choose a common integer polynomial representation A=N/Q, with deg Q=d and deg N_ij<=d. Such a representation exists because A has finite limit at infinity. Let q_d!=0 be the leading coefficient of Q. For J=2(a+b+c), define

    F_(a,b,c)(x)=prod_{j=0}^{2a-1}Q(x+j)
                prod_{j=0}^{2b-1}Q(x+j)
                prod_{j=0}^{2c-1}Q(x+j) Delta_(a,b,c)(x).

Clearing the three noninitial rows shows F belongs to Z[x]. Equation (11) proves

    deg F=dJ-1=O_M(H),
    [x^(dJ-1)]F=q_d^J L_(a,b,c)=:c_(a,b,c),                 (12)

a specific nonzero integer coefficient. This is the first NONZERO coefficient, one degree below the naive upper bound. Let K=max(1,||C||_infinity), L=max(1,||C_1||_infinity), with induced row-sum norms. The displayed product expansion bounds the first correction by jLK^(j-1). The determinant expansion then gives

    1<=|c_(a,b,c)|<=C_M H (max(1,|q_d|)K)^(6H),
    log|c_(a,b,c)|=O_M(H).                                  (13)

If necessary enlarge the fixed multiplicative constant to cover H>=3. Lower polynomial coefficients can have log-height O_M(H log H); none is used for the sharper bad-prime cost.

Let E_H be E_0 times the product of these c over all gap triples and all finitely many matrices. Then

    log|E_H|=O_M(H^4),  sum_{p|E_H}log p=O_M(H^4).            (14)

For primes not dividing E_H every F is nonzero modulo p, hence also over every residue-field extension, and has O_M(H) roots. Formula (14) charges every possible identically-zero reduction; real nonvanishing alone would not suffice.

## 5. Short-gap zero counting in every finite-field branch

Fix p outside E_H Delta_q and one branch P above p. Partition each parity class of (4) into blocks of H consecutive parity positions. Discard blocks whose entire integer span meets a denominator or boundary-source singularity, and fixed endpoint margins. The O_M(1) singular positions remove O_M(H) positions. Every remaining starting state is nonzero and every intermediate transfer is defined.

If a block has z zeros of W_e modulo P, each of its first max(0,z-3) zeros starts a quadruple of successive zeros. The parity gaps 1<=a<b<c<=H determine four rows annihilating the same nonzero state in the residue field. Therefore F_(a,b,c)(m)=0 modulo P. Since F has coefficients in F_p, this means its value at m in F_p is zero, and at most O_M(H) starting residues are possible per pattern. There are O(H^3) patterns. Each start is charged only once. At most three uncharged zeros per block remain, so

    N_(e,p,P)(X)<=C_M(p/H+H^4),  p not dividing E_H Delta_q. (15)

All constants are independent of q and of the residue-field degree. Summing branches weighted by their residue degrees costs exactly r, since p is unramified and sum_(P|p) f_P=r.

For a single nonzero weight the reviewed three-row proof, using the verified new interval and its retained cutoff, instead gives C_M(p/H+H^3), with log|E_H|=O_M(H^3). The coefficient's value is irrelevant once it is a unit at the branch.

Taking H=floor(c_M log p), with sufficiently small positive c_M, makes all certified nonzero coefficients in (13) smaller in absolute value than p, for large p. Thus p divides none of them. Formula (15) gives O_M(p/log p) uniformly for primes outside the fixed exceptional sets.

## 6. Log-weighted average and truncated second layer

On a dyadic prime interval P<p<=2P, take H=max(3,floor(P^(1/5))). For primes outside E_H Delta_q, (15) and the elementary Chebyshev bound theta(2P)=O(P) give

    sum log p sum_(P|p) f_P N_(e,p,P)(X)
        =O_M(P^2/H+P H^4).

For primes dividing E_H but not Delta_q, use only O_M(P) possible m and (14): their total contribution is O_M(P H^4). Both terms are O_M(P^(9/5)). The largest prime in the band is at most 2hX+r/2, so the dyadic sum is O_M(X^(9/5)). In the one-weight case use H=P^(1/4), recovering exponent 7/4.

For any p-adic integral z, tau_P(z)<=2*1_(z=0 mod P), including z=0. Outside the fixed prime 7,

    |tau_P(7W_1)-tau_P(W_0)|
        <=2[1_(W_1=0 mod P)+1_(W_0=0 mod P)].                (16)

This bounds the actual second truncated layer through first-layer supports; it does not lift a mod-p identity to mod p^2. Fixed exceptional primes from E_0, 7, and the unit-source threshold occur in (4) for only O_M(p) integers m and therefore cost O_M(1) after summing their finite fixed set.

For primes dividing Delta_q, retain the exact actual local formula. Each branchwise absolute difference is at most 2. Their number of actual m is at most C_M min(X,p), and the sum of residue degrees is r. Their total contribution is at most C_M E_q(X), proving (2), hence (1). This deals with zero reductions of one or both weights without assigning them a nonexistent nonzero state.

## 7. What this pays, and what remains open

The reviewed upper-half estimate and (3) imply that for fixed even M>=10, the combined denominator contribution of T_m/3<p<=T_m is O_(M,q)(X^(9/5)) in summed absolute value over m<=X. Consequently, for every epsilon>0,

    #{m<=X: |F_2(m)|>epsilon m}=O_(M,q,epsilon)(X^(4/5)),      (17)

and likewise for the combined top two bands. This is convergence to zero after division by m in natural density. Exceptional subsequences remain possible; no fixed-m o(m) statement or favorable sign follows.

The complete arithmetic identity is still

    log[N(C_1)/N(C_0)]
       =log[N(G_1)/N(G_0)]+F_top(m)+F_2(m)+F_below(m)+R_m,
    |R_m|<=2r(floor(sqrt(T_m))+omega(M))log T_m,

where F_below contains sqrt(T_m)<p<=T_m/3 with ALL its t terms, branches and circular weights. Neither F_below nor G_1/G_0 is bounded here. Prime factors of the normalizers are not discarded from the actual denominator formula. All Archimedean conjugate costs remain unchanged.

In particular the reviewed signed full-budget new/old ratio remains

    [7s_*/(3m)](7/2)^(r-1) [N(C_0)/N(C_1)](1+o(1)),

and the row comparison still needs

    log[N(C_1)/N(C_0)]>-log m+log[(7s_*/3)(7/2)^(r-1)]+o(1).

This theorem supplies neither that signed threshold nor the stronger gains demanded by the original absolute analytic budget. It proves no Milnor conjecture, no infinite winning subsequence, and no no-go theorem for exceptional winning subsequences. The originally selected embedding's vanishing relation is never propagated to other embeddings.

## 8. Verification policy

The proof is the exact recurrence, boundary-unit inequalities, confluent coefficient identity, bounded-degree root count and charged bad-prime divisor sum above. Finite computations serve only as implementation checks. No empirical prime scan is used as an asymptotic theorem. The original two polynomial certificates are included unchanged with provenance; a separate confluent lemma and exact checkers accompany this report.

The producer checker passed 2 unrestricted symbolic source-leading identities, 2 unrestricted boundary-ratio first-order identities, 6,279 exact interval/endpoints, 643 cutoff residue-class reductions, 20,080 boundary-unit checks, 49,220 weighted transfer-state transitions, 35,140 integer p^2 support checks, 1,580 exact circular-weight/Frobenius identities, 288 Hensel-lifted prime-ideal factors, and 1,440 branchwise p^2 support checks. The latter include zero weights, one nonzero weight, extension residue fields, and coefficient-norm exceptions. The separate confluent checker passed 105 exact coefficient cases including arbitrary first-order top-block perturbations. These are verification scopes, not evidence extrapolated to the theorem.
