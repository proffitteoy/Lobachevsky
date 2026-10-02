# Independent audit of the actual upper-half Jacobi-tail average

Date: 2026-10-02. Final reviewed theorem SHA-256:
`46cf1c8ec99c94821dfb3938166d08ccfc7c7eabb5ffa9b23621366f75321050`.

## Verdict and scope

**Theorems A and B pass this independent mathematical review.** For every fixed even `M >= 6`, the supplied certificates and the argument in Sections 2–6 prove

    Z_0(X) + Z_1(X) = O_M(X^(7/4)),

with the actual `+r` cutoff, strict upper-half endpoint, and `log p` weights. They also prove the uniform swapped estimate `O_M(p/log p)` for each sufficiently large prime. The support domination for valuations truncated at two is valid; no unsupported lift of a mod-p hypergeometric formula is used.

This verdict rests on the all-order algebraic and counting arguments below. Exact symbolic certificate checks validate finite polynomials for all their parameters. Finite sequence, modular, and endpoint replays only check implementations and examples; they do not prove the asymptotic estimate.

The arithmetic consequence for the upper-half denominator contribution passes after using the previously reviewed all-branch denominator decomposition as an input. I read that decomposition and its independent review and checked that the present use preserves their hypotheses and factors. I did not re-prove the earlier entire analytic construction or the original conjecture. The original single-embedding target is unchanged: no vanishing relation is propagated to other embeddings.

## 1. Exact interval, specialization, and the actual unit source

From `T_m/2 < p <= T_m` one obtains, without endpoint loss,

    max(1,ceil((p-r)/(4h))) <= m <= ceil((2p-r)/(4h))-1.

Intersecting with `m<=X` gives exactly the stated `I_p(X)`. In particular the interval length is `O_M(p)`, and for sufficiently large p its integer positions are distinct residues modulo p.

For `a=ceil((p-r)/h)`, the condition `p<=T_m` gives `a<=4m`, and the upper bound on m gives `m<a` for every sufficiently large p. Thus `J_m(p)=a-m` throughout the interval. The substitution `k=m+j` gives exactly

    t_e(m,k)=(3m+k-e)!/((k-m)!(4m-k)!(k-e)!),

with support `m<=k<=4m`. It changes no truncation.

Choose `s` in `[0,h-1]` with `p+s-r=0 mod h`. Then `a=(p+s-r)/h`, so its reduction is the fixed rational `kappa=(s-r)/h`. Since `p` is coprime to `M`, its class modulo h is reduced. If `kappa=0`, then `s=r` and h divides p, which is impossible here. If `kappa=1`, then `s=h+r`, outside the allowed range. There are only finitely many classes for fixed M.

Replacing a by kappa is reduction of rational functions over `Z[1/h]`, away from their denominators. It is not a real approximation of a by a bounded number. Similarly, the later limit at infinity of the specialized rational matrix is an auxiliary characteristic-zero calculation; it is not an assertion that the actual matrices, at `a≈p/h`, have eigenvalues close to those limits.

On the actual interval,

    3m+a-e <= (5/(2h))p + O_M(1) <= (5/6)p + O_M(1) < p.

Every denominator factorial has a nonnegative argument at most this numerator argument. Consequently `t_e(m,a)` is a p-adic unit, uniformly for sufficiently large p. This is the crucial actual-sequence nonzero input, rather than positivity, formal recurrence invertibility, or a generic solution-space claim. The strict margin fails for the analogous `h=2` bound, so the proof does not include M=4.

## 2. Certificate identity and the shifted-support boundary

Both supplied coefficient identities were expanded independently as polynomials in `Z[m,k]` and are identically zero after subtraction. The supplied degrees and leading coefficients are also correct:

    deg P_i = 11+e,
    leading(P_0,P_1,P_2) = (-515980800,-222902511200,515980800),
    deg_m Q_e = 17+e,
    leading_m Q_e = 125605249142400.

The polynomial identity can be multiplied by the common factorial factor

    (3m+k-e)!/((k-m)!(4m-k+8)!(k-e)!)

on the common-support range. Its right-side terms are exactly `P_i(m)t_e(m+i,k)`. Its left side is exactly `G_e(m,k+1)-G_e(m,k)` with the canceled-factorial definition in the manuscript. Falling factors automatically enforce the lower support of the shifted terms. Above the common support, all terms vanish; below the lower support they vanish as well. This justifies the pointwise identity including the positions at which an uncanceled quotient `R_e` would have apparent poles.

In particular, `G_e(m,k)=0` for `k>4m+8`. Summing from a to infinity gives the boundary `-G_e(m,a)`, with the stated sign. At an actual `m<a<=4m`, the denominator of `R_e(m,a)` has no rational zero, and `G_e(m,a)=R_e(m,a)t_e(m,a)`. Thus equation (10) is the actual inhomogeneous recurrence; the source has not been discarded by completing a tail.

Canceling successive factorials gives the exact ratio in (11). Since actual a is fixed as m is shifted for this recurrence, this ratio is precisely the one needed for the third coordinate of the transfer state.

## 3. Transfer matrix, singular positions, and observable modes

The supplied transfer matrix follows directly from solving the order-two recurrence for `f_e(m+2,a)` and advancing the boundary source. Its limiting upper-left block and third eigenvalue are correct. More explicitly, the independent symbolic calculation for unrestricted a gives

    lim_(m→infinity) m B_e(m,a) = (2921161/786432)(a-e).

This proves nonvanishing and the asserted order at infinity simultaneously for every permissible kappa, since `kappa!=0,1`. It is stronger than testing a few sample kappas. Also `B(m+1)/B(m)→1` and `g(m,a)→-27/256`, proving the claimed limit of rho.

The limiting eigenvalues are exactly `432`, `-1/432`, and `-27/256`. The manuscript's three eigenvectors are correct and all have first coordinate 1. Their column determinant is

    -545161671625/28311552,

so they form a basis, including the forcing eigenmode. Therefore no eigencomponent is invisible to the scalar output used in the determinant argument.

For fixed `(e,kappa)`, after excluding the fixed coefficient primes, the numerator and denominator of B and the common denominator D are nonzero polynomials modulo p. Their zero sets have uniformly bounded size. At any nonsingular actual position the third state component `B(m,a)t_e(m,a)` is nonzero modulo p. This proves the entire state nonzero independently of both tail coordinates.

Discarding every parity block whose entire integer span touches one of those exceptional residues removes only `O_M(H)` positions: there are `O_M(1)` residues, each in at most a bounded number of the two parity partitions' spans, and each block has at most H parity positions. All intermediate transfer steps between the remaining parity positions are then legitimate. No global invertibility of the transfer matrix is required. If a numerator of another matrix entry vanishes, that alone is not a problem for the argument.

The final text explicitly includes the leading coefficients of D and of the B numerator and denominator in the fixed exceptional integer. This excludes the possibility of one of the singularity polynomials reducing identically to zero.

## 4. Uniform short-gap determinants and bad primes

A common representation `A=N/D` over the integers with `deg N_ij<=deg D=d` exists: start with reduced rational entries, take a common denominator, then clear rational coefficient denominators. The finite limit at infinity gives the degree inequality. The leading coefficient matrix is `d_0 A_infinity`.

The limits of the gap determinants are nonzero for every `1<=a<b`, not only the tested examples. In the eigenbasis they are a fixed nonzero factor times the evaluation determinant for powers `0,a,b` at the three distinct positive numbers

    432^2, 432^(-2), (27/256)^2.

If this determinant vanished, a nonzero polynomial with at most the three monomials `1,x^a,x^b` would have three distinct positive roots. Descartes' rule forbids this. Equivalently, after one differentiation and removal of a monomial factor, its derivative has at most one positive root, so Rolle's theorem gives the same contradiction. The even gaps are essential to this simple positive-node argument.

Multiplying the second and third rows by their respective products of D produces an integer polynomial `F_ab`. Its degree is at most `2d(a+b)`. The coefficient at that degree is exactly

    c_ab=d_0^(2a+2b) det(ell;ell A_infinity^(2a);ell A_infinity^(2b)).

Because the limiting determinant is nonzero, the coefficient is a nonzero integer and the top degree is attained. Shifts `D(x+j)` have the same leading coefficient, so they introduce no omitted factorial or `H log H` factor into this particular coefficient.

With the final text's induced maximum-row-sum norm, the coefficient estimate in (18) follows directly from matrix submultiplicativity and the six-term determinant expansion. Thus `log|c_ab|=O_M(H)` uniformly over `a,b<=H`. Lower coefficients need not satisfy this better height bound and are not used for the bad-prime estimate.

For complete precision one may choose

    E_H = E_0 product_(e,kappa) product_(1<=a<b<=H) c_ab

up to sign. There are `O_M(H^2)` factors of logarithmic size `O_M(H)`, so `log|E_H|=O_M(H^3)`. Therefore the sum of `log p` over its distinct prime divisors has the same bound. Outside this set every F_ab is a nonzero polynomial modulo p and has at most `4dH` roots. This is the necessary arithmetic bridge from the characteristic-zero eigenvalue argument; no real-spectrum conclusion is incorrectly applied directly in characteristic p.

## 5. Zero-cluster count and both choices of H

In a nonsingular parity block with z scalar zeros, each of the first `max(0,z-2)` zeros starts a triple. The next two zeros have parity gaps `a,b` with `1<=a<b<=H`. The three evaluation rows annihilate one nonzero state, so their determinant, and then F_ab, vanishes at the start.

A starting position is charged once. Over the whole actual interval, each gap pattern has `O_M(H)` possible starts because the interval positions are distinct residues modulo p. There are `O(H^2)` patterns. At most two uncharged zeros remain per block, including the possibly shorter last block. Combining these with the `O_M(H)` discarded positions proves

    N_(e,p)(X) <= C_M(p/H + H^3)

for primes outside E_H. Constants depend on the finitely many fixed rational matrices, hence only on M, and not on X or p.

For Theorem B, let `H=floor(c_M log p)` with a sufficiently small positive fixed constant. The uniform coefficient-height inequality makes every nonzero `|c_ab|<p` once p is large. Such a coefficient cannot be divisible by p. The finite E_0 primes are already excluded. Then `p/H+H^3=O_M(p/log p)`, since any fixed power of `log p` is eventually smaller than `p/log p`.

For Theorem A, on `P<p<=2P` take `H=max(2,floor(P^(1/4)))`. Chebyshev's elementary bound gives total good-prime contribution

    O_M(P^2/H + P H^3).

For bad primes, `N_(e,p)(X)=O_M(P)` and the weighted divisor bound gives `O_M(P H^3)` directly. This avoids both an unweighted-prime-count substitution and an extra logarithmic loss. Both terms are `O_M(P^(7/4))`. Since `p<=4hX+r` in the original finite sum, dyadic summation is geometric and proves the claimed total. A fixed prime belongs to the upper-half interval for only finitely many m, so all fixed-prime exceptions contribute a constant independent of X.

## 6. Valuations, inherited budget, and exact limitations

For an integer u, `min(v_p(u),2)<=2·1_(p|u)`, including the usual convention at zero. Hence the stated absolute difference of truncated valuations is bounded by twice the sum of the two first-layer supports. This legitimately controls the second layer without evaluating it. Multiplication by 7 changes only the fixed prime 7, which contributes only a bounded total here.

For a fixed direction with `U_q(1)!=0`, primes outside the fixed norm exception make the circular weight a unit in every branch. The sum of residue degrees is r, so the retained factor r in the upper-half formula is correct even at inert or partially split primes. Fixed norm-exception primes must retain their actual branch formula, but their total upper-half contribution over m is bounded. If `U_q(1)=0`, the upper-half denominator contribution is zero instead; its nonzero value is not inferred from `q!=0`.

The theorem does not remove primes dividing the normalizers from the true denominator formula. Their separate numerator content remains in `G_1/G_0`. The inherited lower band, branch weights, circular weights, explicit `R_m`, and all conjugate analytic costs are retained. In particular the full comparison still has the factor

    [7s_*/(3m)](7/2)^(r-1) N(C_0)/N(C_1)

and still requires a signed content comparison at the `-log m` threshold before any stronger absolute-budget claim.

The density assertion also follows: on each `Y<m<=2Y`, a threshold `epsilon*m` costs at least `epsilon*Y`; the averaged bound gives `O_(M,q,epsilon)(Y^(3/4))` exceptional m in that block. Sum dyadically to obtain the stated `O(X^(3/4))` count. This proves only convergence to zero in natural density. It supplies neither a fixed-m `o(m)` estimate nor a favorable sign, a `1/p` law, a winning order, an infinite winning subsequence, or a no-go theorem for an exceptional subsequence. It does not prove the original conjecture.

## 7. Computational coverage, corrections, and provenance

The independent checker verifies:

- 2 exact bivariate polynomial certificate identities
- 2 generic symbolic leading-source coefficients, without restricting a to sampled residue classes
- 3 exact limiting eigenvectors and a nonzero eigenbasis determinant
- 888 canceled-support point identities, including shifted upper endpoints and zero-support positions
- 468 exact boundary ratios, including `a=m+1`

Both final producer checkers were also replayed in an isolated copy. Results match the producer summaries:

- 1,386 integer-tail recurrences, 1,220 exact boundary ratios, 10 source-limit specializations
- 50,334 boundary units, 50,056 actual transfer transitions, 27,068 interval equivalences
- 25,167 truncated-p² support checks, 4,284 finite transfer checks, 105 limiting determinants, 2 opposite-sign examples

One initial checker loop was a no-op and its boundary-ratio count stayed zero. This was reported immediately and replaced by real exact-rational assertions before the final review. Two exposition tightenings were also applied: use the specific induced row-sum norm, and name the fixed bad-coefficient primes for D and B explicitly. None changes the theorem statement or exponent. No unresolved mathematical correction remains.

The primary Zeilberger paper was inspected for the rational telescoping framework; the recurrence used here is independently certified rather than imported as an unverified existence statement: [A fast algorithm for proving terminating hypergeometric identities](https://sites.math.rutgers.edu/~zeilberg/mamarimY/Zeilberger_y1990_p207.pdf), pp. 208–209. No factorial-distribution theorem, Weil/Deligne estimate, Greene lift, or literature zero-density result is used in this audit.

A final portability patch changed only the producer scripts' input/output paths to `Path(__file__).resolve().parent`. Its diff was inspected independently; the theorem and certificates were unchanged. The final producer checker was replayed again with unchanged passed counts. The independent checker is also portable: put it in `independent_audit/` beside this report, keep the producer source artifacts in the parent directory, and run `python independent_audit/independent_check.py`. It writes only `independent-checks.json` in its own directory and does not copy source bodies.

`PROVENANCE.json` records the exact final producer hashes and the prior arithmetic inputs. `independent-checks.json` contains this review's separate exact results. This publication bundle contains only the authored audit, independent checker, independent result, provenance, and their SHA manifest. No early snapshots or third-party source bodies are included. No remote repository or input source was modified by this reviewer.
