# Independent audit: universal Cauchy kernel and periodic saddle pairing

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

2026-10-02 UTC

## Verdict and dependency boundary

**The kernel, parameter-continuation, shift/reflection, and actual low-frequency divergence arguments pass.** No sign or normalization correction was found. In particular the continued scalar half-family \(H_d=EG_d\) is entire in its parameter, and the low-frequency obstruction is genuine signed divergence, not merely failure of absolute convergence.

**The scalar saddle-coefficient statement retains an inherited hypothesis:** the existence of the common, rank-one source-free logarithmic saddle mode, normalized to start with \(t_i^2\). The preceding independent full-extension audit explicitly did not certify that saddle hypothesis. Conditional on it, the deduction that \(C_i\) is entire, odd and one-periodic is valid. The new argument does not remove this dependency. Without that hypothesis, the same argument still proves periodicity/reflection of the saddle monodromy difference as a function-valued family; it does not by itself identify that family with one scalar coefficient times one fixed mode.

The optional Mellin-density/source-half formula also passes under its stated strip and matched local branch convention. It does not justify moving a continued noncompact integral to a saddle.

No connection coefficient value, Fourier-support bound, integer continuation word, original independence theorem, or CDT consequence is certified by this audit. The subsequently supplied finite-Fourier-support addendum is a separate audit target, not included in this verdict.

## 1. Frozen sources and independent checks

The following three files in `../lobachevsky-actual-connection-geometry-20261002` were read and remained unchanged:

- `UNIVERSAL_CAUCHY_KERNEL_AND_PERIODIC_SADDLE_PAIRING.md`: `c262e403f96b546e00c6d2ea836b2bf2da92836457d70e9983c39f92cc0657ea`
- `check_universal_kernel.py`: `21a24a1fbc6f75649a75895bc32543a4c95c99f8d2b1017d37e7eabedb317368`
- `exact-check-results.json`: `d353edf4f9c872856ecd6c51b88072de58be6ce367a08ca9117dd7595323d5d8`

The inherited actual source, Pearson realization, ray normalization, local half-regularity, and previous independent audits were inspected. In particular the saddle boundary was checked against Sections 1 and 8 of `../../local-regularity-20261002/lobachevsky-full-extension-audit-20261002/INDEPENDENT_FULL_EXTENSION_AUDIT.md`, which leaves rank-one saddle input conditional.

This directory's `independent_checks.py` neither imports nor executes the author's checker or its helper. It uses independently assembled polynomial division, original moment definitions, and direct contour quadrature. All **1,638 regressions** pass. Exact tests and 65-digit numerical checks are explicitly distinguished in `independent-results.json`; the analytic arguments below, not the test count, support the global parameter conclusions.

## 2. Actual normalization and the two contour evaluations

The sine-quotient identity has residue \(-s c(r)/(M\pi)\) at \(x=r/M\), with \(s=\sin(2\pi/M)\). Its cotangent representation has the same sign and derivative factor \(s\pi/M\). The cancellation at the two imaginary ends follows from the antisymmetry of \(c\); rationality in \(e^{2\pi ix}\) removes the possible entire-periodic ambiguity.

The substitution \(x=iy/M\) is a parameterization, not a contour rotation argument. Since \(\epsilon=(-1)^{d+1}\), the powers of \(i\), derivative, orientation and the factor \(1/2\) yield exactly

\[
g_{q,d}(z)=\frac{M^{2d+1}}{2is}\int_{-i\infty}^{i\infty}
x^{2d+1}\mathcal H'_q(x)(S_{x,d}(z)-1)\,dx.
\]

Substitution of the cosecant identity gives the stated \(M^{2d}\)-weighted sampling of \(G_d\).

Both elementary contour evaluations are correct. The Bernoulli evaluation follows by integrating the two decaying Fourier expansions; \(e=0\) has the usual interior-strip interpretation of \(B_1\). For the rational evaluation, closing to the right is clockwise. At \(x=\xi+n\), the residue is

\[
\frac1{2\pi^2}\big((j-n-\xi)^{-2}+(j+n+\xi)^{-2}\big),
\]

while the simple pole at \(j\) contributes \(-\tfrac12\csc^2\pi\xi\). Multiplication by the clockwise factor and \(\pi/(2i)\) gives precisely \(-\Psi_j\). One can take right boundaries at a fixed distance from the periodic poles; their integrals are \(O(1/R)\). Horizontal boundaries decay exponentially.

As \(x^{2d}r_{k,2k}(x)=(-1)^dR_{k,d}(-x^2)\), these evaluations give exactly equation (5), including its \(\epsilon\) and Bernoulli signs. The relation \(\Psi_0-\Psi_j\) has the correct factor \(1/2\). Summing \(\Psi_0\) against antisymmetric \(c\) equals summing \(\psi_1\). Independent original-functional checks recover both the \(M^{2d}\) scaling of \(a\) and the \(M^{2d+2}\) scaling of \(b\).

## 3. The integral defines a genuine small-z germ

Coefficientwise contour identities alone would not establish convergence. Here an elementary majorant supplies it. On \(x=i\eta\), the source coefficient is positive and can be bounded using

\[
\frac{\prod_{j\le k}(j^2+\eta^2)^5}
     {\prod_{k<j\le2k}(j^2+\eta^2)}
\le \frac{(k^2+\eta^2)^{5k}}{(k!)^2}.
\]

Factorial bounds then give constants \(A,C\), independent of \(\eta,k\), such that this expression multiplied by \(C_{k,d}\) is at most

\[
CkA^k(1+(\eta/k)^2)^{5k}.
\]

On a compact subset of the parameter strip \(0<\Re\xi<1\), the cosecant kernel is bounded by a constant times \(e^{-2\pi|\eta|}\). The supremum of \((1+u^2)^5e^{-\pi u}\) on \(u\ge0\) is finite. Therefore the absolute integral of the kth coefficient, including \(|\eta|^{2d+1}\), is bounded geometrically in \(k\). For sufficiently small \(|z|\), the sum of the integrals converges uniformly on compact parameter sets. Tonelli/Fubini and holomorphic parameter differentiation apply on this initial germ.

The same argument works on vertical contours \(\Re x=\delta\) with \(|\delta|<1/2\): each factor \(|j^2-x^2|\) is comparable, with uniform constants, to \(j^2+\eta^2\). Moving such a contour locally adds only the explicit double-pole residue. These charts cross a vertical parameter-strip boundary without assuming the undeformed integral stays valid there. They include a neighborhood of \(\xi=0\); integer translates are then handled by the exact shift relation. Thus the coefficient formula's meromorphic parameter germ is analytically justified, not merely formal.

The source itself has locally uniform Taylor convergence away from its integer parameter poles, either by its explicit coefficient ratio or by gamma-ratio estimates. The source differential equation has leading coefficient independent of \(\xi\), and its other coefficients depend polynomially on the hypergeometric parameters. Common z-paths therefore do not acquire additional parameter singularities through a parameter-dependent leading coefficient.

## 4. Shift, reflection, and finite polynomial principal parts

The two recurrence identities used in the manuscript give

\[
G_d(\xi+1,z)-G_d(\xi,z)
=\partial_\xi\{\xi^{2d+1}(S_{\xi,d}(z)-1)\}.
\]

The derivative sign agrees with direct rational differentiation of every source coefficient. Bernoulli/trigamma reflection gives \(G_d(1-\xi,z)=-G_d(\xi,z)\). It would be incorrect to infer periodicity of \(G_d\) from the pointwise periodic cosecant integrand; the residue fixes exactly the missing term.

A more precise description of the parameter poles makes the entireness argument transparent. At \(\xi=N\):

- If \(N\ge1\), \(\Psi_j\) can have a pole only for \(j\le N-1\), with double-pole coefficient \(-1/2\)
- If \(N\le0\), it can have a pole only for \(j\le-N\), with double-pole coefficient \(+1/2\)
- Trigamma has no simple term at such a pole

Since \(k+1\le j\le2k\), the entire principal part of \(G_d\) at that fixed \(N\) is exactly \(P_N(z)/(\xi-N)^2\), with \(P_N\) a finite polynomial. There is no simple-pole term. In particular the possible poles are actually absent at \(N=-1,0,1,2\).

For the source, the kth coefficient has a simple pole at \(\xi=\pm m\), \(m\ge1\), only when \(\lceil m/2\rceil\le k\le m-1\). Its principal part is likewise a polynomial in z. If \(k\ge m\), that coefficient instead has a zero of order five at the parameter point, after numerator/denominator cancellation.

To carry these facts beyond the initial z-disk, take a small parameter circle around \(N\). The accepted forced-moment realization is continued along one fixed finite z-path. Its homogeneous moment operator is parameter-independent; its source and initial data are holomorphic on the parameter circle. Standard ordinary parameter-dependent continuation gives uniform holomorphy on that compact circle. Laurent-coefficient extraction by integration around the circle therefore commutes with continuation.

Every negative Laurent coefficient begins as a polynomial in z. Its analytic continuation remains that same polynomial, by uniqueness. No extra principal part can appear: the lower Laurent coefficients initially vanish identically and remain zero after continuation. Consequently \(E=(I-T_{16})/2\) annihilates the complete principal part and \(H_d\) is entire in \(\xi\) on every chosen common z-branch. This argument uses ordinary continuation on compact parameter sets; it does not require a growth bound as \(|\xi|\to\infty\).

The same reasoning proves \(ES_\xi\) entire. Subtract the finitely many coefficients below \(m=|N|\); the remaining source tail is divisible by \((\xi-N)^5\). The subtraction is a polynomial in z and E kills it. The factorization survives common continuation, proving the claimed fifth-order zero for every nonzero integer parameter.

## 5. What follows at a saddle

Sources, their parameter derivatives, polynomial boundary coordinates and Euler restoration are ordinary at the three saddle points. Hence the right side of the shifted H identity has trivial saddle monodromy.

Without any rank-one assertion, this already proves

\[
(T_i-I)H_d(\xi+1)=(T_i-I)H_d(\xi),
\qquad
(T_i-I)H_d(1-\xi)=-(T_i-I)H_d(\xi).
\]

These are entire parameter families of scalar germs. If the inherited rank-one saddle hypothesis supplies a common nonzero source-free logarithmic mode \(h_i\), normalized as in the manuscript, then

\[
(T_i-I)H_d(\xi,z)=2\pi i\,C_i(\xi)h_i(z)
\]

with the orientation convention fixed. Choose one ordinary point at which \(h_i\ne0\); dividing the evaluated monodromy difference there proves that \(C_i\) is entire, without invoking an unjustified parameter-uniform Frobenius limit. The two functional identities give periodicity and reflection, hence oddness.

The homogeneous moment equation and scalar restoration do not depend on the source locations, so this normalization is shared by all sampled parameters. Linearity, the exact original-functional sampling, and \(EB_d=0\) give equation (4). All paths must be the same, including their stems. No statement about filling zero on returned branches follows.

This is a valid implication from the inherited saddle hypothesis, not an independent certification of that hypothesis. In particular one should not advertise unconditional actual scalar saddle rank one on the strength of this audit.

## 6. Actual divergence, cancellation, and the convergent endpoint sector

The stated source coefficient is entire in its parameter. At \(i\eta\),

\[
\kappa_{i\eta,d}
=\frac{\Gamma(-\beta)}{8\pi^5\sqrt{2\pi}}
\eta^{-5}e^{5\pi\eta}(1+O(e^{-2\pi\eta})).
\]

The \(-4\) and the phase in the upper-end cosecant expansion are correct. For the actual combined direction, the first nonzero positive frequency determines \(\mathcal H_q(i\eta)\) and its derivative, with a nonzero leading coefficient. On the positive real parameterization the proposed full coefficient integrand is

\[
\frac{(-1)^dM^{2d+1}}s\eta^{2d+1}
\frac d{d\eta}\mathcal H_q(i\eta)\,\kappa_{i\eta,d}.
\]

Its leading constant is exactly equation (14). For real original q it has a fixed nonzero sign for sufficiently large \(\eta\). The integrand on the complete imaginary contour is even: both the power of x and \(\mathcal H'_q\) are odd, while \(\kappa_x\) is even. Thus the two ends add. For first frequency 1 or 2 the improper integral truly diverges; symmetric truncation does not repair it. The assertion concerns the actual combined direction, not an arbitrary lone kernel such as the identically cancelling reflection-symmetric parameter \(\xi=1/2\).

For first frequency at least 3 the exponential tail decays and the coefficient integral converges. Its identification with the original local coefficient can be justified independently of an illicit full-function interchange. Write

\[
P_k(\eta)=\prod_{j=1}^k(1+\eta^2/j^2).
\]

Then \(s_k(i\eta)/s_k(0)=P_k(\eta)^6/P_{2k}(\eta)\le P_\infty(\eta)^5\), with pointwise limit \(P_\infty^5\). The first-frequency assumption makes this bound integrable against the actual signed moment weight. Dominated convergence gives the endpoint coefficient asymptotic. Combining it with the independently established analytic-plus-half local form, an Abelian derivative comparison identifies the \(t^\beta\) coefficient with the convergent integral. This is the original approach branch, with source-trivial detours; it is not an arbitrary transported branch assertion.

Even here, no domination for continuation of the full half-function to a different saddle has been proved. The report correctly retains that stopping boundary.

## 7. Optional Mellin density and source-half normalization

The gamma expression in equation (15) agrees with the full hypergeometric parameter lists, including the appended denominator 1, and satisfies \(h_\xi(0)=1\). Its excess is \(\sum D-\sum A=\beta+1\). In \(|\Re\xi|<1\), every numerator parameter has positive real part. Along a fixed admissible vertical line the gamma ratio decays like \(|\Im s|^{-\beta-1}\), so the displayed inverse Mellin integral is absolutely convergent for fixed positive r. This direct estimate is needed at the balanced Meijer-G boundary; one must not infer it from a strict-inequality convergence condition in a generic table.

Shifting all denominator parameters by one sufficiently large integer L makes every paired beta integral convergent. The product density has endpoint exponent \(\beta+pL\) at 1. Applying the pL first-order Euler factors lowers this to \(\beta>0\); every earlier boundary derivative still vanishes. At zero, positive real parts of the numerator parameters leave an integrable power, possibly with finite logarithmic factors, and Euler differentiation does not lower that power. Thus the integrations by parts create no endpoint delta terms. The kth moment multiplier is exactly \(\prod_b(b+k)_L/(b)_L\), restoring \(h_\xi(k)\).

The Stieltjes representation follows first for \(|w|<1\) by integrable domination. Its jump for \(w>1\) has positive sign \(2\pi i\rho_\xi(1/w)/w\), as stated. With continuation of r below 1, \(1-r\) acquires argument \(+\pi\). Since \(\beta=2d-3/2\), this gives the phase in equation (18); the normalization identity is

\[
\frac{i\pi e^{i\pi\beta}}{\Gamma(\beta+1)}=\Gamma(-\beta).
\]

There is a single nonintegral local source sector, so matching its leading coefficient identifies the full local half-solution. Further continuation is allowed only along matching paths. Arbitrary windings of zero or an unrecorded opposite branch would not preserve the same formula automatically.

The gamma/Mellin conventions were checked against [DLMF §16.17](https://dlmf.nist.gov/16.17), the beta-integral representation against [DLMF §16.5](https://dlmf.nist.gov/16.5), and the vertical gamma-ratio estimate against [DLMF §5.11](https://dlmf.nist.gov/5.11). The arguments above establish the particular convergence and endpoint conditions rather than importing a global connection theorem from these references.

## 8. Regression scope and reproduction

Run `python independent_checks.py` in this directory. Results are retained in `independent-results.json`.

The exact checks cover symbolic full G shifts, A reflection, original physical functional normalization, finite integer pole windows, fifth-order source-tail zeros, all density moments and the denominator-shift restoration factors. The numerical checks directly integrate both elementary contour identities and actual G coefficients at real and complex strip parameters, verify the combined cotangent/cosecant kernel, compare complex noninteger Mellin interpolation, and verify the signed asymptotic constants for first frequencies 1, 2 and 3.

These tests do not claim numerical monodromy, evaluate any \(C_i\), establish a Fourier cutoff, or certify a global saddle hypothesis. All three frozen source hashes matched before and after execution.
