# Independent audit: actual second-prime-band denominator differences

Date: 2026-10-02. Final source hashes are recorded in `PROVENANCE.json`.

## Verdict and limits

**The corrected second-band theorem and the confluent short-gap lemma pass this independent mathematical review.** For every fixed even M>=10 and fixed integer direction q, the argument proves the actual all-branch absolute truncated denominator-difference estimate

    D_2(X) <= C_M [X^(9/5) + E_q(X)],

with exactly the stated coefficient-norm exception cost. If exactly one of the two circular weights is nonzero, the exponent improves to 7/4. If both weights vanish, D_2(X)=0. Provided at least one weight is nonzero, the prime-uniform actual-combination zero count is O_M(p/log p) in every residue-field branch, away from the fixed weight-norm exceptions.

The proof is an all-order algebraic and counting argument. Polynomial certificate expansion and generic symbolic identities establish exact finite algebraic identities. Finite interval, state, and residue-field scans only test implementation and examples; they are not evidence extrapolated into an asymptotic distribution theorem.

The all-branch arithmetic interpretation uses the reviewed bounded-row denominator decomposition as an input. I checked its hypotheses, signs, weights, normalization, branch degrees, and retained remainder against the present use. I do not independently re-prove the original entire analytic construction, and this audit makes no claim about the original Milnor conjecture, a winning order, an infinite winning subsequence, or an obstruction to exceptional winning subsequences.

One initial statement correction was required and has been made: the prime-uniform raw W_e zero-count claim must assume (A,B)!=(0,0). It cannot apply to identically zero weights, even when q is a nonzero direction. The denominator-difference theorem itself was already correct in that case. No unresolved substantive correction remains.

## 1. Exact second-band arithmetic and branch normalization

The actual band is equivalent to

    2p <= 4hm+r < 3p.

Consequently its reversed interval is exactly

    max(1,ceil((2p-r)/(4h))) <= m <= ceil((3p-r)/(4h))-1,

intersected with m<=X. In particular the lower equality 2p=T_m is retained, and the upper equality 3p=T_m is excluded. No prime or endpoint is moved into the wrong band. Since these band primes exceed 3, p^2>3p>T_m, so the inherited large-prime denominator formula applies to the entire band.

There are exactly two local terms t=1,2. Multiplication by 4 puts their original t^(-2) weights into the combination

    W_e = 4U_q(1) f_e(m,a_1) + U_q(2) f_e(m,a_2).

The exact cyclotomic identity U_q(pt)=u_p sigma_p(U_q(t)) gives S_0=u_p sigma_p(W_0)/4 and S_1=7u_p sigma_p(W_1)/4. Here u_p is a unit: the quotient (1-zeta_M^(2p))/(1-zeta_M^2) and its inverse are algebraic integers because p is invertible modulo the order of zeta_M^2. Its real sine-ratio form lies in K. The factor 4 is also a unit at every band prime.

For p not dividing M, the extension is unramified and sigma_p permutes primes above p preserving residue degree. Thus the sum over all branches of the absolute truncated-valuation difference, weighted by log N(P), is unchanged by this normalization. A branch need not be fixed individually by the automorphism. Neither a circular coefficient nor a nontrivial residue-field branch is discarded.

The reviewed denominator decomposition applies even at primes dividing the old normalizers: the corresponding extra numerator cancellation stays in G_1/G_0. The present statement correctly concerns the true denominator part and does not replace the full content ideal by its denominator.

## 2. Both actual boundary terms are units

The exact cutoffs are a_t=ceil((tp-r)/h), and 2p<=T_m implies a_1<a_2<=4m for sufficiently large p. The other band inequality gives m<=3p/(4h)+O_M(1), while a_1=p/h+O_M(1). Hence m<a_1 with a positive linear margin. This also permits the bounded shifts used in the recurrence after harmless fixed endpoint margins.

For either cutoff and e=0,1,

    t_e(m,a_t)=(3m+a_t-e)!/((a_t-m)!(4m-a_t)!(a_t-e)!).

All factorial arguments are nonnegative. The largest satisfies

    3m+a_t-e <= 17p/(4h)+O_M(1) <= 17p/20+O_M(1) < p.

Every denominator argument is at most this numerator argument. Therefore each factorial is a p-adic unit, and both boundary terms are units, uniformly above an M-dependent prime threshold. It is important that the second cutoff, not just the first, is covered. The proof uses M>=10 exactly to ensure this strict margin; no extension to smaller M is implicit.

The actual interval has length O_M(p), and lies inside [1,p-1] for sufficiently large p. Therefore different integer starting positions in it yield different residues modulo p. This injectivity is required by the later root count.

On a reduced residue class of p modulo h, choose s_t in [0,h-1] with tp+s_t-r divisible by h. Then

    a_t=(tp+s_t-r)/h,   a_t mod p = kappa_t=(s_t-r)/h.

If kappa_t=0, h divides tp, impossible because gcd(p,h)=1 and h>=5>t. If kappa_t=1 then s_t=h+r is outside its allowed range. Equality kappa_1=kappa_2 forces h|p and is also impossible. Thus the finitely many rational parameter pairs are distinct and avoid 0 and 1. Their use is an exact reduction of rational functions; it is not a real approximation to a growing cutoff.

## 3. Exact inhomogeneous recurrence and the actual nonzero state

Both supplied telescoping certificates are hash-identical to the reviewed upper-half inputs. I expanded their two polynomial identities independently in Z[m,a] and obtained zero residuals. Thus the recurrence is certified algebraically for all its parameters, rather than fitted to a finite list of tails.

The inherited canceled-factorial definition of the telescoping term handles the support endpoints. Summing its pointwise difference leaves -R_e(m,a)t_e(m,a), including the sign. The cutoff a is held fixed while m advances. This is exactly the dependence required after reversing the actual m,p sum.

Solving for the next tail and retaining both inhomogeneous sources gives the displayed four-state recurrence, with source coordinates A B_e(m,a_1)t_e(m,a_1) and B B_e(m,a_2)t_e(m,a_2). Both sources enter the second row with coefficient 1 because their circular coefficients have already been included in those coordinates.

Independent symbolic leading-coefficient calculations for unrestricted a give

    B_e(m,a)=(2921161/786432)(a-e)m^(-1)(1+O(m^(-1))),
    g_e(m,a)=(-27/256)[1+(a-e-1/2)/m+O(m^(-2))].

Since kappa_t!=e, B_e(m,kappa_t) is a nonzero rational function. Its shifted ratio is 1-1/m+O(m^(-2)), proving

    rho_(e,t)(m)=lambda[1+beta_t/m+O(m^(-2))],
    lambda=-27/256,   beta_t=kappa_t-e-3/2.

Thus beta_2-beta_1=kappa_2-kappa_1 is nonzero. The limiting top-left block has eigenvalues 432 and -1/432, distinct from lambda.

The fixed exceptional integer E_0 must contain the leading coefficients of the chosen common matrix denominator and of every source numerator/denominator after integral clearing, together with rational coefficient-denominator primes. This is what the manuscript specifies. Outside those fixed primes, none of the finitely many singularity polynomials reduces identically to zero, so only O_M(1) residue positions are exceptional.

Outside the weight norms, a nonzero weight is a unit at every branch. At every nonsingular actual position its associated B_e factor and boundary term are also nonzero. Therefore the actual state is nonzero even when its observed W_e coordinates cancel. This step does not depend on positivity, matrix invertibility, a generic solution, or absence of cancellation. When just one weight is present, deleting the absent source gives precisely the reviewed three-state mechanism, with its nonzero source now verified on the new interval.

## 4. The confluent determinant and its first nonzero coefficient

The limiting four-state matrix has a repeated source eigenvalue. Its two source observation columns agree, so the constant term of each four-row gap determinant is zero. Treating this as a four-distinct-eigenvalue problem would be invalid; the submitted proof does not do so.

Write A(x)=C+C_1/x+O(x^(-2)). For every fixed j,

    Phi_j(x)=C^j+x^(-1) sum_(i=0)^(j-1) C^(j-1-i) C_1 C^i+O(x^(-2)).

Every additive shift contributes the same first Laurent coefficient. For d=e_4-e_3 one has Cd=lambda d and ell C^n d=0. Subtracting the third observation column from the fourth thus makes its constant term zero. Only that column's first-order term can contribute to the determinant's coefficient of x^(-1); first-order changes in the other columns cannot contribute.

In particular C_1d=lambda(beta_2 e_4-beta_1 e_3), so the arbitrary first-order changes in u and v disappear. If g_n(lambda)=ell C^n e_3 is the common source observation, the new column's first-order output is lambda(beta_2-beta_1)g_n'(lambda). Modulo the two homogeneous observation columns and g_n itself, this is (beta_2-beta_1)n lambda^n/P(lambda).

With D=r_+-r_- and P(z)=(z-r_+)(z-r_-), the resulting exact coefficient is

    L_(a,b,c)= -2(beta_2-beta_1)/(D P(lambda)^2)
       det[mu_1^k,mu_2^k,mu_3^k,k mu_3^k]_(k=0,a,b,c),

where mu_1=432^2, mu_2=432^(-2), and mu_3=(27/256)^2. The sign, denominator, and factor 2 agree between the theorem and the independent confluent lemma.

The coefficient is nonzero for all positive ordered gap triples, not just tested triples. A vanishing confluent alternant would give a nonzero polynomial with at most four monomials, with roots at the three distinct positive nodes and a double root at mu_3. This is four positive roots counted with multiplicity, forbidden by Descartes' rule. Equivalently the explicit Schur factorization in the lemma has a strictly positive Schur factor at positive arguments. Its stated positive prefactor is correct:

    46897456405219363125/2251799813685248.

I separately verified its minimal-gap coefficient symbolically with unrestricted u_1,v_1,beta_1,beta_2, and verified the general determinant formula for all 120 triples through c=10 with those same symbols. These checks support the algebra; the all-gap nonvanishing rests on the displayed proof.

## 5. Integer clearing, height, and every bad prime

A common representation A=N/Q with N an integer polynomial matrix, Q an integer polynomial of degree d, and deg N_ij<=d exists because every entry has a finite limit at infinity. The nonzero beta difference forces d>=1.

Clearing the three noninitial observation rows separately gives the integer polynomial F_(a,b,c). If J=2(a+b+c), its asymptotic expansion has first nonzero term

    F_(a,b,c)(x)=q_d^J L_(a,b,c) x^(dJ-1)+O(x^(dJ-2)).

Therefore its degree is exactly dJ-1, and the coefficient c_(a,b,c)=q_d^J L_(a,b,c) is a specific nonzero integer. Clearing additive shifts does not alter this coefficient: their leading coefficients are all q_d, and the zero constant term of the un-cleared determinant kills any possible cross term from a lower coefficient of the clearing product.

The first matrix correction is bounded by j||C_1|| K^(j-1). Multilinearity of the determinant gives |c_(a,b,c)| <= C_M H(max(1,|q_d|)K)^(6H), so log|c|=O_M(H). The direct alternant bound in the confluent lemma gives the same conclusion. Lower coefficients can have logarithmic height O_M(H log H), but they are not used to charge bad primes.

There are O(H^3) gap patterns and only finitely many fixed matrices. Taking E_H to contain E_0 and their certified coefficients yields

    log|E_H|=O_M(H^4),  sum_(p|E_H) log p=O_M(H^4).

Every identically zero reduction of a gap polynomial is therefore charged. Outside E_H the polynomial is nonzero modulo p and has O_M(H) roots. This is the necessary arithmetic step between characteristic-zero nonvanishing and finite-field root counting.

## 6. Singular blocks and roots in extension branches

Partition each parity class of the actual interval into blocks of H parity positions. A transfer between parity positions uses all intermediate integer positions, so one must discard a block if its entire integer span meets a matrix denominator or source singularity. The manuscript uses precisely this rule. Each of the O_M(1) singular positions meets only a bounded number of parity block spans, so only O_M(H) positions are lost. All required intermediate transfers in the other blocks are defined, and their starting states are nonzero.

For z observed zeros in a remaining block, the first max(0,z-3) zeros start quadruples of successive zeros. Each start is charged once to its gap pattern 1<=a<b<c<=H. The four rows annihilate the same nonzero state over the branch residue field, which forces their determinant to vanish.

Although the state and weights may lie in F_(p^f), the cleared determinant polynomial lies in F_p[x], and its argument is the integer start reduced in F_p. Its vanishing in the extension is exactly its vanishing in the prime field. Thus there are still at most O_M(H) possible starts per pattern; no factor p^(f-1) or other branch-degree loss appears. Distinct starts remain distinct residues by the interval bound.

The O(H^3) patterns contribute O_M(H^4) charged starts. The at most three uncharged zeros per block contribute O_M(p/H+1). Discarded positions and endpoint margins are absorbed, proving

    N_(e,p,P)(X) <= C_M(p/H+H^4).

The argument needs no transfer-matrix invertibility. Summing over primes above p with log N(P)=f_P log p costs exactly sum f_P=r, because p is unramified. The constants are independent of q and of the branch degree.

For H=floor(c_M log p) with sufficiently small positive c_M, the certified nonzero coefficients all have absolute value less than p for large p. None can then vanish modulo p. Since H^4=o(p/log p), this proves the claimed prime-uniform bound whenever at least one weight is nonzero. The one-source case has the inherited H^3 term and the same prime-uniform conclusion.

## 7. Log-weighted average, exceptional weights, and truncated valuations

For P<p<=2P take H=max(3,floor(P^(1/5))). At good primes, Chebyshev's theta(2P)=O(P) and the root bound give

    O_M(P^2/H+P H^4).

At primes dividing E_H, the trivial O_M(P) actual interval length, multiplied by sum_(p|E_H)log p, gives O_M(P H^4). Both bounds are O_M(P^(9/5)). Since every actual p is at most 2hX+r/2, the dyadic sum is geometric and is O_M(X^(9/5)). The one-source case substitutes H=P^(1/4) and O(H^3), yielding 7/4. In particular the argument preserves the logarithmic prime weights and incurs no extra log X loss.

For every p-adically integral z, including zero,

    min(v_P(z),2) <= 2 * 1_(z=0 mod P).

Outside p=7 this gives the stated domination of the actual absolute truncated difference by twice the two first-layer supports. It does not attempt to lift a mod-p identity to mod p^2. Fixed small-prime, denominator, and boundary-unit exceptions each occur in the moving band for only O_M(p) values of m and have a finite total cost depending only on M.

For a nonzero algebraic-integer coefficient C, any branch at which it is nonunit lies over a rational prime dividing |N(C)|. The manuscript conservatively excludes all such rational primes for either nonzero weight. Their actual number of admissible m is at most C_M min(X,p); each branchwise absolute truncated difference is at most 2; and sum f_P=r. Their total is therefore at most C_M E_q(X). This remains valid if one coefficient reduces to zero at some branches, if both do, or if they have deeper valuations. No nonexistent nonzero source is assigned to such branches.

The elementary bounds E_q(X)<=X log Delta_q and E_q(X)<=sum_(p|Delta_q)p log p are correct. For fixed q the latter is finite, proving the stated O_(M,q) estimate. Algebraic coefficient norms are nonzero integers, and zero coefficients are explicitly omitted from the product.

If A=B=0, W_0=W_1=0 and the actual two truncated valuations are both 2. Hence the difference is exactly zero despite a maximal raw zero count. The added genuine example M=18, q=(1,-1,1) on primitive indices (1,5,7) is correct: independently reducing the sine-ratio polynomials modulo theta^3-3theta-1 gives U_q(1)=U_q(2)=0. Nonzero q alone cannot justify a raw zero-count claim.

## 8. Retained budget and density consequence

Triangle inequality combines the reviewed upper-half average with this second-band average. A dyadic Markov argument gives O_(M,q,epsilon)(X^(4/5)) integers m<=X for which |F_2(m)|>epsilon m, and the same exponent for the combined top two bands. This is a natural-density assertion. It does not prove a pointwise o(m) bound or a favorable sign.

The terms G_1/G_0, the remaining band sqrt(T_m)<p<=T_m/3 with all original t terms, the explicit small-prime/ramification remainder, and all Archimedean conjugate costs remain present. The original signed comparison still contains

    [7s_*/(3m)](7/2)^(r-1) N(C_0)/N(C_1),

and still needs the entire content logarithm to exceed -log m plus the stated constant, before addressing any stronger absolute analytic budget. The new estimate pays none of those unproved signed costs. It never propagates the chosen embedding's vanishing relation to other embeddings.

## 9. Independent computation and reproducibility

The independent checker is portable and reads only the theorem's two certificate JSON files in its parent directory. It writes only its own `independent-checks.json`. Run:

    python independent_audit/independent_check.py

Its exact checks include two bivariate certificate identities, two generic source-leading calculations, two generic boundary-ratio first-order calculations, the minimal-gap coefficient with symbolic perturbations, and all 120 symbolic confluent gap patterns through H=10. It also checks the actual interval, both cutoffs, factorial units, weighted recurrence states including zero weights, and genuine M=12 quadratic coefficient algebras. The latter include inert degree-two fields and split branches; branch valuations are evaluated modulo p and p^2 using explicit Hensel-lifted square roots at split primes.

The complete counts are in `independent-checks.json`. The main replay contains 9,539 endpoint equivalences, 1,890 cutoff reductions, 30,748 boundary-unit checks, 60,372 weighted transitions, 2,452 quadratic-algebra transitions, and 7,470 all-branch actual normalization/cost checks. The nonzero-direction both-zero example is checked symbolically as well.

The producer second-band checker was inspected and replayed in an isolated temporary copy, so no producer files were changed. Its result exactly matches the supplied output. The producer confluent checker was also replayed through H=8, passing 168 exact coefficient cases across its three perturbation choices; its Jacobi--Trudi Schur computation provides an additional implementation distinct from the independent checker's direct confluent alternant.

No source or remote repository was modified by this reviewer. Only files in this separate audit directory were authored. `PROVENANCE.json` records final reviewed source hashes and the inherited arithmetic input locations; `SHA256SUMS` covers this audit bundle.
