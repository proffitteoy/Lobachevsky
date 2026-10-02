# Actual moving Jacobi tails: finite-field representations and the precise Frobenius obstruction

Date: 2026-10-02. Research input: the reviewed bounded-row construction at commit `7d6d0aff6874970e4dd1c2956160ddc928ada9eb`, together with its independent moving-prime audit. This report does not claim Milnor's conjecture, an infinite winning subsequence, a favorable content asymptotic, or a nonvanishing theorem.

## Result in brief

The actual tails do admit exact hypergeometric descriptions. There is:

1. An exact terminating classical 3F2 identity that preserves the moving cutoff
2. An exact inhomogeneous Jacobi differential equation, with a generally nonzero boundary source
3. A valid mod-p representation as a difference of two complete Greene 3F2 values plus a 2F1 boundary term
4. An exact mod-p² Fourier formula over Teichmüller lifts, valid for every moving prime p²>T

These are algebraic identities proved below. They do not give the required prime-weighted zero distribution. Two tempting shortcuts are demonstrably false: completing a p-adically matched classical 3F2 introduces a second unit block, and lifting the Greene mod-p identity unchanged to mod p² gives the wrong answer even in an actual moving-cutoff example.

## 1. Fixed notation and the retained arithmetic debt

Fix even M>=4, h=M/2, r=phi(M)/2 and m>=1. Set n=3m and T=4hm+r. The original cutoff is

    J(k)=max(0,ceil((k-r)/h)-m).

For e=0,1 define

    c_e(j)=binom(3m,j) binom(4m+j-e,3m),  0<=j<=3m,
    L_e^*(J)=sum_{j=J}^{3m} c_e(j),
    P_e(X)=sum_{j=0}^{3m} c_e(j) X^j,
    R_e,J(X)=sum_{j=J}^{3m} c_e(j) X^j.

The reviewed notation is L_0=L_0^* and L_1=7L_1^*. No period, shift of the partial sums, or +r cutoff is changed here.

For p²>T, p not dividing M, the reviewed local sums are

    S_0=sum_{1<=t<=T/p} U_q(pt) L_0^*(J(pt))/t²,
    S_1=7 sum_{1<=t<=T/p} U_q(pt) L_1^*(J(pt))/t².

The reviewed all-order decomposition remains

    log N(C_1)/N(C_0)=log N(G_1)/N(G_0)+F_m+R_m,
    |R_m|<=2r(floor(sqrt(T))+omega(M))log T=o(m).

This report leaves the genuine normalizer numerator cancellation G_1/G_0 intact. A result about the tails alone cannot discard it.

## 2. Exact classical hypergeometric identity

For 0<=J<=n, put N=n-J. Then over Q,

    L_e^*(J)
      =c_e(J) * 3F2(1,-N,4m+J+1-e; J+1,m+J+1-e; -1).       (2.1)

The 3F2 is terminated after k=N. All its displayed lower parameters are positive integers.

Proof. The ratio of successive original coefficients is

    c_e(j+1)/c_e(j)
      =(n-j)(4m+j+1-e)/((j+1)(m+j+1-e)).

The quotient c_e(J+k)/c_e(J) is consequently

    (-1)^k (-N)_k (4m+J+1-e)_k
           /((J+1)_k (m+J+1-e)_k).

The upper parameter 1 cancels the k! in 3F2. Summing proves (2.1), including J=n.

Also, with the usual classical Jacobi normalization,

    P_e(X)=P_{3m}^{(m-e,0)}(1+2X).                         (2.2)

This follows from the same coefficients, or the defining terminating 2F1 formula. It does not say the cutoff tail itself is a Jacobi polynomial with those parameters.

### The boundary source is exact and cannot be erased

Let theta=X d/dX and

    D_e=theta(theta+m-e)
           +X(theta-3m)(theta+4m+1-e).

Then

    D_e P_e=0,
    D_e R_e,J=J(J+m-e)c_e(J) X^J.                         (2.3)

Proof. At X^j the two terms cancel by the coefficient ratio above. In R_e,J the missing coefficient at j=J-1 leaves precisely the displayed source. The coefficient beyond degree n is zero because of theta-3m.

If p>7m and J>0, every factorial occurring in c_e(J) is below p, and J,J+m-e are nonzero modulo p. Thus the right side of (2.3) is nonzero modulo p. In this range the actual cutoff polynomial is provably an inhomogeneous object. A homogeneous Jacobi or unit-root statement cannot be transferred to it without accounting for this source.

For J=0 the source vanishes. This is the complete polynomial, a genuinely different situation. No claim about failure of every possible larger relative-cohomology construction is intended.

## 3. Exact mod-p² Fourier extraction for every moving prime

Let p be odd and choose Q=p^f with Q-1>n. Let O be the ring of integers of the unramified degree-f extension of Q_p, reduced modulo p². For u in F_Q^*, let [u] be its Teichmüller lift and put

    K_J(X)=sum_{j=J}^n X^(-j).

Then

    L_e^*(J)
      =(Q-1)^(-1) sum_{u in F_Q^*} P_e([u]) K_J([u]) mod p². (3.1)

Proof. The Teichmüller units form the cyclic group of order Q-1. Their power sum is Q-1 for exponent zero and zero for every nonzero exponent of absolute value <=n<Q-1. In the latter case this follows from multiplication by a root whose corresponding power differs from 1 by a unit. Expand P_e and K_J; only equal exponents survive.

For Q=p one may take [u]=u^p modulo p². For the full moving range p²>T, take Q=p². Since T>=8m+1, Q-1>n automatically. Thus (3.1) covers all the actual moving cutoffs J(pt), not only the upper half.

Consequently, after an unramified scalar extension, each actual S_e is given modulo p² by the same polynomial P_e paired with

    sum_{1<=t<=T/p} U_q(pt)t^(-2)K_{J(pt)}([u]),

and with the original factor 7 for e=1. Every t is a p-adic unit because p²>T. This formula retains the circular weights and all branches. The unramified extension is only an auxiliary coefficient-extraction device; it is not an assumption that conjugate periods vanish.

Equation (3.1) is a valid representation, not a zero estimate. Computing its right side by the original P_e merely repackages the same arithmetic.

## 4. A genuine Greene representation of the incomplete tail modulo p

Here Q=p^f is odd and Q>4m+1-e. We reduce algebraic integers in Q(zeta_(Q-1)) at a prime above p chosen so that the Teichmüller character omega satisfies omega(u) congruent to u.

### 4.1 The finite-field Euler identity

As polynomials over F_Q,

    P_e(X)=(-1)^(m+1)
      sum_{t in F_Q} t^(4m-e)(1-t)^(Q-3m-1)(1+Xt)^(3m).     (4.1)

Proof. The X^j coefficient on the right contains the power sum of
t^(4m-e+j)(1-t)^(Q-3m-1). Its degree is less than 2(Q-1), and its least exponent is positive. Only exponent Q-1 survives. If the required binomial coefficient is in range, the result is

    -(-1)^(Q-1-4m+e-j)
       binom(Q-3m-1,m+j-e).

For k<Q,

    binom(Q-3m-1,k)=(-1)^k binom(3m+k,k) mod p.             (4.2)

One can prove (4.2) without dividing by k!: use
(1+X)^Q=1+X^Q in characteristic p and compare coefficients below Q in
(1+X)^(Q-3m-1)=(1+X)^Q(1+X)^(-3m-1).
The resulting signs give (4.1). If k>Q-3m-1, (4.2) says the corresponding original coefficient vanishes modulo p, so the out-of-range case is included.

Define the characters

    A=omega^(-3m), B_e=omega^(4m-e), C_e=omega^(m-e)=A B_e.

All characters, including the trivial one, are extended to 0 by value 0. In Greene's normalization, Definition 3.5 gives, for X!=0,

    P_e(X)=-Q * 2F1(A,B_e;C_e;-X)_Q mod p.               (4.3)

Indeed, Q times this 2F1 equals B_e C_e(-1)=(-1)^m times the character sum in (4.1). The quantity Q*2F1 is an algebraic integer, so reduction makes sense. Do not reduce 2F1 alone before its denominator has been cleared.

For all moving primes p²>T, the choice Q=p² satisfies the strict hypothesis in (4.1). This provides a genuine finite-field hypergeometric object for the actual data.

### 4.2 Removing the cutoff kernel gives two 3F2 values and a boundary term

Put

    H_e=2F1(A,B_e;C_e;-1)_Q,
    G_e(s)=3F2(A,B_e,omega^s; C_e,omega^(s-1); -1)_Q.

For every 0<=J<=n, N=n-J,

    L_e^*(J)
      =Q² [G_e(1-J)-G_e(-n)] +(N+1)Q H_e mod p.          (4.4)

Again the quantities Q²G_e(s) and QH_e are algebraic integers. Formula (4.4) does not assert a single uncorrected complete hypergeometric value.

Proof. Work first over F_Q. For u!=0,1,

    K_J(u)=-(u^(1-J)-u^(-n))/(1-u),

while K_J(1)=N+1. Set

    D_e(s)=sum_{u!=0,1} P_e(u)u^s/(1-u).

Because Q-1=-1 in F_Q, Fourier extraction gives

    L_e^*(J)=D_e(1-J)-D_e(-n)-(N+1)P_e(1).               (4.5)

Greene's inductive Euler identity (Theorem 3.13), with third upper character omega^s and third lower character omega^(s-1), has outer factor
omega^(2s-1)(-1)/Q=-1/Q. Combining this with (4.3) gives

    D_e(s)=Q²G_e(s) mod p.

Finally P_e(1)=-QH_e, proving (4.4). The definitions cover trivial or coinciding characters; no generic nondegeneracy assumption or omitted delta term is used.

### Endpoint when choosing Q=p too small

If Q=4m+1 and e=0, an additional power 2(Q-1) occurs at the top degree. The correct formula is

    P_0(X)=(-1)^(m+1)(Euler sum)-X^n.

Thus the naive polynomial Euler identity and its extracted tail are off by X^n and 1 respectively. The always-available choice Q=p²>T avoids this endpoint. For e=1, Q>4m already suffices.

### The mod-p identity does not lift unchanged

An actual upper-half configuration is M=8, m=1, T=18, p=11, J(p)=2. For e=0, L_0^*(2)=95. Evaluate the right side of (4.4) using genuine Teichmüller character values modulo 121. It is 51, not 95. Their difference is 77=7p modulo 121. For e=1 the two values are 50 and 6, with the same discrepancy.

For the reviewed negative example m=7,p=137,J=16, the unscaled old tail is 16851 modulo 18769; the lifted right side of (4.4) is 14659. This is another nonzero p-linear error. Therefore (4.4) cannot determine tau_p(L)=min(v_p(L),2) without additional first-order information. Equation (3.1), in contrast, really is valid modulo p².

## 5. Completing the matched classical 3F2 adds a second unit block

This gives a precise obstruction to a common use of Dwork-style complete truncations.

Assume p>7m+1 and 1<=J<n. Put

    N=n-J, a=4m+J+1-e, c=J+1, d=m+J+1-e,
    alpha=N/(p-1), beta=(p-a)/(p-1),
    gamma=(p-c)/(p-1), delta=(p-d)/(p-1).

These positive fractions are p-adically congruent to -N,a,c,d, respectively. For the complete p-term truncation of

    3F2(1,alpha,beta;gamma,delta;-1),

let t_k=(-1)^k(alpha)_k(beta)_k/((gamma)_k(delta)_k).
Then, for 0<=k<=p-1,

    v_p(t_k)=1_(k>N)+1_(k>p-a)-1_(k>p-d)-1_(k>p-c).      (5.1)

Proof. Each Pochhammer sequence meets exactly one p-divisible factor in this range. At the four crossing indices the factors are respectively
Np/(p-1), (p-a)p/(p-1), (p-c)p/(p-1), (p-d)p/(p-1),
all of exact valuation one. The inequalities are ordered

    N<p-a<p-d<=p-c.

This proves (5.1). In particular the p-adic units occur in exactly two blocks:

    0<=k<=N,   and   p-J<=k<=p-1.                         (5.2)

There are J terms in the second block. Thus

    [3F2]_p-1
       =L_e^*(J)/c_e(J)+sum_{k=p-J}^{p-1}t_k mod p.       (5.3)

The second block cannot be removed termwise. It need not even have zero sum.

Concrete checks using the original moving cutoffs:

- m=7,p=137,J=16,e=0: normalized actual tail 0; complete matched sum 15; added end block 15
- m=7,p=137,J=16,e=1: normalized actual tail 68; complete matched sum 125; end block 57
- m=24,p=359,J=36,e=0: normalized actual tail 357; complete matched sum 62; end block 64
- m=24,p=359,J=36,e=1: normalized actual tail 0; complete matched sum 137; end block 137

All numbers in this list are modulo p. Thus even nonvanishing of the complete matched value would not prove nonvanishing of our tail.

The excluded J=n case has N=0 and a literal terminating parameter 0. Its tail is one coefficient; it should be handled directly, not by (5.1).

## 6. Which primary results actually apply, and which do not

### Greene: representation applies; a zero theorem does not follow

John Greene, “Hypergeometric functions over finite fields,” Transactions AMS 301 (1987), 77–101:
https://www.d.umn.edu/~jgreene/papers/Hypergeometric_Trans.pdf

Definition 3.5 and Theorem 3.13 apply exactly with the characters displayed in Section 4, including degenerate characters because the Euler definitions remain valid. They justify the normalization in (4.3)–(4.4). Their transformation identities do not supply a prime-weighted zero-distribution theorem for this moving combination. The field, characters, m, and J all change. This report uses the two specific identities, not a claim that every analogous classical sum automatically matches a finite-field function.

### McCarthy: the standard mod-p² comparison theorem has the wrong hypotheses

Dermot McCarthy, “Extending Gaussian hypergeometric series to the p-adic setting,” International Journal of Number Theory 8 (2012), 1581–1612:
https://arxiv.org/abs/1204.1574

Theorem 2.3 compares a full p-1 truncation at argument 1, all lower classical parameters 1, and upper fractions in (0,1), subject to a sum condition and congruence classes for p. Our exact shifted tail has argument -1, two different moving lower parameters, and a genuine cutoff. Its integral upper and lower parameters cannot simply be inserted into a fractional-part-only function: that loses the cutoff data. Section 5 shows that even a residue-matched full truncation has an extra unit block. The paper therefore does not supply a mod-p² identity for these tails.

### Beukers–Vlasenko: unit-root control is conditional on ordinarity

Frits Beukers and Masha Vlasenko, “Dwork Crystals I,” IMRN 2021, 8807–8844:
https://arxiv.org/abs/1903.11155

Theorem 4.3 and Theorem 5.3 assume an invertible Hasse–Witt matrix. They then construct the unit-root quotient and Frobenius congruences for its coefficient matrices. These are powerful propagation statements after ordinarity has been established. They do not prove the initial nonvanishing being asked for here. We have not embedded the boundary-source equation (2.3), together with every cutoff and weight, into a fixed integral crystal whose needed matrix is known invertible. Even such an embedding would still require an estimate across moving primes, not merely across p-power levels for one p.

### A recent general-lower-parameter method still does not cover this family

M. Allen et al., “The explicit hypergeometric-modularity method I,” Advances in Mathematics 478 (2025), 110411:
https://www.math.lsu.edu/~llong/EHMM1.pdf

The paper defines primitive data by no integral upper-minus-lower differences. Lemma 5.4 requires primitive data, lower multiset of the form {q_1,...,q_(n-2),1,1}, ordering inequalities, and p=1 modulo the datum denominator. Our original 3F2 data are all integral, hence not primitive. The residue-matched data still share an upper and lower 1 and do not have the required lower shape. Its unit-root discussion also expressly assumes the first truncation is nonzero modulo p. These hypotheses cannot be deleted; the second unit block in Section 5 is a concrete local warning, not only a formal mismatch.

### An actual zeros paper studies specific parameter families, not arbitrary tails

Neelam Saikia, “Zeros of hypergeometric functions in the p-adic setting”:
https://arxiv.org/abs/2012.11173

Theorem 2.1 treats the family with upper fractions (2k-1)/(2n) and lower fractions 0,1/n,...,(n-1)/n. The other family in the paper also has prescribed equally spaced fractions. Its zero descriptions depend on explicit power-residue or polynomial-root conditions. The character exponents in (4.4), including the pair s and s-1 and the arbitrary moving m,J, do not form these prescribed families in general. Nor does a theorem for each individual special value automatically determine cancellation in the difference and boundary term in (4.4).

### Delaygue–Rivoal–Roques: formal congruences need a verified family and give no zero density

E. Delaygue, T. Rivoal and J. Roques, “On Dwork's p-adic formal congruences theorem and hypergeometric mirror maps”:
https://arxiv.org/abs/1309.5902

Theorem 4 is a formal-congruence theorem for sequences satisfying its explicit divisibility and ratio conditions. Its conclusion concerns p-power block sums. The hypergeometric integrality applications concern fixed parameter tuples and do not identify our moving-cutoff family automatically. A hard cutoff at J destroys the unrestricted coefficient pattern unless the boundary is handled separately. None of those required ratio conditions or a cross-prime zero theorem has been established here. The theorem remains a possible tool after such work; it is not a substitute for that work.

These observations are applicability checks, not a proof that no future theorem or transformation can solve the problem. I found no applicable published theorem giving the required all-order distribution for this exact moving family.

## 7. The next lemma must concern this moving family and the right scale

Assume U_q(1) is nonzero. For upper-half primes outside the fixed direction exceptions and p=7, write

    V_e,k(m)=sum_{T/2<p<=T, p^k divides L_e^*(J(p))} log p,
    k=1,2.

The reviewed denominator contribution from this range is exactly

    r[(V_1,1+V_1,2)-(V_0,1+V_0,2)].                     (7.1)

This expression concerns actual divisibility, not complex absolute values of character sums. Its mod-p part can now be studied through (4.4), but its second layer requires a valid mod-p² refinement.

If U_q(1)=0, the reviewed upper-half denominator contribution is identically zero; the scalar tail distribution in (7.1) must not be substituted for that case.

A first genuinely useful new lemma would be the uniform sparse-zero bound

    # {T/2<p<=T : p divides L_0^*(J(p)) L_1^*(J(p))}
         =o(m/log m).                                  (7.2)

It would imply that the entire upper-half contribution is o(m), since every local difference has magnitude <=2. Equation (7.2) has not been proved here. Also, o(m) is not sufficient to beat a -log m threshold or to furnish a favorable linear exponential gain.

A concrete one-sided distribution target is stronger. Let P_+(m) consist of upper-half primes dividing L_1^* but not L_0^*, and P_0(m) of those dividing L_0^*. Then, without any assumption on second powers,

    upper-half contribution
      >=r[sum_{p in P_+}log p-2sum_{p in P_0}log p].       (7.3)

Therefore a new lemma showing the bracket >=c m along an infinite sequence, together with a bound that the remaining moving-prime contribution and log N(G_1)/N(G_0) lose less than rc m by a fixed positive linear margin, would imply a favorable full content ratio and the bounded-row comparison for that sequence. It would still need to be inserted into the complete absolute analytic budget before claiming anything about the original conjecture.

For merely winning the row comparison, the actual required estimate remains

    log N(G_1)/N(G_0)+F_m+R_m
      >-log m+log[(7s_*/3)(7/2)^(r-1)]+o(1).

No estimate proved in this report reaches that scale. A theorem about all conjugate periods is neither assumed nor needed for any identity here.

## 8. Verification and provenance

The local checker verifies exact rational 3F2 identities, coefficientwise boundary-source identities, prime-field Euler identities including the endpoint, mod-p² Teichmüller extraction, and the exact valuation profile of the matched full truncation. Further checks test extension-field Fourier extraction and the complete Greene combination via its defining character sums.

These are finite implementation checks only. The all-order statements rest on the displayed coefficient, power-sum, and valuation proofs. No finite scan is offered as evidence for (7.2), (7.3), a density, or an infinite subsequence.

The first checker passed 492 rational 3F2 identities, 492 coefficientwise source equations, 346 prime-field Euler configurations, 6 endpoint checks, 1,384 prime-field mod-p² extractions, 34,932 individual valuation-profile terms and 452 full-truncation correction checks. The second checker passed 264 nonzero Teichmüller lift checks and, over genuine quadratic residue-field extensions, 106 mod-p² extractions and 106 Greene-tail identities. It also reproduced the two failed-lift examples and four matched-completion examples printed above.

The package does not modify the input packages or any remote repository. File hashes and the primary-source manifest are included separately.
