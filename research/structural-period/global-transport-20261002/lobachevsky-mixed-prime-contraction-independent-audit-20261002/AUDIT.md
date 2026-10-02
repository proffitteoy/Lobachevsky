# Independent audit: the two-large-odd-prime contraction theorem

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

Date: 2026-10-02 UTC

## Verdict and exact scope

**PASS. No mathematical gap or required correction was found.** The proof establishes actual local `d=2` rational coefficient injectivity for

\[
M=2^e p^a r^b,\qquad e,a,b\ge1,
\]

where `p,r` are distinct odd primes at least 5 and

\[
(p-11)(r-11)>110.
\]

The stronger displayed theorem also passes: the scalar map `T_M` is rationally injective on **all odd indices** `1<=j<M/2`, without imposing coprimality to either odd prime. The argument never uses primitive input support.

This is an infinite-family proof, uniform in all three exponents. It retains the entire corrected distribution operator, including every mixed term and the eventually periodic tails caused by the dyadic factor. It does not rely on finite-rank evidence or replace coupled distribution terms with arbitrary periodic vectors.

The accepted inputs are the previously audited complete rational cotangent-distribution criterion and the local coefficient normalization. The primitive cotangent independence underlying that criterion uses the standard Dirichlet nonvanishing theorem, not a new conjectural assumption.

The result concerns the stated even moduli. It proves no corresponding odd-modulus theorem, original Milnor/Lobachevsky independence conjecture, global connection assertion, or CDT cost bound. Failure of the sufficient inequality does not exhibit a kernel. No physical Xi relation is used.

## Material and independent methodology

The source package was read without modification in `../lobachevsky-mixed-prime-contraction-20261002`:

- `LARGE_TWO_ODD_PRIME_THEOREM.md`: SHA-256 `81c1f75eff9c6b06bd02fc360b1b60b06788c027778e22ae6b41932145ac5618`
- `check_large_two_odd_prime_theorem.py`: SHA-256 `fed5c5ad5e236380452813b42629c7d835e55ec6413a21de69410673cd09a490`
- `check-results.json`: SHA-256 `99ad6714115541631e8a0a98c22433668eeb4f638645a636e3f38709a3c916d4`

No author code was imported or executed. The independent checker solves the rational resolvent equations by separating the functional graph into directed cycles and attached trees, rather than using the author's per-starting-point orbit summation. It independently reproduces both published regression records exactly. Separate checks use Gaussian-integer inputs for the complex norm lemma and cyclotomic polynomial inversion for the original trigonometric bridge.

All audit outputs are in this separate directory. The source hashes were verified before and after execution.

## 1. The quantitative rectangular lemma

For any complex function `q` on `Z/mZ`, write

\[
d(b)=q(b)-q(b-1),\qquad D=\max_b|d(b)|.
\]

The channels are

\[
H_1(b)=d(b+1)+3d(b),\qquad H_3(b)=-3d(b+1)-d(b).
\]

Let `delta` be the maximum of their values at the specified unit positions. These sets are nonempty, for example the first channel at `b=0` tests the integer 1. Choose a maximizing position `b` for `D`.

If `4b+1` is a unit, the reverse triangle inequality gives

\[
\delta\ge|H_1(b)|\ge3D-|d(b+1)|\ge2D.
\]

If `4b-1` is a unit, the analogous estimate uses `H_3(b-1)=-3d(b)-d(b-1)` and gives the same conclusion. These estimates are valid for complex coefficients; no order or sign assumption on `d` is present.

### The exceptional local configuration

Otherwise both `4b+1` and `4b-1` are nonunits. They are odd and differ by 2, so they are coprime. Since the only odd prime divisors of `m` are the two distinct primes `p,r`, one divides the first integer and the other divides the second. Neither prime can divide both; if one integer contained both primes, the other would be a unit, a contradiction.

The three neighboring integers `4b+3,4b+5,4b+7` are units. Their differences from `4b+1` are `2,4,6`; their differences from `4b-1` are `4,6,8`. None of these differences is divisible by a prime at least 5. Powers of two are irrelevant because every tested integer is odd. This argument depends only on distinct prime divisors, so all prime exponents are unrestricted.

Consequently both channels at `b+1` are bounded by `delta`. The exact inverse relation

\[
d(b+1)=\frac{3H_1(b+1)+H_3(b+1)}8
\]

implies `|d(b+1)|<=delta/2`. The third available unit value is `H_3(b)`, hence

\[
D=|d(b)|\le|H_3(b)|+3|d(b+1)|\le\frac52\delta.
\]

This proves the claimed norm bound uniformly. The cyclic indexing causes no boundary exception. The exclusion of the prime 3 is essential to this particular argument, since 3 can divide the displayed difference 6; the note correctly requires both primes to be at least 5.

## 2. The scalar-to-cotangent bridge, including nonprimitive inputs

Let `N=2M=4m`, and set

\[
Q(X)=\sum_{1\le j<M/2,\ j\text{ odd}}c_j(X^{2j}-X^{-2j}).
\]

This vector is rational and odd under index negation. Because every input index `j` is odd, its support lies at `2 mod 4`. Neither property uses `gcd(j,M)=1`.

The map from the displayed input coefficients to `Q` is injective: all positive exponents `2j` lie strictly between 0 and `M=N/2`; their negatives lie strictly between `M` and `N`; no signed pair collides with another or with itself.

Direct convolution with

\[
w=X^{-5}(X^2-1)^4(X^2+1)
 =X^5-3X^3+2X+2X^{-1}-3X^{-3}+X^{-5}
\]

gives, for `q(b)=Q_(4b+2)`,

\[
H_{4b+1}=d(b+1)+3d(b),\qquad
H_{4b+3}=-3d(b+1)-d(b),\qquad H=wQ.
\]

The vector `H` is rational, odd, and supported at odd indices. These two channels exhaust its support, so

\[
\|H\|_\infty\le4D.
\]

Also, since `N=4m` and both channel indices are odd, being a unit modulo `m` is equivalent to being a unit modulo `N`. Thus the `delta` in the norm lemma is exactly `max_(u unit mod N)|H(u)|`, with no mismatch between the two unit sets.

### Exact trigonometric normalization

For `X=exp(2 pi i/N)`, expansion of the original sine and cosine factors gives

\[
64iT_M(c)=\sum_{s=1}^{M-1}H(X^s).
\]

For every odd exponent `v`, including nonunits, `X^(vM)=-1` and `X^v!=1`. The finite geometric sum therefore gives

\[
\sum_{s=1}^{M-1}X^{vs}
=-\frac{X^v+1}{X^v-1}=iD_N(v).
\]

Consequently

\[
64T_M(c)=\sum_{v\bmod N}H_vD_N(v).
\]

This calculation proves the bridge on all the claimed odd input directions. No coprimality was silently inherited from the originally admitted primitive family. For the admitted directions, the already accepted nonzero scalar prefactor relating `T_M` to `B_2(0)` supplies the stated actual local-coefficient conclusion.

## 3. Full distribution operator and tail estimate

By the accepted rational cotangent criterion, `T_M(c)=0` implies

\[
(R_NH)(u)=0\quad\text{for every unit }u\bmod N.
\]

There are exactly three prime divisors of `N`: `2,p,r`. Since `H` has odd-index support, `P_2H=0`. Each odd-prime operator preserves this support. The operators commute, so after either or both odd-prime resolvents, the `P_2` operator is still zero. Thus omitting the entire `2`-resolvent is justified, and

\[
R_NH=(I-P_p/p)^{-1}(I-P_r/r)^{-1}H.
\]

The two convergent Neumann series give exactly

\[
(R_NH)(u)=\sum_{i,j\ge0}\frac{H(p^ir^ju)}{p^ir^j}.
\]

The series is absolutely convergent, uniformly in the finite set of residues: each summand is bounded by `||H||_infinity/(p^i r^j)`, whose total mass is finite. Repeated multipliers or eventually periodic orbits merely repeat values with their proper weights; they neither invalidate the estimate nor justify deleting a term. No truncation based on `p^a` or `r^b` is performed.

The nonconstant terms have total weight

\[
\tau=\sum_{i,j\ge0,\ i+j>0}p^{-i}r^{-j}
=\frac{1}{(1-1/p)(1-1/r)}-1
=\frac{p+r-1}{(p-1)(r-1)}.
\]

Every mixed term with `i,j>0` is included. At each unit, vanishing of `R_NH` then gives `|H(u)|<=tau ||H||_infinity`, and hence

\[
\delta\le4\tau D.
\]

The estimate involves the true common coefficient vector `H` and its exact resolvent. It does not invoke, choose, or decouple any periodic defect vectors. The coupling problem identified in the earlier two-prime obstruction is therefore absent here.

## 4. Contraction, exponents, and zero mode

Combining the two bounds yields

\[
D\le\frac52\delta\le10\tau D.
\]

The sufficient inequality is exactly the stated one, because the denominator `(p-1)(r-1)` is positive and

\[
(p-1)(r-1)-10(p+r-1)
=(p-11)(r-11)-110.
\]

Thus the assumed strict inequality gives `10tau<1`, forcing `D=0`. All quantities are finite maxima, so there is no limiting or asymptotic qualification in this contraction step.

The condition `D=0` makes `q` constant. Oddness of `Q` gives

\[
q(-b-1)=-q(b),
\]

since `-(4b+2)=4(-b-1)+2 mod N`. A constant satisfying this equality over characteristic zero is zero. Therefore `Q=0`, and injectivity of the coefficient encoding yields every `c_j=0`.

This handles the constant mode even when the involution has fixed points, as happens for odd `m`. There is no need to impose zero sum or primitive input support separately.

The only use of `e>=1` is to ensure `4|N`, hence the two-channel representation. The local norm estimate depends only on the two odd primes, and the full resolvent bound depends only on their geometric weights. Accordingly `e,a,b` are genuinely unrestricted positive exponents. This is not an induction established only to some finite exponent.

### Optional quantitative certificate

The same estimates yield a useful stronger operator bound without assuming a zero relation:

\[
\|\pi_U R_NH\|_\infty
\ge\left(\frac25-4\tau\right)D.
\]

Indeed `delta <= ||pi_U R_NH||_infinity + tau ||H||_infinity`, and the norm lemma gives `delta>=2D/5`. Under the theorem's inequality the parenthesis is positive. This independently expresses the contraction as a lower bound for the full corrected rectangular operator.

The rectangular operator bound is valid for complex inputs. The **scalar trigonometric independence theorem remains rational**: applying primitive cotangent independence to pass from one scalar relation to the rational operator equations requires rational coefficients. The proof does not assert impossible complex-linear independence of several scalar values.

## 5. Advertised families and boundary

The example prime pairs satisfy the inequality exactly:

- `p=17,r=31`: `10tau=47/48<1`
- `p=19,r=29`: `10tau=235/252<1`
- `p=13,r=67`: `10tau=395/396<1`
- For any distinct primes at least 23, `(p-11)(r-11)>=12^2>110`

Therefore all displayed families, with arbitrary positive exponents and arbitrary positive dyadic exponent, are covered.

The argument does not apply to odd `M`, because its channel indexing requires `4|N`. Nor does the present inequality cover prime factors `3,5,7,11`. No conclusion of noninjectivity follows for excluded parameters. The stated boundary is accurate.

## 6. Independent exact verification

Run:

```text
python independent_checks.py
```

The independent checker completed **19 reported exact groups**, including:

- Symbolic inversion of the anchor channel system and symbolic threshold equivalence
- Exact residue checks for all 66 unordered prime pairs from 5 through 43
- Gaussian-integer norm checks at seven cyclic sizes, comparing squared norms with integer arithmetic and no floating-point tolerance
- Exact full resolvents at `M=140,350,490,1054,2108,1742`, covering changes in the dyadic exponent and each odd-prime exponent, with deliberately nonprimitive odd inputs
- Both orders of the odd-prime resolvents, the full inverse equation at every residue, the unchanged result after the `2`-resolvent, and the exact tail inequality
- The quantitative positive lower bound for the corrected unit output in covered cases
- Exact agreement with every field of the author's two published regression records
- The original-product/cotangent bridge at every one of the 17 odd upper-half input directions for `M=70`, including nonprimitive directions `5,7,15,21,25`
- Source-hash stability

The resolvent checks use exact `Fraction` arithmetic. Cyclotomic checks use rational polynomial inversion and exact remainders. The author checker's orbit formulas, including prefix and cycle weights, are valid; the independent graph solver confirms their outputs without sharing their implementation.

The finite checks support the algebra and implementation. The all-parameter conclusion follows from Sections 1–4 of this report.

## Final conclusion

The new infinite even-modulus family is rigorously established within the stated condition, and the stronger all-odd-input rational injectivity claim is valid. All distribution factors, mixed terms, dyadic tails, exponent ranges, support conditions, constant-mode elimination, and coefficient normalizations pass the independent audit. No correction is required.
