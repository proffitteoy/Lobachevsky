# Independent audit: factor-7 channel bound and strengthened contraction

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

Date: 2026-10-02 UTC

## Verdict

**PASS. No gap or required correction was found.** The addendum proves

\[
\|H\|_\infty\le7\delta
\]

uniformly for the stated two-channel system whenever the only odd prime divisors are two distinct primes `p,r>=5`. Combining this bound with the complete corrected resolvent establishes rational injectivity of the actual local coefficient for

\[
M=2^e p^a r^b,\qquad e,a,b\ge1,\qquad (p-8)(r-8)>56.
\]

The stronger assertion for **all odd input indices** `1<=j<M/2`, without an odd-prime coprimality restriction, remains valid. Arbitrary positive exponents are covered. The proof retains all mixed distribution terms and uses the already audited coefficient bridge and rationality requirement unchanged.

No optimality of the constant 7 is established or needed. Excluded parameters are not counterexamples. The theorem still concerns even moduli, not odd mixed moduli, the original Milnor/Lobachevsky conjecture, global connection coefficients, or CDT costs.

## Sources and preservation

Read-only source files in `../lobachevsky-mixed-prime-contraction-20261002`:

- `SHARP_CHANNEL_NORM_ADDENDUM.md`: `d4bb398e241cef6ce70ff692f8a5d239826ca28e275b6e831a3ae0106ad518e8`
- `check_sharp_channel_norm.py`: `ef45d240f521e0a38c03da2cc772c1d3410a1c80658b7d68873451827d487590`
- `sharp-channel-check-results.json`: `c821f226e6a274de63aa9eab231888cd3ef45d5e233f8ca9c47bf165a82f4781`

The three original base-theorem files were also pinned and verified unchanged:

- `LARGE_TWO_ODD_PRIME_THEOREM.md`: `81c1f75eff9c6b06bd02fc360b1b60b06788c027778e22ae6b41932145ac5618`
- `check_large_two_odd_prime_theorem.py`: `fed5c5ad5e236380452813b42629c7d835e55ec6413a21de69410673cd09a490`
- `check-results.json`: `99ad6714115541631e8a0a98c22433668eeb4f638645a636e3f38709a3c916d4`

The base proof's independent audit is in `../lobachevsky-mixed-prime-contraction-independent-audit-20261002/AUDIT.md`. Its conclusions about the `5/2` node bound, complete distribution criterion, trivial `2`-factor, rationality, and original coefficient normalization remain applicable.

No author code was imported or run. The independent checker and report are confined to this new directory. The reviewed source fingerprints were verified.

## 1. Uniform edgewise channel bound

Use the base proof's notation

\[
H_1(b)=3d(b)+d(b+1),\qquad H_3(b)=-d(b)-3d(b+1),
\]

with `delta` the maximum modulus of the available unit channels. The already audited lemma gives

\[
D=\|d\|_\infty\le\frac52\delta.
\]

Fix an arbitrary edge `b` and write `t=4b+1`. The following cases exhaust it.

### Both channels available

If `t` and `t+2` are units, the definitions give `|H_1(b)|,|H_3(b)|<=delta` directly.

### Exactly one channel available

The two exact elimination identities are

\[
H_1(b)=\frac83d(b)-\frac13H_3(b),\qquad
H_3(b)=-\frac83d(b+1)-\frac13H_1(b).
\]

They follow by direct substitution and have the stated signs and coefficients. Apply the appropriate identity to the unavailable channel. Since the other channel has modulus at most `delta`,

\[
|H_{\mathrm{missing}}(b)|
\le\frac83D+\frac13\delta
\le\left(\frac83\frac52+\frac13\right)\delta
=7\delta.
\]

This is a triangle-inequality estimate over complex numbers; it assumes no common sign or reality of the inputs. The available channel satisfies the stronger bound `delta`.

### Neither channel available

The odd integers `t,t+2` are coprime, so distinct primes `p,r` must divide them separately. For the preceding edge, the tests are `t-4,t-2`; for the following edge they are `t+4,t+6`.

Every difference of one of these four integers from the appropriate divisible integer `t` or `t+2` has absolute value among `2,4,6`. No prime at least 5 divides one of these differences. Each tested integer is odd, so powers of two introduce no obstruction. Both adjacent edges are therefore anchors, for every choice of dyadic and odd-prime exponents.

At an anchor the channel inverse is

\[
d(c)=\frac{3H_1(c)+H_3(c)}8,\qquad
d(c+1)=-\frac{H_1(c)+3H_3(c)}8.
\]

Both endpoint moduli are at most `delta/2`. Applying this at `c=b-1` bounds `d(b)`, and applying it at `c=b+1` bounds `d(b+1)`. Thus

\[
|H_1(b)|,|H_3(b)|\le\frac32\delta+\frac12\delta=2\delta.
\]

The cyclic indexing does not change the argument. Both neighbors are distinct at the permitted moduli, whose odd part is at least `5*7`.

Taking the maximum over all edges gives the claimed global bound `||H||_infinity<=7delta`. Its largest constant is needed only in the single-missing-channel case. The proof establishes a valid bound, not its optimality.

## 2. Corrected-resolvent contraction

For the actual rational input vector, the base theorem's exact bridge gives

\[
T_M(c)=0\Longrightarrow (R_NH)(u)=0
\quad\text{for every unit }u\bmod N.
\]

Here `N=2M=4m`, and the unit channel positions used to define `delta` are precisely the units modulo `N`. Odd-index support makes the `2`-resolvent trivial, including after the commuting odd-prime resolvents. The complete remaining expansion is

\[
(R_NH)(u)=\sum_{i,j\ge0}\frac{H(p^ir^ju)}{p^ir^j}.
\]

Its nonconstant weight is exactly

\[
\tau=\frac{p+r-1}{(p-1)(r-1)}.
\]

Absolute convergence bounds the tail by `tau||H||_infinity`, even when multipliers repeat or remain in nonzero dyadic fibers. Every mixed term is retained. Hence a zero relation implies

\[
\delta\le\tau\|H\|_\infty\le7\tau\delta.
\]

Because `(p-1)(r-1)>0`, the strict contraction condition is exactly

\[
7\tau<1
\quad\Longleftrightarrow\quad
(p-1)(r-1)-7(p+r-1)>0
\quad\Longleftrightarrow\quad
(p-8)(r-8)>56.
\]

The polynomial identity and threshold are correct. Therefore `delta=0`. Either the previously audited node lemma or the newly proved channel bound makes `d=0`, so `q` is constant. Oddness gives `q(-b-1)=-q(b)`, killing the constant. The injective encoding of the odd input coefficients into `Q` then gives every coefficient zero.

There is no step using primitive support. The rationality requirement is unchanged: the scalar relation is converted to a full unit-resolvent relation by rational cotangent independence. Although the channel inequalities hold for complex vectors, the scalar independence conclusion is over Q.

### Quantitative formulation

Without assuming a zero relation, the same estimates give

\[
\|\pi_U R_NH\|_\infty\ge(1-7\tau)\delta
\]

and also

\[
\|\pi_U R_NH\|_\infty
\ge\left(\frac17-\tau\right)\|H\|_\infty.
\]

These follow from `delta<=||pi_U R_NH||_infinity+tau||H||_infinity` and the channel bound. The independent exact checks verify both forms on newly covered families. This confirms that the improvement concerns the full coupled operator, not an uncoupled surrogate.

## 3. Uniform families and improvement

The stated examples satisfy the strengthened inequality:

- `p=11,r=29`: `7tau=39/40<1`, with `(11-8)(29-8)=63>56`
- `p=13,r=23`: `7tau=245/264<1`, with `(13-8)(23-8)=75>56`
- Any distinct primes at least 17: `(p-8)(r-8)>=9^2>56`

These examples were not all covered by the earlier factor-10 condition. The proof covers arbitrary positive exponents because the local geometry depends only on distinct prime divisors and the resolvent weight depends only on `p,r`. No finite exponent test is used to infer uniformity.

## 4. Independent exact checks

Run:

```text
python independent_checks.py
```

The standalone checker completed **22 reported exact groups**:

- Hash verification of all six frozen source files, before and after execution
- Symbolic verification of both elimination identities, the anchor inverse, the constants 7 and 2, and the threshold equivalence
- Exhaustive double-missing-edge residue geometry for all 66 unordered prime pairs from 5 through 43
- Edgewise complex norm checks, using Gaussian integers and integer squared norms, at 12 eligible cyclic sizes through 3509, including powers of two and repeated odd-prime factors
- An adversarial odd input at `m=35`, constructed with `d(16)=d(19)=33` and all other `d=-2`: its maximum outputs occur at nonunits, with `||H||_infinity=97` and `delta=27`. This guards against tests that accidentally exercise only cases where the global maximum is already a unit value
- Full exact corrected resolvents for `M=638,1276,598,646`, all newly covered by factor 7 and not by factor 10, using nonprimitive odd inputs
- Both odd-prime composition orders, the trivial `2`-factor, the coefficientwise full inverse equation, the exact tail estimate, and the positive quantitative lower bounds
- Exact reproduction of the author's five reported threshold records

The resolvent solver uses functional-graph cycle equations and tree propagation with rational `Fraction` arithmetic, rather than importing either author checker. No floating-point norm or rank tolerance is used. Results are retained in `independent-check-results.json`.

The author's checker is also consistent with its stated role: its negative list indices implement reflection and cyclic differences correctly, the two channel identities are checked exactly, and the published contraction factors are correct. Its finite tests are implementation evidence, while the written proof supplies the infinite theorem.

## Conclusion

The addendum validly strengthens the sufficient condition to `(p-8)(r-8)>56`, preserving the full corrected distribution equations and the all-odd-input rational conclusion. The original audited proof and its files remain unchanged. No correction is required and no optimality claim is inferred.
