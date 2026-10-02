# Independent audit of the actual full extension at 1/16

2026-10-02. This is a narrowly scoped mathematical audit, not a complete acceptance of the inherited ray/trace/CDT manuscript and not a proof of the original conjecture.

## Current verdict

The new local conclusion is valid for the actual fixed-q ray and every fixed admitted integer d≥2, conditional only on the explicitly identified exact Pearson functional identities and ray definitions. The exact high-three-moment quotient removes the x=0 low-jet sector before any limit is taken. Its homogeneous generating operator is ordinary at 1/16. Every actual source branch has an analytic plus half-integer local expansion, and an ordinary forced extension cannot create logarithms from that class. Consequently every reachable b_d branch is holomorphic at 1/16 and every reachable a_d branch satisfies T_16²a_d=a_d and becomes meromorphic under t=u².

The source all-branches claim can be checked without an irreducibility assumption: the ordinary-derivative companion residue has rank one and its sole nonzero eigenvalue is exactly β−p+1=−33/2, independent of both ξ and d. This gives a particularly direct nonresonance certificate.

This does not compute the other global monodromy generators, their connection matrices, or a saddle-good-sheet word. It does not improve the all-place arithmetic costs, prove trace independence or collision-freeness, produce a common admissible pullback, or overcome the inherited two-saddle capacity obstruction. No all-conjugates-zero assumption is used.

The main manuscript reviewed is `EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`, SHA256 `2800e63f89ad847de99e6d753fabe213cf2f93a74398c47cfeded6ecd7c4d923`. The companion independent checker imports no author or previous auditor code.

## 1. Exact dependencies and their review boundary

The public source commit is [99b8396f970dfc50841b512b34f04c749e02f72c](https://github.com/proffitteoy/Lobachevsky/tree/99b8396f970dfc50841b512b34f04c749e02f72c). This reviewer independently retrieved its complete Git tree, then recomputed each local snapshot's Git blob SHA from its bytes. All six matched. Exact repository paths, byte sizes, Git blob SHAs and SHA256 values are in `public-tree-pins.json` and `independent-exact-checks.json`.

The logical dependencies are narrower than the full set of stored snapshots:

1. **Required exact mathematical input:** `ray-sheet-research/ray-recovery/PEARSON_SOURCE_ORIGINAL.md`, under `research/structural-period/`, SHA256 `c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b`. The proof uses its even functional, its sourced identity (3.4), its source decomposition (4.1), and the two exact changes of rational weight (6.2), (7.1). These are mathematical identities, not saddle asymptotics or unproved global-monodromy assumptions. The source's displayed proof retains all interior contour residues, cancels the formal X coefficient separately, and does not require any period to vanish. This audit checks the new deductions from those identities; it is not a fresh full audit of every assertion of that precursor.
2. **Required definitions only:** `ray-sheet-research/ray-recovery/ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH_RECONSTRUCTED.md`, SHA256 `aaf6dfca18f4609fd95a51bd11a14ad0679727779ba69cd7fba357f10df3c937`. Used for the actual A_k, B_k, gamma_k, epsilon and a_d,b_d normalization. This is a reconstruction. It must not inherit the unavailable original ray manuscript's byte hash or a full-review status. The local theorem below does not use its arithmetic G-function certificate, saddle asymptotics, trace independence, or scaled-value separation claim.
3. **Cross-check, independently rederived here:** `ray-sheet-research/section9-review/SECTION9_FOCUSED_REVIEW.md`, SHA256 `54937256c73d6246c11cb83338bcf28659b981b335e68fb26103925be0696f94`. Its normalized transfer argument agrees with Section 3 below. Its review was already explicitly limited to the containing singular set and retained zero as a possible singularity on returned branches.
4. **Context and optional corollary input:** `ray-sheet-research/sheet-access/ACTUAL_LOCAL_MONODROMY_AND_SHEET_ACCESS_ZH.md`, SHA256 `114fbd70c8f3b3448ad6da382530d481ad1423052c0fb9c36da85ca413d7864e`. The source local-type claim is reproved below. The saddle rank-one/unipotent claims and their asymptotic inputs are not promoted to unconditional results by this audit.
5. **Not needed for the main proof:** `ray-sheet-research/period-geometry/EXACT_PERIOD_AND_SHEET_ACCESS.md`, SHA256 `12b7e787595c895dd6f98e8cd9f7087cc49b79aee453efd8aa4ad47ba20b5a2d`. The local theorem does not rely on a contour-intersection computation or an inferred vanishing-cycle connection matrix.
6. **Author regression dependency only:** `pearson-fixed-system/check_pearson_system_independent.py`, SHA256 `96fdfd3c5fb850d98fdcb5492760c6ac6d738b065b1fb5f532ff4b195ecdd6d6`. The author openly reuses its helper definitions. This review's new checker does not import them; the separate author rerun is identified as regression testing.

For the hypergeometric local exponents and the existence of the analytic sector, the cited primary reference is [Beukers–Heckman, Inventiones 95 (1989), Section 2, equations (2.6)–(2.8) and Proposition 2.8](https://math.uchicago.edu/~drinfeld/Hypergeometric_motives/Beukers-Heckman.pdf). Proposition 2.8 does not impose the irreducibility assumptions appearing later in the paper. No global classification theorem is used. Section 5 below gives the direct residue argument needed here, including the parameter derivatives, so there is no reliance on a generic-parameter shortcut. No third-party article body is redistributed.

## 2. Finite-parameter quotient and exceptional denominators

Work with M≥3, integers N≥0, J>N, and even moments u_e=F(x^(2e)). Write b=M(N+1). The exact Pearson polynomial

    P_n=x^4[(x−b)^6(x+MJ)x^(2n)
             −(x+b)^6(x−MJ)(x+M)^(2n)]

is divisible by x^4 for every n≥0. Its degree is at most 2n+10 and the coefficient at that degree is

    kappa_n=−2M(6N+6+n−J).

The even functional kills every odd term. Therefore, if J<6N+6, all kappa_n are nonzero and each u_(n+5) is recovered using only u_2,...,u_(n+4) and the complete source. This is an exact identity before normalization or passage to a limit. It cannot introduce u_0 or u_1 at a later reconstruction step.

The N step multiplies the test polynomial by (b²−x²)^6. Starting from x^(2e), e=2,3,4, only moments with index at least two occur. The maximum index is ten, requiring six successive Pearson divisions. The original N-step denominator product over n=0,...,5 remains a valid certificate. The functional transport requires J≥N+2 so that the target still has J>N+1.

For the J step let a=M(J+1) and

    B(x)=(x−b)^6(x+a)−(x+b)^6(x−a),
    D_2=2a(a−b)^6,
    Q_2=(B−D_2)/(a²−x²).

B is even of degree at most six; B(a)=D_2 and B(−a)=D_2. Division by the polynomial with leading coefficient −1 gives an even polynomial Q_2 of degree at most four with integer coefficients in a,b. The exact new-parameter Pearson identity and the weight relation give

    S_new(1)=F_new(x^4B)
            =D_2 u_(2,new)+F_old(x^4Q_2).

The last term uses only u_2,u_3,u_4. The remaining moments follow from

    u_(3,new)=a²u_(2,new)−u_(2,old),
    u_(4,new)=a²u_(3,new)−u_(3,old).

There is also a direct algebraic check against the full five-moment formula. If

    Q_0=(x^4B−a^4D_2)/(a²−x²),

then, identically for symbolic a,b,

    Q_0=x^4Q_2−D_2(x²+a²).

In the full formula, forming a^4u_(0,new)−a²u_(0,old)−u_(1,old) cancels both low inputs exactly and yields the displayed u_(2,new). This verifies a genuine finite-state quotient for arbitrary free-state data, not only on one actual solution or only at infinity.

All source coordinates remain present and use the original value/derivative update. For 1≤r<M and J>N≥0, a≥2M>r, so a²−r² is nonzero. Also a−b=M(J−N)>0 and D_2>0. No source denominator is silently removed. The old larger J denominator certificate continues to cover the quotient; this argument does not replace the arithmetic accounting with a cheaper unproved certificate.

There are real restrictions:

- At J=N, D_2 vanishes. This transport is not a construction from the pole-free chart
- At J=6N+6+n, the corresponding Pearson reconstruction denominator vanishes. The old cone is retained rather than continued through that resonance
- J transport itself can be written beyond the cone, but subsequent high-moment reconstruction requires a legal target
- At a=6b, B's top-degree term cancels, so “degree at most six/four” is the precise statement. The author corrected this harmless wording issue before the final hash was recorded
- The ray starts at k≥1; the k-dependent moment gauge is not evaluated at k=0

For the ray path (k,2k)→(k,2k+1)→(k,2k+2)→(k+1,2k+2), every required inequality holds for every integer k≥1. Its N-step and all supplementary denominators are therefore legal. The kernel discarded by the quotient is the space of the two free low even jets at x=0. Every target x^(2d) with d≥2 kills this kernel. The proof does not apply to d=1.

## 3. All blocks in the normalized limit

Use h=Mk at the intermediate points and scale u_e by h^(−2e); do not give the fixed-node source coordinates a moment-like scale. At J=2k+j,

    h^(−2n−11) P_n(hy)
      → y^(2n+4)[(y−1)^6(y+2)−(y+1)^6(y−2)]
      = −4 y^(2n+4) f(y²),
    f(z)=2z³−5z²−12z−1.

The scaled top coefficient is exactly −8−2(6+n−j)/k and tends to −8, never to zero. At each fixed r, A_−(r) and its x derivative have degree at most seven in k. The source row after normalizing the equation is consequently O(k^(−2n−4)). Induction through the finite six supplementary moments gives bounded homogeneous coefficients and source coefficients O(k^(−4)).

The normalized J map has raw scalar size h^(−2). In the high-u_2 formula, D_2/h^7 tends to four. The updated source is O(h^(−2)) times the old source; its contribution to S_new is O(h^5). Dividing by D_2, scaling u_2 by h^(−4), and compensating the J map by h² gives O(h^(−4)). The u_3,u_4 formulas preserve this estimate. Thus deleting the low block has not hidden a growing source-to-moment term.

For the limiting homogeneous moments each J step acts by multiplication by (4−z)^(−1). This is legal because f(4)=−1. The N step, after division by h^12, acts by (1−z)^6. Its source block tends to the identity and its derivative off-diagonal is O(k^(−2)). Each scaled J source block tends to (1/4)I, with derivative off-diagonal O(k^(−2)). Finally,

    h^8 gamma_(k+1)/gamma_k → 256

for every fixed d. The change from Mk to M(k+1) in the final moment gauge tends to the identity. It follows directly that A(k), B(k), C(k) are rational in k, A(k) and B(k) are bounded, B(k)→0, and C(k)→16I. Nothing about a fixed q makes d uniform in q; d is fixed only after the original direction is fixed.

The limiting moment algebra can be computed directly as Q[z]/(f). Multiplication by z² identifies it with the ideal generated by z² in Q[z]/(z²f); this is an isomorphism of three-dimensional vector spaces/modules because z²g is zero modulo z²f exactly when f divides g. The operation is multiplication by

    R(z)=256(1−z)^6/(4−z)^2.

Reducing z^iR modulo f for i=0,1,2, this reviewer independently obtains

    A_infinity = [  2135104,  26151808, 17177664
                    8588832, 105201088, 69095968
                   34547984, 423164640,277941008 ].

Its characteristic polynomial is exactly

    lambda³−385277200 lambda²+707092545536 lambda−17592186044416.

In particular,

    det(I−A_infinity/16)=−1556966864 ≠ 0.

The matrix orientation here is the action on functional moments (the dual action). Its eigenvalues are unchanged by a transpose convention. The exact reduction verifies the displayed orientation as well as its determinant. This argument is not a numerical eigenvalue extrapolation. Boundedness of the complete recurrence also proves exponential coefficient bounds and hence convergence of its initial generating germs; the local argument does not need to borrow the unreviewed all-place G-function claim to obtain analytic germs.

## 4. Recurrence-to-ODE ordinary-point certificate

Choose a nonzero common polynomial denominator Q(k) for A(k),B(k), and put P(k)=Q(k)A(k), R_s(k)=Q(k)B(k). Boundedness gives deg P,deg R_s≤H=deg Q and P_H=Q_HA_infinity. Summing the exact recurrence from k=1 yields

    [Q(theta−1)I−zP(theta)]U
       =zR_s(theta)V+Q(0)U_1z,
    theta=z d/dz.

The boundary coefficient is indeed Q(0), not Q(1): the left coefficient at z^k is Q(k−1)U_k. A later starting index only changes the polynomial boundary term.

The coefficient of theta^H is Q_H(I−zA_infinity). Since theta^H has top ordinary-derivative coefficient z^H, the top matrix is exactly

    z^H Q_H(I−zA_infinity).

At z=1/16 it is invertible by the exact determinant above. This makes the matrix operator ordinary there, despite its possibly high differential order. If H=0 the same conclusion is the invertibility of an algebraic matrix. Clearing extra index-denominators can add Euler factors but cannot invalidate this leading-matrix conclusion.

For the X coefficient, V is zero identically, on continuation as well as initially. The right side is a polynomial. An ordinary inhomogeneous operator with analytic forcing has only analytic local solutions. Thus every reached [X]U branch is holomorphic at 1/16. The recurrence-coordinate count three is not the dimension of the differential solution space, and is not asserted to be the minimal differential order.

## 5. Source local type on every continued branch

For xi=r/M in (0,1), the exact value-source germ is c(r)(S_(xi,d)−1), and the derivative-source germ is c(r)M^(−1) partial_xi S_(xi,d). Here c(r) is fixed during the parameter derivative. Direct cancellation of the product defining r_(k,2k)(r) with gamma_k gives

    S_(xi,d)=sum_(k≥0) (4k+1)![(1−xi)_k(1+xi)_k]^6
         /[(k!)^12(k+1)^(2d)(1−xi)_(2k)(1+xi)_(2k)] z^k.

The independent checker verifies the rational coefficient ratio for all symbolic k,xi. Together with the constant term one, this proves the hypergeometric identity; it is not a finite list of matching coefficients. Repeated parameter pairs can be retained without any cancellation. With w=16z, the order is p=16+2d and the excess is

    beta=2d−3/2.

Let the denominator parameter list have p−1 entries b_j and the numerator list p entries a_i. The exact scalar equation is

    [theta_w product_j(theta_w+b_j−1)
       −w product_i(theta_w+a_i)]S=0.

Its highest theta coefficient is 1−w; its next coefficient is sum b_j−(p−1)−w sum a_i. In ordinary w derivatives the top two coefficients are

    (1−w)w^p,
    [(1−w)binom(p,2)+sum b_j−(p−1)−w sum a_i]w^(p−1).

Use t=1−w and the derivative companion vector W=(S,S',...,S^((p−1))) with t derivatives. Its residue matrix has only its last row possibly nonzero, and

    trace R=beta−p+1=−33/2.

The trace is nonzero, so the residue has rank exactly one and is diagonalizable with eigenvalues 0 (multiplicity p−1) and −33/2. For analytic Frobenius solutions, each nI−R, n≥1, is invertible. Any W_0 in ker R generates a unique convergent analytic solution, giving p−1 independent analytic solutions. The nonzero eigendirection generates a convergent t^(−33/2) analytic vector solution: its shifted recursion is also nonresonant. In the scalar first coordinate its exponent is beta; equivalently the indicial polynomial has roots 0,1,...,p−2,beta. Since beta is nonintegral, none of these directions acquires a logarithm. Hence every local scalar solution is

    S=A_xi(t)+t^beta B_xi(t),

with A_xi and B_xi analytic. This includes the entire local solution space, not merely the radial asymptotic of the defining series. Accidental repeated/equal parameters or reducibility cause no difficulty.

The parameter-derivative issue also has an exact answer. In a small complex neighborhood of a fixed xi in (0,1), the initial denominator parameters avoid their excluded nonpositive integers. The differential coefficients and the series germ depend holomorphically on xi. The singular locations 0,1,infinity do not move. Both residue eigenvalues and beta are constant in xi, so the local Frobenius bases can be chosen holomorphically in xi with the same nonresonant recursions. Continuing along any fixed admissible finite path preserves holomorphic parameter dependence. Expressing that continuation in a local basis therefore gives holomorphic connection coefficients in xi. Differentiating commutes with that continuation and produces no derivative of a varying exponent, hence no log t.

Thus every actual value/derivative-source branch, and every finite z derivative of it, lies in

    C = O_t + t^(1/2) O_t[t^(−1)].

The Laurent pole order is finite. In particular the integer-exponent part is analytic: there is no hidden integer t^(−1) forcing term. This last distinction is essential; “meromorphic after double ramification” alone would not exclude a logarithm after an ordinary integration.

## 6. Why the full forced extension has no logarithm

For any ordinary matrix differential operator L at t=0, rewrite LY=F as a first-order equation

    W'=A(t)W+G(t),

where A is analytic. If F is in C componentwise, then so is G: division by the invertible leading matrix and analytic coefficient multiplication preserve C. Let Phi be an analytic invertible fundamental matrix at zero. Variation of constants gives

    W=Phi[C_0+integral Phi^(−1)G dt].

The analytic part of the integrand has an analytic primitive. Every nonanalytic exponent of the integrand is n+1/2 for an integer n in a set bounded below. Termwise integration divides by n+3/2, which cannot vanish. The resulting Laurent series remains convergent on the local punctured disk and still has a finite lower bound. Thus all local solutions, including arbitrary homogeneous integration constants, lie in C.

Applied to Section 4, the forcing zR_s(theta)V is a finite derivative combination of the actual sources, plus an analytic polynomial. It lies in C on every continued branch by Section 5. Therefore the full moment solution U lies in C on every such branch. This explicitly controls the source-to-moment extension. It neither deletes the source columns nor assumes an abstract extension splits merely because its quotient monodromy has order two.

## 7. Recovery of the actual a_d and b_d

For d=2,3,4 the needed moments are present. For fixed d≥5, the finite Pearson reconstruction expresses u_d as a rational-in-k row in u_2,u_3,u_4 and all source coordinates. Including gamma_k and the moment gauges changes only that rational row. The factors M^(2e)k^(2e), and every reconstruction denominator, remain in it; there is no uncharged change of normalization.

Clear an index denominator q(k). For the scalar target f this gives an equation

    q(theta)f=sum_j p_j(theta)Z_j + a polynomial boundary term.

At z=1/16 the Euler operator q(theta) is ordinary: its highest ordinary derivative coefficient is the nonzero leading coefficient of q times z^(deg q). It has no new finite nonzero singularity. Finite differentiation preserves C, and this ordinary inverse step preserves C by Section 6. For the X coefficient all forcing is analytic, so the reconstructed target is analytic. Even if an index denominator needed finite initial-term treatment, that would contribute only a polynomial; the actual legal positive-k ray has no vanishing reconstruction denominator in the first place.

The original signs are consistent:

    u_d=(−1)^d(A_k+XB_k),   epsilon=(−1)^(d+1),
    a_d=−sum_(k≥1) gamma_k u_d|_(X=0) z^k,
    b_d=−sum_(k≥1) gamma_k [X]u_d z^k.

Consequently, near t=1−16z=0, on every reachable sheet,

    b_d is holomorphic,
    a_d=A(t)+t^(1/2)B(t),  A analytic, B meromorphic of finite pole order.

This proves T_16 b_d=b_d and T_16²a_d=a_d. Under t=u² the latter is meromorphic. Because the statement applies to every continued germ, the same square relation holds for every conjugate of the local loop on the actual cyclic continuation module. The statement is not restricted to the initially selected approach path. It also holds after applying any coefficient embedding, without making any additional Xi_sigma vanish.

**Meromorphic is the certified conclusion for a_d, not holomorphic or removable.** A term t^(1/2−m) with integer m≥1 becomes u^(1−2m), a genuine pole on the quadratic cover. The proof excludes logarithms and essential singularities, but has not bounded all forcing/restoration orders so as to exclude these finite poles. The undifferentiated source channels themselves have exponent beta>0 and are holomorphic on that cover; their differentiated forcing and the reconstructed moment target cannot inherit that stronger conclusion without an additional order estimate. In contrast, b_d is separately proved holomorphic in the original t coordinate on every branch.

## 8. Optional commutator corollary: valid algebra, conditional saddle input

The separate manuscript `ACTUAL_SADDLE_COMMUTATOR_WORDS_ZH.md`, SHA256 `f6a6521cb36efac2975a66b7db9f7131b53566a09d70b59845e9bc330cea3810`, is also reviewed here. Its algebra is correct under its stated rank-one-unipotent saddle hypotheses. Those extra hypotheses retain their inherited conditional status; this audit does not independently certify all saddle asymptotics.

Let H be the full source-free, polynomial-constant-free differential solution sector, including the homogeneous kernels of the Euler recovery operators. It is not asserted to have dimension three. The main proof gives T²=I, T|H=I for T=T_16. For the full parameter-jet source realization this still holds: every source solution and its parameter derivative has the local basis of Section 5, so no larger solution space introduces an unexamined logarithmic source mode.

Put E=(I−T)/2. Under the additional saddle input T_j=I+h_j tensor ell_j, ell_j(h_j)=0, sources and polynomial constants are ordinary at the saddle. Thus im(T_j−I) lies in H, in particular h_j lies in H and Eh_j=0. All operators must be transported to the same regular basepoint with fixed approach paths.

Multiplication, with the rightmost factor acting first, gives

    K_j=T T_j T T_j^(−1)=I−2h_j tensor (ell_j E).

The quadratic correction vanishes because ell_j(Th_j)=ell_j(h_j)=0. For every i,j the product of the two variations is zero, since E h_j=0. Therefore K_i and K_j commute, K_j^n=I−2n h_j tensor(ell_jE) for every integer n, and T K_j T=K_j^(−1).

For fixed actual v the formulas

    ell_i((product_j K_j^(n_j))v)
       =ell_i(v)−2 sum_j n_j ell_i(h_j)ell_j(Ev)

and the two-coset version with a left factor T^epsilon follow exactly. The self-term j=i vanishes. The displayed integer-span criteria are therefore necessary and sufficient within the displayed subgroup. They are not a classification of the complete monodromy group, and the integer coefficients cannot be replaced by arbitrary complex coefficients.

Neither ell_i(h_j) nor ell_j(Ev) has been evaluated here. Thus the corollary supplies an exact candidate word family and an exact connection-constant criterion, but supplies no certified good sheet. The same caution applies to any simultaneous conditions required by the full trace package. Its text correctly retains zero/infinity monodromy and warns that a continued branch's fresh Taylor expansion does not automatically inherit the original arithmetic coefficient certificate.

## 9. What remains unproved and what costs remain

There is no hidden all-conjugates-zero hypothesis: the local theorem is independent even of Xi_id=0. Any later use of a vanishing relation must still use only the designated original one. Each Xi_sigma remains its own actual period in a_sigma+Xi_sigma b=g_sigma.

The manuscript's scaled-trace sentence is correctly conditional on the inherited separation of scaled registered values. If scaled singularities collide, the component-by-component “other components ordinary” argument needs separate checking; this local audit does not resolve such a collision by assertion. Neither trace linear independence nor a common admissible meromorphic pullback is proved here.

The fixed-q quantifier is unchanged. One may choose a sufficiently large fixed d for the original direction and then impose d≥2; one may not substitute a uniform d for all q. The original denominator sequence, Q_M, alpha_sigma, B_*=max(2M,13+2d), and tau=(1−m^(−2))(2B_*+4d) retain their original roles and costs. The small recurrence state is not evidence of cheap coefficient clearing, cheap determinant growth, or a reduced differential order.

The source and homogeneous results at 1/16 do not determine T_0,T_B,T_1,T_2,T_infinity or cross-saddle connection constants. The original Taylor germ's regularity at zero says nothing about a returned branch there. Making the 16 value meromorphic under double ramification alone cannot defeat a previously chosen obstruction based on two values from the B,1,2 saddle clusters. No positive CDT margin or original-conjecture proof is established.

## 10. Reproducible checks and their limits

Run the independent checker with Python and SymPy:

    python check_full_extension_independent.py --author-dir PATH_TO_AUTHOR_BUNDLE

It passed 84 exact checks, using symbolic polynomial/rational arithmetic and a 1 GiB address-space limit. It imports no author/previous-auditor helper code. The resulting `independent-exact-checks.json` records the checked manuscript hash and all public input pins. The checks include the symbolic free-state J quotient identity, the exact degree-drop exception, the direct three-dimensional quotient matrix, the exact determinant, the all-k/all-xi source ratio, the general-d excess and residue, the theta-to-ordinary leading coefficient, and a symbolic commutator representation.

Separately, this reviewer reran `check_three_moment_quotient.py`; its output is `author-regression-rerun.json`. That regression suite explicitly reuses the public Pearson auditor helper definitions and is not relabeled an independent implementation. Its 9278 exact assertions exercise finite actual states, the X coefficient, both transfers, and target restoration.

The finite tests are implementation checks. The arbitrary-parameter closure, all-branch source statement, convergence, ordinary lifting, and Euler restoration are established by the written arguments above. No numerical period values, numerical monodromy-word search, or finite sampling is used as their proof.
