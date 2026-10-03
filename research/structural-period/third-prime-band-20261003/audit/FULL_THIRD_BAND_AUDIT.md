# Independent full audit of the actual third-prime-band theorem

Date: 2026-10-03. Audited object: `ACTUAL_THIRD_PRIME_BAND_THEOREM_ZH.md`, §§1–10, at the exact hash below. This report audits the original arithmetic application, not merely the confluent matrix lemma.

## Verdict

**Accepted after the two corrections recorded below, both incorporated in the audited version.** The actual three-cutoff denominator-difference theorem, the active-weight refinements, the explicit coefficient-norm exceptions, the `11/6` average, and the density corollary follow from the supplied inherited certificates and the new confluent lemma. No assumption that `p` avoids the original normalizers `A Z` is needed. All residue-field branches remain included.

The report does not endorse a bound for the full content ratio, a favorable sign, a pointwise `o(m)` conclusion, or a proof excluding infinitely sparse successful orders. The draft correctly preserves these limitations.

Two findings communicated during review and now resolved:

1. The individual zero-count claim needs `nu>=1`. If all weights vanish, both observed sequences vanish identically, even though the actual valuation-difference cost is zero. The audited version explicitly states this restriction and the zero case.
2. Nonempty actual intervals already imply `p>h`, hence the three cutoffs are strictly increasing with no additional small-prime exception. The audited version now uses this stronger argument.

No remaining mathematical blocker was found in §§1–10.

## Exact input identity

SHA-256 hashes of the local files actually audited:

| Input | SHA-256 |
|---|---|
| `ACTUAL_THIRD_PRIME_BAND_THEOREM_ZH.md` | `3c6ca41445539a418cd92ce606d9e72368b5674757cc078e8ee867eb646ba463` |
| `input/BOUNDED_ROW_MOVING_PRIME_CONTENT_ZH.md` | `2d9aa4b6ee9678943465a99cafad28a0c4ef89488c26a526a3ecdef78f9d680f` |
| `input/ACTUAL_SECOND_BAND_THEOREM.md` | `f82f5434bc93254454d1e3c172d393bc442a6c4e6e3974bae019f3c288043efe` |
| `input/telescoper_e0.json` | `1c235531f126096b3a423d397f2fb8746b6d309848401441f97b01c1a5eceb66` |
| `input/telescoper_e1.json` | `c4d71b2f2cc42fac49a707bd3c4b5224aa7f6c34e7416a1f764d4756f0ceca0c` |
| `input/confluent/confluent_short_gap_lemma.md` | `2218990a352d24d9e6498972594499266c805d001795ebc173de05bdfcdb6e9a` |
| `check_third_band.py` | `e5b21b6dd07e6d9604d69485a6c148fe0a70f03f4ca49fa7728728d7b5bf63ab` |
| `audit/TRIPLE_CONFLUENT_AUDIT.md` | `c8aefa724ac733b7b187ff8c6be2e497a7e870bb1a4b2d08c92ad9b662c760b2` |
| `audit/independent_full_checks.py` | `3173ebf07f5f265cfb386f309f95a5a91f128ecc22589fb3257b40d31b158c64` |

These hashes identify the audited bytes. This audit independently checks the mathematics and file hashes. The pinned upstream Git provenance is recorded and verified separately in SOURCE_PROVENANCE.json.

## 1. Exact original-denominator correspondence

The supplied bounded-row-content document defines the original finite sums by

`U_q(k)=sum_a q_a (zeta^(ak)-zeta^(-ak))/(zeta-zeta^(-1))`,

and gives the exact coefficient identity

`4 binom(3m,j)binom(4m+j,3m) - 3 x_j = 7 binom(3m,j)binom(4m+j-1,3m)`.

After exchanging the original finite sums, its `L_0(J)` is exactly the present `f_0(m,a)` when `J=max(0,a-m)`, while its `L_1(J)` is exactly `7 f_1(m,a)`. The original `+r` cutoff is retained. Thus, whenever `p^2>T_m`, extracting terms whose index is divisible by `p` gives

\[
B_i=p^{-2}S_i+R_i,\qquad R_i\in\mathcal O_{K,\mathfrak p},
\]

with the actual `S_0,S_1` displayed in §2 of the draft. The denominators `t^2` in `S_i` are units because `t<=T_m/p<p`.

For integral `S_i`, the actual pole order of `B_i` is

\[
d_{\mathfrak p}(B_i)=\max(0,2-v_{\mathfrak p}(S_i)),
\]

since the regular remainder cannot cancel a strictly negative valuation and cannot create a pole when `v(S_i)>=2`. Therefore

\[
d_{\mathfrak p}(B_0)-d_{\mathfrak p}(B_1)
=\tau_{\mathfrak p}(S_1)-\tau_{\mathfrak p}(S_0).
\]

This is precisely the signed denominator contribution to the original `log N(C_1)/N(C_0)` decomposition. It does not use `A` or `Z` being units. Their additional positive numerator cancellation belongs to the distinct term `G_1/G_0`, as the draft states.

The result applies also when an original numerator is zero: it then has no denominator, while `S_i` is divisible by `p^2`, so the truncated expression still gives the same pole order.

## 2. Exactly three terms and the factors 36 and 7

For `T_m/4<p<=T_m/3`, one has `3p<=T_m<4p`, hence `floor(T_m/p)=3` exactly. For `M>=14`, `h>=7`, `m>=1` and `r>0`, one has `T_m>28`, so every such prime is at least 11. Consequently `p^2>4p>T_m`, and both 36 and 7 are units at every relevant branch.

The integer weights are correct because

`36/t^2 = 36,9,4` for `t=1,2,3`.

The identity

\[
U_q(pt)=u_p\sigma_p(U_q(t)),\qquad
u_p=\frac{\zeta^p-\zeta^{-p}}{\zeta-\zeta^{-1}},
\]

follows directly from the definition and integer coefficients `q_a`. For `p` coprime to `M`, the quotient is a real cyclotomic unit: up to a root of unity it is `(1-zeta^(2p))/(1-zeta^2)`, whose inverse is again an algebraic integer because `p` is invertible modulo the order of `zeta^2`. Thus

\[
S_0=u_p\sigma_p(W_0)/36,\qquad
S_1=7u_p\sigma_p(W_1)/36
\]

are exact, not merely congruences. Galois automorphisms permute the primes above `p` and preserve their residue degrees, so the sum of the absolute branchwise differences is unchanged. No single-branch equality is needed or silently assumed.

## 3. The swapped interval and the genuine endpoint exception

Solving the two inequalities `3p<=4hm+r<4p` for integer `m`, then imposing `1<=m<=X`, gives exactly

\[
I_p(X)=\left[\max\!\left(1,\left\lceil\frac{3p-r}{4h}\right\rceil\right),
\min\!\left(X,\left\lceil\frac{4p-r}{4h}\right\rceil-1\right)\right]\cap\mathbb Z.
\]

The lower equality is included and upper equality excluded. In particular, no endpoint is lost through an informal floor/ceiling replacement.

Writing `x=(p-r)/h`, the upper band inequality gives

`m < x+3r/(4h) <= x+3/4`.

As `m` is an integer, this implies `m<=ceil(x)=a_1`. There is therefore at most one position with `m>=a_1`, necessarily the uppermost position `m=a_1`. This endpoint really occurs, e.g. `(M,p,m)=(14,17,2)`, with cutoffs `(2,5,7)`, so it should not be omitted from the proof. Removing it has total cost `O_M(sum_{p<=C_M X} log p)=O_M(X)`.

Whenever the interval is nonempty, `p>T_m/4>=h+r/4>h`. Hence each consecutive cutoff argument increases by more than one, proving `a_1<a_2<a_3` immediately. Also `3p<=T_m` gives `(3p-r)/h<=4m`, so `a_3<=4m` exactly. After the one endpoint is removed, all inequalities `m<a_1<a_2<a_3<=4m` hold.

## 4. All factorials are units

From the strict upper interval endpoint and the ceiling estimate,

\[
3m+a_3
<\frac{3(4p-r)}{4h}+\frac{3p-r}{h}+1
=\frac{6p}{h}-\frac{7r}{4h}+1
<\frac{6p}{h}+1\le\frac{6p}{7}+1<p,
\]

where the final inequality holds for `p>=11`. The largest numerator factorial is thus below `p`.

For each `a=a_t` and `e=0,1`, all denominator arguments `a-m,4m-a,a-e` are nonnegative. Each is at most `3m+a-e`: for the only nontrivial comparison, `4m-a<=3m+a-e` is equivalent to `m+e<=2a`, true because `a>m>=1`. Therefore every factorial in the exact boundary expression is a `p`-adic unit, in every branch.

No positivity or nonvanishing assertion about the full tail sums is used here. The unit is the individual source boundary term.

## 5. Fixed residue-class matrices and actual nonzero states

For `p` coprime to `h`, define `s_t` and `kappa_t` as in §3. The exact identity `h a_t=tp+s_t-r` proves reduction `a_t=kappa_t` modulo `p`; it is legitimate in the rational functions because `h` is a unit.

Equality of two kappas would imply `h|(t-u)p`, hence `h|t-u`, impossible for `1<=|t-u|<=2<h`. If `kappa_t=0`, then `h|tp`, so `h|t`, impossible for `t<=3<h`. If `kappa_t=1`, then `s_t=h+r>=h`, also impossible. In particular `kappa_t-e` never vanishes, for either `e=0` or `e=1`.

I separately read the supplied polynomial certificates and checked their all-parameter leading coefficients. For `e=0` the three `P` polynomials have degree 11 and the boundary coefficient numerator/denominator degrees are 18/19. For `e=1` these degrees are 12 and 19/20. In both cases the exact leading ratios give

`u(infinity)=1`, `v(infinity)=186623/432`,

`B_e(m,a)=(2921161/786432)(a-e)m^(-1)(1+O(m^(-1)))`.

The explicit boundary ratio independently gives leading value `-27/256` and first relative coefficient `a-e-1/2`; dividing the shifted `B` by `B` contributes `-1/m`, giving `beta_t=kappa_t-e-3/2`. These checks are recorded in `independent_certificate_leading_check.txt`.

The inherited exact recurrence therefore supplies the displayed five-state system, with cutoffs held fixed as `m` advances. Its rational functions are drawn from finitely many matrices depending only on `M` and `e`. Clearing coefficient denominators and excluding the relevant fixed polynomial leading coefficients ensures only `O_M(1)` zero/pole positions modulo a nonexceptional prime.

For an active weight `A_t`, `p` not dividing its absolute algebraic norm makes it a unit at every branch above `p`. Its boundary term is a unit, and its specialized `B_e` is a unit at a nonsingular position. Thus that actual source coordinate is nonzero. This proves the full or retained state is nonzero even when both observed tail combinations vanish. No transfer invertibility is assumed.

## 6. Active weights and their exceptional primes

The norm product `Delta_q` contains exactly the nonzero weights. Their norms are nonzero rational integers, so its prime divisors form a fixed finite set for fixed `q`. Excluding this set is stronger than excluding nonunits separately in individual branches, and is valid uniformly over every branch.

If `nu=3`, all three sources are retained. If `nu=2` or `nu=1`, zero source coordinates may be deleted exactly, and the existing four-state or three-state proof applies to the chosen cutoff subset: the boundary units and distinct specialized parameters were verified for all three cutoffs. The numerical size of an active coefficient otherwise does not enter the zero-count constant, explaining why the refined bound has `C_M` rather than a hidden dependence on `q`.

If `nu=0`, both actual `S_i` and both `W_e` are zero. Their truncated valuations both equal 2, so the cost is exactly zero. In this case a small zero count would be false. The corrected draft now distinguishes these statements.

For `p|Delta_q`, each branchwise absolute difference is at most 2 and the actual interval has at most `C_M min(X,p)` positions. Since `sum_{mathfrak p|p} f_mathfrak p=r`, these exceptional primes cost at most `C_M E_q(X)`. Further,

`E_q(X)<=X log Delta_q` and `E_q(X)<=sum_{p|Delta_q} p log p`,

exactly as stated. The first follows from the radical dividing the integer `Delta_q`; the second follows term by term.

## 7. The confluent lemma and coefficient height

The new determinant has been audited separately in `TRIPLE_CONFLUENT_AUDIT.md`, including the exact `-4` coefficient, vanishing orders zero through two, and arbitrary high-order transfer perturbations. It vanishes to exactly order three at infinity. No assumption that the three limiting source eigenvalues are distinct is made.

Rowwise denominator clearing yields an integer polynomial of exact degree `delta J-3`, with leading nonzero integer coefficient `q_delta^J L`. Its log-height is `O_M(H)` because the five-column alternant is bounded by `120 H^3 mu_+^H` and `J<=8H`. The fixed beta differences depend only on the selected residue-class matrix, not on `q`.

There are `O(H^4)` four-gap patterns. Multiplying their certified nonzero leading coefficients over the fixed finite matrix list gives `log|E_H|=O_M(H^5)`. Hence each nonexceptional cleared polynomial remains nonzero modulo `p` and has at most its `O_M(H)` degree in roots. This correctly charges reductions that could otherwise become identically zero.

For fewer sources, the corresponding inherited pattern families and coefficients must be used, yielding log-height `O(H^4)` or `O(H^3)`. The draft explicitly does this when asserting the sharper exponents; retaining the full three-source bad-prime product alone would not establish those sharper bounds.

## 8. All-branch zero counting and dyadic averaging

Interpret the blocks in §7 as blocks of at most `H` consecutive positions of one parity. Removing blocks whose full integer span meets a transfer pole, source zero/pole, or excluded endpoint removes only `O_M(H)` positions. This leaves every required intermediate transition defined.

In a surviving block with `z` zeros, each of its first `max(0,z-4)` zeros determines five successive zeros. The observation rows annihilate a genuinely nonzero state, forcing a zero of the cleared determinant. At most `O(H)` starting residues exist per pattern and `O(H^4)` patterns exist. At most four zeros per block are uncharged, contributing `O(p/H)`. The removed positions are absorbed by `H^5`.

All positions lie in `[1,p-1]`, because `m<p/h<p`, so the polynomial root count bounds actual positions, not just residue classes with repeated representatives. Although a state lives in a residue-field extension, the cleared polynomial and the integer starting position are in `F_p`; vanishing in the extension is precisely vanishing in `F_p`.

This proves `N_{e,p,mathfrak p}<<_M p/H+H^5` uniformly in the branch. Summing branches with `log N mathfrak p=f_mathfrak p log p` gives exactly the fixed factor `r`.

For a dyadic range `P<p<=2P`, Chebyshev's bound yields good-prime cost

`O_M(P^2/H+P H^5)`.

Bad primes dividing `E_H` have at most `O_M(P)` possible positions each and total logarithmic prime mass `O_M(H^5)`, hence the same `O_M(P H^5)` cost. With `H` comparable to `P^(1/6)`, both terms are `O_M(P^(11/6))`. The largest possible prime is `(4hX+r)/3`, so geometric dyadic summation gives `O_M(X^(11/6))`. The two-source and one-source choices give `9/5` and `7/4` respectively.

For the individual-prime bound, taking `H=floor(c_M log p)` with sufficiently small fixed `c_M` makes every nonzero integer leading coefficient have absolute value less than `p`, excluding divisibility by `p` directly. The resulting `H^5` term is absorbed by `p/log p` for sufficiently large `p`. The fixed exceptions, active-weight assumption, and fixed matrix list are essential and have all been retained.

## 9. Truncated valuations and endpoint/small-prime costs

For any local integral value, including zero,

`0<=tau(x)<=2 1_(x=0 mod mathfrak p)`.

Since `p>=11`, the factor 7 is a unit. The displayed support inequality in §8 follows by `|a-b|<=a+b` and bounds the true second truncated layer using first-layer supports. It never asserts a lift of a mod-`p` identity to mod `p^2`.

Fixed primes from the transfer and source-unit exceptions occur for only `O_M(p)` values of `m`, hence contribute a fixed `O_M(1)` amount over any `X`. The single endpoint per prime contributes `O_M(X)`. Both fit every claimed exponent. The explicit norm exceptions remain separately charged by `E_q(X)`.

## 10. The actual M=18 direction

For `theta=zeta_18+zeta_18^(-1)`, the irreducible relation is `theta^3=3theta+1`. Using the sine-ratio recurrence

`S_0=0`, `S_1=1`, `S_(n+1)=theta S_n-S_(n-1)`,

the direction on indices `(1,5,7)` is `U_q(t)=S_t-S_(5t)+S_(7t)`, with indices reduced modulo 18. Direct reduction in `Q[theta]/(theta^3-3theta-1)` gives exactly

`U_q(1)=U_q(2)=0`, `U_q(3)=3(theta^2-1)`.

The latter is nonzero because its degree is below the irreducible cubic degree. Thus the first two bands vanish exactly in every branch, while the third contains one genuinely active source. This is a nonzero integer direction; no period-vanishing relation is being assumed. The one-source `7/4` estimate applies as claimed.

## 11. Density conclusion and unclaimed budget terms

The all-branch identity gives `sum_{m<=X}|F_3(m)|<=D_3(X)`. Adding the already reviewed upper bands preserves the larger exponent `11/6` by the triangle inequality.

To justify the stated exceptional-count exponent explicitly, on any dyadic interval `Y<m<=2Y` the number of positions with `|F(m)|>epsilon m` is at most

`(epsilon Y)^(-1) sum_{m<=2Y}|F(m)| = O_(M,q,epsilon)(Y^(5/6))`.

Summing these bounds over the dyadic partition up to `X` gives `O(X^(5/6))`. Thus `F(m)/m` converges to zero in natural density. No pointwise bound or favorable sign follows.

The remaining exact decomposition continues to contain `G_1/G_0`, all terms from `sqrt(T_m)<p<=T_m/4`, and the inherited `O_M(sqrt(m) log m)` denominator remainder (which also covers ramified-prime candidates). None has been replaced by zero. In particular the density estimate cannot establish the original threshold of order `-log m`, and it does not control the full Archimedean budget. The draft's negative qualifications are mathematically necessary and accurate.

## 12. Independent computational evidence

The new independent script `independent_full_checks.py` does not import the author's checker or its output. It passed **148,257 exact assertions**, including:

- 8,718 exact interval and 8,718 unique-endpoint checks across all 94 even conductors from 14 through 200 and primes below 502
- 14,631 nonempty-band checks of `p>=11`, `p>h`, `p^2>T_m`, strict cutoff ordering, and distinct starting residues
- 12,258 strict numerator bounds and 73,548 checks of every factorial argument
- An independent coefficient-ring calculation of the M=18 nonzero direction
- 1,080 comparisons of the **original full finite numerators**, multiplied by `p^2`, against the three-term `S_i` modulo `p^2`, for M=18, `m<=20`, and four directions
- 40 of those original-numerator comparisons explicitly retaining primes dividing `A` or `Z`

The original numerator comparisons are made in the entire exact coefficient ring `Z[theta]`, rather than in a selected split branch. Their mod-`p^2` equality therefore holds simultaneously at every branch. Examples retained include `(m,p)=(6,61)` with `Z=0 mod p`, and `(19,193)` with `A=0 mod p`; these directly test the absence of a normalizer-unit assumption.

Saved evidence is in `independent_full_check_results.json` and `independent_certificate_leading_check.txt`. Separately, the confluent audit passed 60 exact finite-product determinant calculations and 15 Schur factorizations. These checks support implementation and example correctness; the all-parameter and asymptotic conclusions follow from the proofs above, not from the finite scans.

## Audit boundary

The inherited all-order telescoping identities and earlier one-/two-source short-gap arguments are accepted from their supplied reviewed files. Their applicable hypotheses, the certificate leading coefficients, new cutoffs, new boundary units, actual circular weights, original numerator identities, and full arithmetic transfer have been checked here. No new claim about the original Milnor conjecture or the whole content budget is part of this audit.
