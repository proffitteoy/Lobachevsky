# Independent audit: two-prime rectangular uniqueness and coupling obstruction

Date: 2026-10-02 UTC

## Verdict

**PASS within the stated scope.** The anchored-edge argument proves rectangular uniqueness uniformly for every positive integer `m` with at most two distinct odd prime divisors, with arbitrary exponents and arbitrary dyadic part. The proof applies to all complex input functions and requires neither primitive support nor rationality.

The `M=30` example also passes independently: its nonzero admitted rational input satisfies the proposed free periodic-plus-nonunit decomposition, while

\[
(R_{60}H)(1)=-1081/40\ne0.
\]

The original sine-product polynomial has exactly the stated remainder, with constant coefficient `428`. Thus the example refutes the sufficiency of the weakened decomposition. It is **not** a counterexample to actual coefficient injectivity: its actual coefficient is nonzero.

No proof of actual coefficient injectivity for all two-odd-prime moduli follows from this note. No original Milnor/Lobachevsky conjecture, global connection statement, or CDT cost bound is proved. No physical Xi relation is used.

There is no mathematical blocker. Two optional wording clarifications appear in Section 5 below; neither affects the theorem or example.

## Sources and independence

The following reviewed source snapshots are identified in `../lobachevsky-multiple-odd-prime-research-20261002/`:

- `TWO_PRIME_RECTANGULAR_LEMMA_AND_COUPLING_OBSTRUCTION.md`, SHA-256 `f162d5995b75332bfcbc7d3f17958c5438c45a6b80961a92cc35866d34a67a69`
- `check_two_prime_obstruction.py`, SHA-256 `6e5b34068c7efca8ac2d9f68a16b347aa5ec4f0a3e22c51dfd6b14174a0dba16`
- `exact-check-results.json`, SHA-256 `3a0452e883f0d1ca3e5e80aae3e32d871a9268f68260bca82883c136dad513bf`

The independent checker in this directory neither imports nor executes the author's checker. Source hashes are checked before and after the exact calculations. Reviewed-snapshot hashes above are distinguished from current repository fingerprints in `../SOURCE_PROVENANCE.json`.

## 1. Uniform anchored-edge proof

Write `d(b)=q(b)-q(b-1)`. The channels are

\[
H_1(b)=d(b+1)+3d(b),\qquad
H_3(b)=-3d(b+1)-d(b).
\]

At an edge where both equations are imposed, the coefficient matrix on `(d(b+1),d(b))` has determinant `8`. Both endpoints are therefore zero. At an edge with exactly one imposed equation, its two coefficients are nonzero, so either endpoint is zero if and only if the other is zero. Removing an edge where neither equation is imposed is consequently a faithful model of the available constraints.

The two tested integers `4b+1` and `4b+3` are odd, so powers of two have no effect on the edge type. They differ by two and are coprime. With at most one odd prime factor, no edge can be removed. An anchor exists: for a single odd prime, at most two residue classes are forbidden, leaving at least one; with no odd primes, all edges are anchors. Thus the connected cycle forces `d=0`. This covers the one-vertex cycle `m=1` as well.

Suppose now that `m` has exactly two distinct odd prime divisors `p,r`. At a removed edge put `t=4b+1`. The two odd coprime integers `t,t+2` must be divisible by different primes. A single one of them cannot contain both primes, since the other would then have no available prime divisor in `m`.

### Both primes at least 5

Assume `p|t`, `r|(t+2)`, after interchanging prime names if necessary. The following edge tests `t+4,t+6`. Their differences from `t` are `4,6`; their differences from `t+2` are `2,4`. None is divisible by a prime at least 5. Neither new integer has a prime divisor in common with `m`, so the very next edge is anchored.

### One prime is 3

Let the other be `r>=5`.

- If `r|t` and `3|(t+2)`, then `t=1 mod 3`. Both `t+4` and `t+6` are nonzero modulo 3, and their differences `4,6` from `t` are nonzero modulo `r`. Thus the next edge is anchored
- If `3|t` and `r|(t+2)`, then `t+4` is a unit, while `t+6` is divisible by 3. The next edge therefore has exactly one constraint. At the subsequent edge, `t+8,t+10` are both nonzero modulo 3, and their differences from `t+2` are `6,8`, neither divisible by `r>=5`. This subsequent edge is anchored

Thus every removed edge is followed by an anchor either immediately or after exactly one retained single-constraint edge. In particular another removed edge cannot intervene. Every connected component after edge removal begins after a removed edge and contains that anchor; zero propagates along its retained edges. If there are no removed edges, the cycle is connected and an anchor exists by CRT, choosing a permitted class for each prime. There are `p-2` and `r-2` such classes, both positive. Passing from residue classes modulo `pr` to modulo `m` causes no issue, irrespective of prime exponents.

Therefore `d(b)=0` everywhere, and `q` is constant. Conversely the displayed stencil kills constants, so the kernel consists **exactly** of constants. This is a proof for all allowed `m`, not a finite-rank inference.

## 2. The weak decomposition is necessary but loses coupling

The accepted exact cotangent criterion is `pi_U R_N H=0`. Set `f=R_N H`. Then `f` is rational, odd and zero on units. Expanding the commuting inverse factors gives

\[
H=\prod_{p\mid N}(I-P_p/p)f.
\]

The term with no `P_p` factors is `G=f`, supported on nonunits. A term involving the nonempty squarefree prime product `s` has the form `c f(sj)` and period `N/s`. Assign it to any prime `p|s`; since `N/s` divides `N/p`, it is also periodic with period `N/p`. Grouping all such terms proves the stated necessary decomposition.

For the odd-supported vectors in the even-modulus application, the `P_2` factor acts trivially, and every remaining factor preserves odd support. Thus grouping only the odd-prime terms is legitimate. Oddness and rationality are preserved by the construction.

The construction imposes more than membership in a sum of subspaces: every grouped term is obtained from the **same** `f`. Allowing unrelated periodic vectors and a free nonunit vector discards those equations. The explicit example below proves that the discarded information is essential even among the admitted primitive inputs.

## 3. The exact M=30 obstruction

All four indices `1,7,11,13` lie strictly between 0 and 15 and are coprime to 30, so

\[
(q_1,q_7,q_{11},q_{13})=(-5,-17,-1,3)
\]

is an admitted nonzero rational vector. Direct cyclic expansion of

\[
Q=\sum_aq_a(X^{2a}-X^{-2a}),\qquad
w=X^{-5}(X^2-1)^4(X^2+1),\qquad H=wQ
\]

modulo `X^60-1` reproduces all 60 coefficients in the stated identity `H=G+F_3+F_5`. The independently reconstructed `G` has exactly the upper-half nonzero entries

\[
(3,45),(5,15),(9,-5),(15,-34),(21,-13),(25,48),(27,10).
\]

It is odd and supported on nonunits. The displayed `F_3` and `F_5` have periods 20 and 12, respectively. The decomposition therefore satisfies precisely the claimed weak condition.

### Independent full-distribution calculation

The author's checker uses inverse matrices on the compressed odd subspace. The independent calculation instead sums the exact eventually periodic multiplication orbits on the full residue set.

For `p=3 mod 60`, the inverse weights at multipliers `1,3,9,27,21` are respectively

\[
1,\quad 27/80,\quad9/80,\quad3/80,\quad1/80.
\]

For `p=5`, the weights at `1,5,25` are

\[
1,\quad5/24,\quad1/24.
\]

After applying the `p=5` inverse, the values at `1,3,9,27,21` are respectively

\[
-43/2,\quad-27/2,\quad-17/2,\quad-7/2,\quad19/2.
\]

Hence the remaining `p=3` inverse gives

\[
(R_{60}H)(1)
=-\frac{43}{2}
 +\frac{27}{80}\left(-\frac{27}{2}\right)
 +\frac9{80}\left(-\frac{17}{2}\right)
 +\frac3{80}\left(-\frac7{2}\right)
 +\frac1{80}\left(\frac{19}{2}\right)
=-\frac{1081}{40}.
\]

The `p=2` factor is trivial because all intermediate vectors have odd-index support. In addition to evaluating this one coefficient, the checker verifies the inverse equation

\[
(I-P_3/3)(I-P_5/5)(R_{60}H)=H
\]

at all 60 residues. The full corrected relation therefore genuinely fails.

### Independent original-product calculation

To avoid relying on the cotangent reduction or a pre-entered stencil, expand the raw exponential factors

\[
\sum_{r=1}^{29}\sum_a q_a
 (X^{2ar}-X^{-2ar})(X^r-X^{-r})^4(X^r+X^{-r}).
\]

At `X=exp(pi i/30)`, this is `64i T_30(q)`. Its remainder modulo `Phi_60(X)` is exactly

\[
136X^{15}+452X^{14}-56X^{12}-488X^{11}-912X^{10}-488X^9
+508X^6-452X^4+488X+428.
\]

It is nonzero, so its value at a primitive 60th root is nonzero. The constant `428` is a convenient coefficient certificate, not a numerical approximation to `T_30(q)`. A further exact cross-check computes `iD_60(j)=-(X^j+1)/(X^j-1)` by polynomial inversion and obtains the same remainder from `sum H_j iD_60(j)`.

The weak decomposition therefore holds while both exact ways of detecting actual vanishing reject it. This is precisely the claimed coupling obstruction.

## 4. Reproducible checks

Run from this directory:

```text
python independent_checks.py > independent_checks.out
```

The independent checker completed **22 reported exact regression groups**:

- Source hashes before and after execution
- Direct gcd-based edge classification and zero propagation for all 385 eligible moduli `1<=m<=400`
- Direct cyclic-convolution channel matrices and exact kernel ranks for `m=1,2,3,5,6,8,9,15,21,30,35,45,60,77,99,143`
- Every coefficient of the weak decomposition
- Exact orbit-sum evaluation and the inverse equation at all 60 residues
- The raw original-product remainder and independent cotangent normalization cross-check

Results are retained in `independent-check-results.json` and `independent_checks.out`. These tests check transcription and implementation; the infinite rectangular theorem rests on Section 1 above.

The author's compressed distribution matrices are also valid: odd residue pairs modulo 60 have unique representatives among `1,3,...,29`, multiplication by an odd prime never lands at the self-opposite even residues 0 or 30, and the sign flip on reflection is correct. The two inverse factors commute. The checker uses exact rational ranks and arithmetic throughout.

## 5. Optional wording clarifications, not blockers

1. The general definition of `e_(L,a)` can be made unambiguous by writing the indicator difference `1_(j=a mod L)-1_(j=-a mod L)`, or by requiring `a` not to be self-opposite modulo `L`. For arbitrary even `L` and odd `a`, the two classes can coincide, for example `L=6,a=3`. None of the actual `L=20,12` and listed `a` values has this issue, so the example is unaffected
2. The note says its companion checker verifies the channel identities. The inspected author script constructs those channel matrices and checks their ranks but does not separately assert their equality with cyclic convolution. The independent checker supplied here adds that explicit identity check. The identities themselves are correct

## Final scope

Accepted: uniform rectangular uniqueness with at most two distinct odd prime divisors, plus an exact counterexample to sufficiency of the free periodic-plus-nonunit decomposition.

Not established: actual local coefficient injectivity for every two-prime modulus. The `M=30` vector has a nonzero actual coefficient, so it provides no counterexample to that injectivity question.
