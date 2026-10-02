# Independent audit: finite Fourier support and core/scalar crosswalk

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

2026-10-02 UTC

## Verdict

**The finite-Fourier-support proof passes, conditional on the same common rank-one saddle-image input used to define its scalar pairing.** It proves some finite cutoff depending on d and the fixed paths. It does not prove cutoff 2 or evaluate any coefficient.

**The corrected crosswalk also passes under its explicitly stated full-core inputs.** The author resolved the auxiliary-intertwining overstatement by restricting the claim to the actual U,V germs and properly matched auxiliary multipliers/indices. The revised paragraph and its shifted-forcing example were checked exactly. No correction remains outstanding in the reviewed final text. Section 6 records the issue and its resolution.

The current independent base audit already proves entire, odd, one-periodic dependence of the scalar pairing conditional on the common saddle mode. The new exponential-type proof genuinely supplies an additional argument; it does not recycle the source's local type \(5\pi\). Consequently the previously unavailable finite-support conclusion is now justified within that stated dependency boundary.

The newly supplied homogeneous transport report contains a separate proof intended to discharge parts of the saddle input. Its independent review is a separate task. This audit does not silently mark that task complete, or promote the full-core source extension beyond its supplied review status.

## Pinned material and tests

Reviewed, without changing, the two files in `../lobachevsky-actual-connection-geometry-20261002`:

- `FINITE_FOURIER_SUPPORT_OF_ACTUAL_PAIRING.md`, SHA-256 `e1df2f38194078e2a54d8b70dc4ffe62afa2532d596d265538accac5df9350e3`
- `SCALAR_LEADING_LOG_AND_CANONICAL_CORE_CROSSWALK.md`, final SHA-256 `a7536ede974d0353d65feed86fed1c2cba3e4d6ab360e96e5b70026438c9bd23` (supersedes initial `2b4ed8217e9f61753de2b3cac5d71801a959bc56a944012be813917d2474aba5`)

The former supersedes the earlier supplied hash `3788aa2de3296b130565d24d09aaa119341a668d2d2998ab8fdf9155200fa027`; this verdict is on the newly pinned text. The base kernel hash remains unchanged.

`check_addenda.py` provides **1,007 independent regressions**: exact source/Euler weighted-degree checks, U,V coefficient normalization, canonical image/scalar leading factors, exact cyclotomic aliases, and high-precision tests of the stated majorants. It also verifies the auxiliary qualification explicitly, reconstructs the prior source hash by reversing precisely the revised paragraph, and checks all five source hashes in the updated provenance manifest. That manifest has SHA-256 `d3ea447927ec8363a373cf984c5612eb345c2e27fe847730bea38db1aa88705f`. Its output is in `addenda-results.json`. These are supplementary regressions, not computations of unknown connection constants or a finite cutoff.

## 1. Actual forcing closure and denominator classification

The source-to-moment closure can be kept separate from the homogeneous moment differential operator. This is the essential valid choice in the proof.

For one J update, the only source-location denominators are \(a^2-\xi^2\) and its square. On the two actual ray steps, \(a=2k+1,2k+2\). Their factors are precisely the four listed affine factors in k and \(\xi\), with a second copy for \(1-\xi\). An N update only multiplies by a polynomial in \(k,\xi\). The finite Pearson reconstruction divides by \(-2(6N+6+n-J)\), which is independent of \(\xi\), and has polynomial source-location coefficients. Moment gauges and factorial ray normalization introduce only k-dependent factors. Thus no omitted nonlinear parameter-dependent denominator arises in the actual finite restoration.

To represent a rational forcing multiplier p/q, retain \(q(\theta,\xi)f=p(\theta,\xi)V\) with its actual initial polynomial. Its leading Euler coefficient is independent of \(\xi\), because every parameter-dependent factor is affine in \(\theta\) with constant leading coefficient. Keep the homogeneous moment denominator separate. Clearing these source denominators into the homogeneous moment operator instead would obscure precisely the property needed for the growth estimate.

After including both source locations, parameter derivatives, forcing Euler auxiliaries, moment companions, scalar-restoration auxiliaries and boundary constants, the graph is directed from sources towards restoration. There is no reverse dependence. Elimination of higher derivatives uses only preceding blocks and leading matrices independent of \(\xi\). Along a fixed compact z-path avoiding the registered points, the remaining coefficients are polynomially bounded in \(\xi\), with z-dependent constants uniformly bounded. This is a genuine finite first-order realization argument, not a count of recurrence coordinates as ODE solutions.

## 2. The parameter gauges really give linear norm growth

For an order-p diagonal block satisfying \(\deg_\xi a_j\le p-j\), the jet gauge \(\lambda^{-j}\theta^jf\), \(\lambda=1+|\xi|\), changes a bottom-row term to

\[
\lambda^{1-p}a_j\lambda^j=O(\lambda).
\]

The shift entries are also \(O(\lambda)\). Every source hypergeometric factor is affine in \(\xi\), and the leading coefficient is \(1-16z\). Every Euler denominator has the same affine-factor weighted-degree property. The moment diagonal block is independent of the parameter. The parameter-derivative extension causes no leading-coefficient derivative term; any remaining off-diagonal terms have finite polynomial growth.

For an edge from predecessor i to block j, suppose the already jet-gauged block is \(O(\lambda^{m_{ji}})\). Further block scalings \(\lambda^{-b_j}\) change its exponent to \(m_{ji}+b_i-b_j\). Choose b recursively in a topological ordering so each exponent is at most 1. A finite acyclic graph always permits this. Both the full gauge and its inverse have polynomial bounds in \(\lambda\).

No differentiation in the parameter is being performed on this nonholomorphic norm gauge; it is constant along the z-path. Thus using \(1+|\xi|\) instead of a holomorphic gauge is harmless for this estimate. No resonance denominator in \(\xi\) is inverted.

## 3. The initial bound covers the full period cell

The binomial majorant is valid. Before cancellation the source rational factor has numerator power six and the full denominator through \(2k\), so the twelfth Pochhammer power is a permissible overestimate. On \(x=\delta+i\eta\), \(|\delta|\le\delta_0<1\),

\[
|1-x^2/j^2|\le(1+|x|/j)^2,
\qquad
|1-x^2/j^2|\ge1-\delta_0^2/j^2.
\]

The denominator majorant converges; in fact its value is \(\pi\delta_0/\sin(\pi\delta_0)\), with the continuous value 1 at zero. Also \(s_k(0)\le4\cdot16^k\) for all k and \(d\ge2\). Nonnegativity gives \(\sum a_k^{12}\le(\sum a_k)^{12}\), and the binomial series then yields the stated type

\[
\tau=-12\log(1-(16|z|)^{1/12}),
\]

which tends to zero with \(|z|\). This bound is on an actual convergent source series. Fixed z-jets follow by Cauchy estimates on a slightly larger small disk; parameter derivatives follow from a fixed small parameter circle. For source parameters in the entire closed real cell and large imaginary part, separating the j=1 denominator gives a uniform bound. A slightly enlarged real strip is allowed for the derivative circles.

The two-contour cover removes the otherwise genuine gap at the parameter-cell edges. In the middle half-cell use \(\Re x=0\), and in the edge quarters use \(\Re x=1/2\). Every moving kernel pole is then at least 1/4 away horizontally. Explicitly,

\[
|\csc^2\pi(x-\xi)|\le4e^{-2\pi|\Im x-\Im\xi|}.
\]

Moving the contour through the half strip crosses no fixed source pole. In the left quarter it crosses the single moving pole \(x=\xi\), whose contribution is the known derivative residue; in the right quarter it crosses none. With upward-oriented contours, the original integral equals the shifted-contour integral minus that derivative in the left quarter. The sign is immaterial to the bound but agrees with the companion shift convention.

For \(\tau<2\pi\), convolution of \(e^{\tau|\eta|}\) times a fixed polynomial with \(e^{-2\pi|\eta-Y|}\) is bounded by a polynomial in \(|Y|\) times \(e^{\tau|Y|}\). The residue has the same bound. This proves uniform control over the whole cell, not just an interior strip.

The finitely many moment jets admit the same estimate, with different polynomial powers. Original Euler denominator factors have modulus at least \(|\Im\xi|\) when that is at least 1. All allowed rational multipliers therefore add at most polynomial factors in k and \(|\xi|\); a smaller initial z-disk absorbs the k powers. Prescribed boundary data are finite and obey the same bound. This completes the initial-state estimate needed for the full realization.

## 4. Fixed transport and the Fourier conclusion

Choose finite piecewise-smooth representatives of the fixed common paths. Their distance from the excluded z-points is positive. Grönwall applied after the gauges gives an exponential in \(1+|\xi|\); undoing the gauges costs only a polynomial. On a fixed real cell this is

\[
C(1+|\Im\xi|)^B e^{K|\Im\xi|}
\]

for a finite K. K can be much larger than the initial/source type and may depend on the paths and d. The proof claims no explicit value.

Under the common rank-one saddle-image input, evaluate the monodromy variation at one fixed ordinary point where the scalar image does not vanish. Division by its fixed nonzero value extracts the coefficient. This avoids any unproved estimate on a parameter-dependent adjoint connection row. Entire parameter continuation, supplied by the base audit, removes the possibility that a merely meromorphic periodic function is being used.

For the nth Fourier coefficient, translate the horizontal integration line downward for \(n>0\) and upward for \(n<0\). The coefficient is line-independent by holomorphy and periodicity. Its bound tends to zero whenever \(2\pi|n|>K\). Thus all but finitely many Fourier coefficients vanish. Oddness leaves a finite sine sum. The cutoff and its coefficients are independent of M and q because the entire realization is dimensionless and contains only the two universal source locations.

The exact sampling formula retains both aliases \(n\equiv a\) and \(n\equiv-a\pmod M\), with prefactor \(M^{2d+1}/(2s)\). It follows from finite sine orthogonality and is correct even when n exceeds M or is a self-opposite residue. For \(M>2N\), a direction supported entirely above N makes the stated fixed-path pairings zero. This says nothing about arbitrary other continuation words, and N depending on d need not be useful at a given conductor.

## 5. Canonical scalar/core normalization

Let the canonically normalized core image restore to

\[
-\frac{M^{2d}u_i^{d-2}}2t_i^2+O(t_i^3).
\]

A positive loop adds \(2\pi i\) times the scalar logarithmic coefficient. Comparing this with the rank-one core variation gives exactly

\[
c_i^{\rm core}(q,d)
=-4\pi i\,u_i^{2-d}\sum_r c(r)C_{i,d}^{\rm lead}(r/M).
\]

Both powers of M cancel. The factors \(2\pi i\), \(-2\), and \(u_i^{2-d}\) are required. These are canonical, matched normalizations; a reciprocal rescaling must be carried through both row and image.

For the universal parameter germ and fixed moment index \(e=2,3,4\), the contour moment \(J_{e,k}(\xi)\) is independent of d. The sole d-dependence in

\[
U_{e,k,d}^{\xi}=-k^{-2e}C_{k,d}J_{e,k}(\xi)
\]

is \((k+1)^{-2d}\). The same holds for the source value and derivative coordinates. Thus, with \(n=2d-4\), the coefficientwise identities \((\theta+1)^nU_d=U_2\) and \((\theta+1)^nV_d=V_2\) are exact, not inferred from a finite-conductor sampling span. They continue along common paths and commute with E.

The symmetrized Cauchy functional has its two source locations at \(\xi\) and \(1-\xi\). The original finite Pearson contour proof only requires these locations to lie inside the initial strip; they need not be rational. This supplies the universal-family closure. Extension outside the strip follows by the already justified meromorphic parameter identities.

On the canonical source-free image line, the leading \(t_i^{2d+2}/(2d+2)!\) term is mapped by \((\theta+1)^{2d-4}\) to \(t_i^6/6!\), with positive sign because the derivative count is even. The separately supplied canonical image identity therefore yields equality of the two scalar coefficients in the core rank-one variations. It follows that

\[
C_{i,d}^{\rm lead}=u_i^{d-2}C_{i,2}^{\rm lead}.
\]

This argument needs only the U,V identity on the actual universal germs and the nonzero canonical image mapping. It does not require an isomorphism of full nonminimal companions or an unshifted intertwiner on every auxiliary coordinate.

Consequently, subject to the stated full-core source and image inputs, the fixed-path core pairing can use one finite sine polynomial at d=2, with the crosswalk's prefactor \(M/(2s)\). Neither the original admitted d nor its arithmetic and positivity costs is replaced by 2.

## 6. Auxiliary qualification, now resolved in the final revision

The initial crosswalk sentence claiming that all prescribed Taylor Euler auxiliaries satisfy the same displayed intertwiner merely because their rational multipliers commute with \((k+1)^n\) was too broad. Such commutation works when the same multiplier and coefficient index is used on both sides. It does not prove equality when the multiplier itself depends on d.

An actual ray example is the forcing sequence

\[
F_{d,k}=B_d(k)V_{d,k},\qquad
B_d(k)=\left(\frac{k+1}{k+2}\right)^{2d}B_0(k),
\qquad V_{d,k}=(k+1)^{-n}V_{2,k}.
\]

For any nonzero entry, applying the unshifted \((\theta+1)^n\) to its generating series leaves

\[
\frac{[(\theta+1)^nF_d]_k}{F_{2,k}}
=\left(\frac{k+1}{k+2}\right)^n,
\]

which is not 1 for \(d>2\). The actually shifted forcing \(zF_d\) does satisfy the corresponding intertwining, because its kth source entry occupies coefficient index \(k+1\) and acquires \((k+2)^n\).

The final crosswalk now states exactly the needed restriction: its proof uses actual U,V germs, d-independent matched multipliers inherit the same identity, and d-dependent or shifted auxiliary coordinates require their own index check. It includes the residual factor above and the valid shifted identity. Replacing this one corrected paragraph by its initial version reproduces the initial SHA-256 exactly; no other crosswalk text changed. The correction resolves the issue, and the main proof in Section 5 is unchanged.

## Final boundary

The new result is a genuine finite-support structural constraint, with an unknown cutoff. The crosswalk gives a correctly normalized, conditionally d-independent canonical core pairing. Neither result evaluates that polynomial, a cross-saddle connection number, or an integer word condition. No original independence theorem, completed global sheet construction, or CDT margin follows here.
