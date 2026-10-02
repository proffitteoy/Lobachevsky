# Independent audit: even moduli with one odd prime divisor

Date: 2026-10-02 UTC

## Verdict and precise scope

**PASS. No mathematical defect was found.** Sections 3–6 give a valid uniform proof that the stated actual local coefficient map is injective over **Q** for every

\[
M=2^e p^k,\qquad e\ge 1,\quad k\ge 1,\quad p\text{ an odd prime}.
\]

The argument handles arbitrarily large exponents and primes; its conclusion does not extrapolate from finite ranks. Its inputs are the accepted exact cotangent identity and complete rational distribution kernel. The latter relies on classical Dirichlet nonvanishing through primitive cotangent independence, as documented in the preceding independent audit. No new unproved arithmetic assumption is needed here.

Together with the previously audited odd-prime-power and dyadic results, this establishes the claimed local `d=2` nonvanishing for every `M>=3` with at most one distinct odd prime divisor, for the admitted rational coefficient vectors in those results. The scalar prefactor in the displayed formula for `B_2(0)` is nonzero on this range, so its nonvanishing conclusion follows.

This is **not** a proof of the original Milnor/Lobachevsky independence conjecture, a statement about global connection coefficients, or a CDT cost/margin bound. It does not resolve moduli with at least two distinct odd prime divisors. No physical Xi relation is used.

No correction to the proof is required. An optional expository addition is to spell out why the `E^3` block projections preserve all the constraints in Section 6; this is verified below.

## Sources, independence, and hashes

The audit examines the author's proof and checker in `../lobachevsky-even-primepower-part-20261002/` and the two cited accepted-input reports. Its checker is independent of the author's implementation.

Audited source-snapshot hashes (current repository fingerprints are in `../SOURCE_PROVENANCE.json`):

- `EVEN_SINGLE_ODD_PRIME_THEOREM.md`: `1442ce5b355223635fb076714e4e2a0976a4d41f8b0e4f00fdc8d0b8eb0c4c16`
- `check_even_single_prime.py`: `41b436bf5d222bc6c3595215217e106591e3412e0cf92019acfc26187f43d8a1`

The author's checker uses exact DomainMatrix rank on integer/rational matrices. This agrees with exact matrix rank and introduces neither a numerical tolerance nor an extension-field ambiguity.

The independent checker neither imports nor executes the author's checker. In particular, it computes cotangents by polynomial inversion, rather than the author's differentiated finite geometric sum, and computes the distribution operator by direct rational matrix inversion, rather than the author's eventually periodic multiplication-orbit weights.

## 1. Coefficient model and channel indexing

For `N=2M`, each admitted `a` is odd and coprime to `p`, so the odd vector `Q` is supported at indices `2 mod 4`, with zero coefficient at every index divisible by `p`. The map from the admitted `q_a` to `Q` is injective: the signed pairs `2a,-2a mod N` are distinct, both within each pair and between admitted upper-half representatives.

With `N=4m`, every possible supported coefficient has the form `Q_(4b+2)=q(b)`. Direct convolution with

\[
w=X^{-5}(X^2-1)^4(X^2+1)
 =X^5-3X^3+2X+2X^{-1}-3X^{-3}+X^{-5}
\]

gives exactly

\[
H_1=(E+2-3E^{-1})q,\qquad
H_3=(-3E+2+E^{-1})q,
\]

where `E q(b)=q(b+1)`. In particular, the orientation of `E`, including wrap-around, is correct. If `d=(I-E^-1)q`, then `H_1=(E+3)d` and `H_3=-(3E+1)d`. Hence

\[
(3E+1)H_1+(E+3)H_3=0.
\]

The `64` in `sum H_j D_N(j)=64 T_M(q)` is correct. An independent direct expansion shows that `64i T_(M,a)` is the cyclotomic polynomial value

\[
\sum_{r=1}^{M-1}(X^{2ar}-X^{-2ar})
                  (X^r-X^{-r})^4(X^r+X^{-r}).
\]

The checker verifies the equality to the cotangent expression using

\[
iD_N(j)=-(X^j+1)/(X^j-1)\pmod{\Phi_N(X)}.
\]

All denominators here are invertible for the nonzero odd indices in question. This supplies an independent normalization and indexing check against the original trigonometric product.

## 2. Section 3: rectangular uniqueness for every multiple of p

Let `alpha=-1/4` and `beta=-3/4` in `F_p`. At every residue `b` outside these two classes, both output equations are available. Their coefficient matrix on `(d(b+1),d(b))` is

\[
\begin{pmatrix}1&3\\-3&-1\end{pmatrix},
\qquad\det=8\ne0.
\]

Thus `d(b)=d(b+1)=0` at every good residue.

For `p>=5`, `alpha-beta=1/2` is neither `1` nor `-1`: the first equality would imply `1=2`, and the second would imply `p=3`. Therefore the two exceptional residues are nonadjacent. For any `b`, at least one of `b` and `b-1` is good, forcing `d(b)=0`. This holds on the whole cyclic group for every `m` divisible by `p`, including wrap-around.

For `p=3`, `alpha=2`, `beta=0`. The good class `1` kills `d(3t+1)` and `d(3t+2)`. At class `0`, the first channel is still constrained because `4b+1` is nonzero modulo 3, giving `d(3t+1)+3d(3t)=0`. This kills the remaining class.

Consequently `d=0` and `q` is constant. Neither oddness nor input support is used in this lemma. A zero-sum translation difference can be constant only if it is zero, since the characteristic is zero. The lemma is fully uniform, including `p=3`.

## 3. Section 4: corrected distribution condition

The only primes dividing `N=2^(e+1)p^k` are `2` and `p`. Since `H` vanishes at every even index, `P_2 H=0`. The operators commute, so `P_2 R_p H=R_p P_2 H=0`; thus the entire `2`-factor acts trivially, not merely the first term of its expansion. The complete accepted distribution criterion reduces exactly to

\[
R_p H(u)=0\quad\text{at odd }u\text{ with }p\nmid u,
\qquad R_p=(I-P_p/p)^{-1}.
\]

Its norm-convergent Neumann expansion yields

\[
H(u)=-\sum_{v\ge1}p^{-v}H(p^v u).
\]

Define the right side as `F(j)` for every residue `j`, not just units. This extension is:

- rational, because `F=-(R_p-I)H` and `R_p` is a rational matrix
- odd, because every `P_p` preserves oddness
- zero on even indices, because `p` is odd
- periodic modulo `L=N/p`, because `p^v L` is divisible by `N` for every `v>=1`

Hence `G=H-F` is zero at all units and all even indices. Since there are no additional odd prime divisors, its only possible support is the set of odd multiples of `p`. This is precisely the decomposition used in both base cases. There is no omitted distribution factor or unsupported prime-power simplification.

### Descent for k>=2

Now `p|L`, so a unit `u` and `u+L` are both units and have the same `F` value. Also `4|L`, so translation by `L` preserves each channel. With `l=L/4`, the input difference `(I-E^l)q` therefore satisfies the rectangular lemma. Its sum is zero, giving `(I-E^l)q=0`. This proves that both `Q` and `H` are `L`-periodic.

The quotient vectors modulo `L` remain rational and odd, supported at `2 mod 4` in the input, and zero at multiples of `p`. The last property is well-defined after quotienting because `p|L`. They consequently correspond to an admitted rational input at `M/p`, and convolution with `w` commutes with the quotient.

The distribution identity gives

\[
\sum_{j\bmod N}H_jD_N(j)
 =p\sum_{u\bmod L}\overline H_uD_L(u).
\]

At `u=0`, the identity is still correct with the stipulated zero cotangent value: the remaining fiber terms cancel in opposite pairs. Thus a zero relation descends without any missing exceptional fiber. Repeating decreases `k` while keeping `e` fixed, terminating at `k=1`.

## 4. Section 5: p>=5 base and disjoint defects

At `k=1`, write `m=lp` with `l=2^(e-1)`. In channel coordinates, `F_1,F_3` are `l`-periodic; `G_1` is supported at `alpha mod p` and `G_3` at `beta mod p`.

Applying the range identity shows that

\[
J=(3E+1)G_1+(E+3)G_3
\]

is `l`-periodic. Its support lies in

\[
\{\alpha,\alpha-1,\beta,\beta-1\}\pmod p.
\]

These four classes are pairwise distinct for `p>=5`, by the same nonadjacency calculation as above, and at least one residue is absent even when `p=5`. For every class modulo `l`, the Chinese remainder theorem provides a representative in that absent class modulo `p`, since `gcd(l,p)=1`. Periodicity therefore makes `J` zero everywhere.

At any `b=alpha mod p`, only the unshifted `G_1` term of `J(b)` can survive, and it has coefficient `1`. Thus `G_1(b)=0`. At any `b=beta mod p`, only the unshifted `G_3` term can survive, with coefficient `3`. Hence `G_3(b)=0` as well. These evaluations cover the entire respective supports, so `G=0` and `H=F` is `L`-periodic.

Both channels of `(I-E^l)q` now vanish identically. The rectangular lemma and its zero sum make the difference zero, so `q` is `l`-periodic. But `q(b)=0` whenever `2b+1=0 mod p`. Each class modulo `l` meets this forbidden input class by CRT, forcing `q=0`.

All support and CRT uses are valid for arbitrary powers of two `l`; there is no hidden restriction to small `e`.

## 5. Section 6: p=3 Bloch boundary

Here `m=3l`, `l=2^(e-1)`, and the input vanishes on class `1 mod 3`. Since `(E^3)^l=I` and `t^l-1` has distinct roots over C, the whole input and output function spaces decompose into eigenspaces of `E^3`, with eigenvalues `lambda^l=1`.

This decomposition legitimately preserves the equations: its spectral projections are polynomials in `E^3`, so they preserve every support class modulo 3, commute with the stencil, and preserve `l`-periodicity. We may therefore project `q`, both `F` channels, and both `G` channels into the same block before applying the two unit-value constraints.

Because `gcd(3,l)=1`, cubing permutes the `l`th roots of unity. For each `lambda`, exactly one `z` satisfies `z^l=1` and `z^3=lambda`. The `l`-periodic part of the `lambda` block is the one-dimensional `E` eigenspace with eigenvalue `z`, with coordinates proportional to `(1,z,z^2)`. This proves the structural claim about `F` used in the proof.

On block coordinates `b=0,1,2`, the shift matrix is

\[
E=\begin{pmatrix}0&1&0\\0&0&1\\\lambda&0&0\end{pmatrix}.
\]

For input `(A,0,C)`, matching the two available unit values of each channel gives exactly

\[
\begin{pmatrix}
-(3+2z)&1+3z/\lambda\\
-(3\lambda+z)&2+3z
\end{pmatrix}
\binom AC=0.
\]

After `lambda=z^3`, its determinant is

\[
\frac3z(z^4-2z^3-z^2-2z+1)
 =\frac3z(z^2+z+1)(z^2-3z+1).
\]

The first quadratic vanishes only at primitive cube roots, which cannot be `l`th roots for dyadic `l`. The second cannot vanish on the unit circle: dividing by `z` would give `z+z^-1=3`, while that real sum is in `[-2,2]`. Thus every block is nonsingular.

The smallest case `e=1`, `l=1` is covered: `z=lambda=1` and the determinant is `-9`. No missing constant block, sign, inverse eigenvalue, or wrap-around exception exists. Every projected input vanishes, proving the full `p=3` base case.

## 6. Checker audit and independent exact regressions

The author's eventual-orbit construction of `R_p` is correct. If `N=2^(e+1)p^k`, valuations `v<k` form the transient part. For `v>=k`, multiplication powers repeat with period `ord_(2^(e+1))(p)`. Summing the geometric tail therefore produces exactly the displayed rational weights. Its cotangent polynomial represents `iD_N(j)`, and the upper-half unit basis needs the factor `2` that the checker includes. Its polynomial-side expansion represents `64iT`, so the checked matrix identity has the correct normalization. Replacing matrix rank by DomainMatrix rank preserves exact rational semantics.

The independent checker completed **54 reported exact regression groups**, with no numerical trigonometry or rank tolerance:

- Direct stencil/range matrices at 11 cyclic sizes
- Symbolic derivation and factorization of the exceptional `p=3` determinant, plus dyadic polynomial gcd regressions through order 1024
- Rectangular uniqueness ranks at 15 `(p,m)` pairs, including the exceptional prime and composite multiples of `p`
- Direct rational inversion of `I-P_p/p` at 17 parameter triples, verifying full column rank on **all** primitive-supported input coordinates, not only the odd subspace, and verifying the distribution tail's exact period
- Full ranks of the original trigonometric-product polynomials at `M=6,10,12,18,20,24,28,36,40,48,54,56,72,100,108,192`
- Independent polynomial-inverse cotangent normalization checks at the 12 listed moduli up to 56
- Defect-residue transcription checks for every prime from 5 through 149
- Source-hash checks before and after execution

The corrected rational rectangular system can be injective even over C, as these broader tests reflect. The scalar trigonometric theorem remains a **rational** independence statement: it would be incorrect to reinterpret the actual scalar `T_M` as an injective C-linear map when there are multiple input coordinates.

To reproduce:

```text
python independent_checks.py > independent_checks.out
```

Machine-readable results are in `independent-check-results.json`. These regressions corroborate transcription and normalization; the infinite result rests on the arguments in Sections 2–5 above.

## Final conclusion

The requested independent audit passes the rectangular uniqueness lemma, the corrected one-odd-prime distribution decomposition and descent, the disjoint-defect CRT base, and the exceptional `p=3` Bloch base. Together they establish the precise new local coefficient theorem for every `M=2^e p^k`. No unresolved gap remains within that stated scope.
