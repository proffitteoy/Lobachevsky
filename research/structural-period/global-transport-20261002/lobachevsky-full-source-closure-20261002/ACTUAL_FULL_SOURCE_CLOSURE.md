# Actual finite source closure and full-core rank-one saddle theorem

2026-10-02. Exact derivation and checkers accepted by the independent full-source audit. This closes the explicit source-closure and source-ordinariness dependencies in §8 of the audited homogeneous saddle report. It does not evaluate any connection pairing, establish an integer cancellation word, or prove the original conjecture.

## 1. Result and precise scope

For every original integer M≥3, every original direction q, and every fixed d≥2 (in particular its original q-specific admitted d), the actual normalized high-three-moment recurrence has

    U_(k+1) = A_d(k) U_k + Σ_(r=1)^(M−1) B_d(k,r/M) V_(r,k), k≥1.       (1.1)

Here A_d is exactly the audited 3×3 rational transfer, V has two entries, and B_d is the explicit rational circuit in §3 and `source_closure.py`. Both intermediate Geronimus sources and the Christoffel sources are included. There is no truncation of the parameter derivative.

The value/derivative source pair has an explicit first-order rational differential realization with finite poles only at 0 and 1/16. The same is true after adjoining every inverse-Euler auxiliary needed by the rational forcing. Therefore the source subsystem is ordinary at each of the three actual saddles.

Using the original audited denominator Q_d, with H_d=max(21,2d+5), gives a full-core connection whose only saddle residue row is the final moment derivative row. Its residue has rank one, trace 2d+3−H_d<0, and nontrivial rank-one unipotent monodromy with the same source-free canonical image as the audited homogeneous system. Polynomial boundaries and all Euler kernel directions remain present. The precise proof is in §6.

An alternative completely polynomial clearing is also supplied. It has exactly H=2d+8M+32, leading moment block I−z A_infinity, and the same rank-one conclusion. This is proved by denominator and degree bounds, not by saying an arbitrary enlargement is harmless.

All these statements are formal/algebraic or local analytic. They use no vanishing period relation at all. Consequently, when the original physical hypothesis Xi_id(q)=0 is subsequently used, it remains the only such hypothesis; no Xi_sigma=0 at another embedding is introduced.

## 2. The actual normalization and its M dependence

Put xi_r=r/M and

    R_(N,J)(x)=∏_(j=1)^N(j²−x²)^6 / ∏_(j=1)^J(j²−x²),
    C_(k,d)=(4k+1)! / ((k!)^12 (k+1)^(2d)).

The raw source in the original Pearson report is v_r=c(r)r_(N,J)(r), z_r=c(r)r'_(N,J)(r). At the ray N=k,J=2k,

    V_(r,k)=(S_(r,k),T_(r,k))^t
             =C_(k,d)c(r)(R_(k,2k)(xi_r), ∂_xi R_(k,2k)(xi_r))^t
             =(gamma_k v_r, M gamma_k z_r)^t.                       (2.1)

Thus the second channel really is the parameter derivative, with its necessary factor M. The normalized moment coordinates are

    U_(e,k)=gamma_k u_(e,k)/(Mk)^(2e), e=2,3,4.                     (2.2)

Indeed r_(N,J)(Mx)=M^(12N−2J)R_(N,J)(x). On putting x=M x_tilde in the original Pearson identity, every term has the same factor M^(12N−2J+11+deg p). The scaled moments are M^−(12N−2J+2e)u_e. The resulting identities are exactly the M=1 formulas below, with the original c(r) and scaled formal parameter M²X. No arithmetic problem is replaced by an M=1 problem. In (2.1)–(2.2), all M powers cancel from A_d and B_d; the positions xi_r and source initial data retain the actual M and q.

## 3. Explicit rational B_d, with every intermediate source

All formulas in this section are dimensionless. For one source position xi, let its two raw channels be (v,zeta)=(cR,cR'). At one step act on the five-entry column (u_2,u_3,u_4,v,zeta). Different source positions add linearly in the first three outputs.

### 3.1 Geronimus step J→J+1

Set a=J+1, b=N+1, g=a²−xi², and

    B(x)=(x−b)^6(x+a)−(x+b)^6(x−a),
    D=2a(a−b)^6,
    Q_2(x)=(B(x)−D)/(a²−x²),
    C_J=[[1/g,0],[2xi/g²,1/g]],
    phi(x)=x^4(x−b)^6(x+a),
    sigma_phi(xi)=(phi(xi)+xi phi'(xi), xi phi(xi)).

Q_2 is an even polynomial of degree at most 4. Let h be the row with entries

    h_f=−[x^(2f−4)]Q_2/D, f=2,3,4.

Then the complete high-moment/source step is

    T_J=[[J_hom,K_J],[0,C_J]],
    J_hom rows = h, a²h−(1,0,0), a^4h−(a²,1,0),
    K_J=(1,a²,a^4)^t sigma_phi(xi) C_J/D.                     (3.1)

In particular the source is evaluated AFTER the source update C_J, at the NEW Pearson parameter J+1. This is needed for the actual Geronimus transfer.

To derive (3.1) from the full five-moment formula, its polynomial quotient is

    (x^4 B(x)−a^4D)/(a²−x²)=x^4Q_2(x)−D(x²+a²).

Multiplying the full u_0,new formula by a^4 and using twice u_e,new=a²u_(e−1),new−u_(e−1),old cancels both u_0,old and u_1,old. It gives

    u_2,new=(S_new(1)−F_old(x^4Q_2))/D,

then the other two rows follow. This proves closure of the actual sourced high-three quotient, not just its homogeneous quotient.

### 3.2 Christoffel step N→N+1

At the old parameters put b=N+1, A_−=x^4(x−b)^6(x+J), A_+=x^4(x+b)^6(x−J). Start with row vectors E_2,E_3,E_4 selecting the first three entries of the five-entry column. For n=0,…,5 define

    P_n(x)=A_−(x)x^(2n)−A_+(x)(x+1)^(2n),
    kappa_n=−2(6N+6+n−J),
    E_(n+5)={ (0,0,0,sigma_(A_minus x^(2n))(xi))
                   − Σ_(e=2)^(n+4) [x^(2e)]P_n E_e } / kappa_n.   (3.2)

Both Pearson polynomials are divisible by x^4, so no u_0 or u_1 term was deleted from this sum. Formula (3.2) includes the full value and derivative source at every recovered moment.

The top three rows of T_N are

    (T_N)_e=Σ_(l=0)^6 binom(6,l)b^(12−2l)(−1)^l E_(e+l), e=2,3,4.

Its bottom-right block is

    C_N=[[h,0],[h',h]], h=(b²−xi²)^6, h'=−12xi(b²−xi²)^5,        (3.3)

and the bottom-left block is zero.

### 3.3 The actual normalized ray

Write

    g_d(k)=∏_(i=2)^5(4k+i)/(k+1)^12 · ((k+1)/(k+2))^(2d),
    D_k=diag(k^4,k^6,k^8,1,1).

The explicit rational circuit is

    T_d(k,xi)=g_d(k) D_(k+1)^−1
                T_N(k,2k+2;xi) T_J(k,2k+1;xi) T_J(k,2k;xi) D_k,
    A_d=(T_d)_[1:3,1:3], B_d=(T_d)_[1:3,4:5].                 (3.4)

All three factors are evaluated at the displayed successive parameters. In D_k the last two entries are 1. The intermediate source states are the actual C_J and C_N updates; no assumption that they equal the beginning-of-ray source was made.

`source_closure.py` implements (3.1)–(3.4), including symbolic k and arbitrary rational xi. `symbolic-ray-d2-xi-one-third.json` records an exact expanded rational witness, not an interpolation. The construction itself, rather than that sample, specifies B for every M,d.

## 4. Finite ordinary source subsystem

The lower-right block of (3.4) is exactly

    [[tau_d,0],[∂_xi tau_d,tau_d]],
    tau_d(k,xi)=g_d(k) ((k+1)²−xi²)^6 /
                    (((2k+1)²−xi²)((2k+2)²−xi²)).              (4.1)

This follows by multiplying derivative/value product-rule matrices. Define the untruncated source series, including its known boundary coefficient,

    S(xi,z)=Σ_(k≥0) C_(k,d)R_(k,2k)(xi) z^k, S(xi,0)=1,
    T(xi,z)=∂_xi S(xi,z), T(xi,0)=0.                          (4.2)

The actual r channels are c(r) times these series. Their rational ratio tends to 16, so the Taylor germs converge for |z|<1/16. Define polynomials

    q_s(k)=(k+1)^12(k+2)^(2d)((2k+1)²−xi²)((2k+2)²−xi²),
    p_s(k)=∏_(i=2)^5(4k+i)(k+1)^(2d)((k+1)²−xi²)^6,
    L_s=q_s(theta−1)−z p_s(theta), theta=z d/dz.              (4.3)

They have the SAME degree n=2d+16, with leading coefficients 16 and 256. Since q_s(−1)=0 identically in xi, the complete equations, including the k=0 boundary, are

    L_s S=0,
    L_s T=−(∂_xi L_s)S.                                    (4.4)

Let l_j(z,xi) be the coefficient of theta^j in L_s. Then

    l_n=16(1−16z), ∂_xi l_n=0,
    deg_theta(∂_xi L_s)≤n−2.

An explicit first-order realization uses (S,theta S,…,theta^(n−1)S,T,…,theta^(n−1)T). Its two final equations are

    theta^n S=−Σ_(j<n)l_j theta^jS/l_n,
    theta^n T=−Σ_(j<n){l_j theta^jT+(∂_xi l_j)theta^jS}/l_n. (4.5)

All other equations are the usual derivative shifts. `source_companion(d,xi,z)` returns exactly this 2n×2n matrix. Its entries have no finite poles except 0 and 1/16, for EVERY fixed xi. There are no divisions by xi or by a parameter-dependent leading coefficient.

The actual saddle reciprocals are roots of the audited cubic

    chi(lambda)=lambda^3−385277200lambda²+707092545536lambda−17592186044416.

Its constant term is nonzero, chi(16)=−6377336274944 is nonzero, and the three roots are distinct. Therefore every actual source value AND its parameter derivative is ordinary at every saddle on every continued branch. This conclusion comes from the explicit differential equations; it is stronger than convergence of one Taylor branch.

For the actual coefficients c(r), adjoin a constant coordinate c_r with c_r'=0. The truncated forcing input is S_r−c_r, while T_r already has zero constant term. Equivalently L_s(S_r−c_r)=z p_s(0)c_r. Thus the source boundary polynomial has been retained explicitly, not discarded.

## 5. Closure with the audited H_d, using inverse-Euler states

Use the original audited Q_d,P_d and H_d:

    Q_d=k²(k+1)^max(16−2d,0)(k+2)^(2d+1)(4k+7)(4k+9)/16,
    L_d=Q_d(theta−1)I_3−zP_d(theta).

Set D_r(k)=Q_d(k)B_d(k,xi_r), a 3×2 rational matrix. Summing (1.1) at k≥1 gives the exact differential equation

    L_d U = z Σ_r D_r(theta)(S_r−c_r,T_r)^t
                   + Q_d(0)U_1 z.                         (5.1)

The displayed last term is identically zero because Q_d has k². The first term is NOT silently zero: in particular S_r is truncated using the retained constant c_r. Rational Euler multipliers in (5.1) mean coefficientwise multiplication on k≥1.

Here is a completely finite first-order realization of that meaning. Every denominator in (3.4) factors into linear factors in k for fixed rational xi. A safe list is given in §7. For 0<xi<1 every denominator root alpha satisfies alpha≤0. Thus none meets k≥1. Take the ordinary rational partial-fraction decomposition of each entry:

    D(k)=p(k)+Σ_(alpha,j) a_(alpha,j)/(k−alpha)^j.

For each input f=S_r−c_r or T_r and each needed pole alpha, append a finite chain

    z y_1'=alpha y_1+f,
    z y_j'=alpha y_j+y_(j−1), j=2,…,m_alpha.              (5.2)

Its actual solution is y_j=Σ_(k≥1)f_k/(k−alpha)^j z^k. For alpha=0 this explicitly fixes the zero constant coefficient. All homogeneous Euler kernels remain part of the ambient first-order system; they have not been quotiented out. On a neighborhood of a nonzero saddle, every such kernel, including z^alpha(log z)^j, has an ordinary analytic branch.

The polynomial part p(theta)f is an explicit linear output of the source state (4.5). In fact the degree bound in §7 gives deg p≤H_d−4<2d+16=n, so the displayed source jets already suffice without any further differentiation. More generally, differentiating an output row and reducing by the ordinary source connection is also valid. This may introduce powers of z and 1−16z in denominators, and introduces no saddle denominator. Constant coordinates are reduced by theta c_r=0.

Consequently (4.5), the constant coordinates, and (5.2) form an explicit finite acyclic source/Euler subsystem Z'=A_source(z)Z, ordinary at all saddles, with an explicit output F(z)=F_row(z)Z equal to the right side of (5.1). Partial fractions are a finite rational algorithm with the displayed denominator factors, not an existence assertion about an unspecified differential equation. The moment equation stays at exactly H_d; no denominator enlargement is needed.

## 6. Full-core rank-one theorem, including all ambient directions

Write L_d=Σ_(j=0)^H C_j(z)theta^j, H=H_d, and W=(U,theta U,…,theta^(H−1)U). Its final equation is

    theta^H U=(I−z A_infinity)^−1
                    (F_row(z)Z−Σ_(j<H)C_j(z)W_j).       (6.1)

Together with the source system, this is the promised finite first-order connection. The source block has no moment feedback and is ordinary at every saddle. All moment rows except the final one are ordinary there.

At r=1/lambda put t=1−z/r and write the spectral projector of A_infinity as Pi=v w, wv=1. The inverse in (6.1) has residue Pi/t in t. Thus the full residue has exactly the form

    R_full=e b_full,

where e is supported in the final three moment derivative coordinates, with value v. The source columns merely append entries to b_full. They do not affect its contraction with e. The audited homogeneous calculation therefore gives

    b_full e=tr R_full=2d+3−H=−m<0,
    R_full²=−m R_full.                                  (6.2)

In particular its rank is exactly one. At every positive integer n, nI−R_full is invertible. The convergent analytic Frobenius recursions therefore provide exactly D_full−1 independent analytic solutions, parametrized by ker R_full.

The subspace Z=0 is invariant and contains the entire audited homogeneous moment connection, including its nonzero logarithmic solution. Hence full local monodromy fixes a codimension-one subspace and has a nonzero variation. Its variation is precisely the already audited analytic source-free image line. It is therefore nontrivial rank-one unipotent, not merely a connection with a rank-one residue. In the original canonical scale,

    T_r−I=hhat_r,d tensor ellhat_r,d(full),
    (hhat_r,d)_U=v t^(2d+2)/(2d+2)!+O(t^(2d+3)),
    (hhat_r,d)_Z=0, ellhat_r,d(full)(hhat_r,d)=0.          (6.3)

The full row may have source components; those are the actual extension data, not a computed cross-saddle value.

There are D_full−1 analytic solutions and the remaining homogeneous exceptional solution has moment coordinates analytic plus holomorphic times log t, with no scalar pole, by the audited result. These span the full solution space. Thus EVERY full-core moment solution has this same pole-free scalar form. Adding arbitrary source/Euler initial directions has not created an extra bad row.

### 6.1 The unchanged-H core is globally Fuchsian

The inequality H_d−4=max(17,2d+1)<n=2d+16 shows that the polynomial part of every D_r is read directly from the existing source jets. Its remaining partial-fraction outputs are constant linear combinations of the Euler chain states. Thus the right side of (5.1) is z G Z with G a CONSTANT matrix. In the z-connection the moment-to-source coupling is exactly (I−zA_infinity)^−1 G in its final block row.

Consequently the displayed unchanged-H realization has only simple finite poles at 0, 1/16, and the three saddles: source companion rows have denominator z(1−16z), Euler rows have denominator z, and the moment block has the audited simple saddle inverse and a factor 1/z. Moreover A_infinity is invertible, so every entry is O(1/z) at infinity. The full unchanged-H core is therefore Fuchsian at infinity too, in this very gauge. This statement concerns the full core connection, not a derivative-output scalar equation obtained after elimination.

The exported M=3,d=2 example is a 188×188 sparse rational matrix in `full-companion-M3-d2.json`. Its metadata specifies every source block, constant boundary coordinate, and Euler chain. `check_export_fuchsian.py` independently reads that export and verifies the allowed finite pole divisor, squarefree denominators, and O(1/z) behavior for every nonzero entry.

## 7. A rigorous polynomial denominator clearing, if desired

The following explicit safe denominators clear whole raw blocks:

    delta_J(N,J;xi)=2a(a−b)^6(a²−xi²)^2,
    delta_N(N,J)=∏_(n=0)^5 2(6N+6+n−J).                  (7.1)

For J this follows directly from (3.1), including C_J; for N, successive recovery in (3.2) divides once by each kappa_n, and all other operations are polynomial. Along the ray, all their zeros in k are nonpositive. All actual k≥1 are in the original admissible cone; in particular no original division by zero is hidden.

A common denominator clearing A_d and every B_d(k,xi_r) is the MONIC version of

    Q_safe(k)= k^6 (k+1)^26 (k+2)^(2d) (2k+1)(2k+2)
                 ·∏_(n=0)^5(4k+4+n)
                 ·∏_(r=1)^(M−1){((2k+1)²−xi_r²)^2
                                  ((2k+2)²−xi_r²)^2}.   (7.2)

The factor (k+1)^20 before the J denominators clears the gamma denominator (k+1)^12 and the largest output moment gauge (k+1)^8; the favorable numerator (k+1)^(2d) was not needed. The two J factors supply k^6(k+1)^6(2k+1)(2k+2), and the N factor supplies the six remaining linear factors. Thus (7.2) is sufficient directly from the circuit. It is divisible by the audited Q_d. Its exact degree, even when some factors coincide, is

    H_safe=2d+8M+32.                                    (7.3)

### The source numerator cannot overtake the moment leading order

For fixed xi and k→infinity, label high moment entries by e,f∈{2,3,4}. Direct weighted-degree bounds in (3.1)–(3.2) give

    (J_hom)_(e,f)=O(k^(2e−2f−2)), K_J,e=O(k^(2e−6)), C_J=O(k^−2),
    (N_hom)_(e,f)=O(k^(2e−2f+12)), K_N,e=O(k^(2e+8)).  (7.4)

For the second line, the recovered source coefficient of u_j, j≥5, is O(k^(2j−4)). The direct Pearson source is O(k^7), division by kappa costs one power, and induction over the lower moments proves this bound. Indeed the coefficient [x^(2h)]P_n has degree at most 2n+11−2h in k; division by kappa gives precisely the needed weight. The Christoffel multiplier then gives K_N,e=O(k^(2e+8)).

The source input after two J steps is O(k^−4), and their accumulated moment forcing in row e is O(k^(2e−8)). Applying N makes both contributions O(k^(2e+4)). Finally g_d(k)=O(k^−8) and the output gauge is O(k^−2e). Therefore, for EVERY d and fixed xi,

    B_d(k,xi)=O(k^−4) entrywise.                         (7.5)

The d factor tends to 1 and cannot change this bound.

Take Q=Q_safe or ANY monic polynomial divisible by Q_d and clearing all B entries, and set P=QA_d, C_r=QB_d. If H=deg Q, then

    deg P=H, leading coefficient P_H=A_infinity,
    deg C_r≤H−4, H≥H_d>2d+3.                            (7.6)

Here deg P and its leading coefficient follow from the audited finite nonzero limit of A_d; the source bound follows from (7.5). Thus the cleared differential equation has exactly leading moment block I−zA_infinity at order H. The source output zC_r(theta)(S_r−c_r,T_r) reduces by the same ordinary source system and has no hidden saddle leading term.

The residue trace calculation is then exactly 2d+3−H. The old homogeneous solutions are retained: if Q=E Q_d, the enlarged operator is E(theta−1)L_d, using E(theta−1)z=zE(theta). Hence it still contains the audited nonzero homogeneous logarithm. The §6 analytic-solution count proves full rank-one unipotence for this enlarged realization as well. Extra Euler directions introduced by E remain present. This proves the legitimacy of the sufficient clearing choice; it does not infer it merely from having multiplied denominators.

## 8. Fixed-d restoration and the d comparison

For d≥5, the original Pearson recurrence at N=k,J=2k reconstructs u_d from u_2,u_3,u_4 and these same sources by finitely many steps. After normalization it has the form

    gamma_k u_d/(Mk)^(2d)=R_d(k)U_k+Σ_r J_d(k,xi_r)V_(r,k),

where R_d(k)=O(1) and J_d(k,xi)=O(k^−4), by the same induction as §7. For d=2,3,4 this is the corresponding coordinate identity. The coefficients are rational and their denominator roots are nonpositive. Thus every source part is handled by the ordinary subsystem above. The rational moment row R_d has a constant polynomial part and only proper Euler fractions. Realize them by ordinary inverse-Euler equations driven by the moment coordinates themselves, retaining the actual initial coefficients and every homogeneous Euler kernel.

Because the moment coordinates have no scalar poles at saddles, these inverse-Euler equations introduce no extra logarithmic row: an ordinary integral of an analytic-plus-holomorphic-log function has that same form, and its homogeneous kernels are analytic. The audited identity R_(d,infinity)v=u^(d−2)≠0 and the actual scalar restoration −M^(2d)theta^(2d) give

    restored(hhat_r,d)=−M^(2d)u^(d−2)t²/2+O(t³),

so restoration does not annihilate the unique bad direction. This completes the source part of the fixed-d restoration dependency without discarding boundaries or Euler solutions.

On the ACTUAL core/source coefficient germs, changing d to 2 changes their common C_(k,d) factor only, so P=(theta+1)^(2d−4) maps U_d and V_d coefficientwise to U_2 and V_2. Analytic continuation on matched paths preserves those equalities. Section 6 supplies the full rank-one factorizations, and the audited identity P hhat_r,d=hhat_r,2 is nonzero. Consequently the corresponding bad rows intertwine on the actual continuation-cyclic modules, including after E_16=(I−T_16)/2.

This is deliberately NOT a blanket componentwise intertwiner on arbitrary auxiliary realizations. For example, if F_(d,k)=B_d(k)V_(d,k), then P F_d is generally not F_2. The correctly shifted identity is P(z F_d)=z F_2. Polynomial boundaries retain their actual indices. The argument needs only the actual core/source germ identities and the nonzero image mapping, not identical coordinates or dimensions for every appended Euler realization.

### 8.1 Generic complex parameter and the universal kernel

For the universal even Cauchy moment functional, use the two positions xi and 1−xi with weights +1/2 and −1/2. Write J_(e,k)(xi) for the Cauchy moment in the universal crosswalk. The exact original dimensionless functional identity is u_tilde_(e,k)=−Σ_r c(r)J_(e,k)(r/M). Reflection gives J_(e,k)(1−xi)=−J_(e,k)(xi). Hence these two weights give u_tilde_(e,k)=−J_(e,k)(xi), and the normalized moment is EXACTLY

    U_(e,k,d)^xi=−k^(−2e) C_(k,d) J_(e,k)(xi),

with the sign and scale used by the crosswalk. The two actual raw source pairs are +(R(xi),R'(xi))/2 and −(R(1−xi),R'(1−xi))/2, multiplied by C_(k,d). In the second pair R' is the derivative in its own source-location variable eta, evaluated at eta=1−xi; it is not the derivative of R(1−xi) with respect to xi. At xi=1/2 the two weighted sources and the actual universal moment cancel, as reflection requires. The sourced Pearson identities apply to this even residue-pair functional. One precise extension route is to prove the coefficient identities at rational 0<xi<1 by the original contour proof for an odd periodic residue-pair sequence. Such a sequence has a finite odd Fourier expansion; frequencies need not be primitive, and the Pearson contour/residue derivation applies linearly to this whole auxiliary finite odd Fourier input. No conjectural period relation is used. One then uses coefficientwise holomorphy on the open strip and meromorphic continuation in xi. This uses linearity of that contour proof and the actual Bernoulli/trigamma coefficient specification, not a new period relation. The same finite construction then has two copies of (4.5) and the rational forcing (3.4).

The companion (4.5) is ordinary at every saddle for EVERY fixed complex xi: its leading coefficient is still 16(1−16z). The actual coefficient germs and B matrices are meromorphic in xi, with the possible coefficient exceptions at integer xi. For generic complex xi, the inverse-Euler poles alpha need no longer be nonpositive; they can be positive nonintegers or complex. What is required is only alpha not in {1,2,…}, so coefficientwise inverses exist on k≥1. The explicit denominator list shows this failure occurs only at integer parameter values. At a generic noninteger parameter the chains (5.2) remain ordinary at a nonzero saddle regardless of alpha. Thus the same full-core local rank-one construction applies there. No alpha≤0 claim is being made outside 0<xi<1.

Coalescing Euler poles require merging partial fractions at that fixed parameter; they do not create an exception in the actual coefficient germ. Equivalently one can retain the explicit product of linear Euler factors as a cascade, which avoids division by pole differences when varying xi.

The removability of integer parameter exceptions after E_16 is the separate established finite-polynomial-principal-part argument in the universal-kernel report; it is not inferred from this ambient companion. Combining that existing removability result with this generic-parameter closure supplies the source input for the universal crosswalk, while retaining its matched-path and actual-germ scope.

## 9. Verification and limits

Run `python check_source_closure.py` in this directory. The checker compares every high-moment and source column with the original full five-moment Pearson implementation at several M,k,r,d; reconstructs a symbolic-k sourced ray; checks the old A block exactly; verifies source value/derivative transfer, the source ODE and its leading coefficient, negative denominator roots, the safe clearing, and the source O(k^−4) witness. The checker passes 1,665 exact assertions. Exact results and an expanded witness are saved locally. The function full_companion(M,d) constructs the entire unchanged-H rational first-order matrix, including explicit Euler chains, without discarding any auxiliary directions.

The general proofs are (3.1)–(3.4), (4.3)–(4.5), the finite partial-fraction realization, the residue/analytic-solution argument, and the denominator/degree induction. Finite regressions are QA, not substitutes for those proofs, and this package is not itself an independent audit.

No cross-saddle A_iB, c_j, source connection constant, global finite-type estimate, integer word, common admissible pullback, or positive energy margin is computed or proved here. The original q-specific paid d and all arithmetic costs remain in force.
