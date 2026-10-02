# Exact actual homogeneous saddle transport and normalized Frobenius seeds

2026-10-02. Independently audited homogeneous transport theorem. This constructs actual connection data, not a toy differential system. It does not evaluate a cross-saddle transport integral or certify an integer cancellation word.

## Results

1. The original source-free normalized high-three-moment ray has an explicit rational transfer A_d(k), independent of M and q. Its full 3H-dimensional differential companion is supplied, where H=max(21,2d+5). Three recurrence coordinates are not three differential solutions.
2. Every one of the three actual saddle points has a rank-one residue with eigenvalue ρ=2d+3−H<0. Its resonance forces a nonzero logarithmic image. Thus rank-one unipotent monodromy is proved here on the displayed actual homogeneous realization; it is not inferred merely from the registered singularities.
3. Exact algebraic Frobenius jets for both the normalized monodromy image and its adjoint row are supplied for d=2,8,9. One cubic-field file gives all three saddles, by selecting its appropriate real embedding. These are genuine connection seeds with their reciprocal scales fixed.
4. The canonically normalized homogeneous connection pairings A_ij=ℓ_i(h_j) are independent of the original fixed admitted d≥2 and of M, on matched paths. This follows from an exact differential intertwiner and nonzero saddle images. It does not replace the original q-dependent d in the arithmetic argument or in scalar recovery.
5. A structural full-core extension and a conditional continuation-cyclic consequence for the source pairings are separated in §8. No c_j=ℓ_j(Ev_a), A_iB, or lattice membership has been numerically or symbolically evaluated across distinct singularities.

## 1. Exact original transfer

Use the original Pearson identities with M=1 only as a dimensionless computation. Restoring x=Mx̃ and u_e=M^(2e)ũ_e shows exactly that the M powers in the two J steps, the N step, the moment gauges, and γ_(k+1)/γ_k cancel. This is not a substitution of a new M=1 arithmetic problem.

For source-free states, construct J(N,J) directly from

    a=J+1, b=N+1,
    B(x)=(x−b)^6(x+a)−(x+b)^6(x−a),
    D=2a(a−b)^6,  Q₂(x)=(B(x)−D)/(a²−x²),
    u₂,new=−F_old(x⁴Q₂)/D,
    u₃,new=a²u₂,new−u₂,old,
    u₄,new=a²u₃,new−u₃,old.

Construct N(N,J) using the original source-free Pearson moment recovery up to u₁₀, then the Christoffel polynomial (b²−x²)^6. The exact normalized ray transfer is

    A_d(k) = ((k+1)/(k+2))^(2d) A₀(k),
    A₀(k) = [∏_(i=2)^5(4k+i)/(k+1)^12]
             diag((k+1)^−4,(k+1)^−6,(k+1)^−8)
             N(k,2k+2) J(k,2k+1) J(k,2k)
             diag(k⁴,k⁶,k⁸).

All nine exact entries are in `transfer_expression.txt` and `exact_transfer.json`; `derive_transfer.py` derives them directly, without interpolation. Their monic least common denominator is

    Q₀(k)=k²(k+1)^16(k+2)(4k+7)(4k+9)/16.

Write P₀=Q₀A₀. For every integer d≥2 the reduced common-denominator form is

    Q_d(k)=k²(k+1)^max(16−2d,0)(k+2)^(2d+1)(4k+7)(4k+9)/16,
    P_d(k)=P₀(k)(k+1)^max(2d−16,0),
    H_d=deg Q_d=max(21,2d+5).

No dependence of admitted d on the original direction q was removed.

## 2. The full homogeneous differential realization

For U(z)=Σ_(k≥1)U_k z^k and θ=zD_z, define

    L_d=Q_d(θ−1)I₃−zP_d(θ).

Then L_dU=0. In this source-free case the possible initial polynomial is exactly Q_d(0)U₁z=0, because Q_d has a factor k².

Write

    Q_d(θ−1)I₃−zP_d(θ)=Σ_(j=0)^H C_j(z)θ^j,
    C_j(z)=q_j I₃−zP_j,
    C_H(z)=I₃−zA∞,

where

    A∞ = [[2135104,26151808,17177664],
          [8588832,105201088,69095968],
          [34547984,423164640,277941008]].

Use W=(U,θU,…,θ^(H−1)U), of dimension D=3H. The exact rational connection W'=D_d(z)W has superdiagonal blocks I₃/z and bottom blocks

    [D_d(z)]_(H−1,j)=−(I₃−zA∞)^−1 C_j(z)/z.

`build_connection.py --d D` exports all q_j,P_j exactly to `companion_dD.json`. Its `first_order_matrix(D)` returns the actual D×D rational matrix. The files d=2 and d=9 are already supplied. This is a concrete nonminimal differential realization; its extra Euler directions are retained, not silently identified with the three recurrence coordinates.

The only finite poles of this connection are 0 and the three reciprocals of roots of

    χ(λ)=λ³−385277200λ²+707092545536λ−17592186044416.

The roots in increasing order are approximately 25.2263505183, 1810.0648843863, 385275364.7088. The B saddle uses the largest root. The numerical display is only for labeling; all construction below is in Q[λ]/(χ).

## 3. Exact saddle residue and its exponent

Let λ be one simple root, r=1/λ, t=1−z/r, and Π the spectral projector of A∞ for λ. Put

    D_j=C_j(r)=q_jI₃−P_j/λ.

The t-connection is W_t=(R/t+A(t))W, with A analytic. R has only a bottom block row, namely (ΠD₀,…,ΠD_(H−1)). Thus rank R≤1. In fact its trace is

    ρ = −H − tr(Π A₁,d)/λ = 2d+3−H,

where A_d(k)=A∞+A₁,d/k+O(k^−2), A₁,d=A₁,0−2dA∞, and

    A₁,0=[[1544048,−36063968,−60998544],
           [5902104,−148866608,−247840360],
           [22304208,−616399968,−1008509040]].

The exact identities

    tr[A∞^j(A₁,0+3A∞)]=0,  j=0,1,2,

and the three distinct eigenvalues imply tr(ΠA₁,0)=−3λ at each root. This proves the displayed trace, not just its numerical value. In particular m:=−ρ=H−2d−3 is a positive integer, at least 2.

Fix v with its first coordinate 1 and wv=1, Π=vw. Explicitly, with

    g(λ)=λ²−383142096λ+726017245184,

one may take

    v=(1,(8588832λ−62226694144)/g(λ),
          (34547984λ+4496293888)/g(λ))ᵀ,
    w=(g(λ),26151808λ+320126058496,
             17177664λ−124453388288)/χ′(λ).

Let e have only its final three coordinates equal to v, and let the row b have blocks b_j=wD_j. Then R=e b, be=ρ. Also v=(1,u,u²), where 2u³−5u²−12u−1=0 and u≠0. These are exact cubic-field identities.

## 4. The genuine adjoint row and its scale

There is a unique adjoint solution

    λloc(t)=t^m(a₀+a₁t+…),  a₀=b/ρ,

satisfying λloc′=−λloc(R/t+A(t)). The leading normalization is a₀e=1. If A(t)=ΣA_n t^n, the exact recursion is

    a_n = −[Σ_(j=0)^(n−1) a_j A_(n−1−j)]
               ( (m+n)I+R )^−1,
    ((m+n)I+R)^−1 = [I−R/n]/(m+n),  n≥1.

All inverses are explicitly nonsingular. The usual regular-singular majorant argument gives convergence. For any holomorphic primal W, λloc W is constant and tends to 0 as t→0, so it is zero. This is an actual flat adjoint row, not an eigenrow substituted for a connection coefficient.

Its remaining logarithmic normalization is fixed by the next section. Before that step it extracts the coefficient of the exceptional Frobenius column, not yet the normalized monodromy coefficient.

## 5. The forced resonance, nonzero monodromy image, and scalar pole absence

Construct an exceptional formal solution with leading term t^−m e. Before resonance its coefficients satisfy

    V₀=e,
    V_n=((ρ+n)I−R)^−1 Σ_(j=0)^(n−1) A_j V_(n−1−j), 1≤n<m,
    ((ρ+n)I−R)^−1=[I+R/n]/(ρ+n).

At n=m, let

    q=Σ_(j=0)^(m−1) A_j V_(m−1−j),
    H₀=(I−R/ρ)q.

Then H₀∈ker R and determines one analytic homogeneous solution H(t). The exceptional solution is a meromorphic vector plus H(t)log t. Its coefficient under λloc is 1. Thus

    T_r−I = H ⊗ (2πi λloc).

The obstruction is provably nonzero. Number the derivative blocks 0,…,H−1, and let s=2d+2=H−1−m. The companion superdiagonal in A_n is −I for every n. Inductively V_n has zero blocks below index H−1−n and block H−1−n equal to

    (m−1−n)! v/(m−1)!.

Consequently the first nonzero block of H₀ is exactly block s, equal to −v/(m−1)!. Since θ=−(1−t)D_t and s is even, the moment part of the logarithmic image is

    H_U(t)=−v t^s/[s!(m−1)!]+O(t^(s+1)).

It is nonzero for every saddle and every d≥2. Moreover the negative-power coefficients of the exceptional vector cannot reach its U block: they occupy only the high derivative blocks. Therefore every scalar moment component has the form analytic + analytic×log t, with no scalar pole. Its logarithmic coefficient vanishes to order at least s.

There are D−1 independent analytic solutions, because nI−R is invertible for every positive integer n. Their codimension-one complement just constructed has one logarithm. Hence the full local monodromy of this homogeneous realization is nontrivial rank-one unipotent, and its logarithmic image is precisely the line H. This re-proves that local statement here; it does not inherit it merely from the earlier saddle report.

Define the canonical reciprocal normalization

    hhat=−(m−1)! H,
    ellhat=−2πi λloc/(m−1)!.

Then T_r−I=hhat⊗ellhat, ellhat(hhat)=0, and

    hhat_U(t)=v t^(2d+2)/(2d+2)!+O(t^(2d+3)).

This normalization is independent of the unknown actual period coefficient C_B. Relating ellhat(v_b) to C_B is a separate scalar scaling calculation, not a replacement of global transport by C_B.

## 6. Exact, already computed Frobenius data

`saddle_frobenius.py --d D --jet-order N` works in the exact cubic field Q[λ]/(χ), not floating point. It constructs the full Laurent-regular matrix coefficients, the resonance obstruction, and the primal/adjoint recursions above. It verifies exactly:

- wv=1, v₃=v₂², be=ρ
- the Laurent inverse of I−(1−t)A∞/λ through the computed order
- RH₀=0, all claimed leading zero blocks and the nonzero leading block
- the conserved pairing λloc hhat=0 through the requested jet order

The supplied `saddle_jets_d2.json`, `saddle_jets_d8.json`, and `saddle_jets_d9.json` contain a₀,a₁,a₂ and hhat₀,hhat₁,hhat₂ in full D-dimensional coordinates. Entries are exact descending rational polynomial coefficients in λ reduced modulo χ. The largest real embedding gives the B row and B image; the other embeddings give the other two saddle rows/images. Taking more jets uses the same exact recursions, with no unspecified integration constants.

In particular d=8 gives H=21, D=63 and m=2, so only one pre-resonance step is needed. Its first nonzero hhat₀ block is block 18 and equals v. This is a computationally convenient representative for the invariant pairings of §7, not an assumption that d=8 is admitted for every original q.

## 7. Exact d-invariance of the homogeneous global pairings

Let n=2d−4, η=min(n,12), and P=(θ+1)^n. Direct noncommutative multiplication, using θz=z(θ+1), gives the exact matrix-operator identity

    L₂ P = θ^η L_d.                                      (7.1)

Thus P maps ker L_d into ker L₂ and commutes with analytic continuation along every allowed path. Neither its injectivity nor its surjectivity on the full nonminimal companions is asserted; Euler kernel directions may be present.

Intertwining local monodromy gives

    P(T_j^d−I)=(T_j²−I)P.

The canonical hhat_j^d is not killed by P: its leading t^(2d+2) coefficient maps to v t⁶/6!. Since the target monodromy image is one-dimensional, this proves exactly

    P hhat_j^d = hhat_j²,
    ellhat_j^d = ellhat_j² P.

The second identity follows from the rank-one factorizations and the nonzero first identity. The same identities hold after transporting the germs along matched stems. Therefore

    Ahat_ij^d := ellhat_i^d(hhat_j^d)
               = ellhat_i²(hhat_j²)=Ahat_ij².             (7.2)

M is absent from the entire core connection and from this canonical normalization, so these pairings are also M-independent. They still depend on the labeled saddles and chosen stems; changing stems conjugates monodromy in the usual way. This result reduces the homogeneous cross-saddle transport once and for all while retaining every original d-dependent arithmetic cost.

## 8. Full sources, restoration, and the precise conditional boundary

The full source transfer and its hypergeometric realization were not expanded into numerical matrices in this directory. The following structural statements explain exactly what is needed to extend the result.

### 8.1 A local full-core rank-one argument

Take the actual sourced moment equation with a common denominator Q clearing both A_d and B_d, and include enough scalar source/parameter-derivative jets to make its right side first order. The sources are ordinary at all three saddle points; the polynomial boundary constants are also ordinary. After this reduction, the only singular row blocks come from the moment companion bottom row. Since C_H^−1 has rank-one residue, the full residue has the form e b_full with e supported only in the final moment derivative block. Its trace is still 2d+3−H; the source columns do not contribute to the trace. Enlarge Q by a harmless polynomial if needed so H>2d+3.

Hence the same analytic-solution count and forced companion resonance prove rank-one nontrivial unipotent monodromy on this full-core ambient realization, with source-free image. The local proof only uses the exact supplied A_d, the actual rational finite source closure, and source ordinariness at saddles. These source inputs retain their existing review status. No general theorem about arbitrary source extensions is substituted for this block calculation.

### 8.2 Actual fixed-d scalar restoration

The original restoration has source-free leading row R_d(k)→R_d,∞, with

    R_d,∞ v = u^(d−2)≠0.

This follows by taking the exact Pearson moment recurrence at infinity, on the eigenline v=(1,u,u²). The restored target is −M^(2d)θ^(2d)R_d(θ)U, interpreted with all finite Euler inverses and their boundary data. A degree-zero rational multiplier is its constant leading value plus proper Euler fractions. At a nonzero saddle, inverse Euler operators integrate analytic-plus-holomorphic-log germs, and their kernels are analytic. Proper fractions smooth the leading logarithm by at least one order. Consequently the restored hhat has a nonzero t² leading coefficient

    −M^(2d)u^(d−2)/2.

Thus restoration does not annihilate the unique saddle bad direction. Additional Euler kernel directions are analytic at the saddle; they do not provide extra bad rows. This identifies scalar kernel conditions with core kernel conditions, while retaining the original d and its full costs.

### 8.3 What d-invariance says for c_j on actual cyclic modules

For the actual full core, including normalized value and derivative sources, every coefficient shares the same factor (k+1)^−2d. Therefore P=(θ+1)^(2d−4) maps the actual d-core germs to their d=2 core germs, coefficientwise. The identity continues along every path, and commutes with E₁₆=(I−T₁₆)/2. On the continuation-cyclic modules generated by these actual germs, the local full-core rank-one conclusion in §8.1 and the nonzero image mapping imply the same row intertwining. Thus, under matched canonical normalizations,

    ellhat_j^d(E₁₆ v_(a,d))=ellhat_j²(E₁₆ v_(a,2)),
    ellhat_j^d(v_(a,d))=ellhat_j²(v_(a,2)).

This is conditional on the stated actual full-core source closure and source ordinariness, and is not a numerical evaluation of either side. It does not assume d=2 is admitted for the original positivity/arithmetic argument. It is an analytic comparison of genuinely defined lower-d auxiliary germs. The original q-specific admitted d, scalar target, trace package and denominator budget remain in force.

## 9. Path-transport formula and stopping boundary

Choose a common regular basepoint and explicit stems to each saddle. Select t_j inside the corresponding convergent Frobenius disk, let z_j=r_j(1−t_j), and evaluate the exact series to the desired certified accuracy. If F(z₂,z₁;γ) is transport for the displayed actual D-dimensional connection, then

    Ahat_iB = ellhat_(i,loc)(z_i)
                 F(z_i,z_B; matched stem path)
                 hhat_(B,loc)(z_B).                     (9.1)

This is now a completely normalized boundary-value problem: the matrix and both endpoint germs have explicit exact generators. The adjoint can instead be transported by λ′=−λD_d. For the B saddle the nearest other finite singularity of the local regular coefficient matrix is t=1 (z=0), so its Taylor constructions converge for |t|<1; for the others use the distance to 0 and the other actual saddles.

No value of (9.1) has yet been certified here. In particular no local source κ, residue eigenvector or A∞ eigenvector is called A_iB or c_B. All integer word conditions retain their actual integer coefficients. The original conjecture, an actual good-sheet word, a common admissible pullback and a positive CDT energy margin remain unproved.

## 10. Reproduction and provenance

- `derive_transfer.py`: derives the original homogeneous J,J,N ray, all exact entries, A∞ and A₁,0
- `build_connection.py --d D`: exports the full true-dimensional differential companion
- `saddle_frobenius.py --d D --jet-order N`: exact normalized primal/adjoint saddle jets over the actual cubic field
- `check_actual_transfer.py`: exact comparisons with the original published Pearson helper, finite d/M/k regression, Ore identity, residue trace identities and moment-root identities
- `exact-checks.json`: recorded check counts; this is implementation QA, not an independent review or a global transport certificate

Source paths and hashes are recorded in `PROVENANCE.json`. No periods were guessed and no finite word scan was substituted for an integer proof.
