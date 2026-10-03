# Independent audit: the actual source-orbit identity

2026-10-03. Independent mathematical audit of the actual source-orbit deductions from the two published source reports.

## Verdict

**The proposed identity is correct, including its positive sign and the constant 8192.** It holds on the actual fifteen-dimensional solution space of the cancelled source equation, without irreducibility, and hence on the canonical source germ. The stronger lower bound is also valid: the canonical source's monodromy orbit has dimension exactly 15 away from xi = 1/3, 1/2, 2/3 in the interval (0,1), and at least 13 at those three parameters. The universal lower bound 11 follows directly from the displayed identity.

Use compatible based generators at 0 and 1/16 so that their product represents the inverse infinity monodromy. Reversing conventions and interchanging product order do not change the characteristic polynomials here. Inversion symmetry alone does not justify arbitrary independent path conjugations.

These are statements about a **nonzero individual scalar source S**, or a full vector germ possessing an equivariant nonzero projection onto that source. They do not, without an additional argument, give the same lower bound for a scalar moment output or an aggregate source combination that might cancel.

## 1. The actual source and its reduced equation

From ACTUAL_FULL_SOURCE_CLOSURE.md, Sections 2 and 4, at d=2 the coefficient ratio is

    a_(k+1)/a_k =
      product_(j=2..5)(4k+j) (k+1)^4 ((k+1)^2-xi^2)^6
      / [(k+1)^12 (k+2)^4 ((2k+1)^2-xi^2)((2k+2)^2-xi^2)].

The original 20F19 parameters in the second supplied report contain five upper parameters 1 and eleven lower parameters 1. Cancelling five exact pairs gives

    upper: 1/2, 3/4, 5/4, (1-xi)^6, (1+xi)^6
    lower: (1-xi)/2, (2-xi)/2, (1+xi)/2, (2+xi)/2, 1^6, 2^4.

There are exactly 15 upper and 14 lower parameters. The independent symbolic check gives

    a_(k+1)/a_k = 16 product_upper(k+a) / [(k+1) product_lower(k+b)].

Thus the function is the specified 15F14 at 16z, with constant coefficient 1. The parametric excess is exactly 5/2. The usual hypergeometric scalar operator consequently has order 15 and singularities only at 0, 1/16, infinity. Additional parameter coincidences at exceptional xi do not invalidate this order-15 ambient equation.

The eigenvalues at 0, including the implicit lower parameter 1, give

    g(X) = (X-1)^11 Q(X),
    Q(X) = X^4 - 2c X^2 + 1,
    c = cos(2 pi xi).

Indeed the remaining four eigenvalues are +/- exp(+/- pi i xi). At infinity the upper parameters give

    f(X) = (X+1)(X^2+1)(X^2-2cX+1)^6.

Both spectra, with multiplicity, are closed under inversion. No semisimplicity at 0 or infinity has been assumed.

## 2. The reflection survives every relevant resonance

At 1/16 the local exponents are 0,1,...,13,5/2. More robustly, the scalar companion system has a rank-one residue with its single nonzero eigenvalue equal to 5/2-14 = -23/2. Thus positive-integer Frobenius recursions are invertible, yielding fourteen analytic solutions, together with one nonintegral-exponent solution. The local monodromy is identity on a hyperplane and -1 on the complementary line.

Therefore T is a nontrivial rank-one reflection, T^2=I, and

    E=(I-T)/2=h ell,     ell(h)=1.

This reasoning is local at 1/16 and uses neither global irreducibility nor separation of exponents at 0 or infinity. Reducibility at the exceptional parameters therefore causes no defect in this step.

## 3. General rank-one lemma and the adjugate sign

Let char(B)=g=(X-1)^m Q, with Q(1) nonzero. Let

    A=(I-2h ell)B,  char(A)=f,  f(1) nonzero,

and let S be a nonzero vector with BS=S. Since

    I-A=(I-B)+2h ell B

is invertible and differs from I-B by rank at most one, I-B has nullity exactly one. Thus the 1-primary subspace of B is a single Jordan block of size m.

The polynomial adjugate formula gives, with no sign change,

    R=(B-I)^(m-1)Q(B)=adj(I-B).

For example, this follows by evaluating

    adj(XI-B) = [g(X)I-g(B)]/(XI-B)

as a polynomial divided difference at X=1. Hence BR=R and the image of R is the line spanned by S. Write Rh=aS. The determinant lemma now gives

    f(1)=2 ell B R h=2 ell R h=2a ell(S).

Consequently ell(S) is nonzero, and

    R E S = R h ell(S) = f(1) S / 2.

In the present case m=11 and

    f(1)/2 = 2(2-2c)^6 = 8192 sin(pi xi)^12.

Both Q(1)=4 sin(pi xi)^2 and f(1) are nonzero for every noninteger real xi. This proves the requested identity on the actual source germ S0, not merely on a hypothetical cyclic vector or a companion-model substitute.

It also proves that Q(B)E S0 has nilpotent height exactly 11 under B-I: its tenth image is nonzero and its eleventh image is zero. The corresponding eleven vectors are independent.

## 4. Stronger dimension bound: valid for the actual reflection vector

Let W be the monodromy span of S0. Since ell(S0) is nonzero, E S0 spans the actual reflection image, so h belongs to W. Both A and B preserve W, and A and B induce the same endomorphism on V/W, because their difference has image contained in the line spanned by h. The characteristic polynomial H of that quotient therefore divides both f and g. It follows immediately that

    dim W >= 15-deg gcd(f,g).

Equivalently, the matrix determinant lemma gives the transfer identity

    f(X)/g(X) = 1 + 2 ell B (XI-B)^(-1) h.

Its reduced denominator g/gcd(f,g) divides the B-cyclic minimal polynomial of h, and therefore also that of E S0. There is no missing assumption that the reflection vector be observable or fully cyclic: unobserved modes can only increase its cyclic dimension beyond this lower bound.

In fact the proved source identity puts S0 in C[B]h. Conversely h belongs to W, and C[B]h is invariant under B and T. Thus

    W = C[B]h = C[B]E S0.

Invariance under inverse generators follows from finite dimensionality and their invertibility. These statements use that the scalar source equation has precisely the three singular points above.

## 5. Complete exceptional-value calculation

The factor (X-1)^11 of g cannot meet f because f(1) is nonzero. Exact resultants of Q with the three factors of f are

    Res(Q,X+1)             = -2(c-1),
    Res(Q,X^2+1)           = 4(c+1)^2,
    Res(Q,X^2-2cX+1)       = 4(c-1)^2(2c+1)^2.

For 0<xi<1 the value c=1 is excluded. Hence only c=-1 and c=-1/2 remain:

- xi=1/2: Q=(X^2+1)^2 and gcd(f,g)=X^2+1
- xi=1/3 or 2/3: Q=(X^2+X+1)(X^2-X+1) and gcd(f,g)=X^2+X+1
- Every other xi in (0,1): gcd(f,g)=1

In particular the repeated roots at xi=1/2 do not increase the gcd degree beyond 2, because f contains X^2+1 only once there. At xi=1/4 or 3/4 the numerator multiplicities coalesce, but no common denominator root appears; these are not exceptions to the dimension-15 result.

For an assertion on all noninteger real xi rather than just the original source interval, state these exceptional classes modulo 1. The identity and lower bounds remain valid there. Integer xi are excluded; the argument does not address their meromorphic parameter limits.

The general argument proves only a lower bound 13 at the exceptional values, not an assertion of exact dimension 13 at all three. Exact 13 is immediate at xi=1/2 by the additional cancellation of upper/lower 3/4 and 5/4. At xi=1/3 it can also be proved: cancel upper/lower 2/3, remove the ratio (4/3)_k/(1/3)_k=3k+1, and write S=(3 theta+1)F for a 13F12. This supplies an upper bound 13, matching the proved lower bound. No exact-dimension claim at xi=2/3 is needed for the proposed theorem.

## 6. Transfer to every original integer d>=2

From the actual coefficients, including k=0,

    (theta+1)^(2d-4) S_(xi,d) = S_(xi,2).

This differential operator has single-valued coefficients and commutes with analytic continuation along matched paths. It therefore induces a surjection from the continuation-cyclic span of S_(xi,d) onto that of S_(xi,2). All proved lower bounds transfer. The same identity holds after E, since continuation and this operator commute. No identification of different full auxiliary realizations is required.

For a weighted channel c(r)S, the conclusion requires c(r) nonzero. Vanishing weights and cancellation between distinct channels cannot be ignored when applying the result to an aggregate target.

## 7. Exact logarithmic corollary

Let Pi_1 denote the generalized eigenvalue-1 projection for B. On its image, write N=B-I. Then N^11=0 and

    N^10 Q(B) Pi_1 = Q(1) N^10 Pi_1.

The complementary primary space is annihilated by Q(B). Dividing the proved source identity by Q(1) therefore gives

    (B-I)^10 Pi_1 E S0 = 2048 sin(pi xi)^10 S0.

For positive monodromy, log z changes by 2 pi i. Write the regular-singular integer-exponent sector as

    Pi_1 E S0 = sum_(j=0..10) a_j(z) (log z)^j,

with single-valued meromorphic coefficients near 0. Its degree is exactly 10, because its tenth variation is nonzero and its eleventh variation is zero. The elementary tenth finite-difference formula gives

    (B-I)^10 Pi_1 E S0 = (2 pi i)^10 10! a_10(z).

Since (2 pi i)^10 = -1024 pi^10, the proposed constant and sign are correct:

    a_10(z) = -2/10! * (sin(pi xi)/pi)^10 S0(z).

In particular this highest coefficient is holomorphic, even though the lower integer-sector coefficients need only be meromorphic. Replacing log z by log(16z), or changing its additive branch constant, does not change a_10. Reversing the loop also does not change the sign in this even tenth-power calculation.

For every nonzero integer n, B^n-I has the same kernel as B-I on the 1-primary space: their quotient is invertible there, with value n at B=I. Thus

    B^n E S0 != E S0    for all n in Z minus {0}.

This proves infinite, pairwise distinct zero-loop iterates of the projected source germ. It does not establish any scalar restored moment's nonfillability or observability.

The exact same logarithmic formula holds for d=2,3,4,5, with S0 replaced by S_(xi,d). Indeed cancellation of all 2d+1 upper parameters 1 leaves the same fifteen upper parameters as at d=2, and lower parameters consisting of the four xi-dependent ones together with 1^(10-2d), 2^(2d). Their monodromy characteristic polynomials are the same f and g, and the excess 2d-3/2 is still half-integral. For larger d, the equivariant map to d=2 guarantees a nonzero tenth integer-sector variation, but it alone does not bound the highest logarithmic degree by 10.

## 8. Independent checks and provenance

SymPy exact computations verified the parameter counts, the complete coefficient-ratio identity, excess 5/2, the constant f(1)/2, all displayed resultants, and the exceptional gcds. Additional exact rank-one companion-matrix checks at c=-1/2,-1,0,1/3 verified T^2=I, rank(T-I)=1, the adjugate formula and the source-eigenvector identity. Those matrix examples are algebraic QA only; the actual resonant monodromy representation was not assumed to be a companion pair.

Verified exact published input SHA-256 values:

- ACTUAL_FULL_SOURCE_CLOSURE.md: c17b980726bbef479ee1a987510fa8c3e5432501cd47c82f08ea19d5c749ec31
- EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md: 1dfd8a73cf42011b44ff48c41408948213dfc8c3d318324b03d66285df3909b5

The reproducible independent checker is `check_independent_rank_one.py`, with results in `independent-rank-one-results.json`. It passed 78 exact assertions, including explicit matrices, the CRT integer-sector projection, and the logarithmic coefficient. It does not import or execute the author checker.

## 9. Final author-deliverable review

Reviewed `deliverable/ACTUAL_SOURCE_T0_ORBIT_THEOREM_ZH.md` and `deliverable/check_source_orbit_exact.py`. **No mathematical error found.** The theorem correctly restricts exact order-15 formulas to d=2 through 5, handles resonances with a lower bound, transfers larger-d lower bounds equivariantly, and distinguishes source orbit statements from scalar moment observability. The author checker is consistent with the written claims; its polynomial companion calculation is appropriately described as algebraic QA rather than proof of an actual resonant companion representation.

The exactly-fifteen-dimensional conclusion concerns an individual d=2,...,5 source. A larger-d or full multichannel orbit need not have total dimension fifteen.

The main theorem already states these dimensional scopes correctly. The optional exact-dimension refinements at xi=1/3 and 1/2 in this audit are not required additions to the author theorem.

This audit independently checks the asserted new source-orbit deductions from the supplied actual source coefficients. It does not claim to have re-audited the surrounding Pearson closure, arithmetic hypotheses, full moment observability, or any global cancellation word.
