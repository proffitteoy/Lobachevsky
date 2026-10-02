# Actual normalized cross-saddle pairing: validated numerical certificate

2026-10-02. This is a local calculation on the current exact transfer in `../lobachevsky-actual-saddle-transport-20261002/`. The underlying homogeneous transfer and this pairing have passed their separate independent audits. The calculation does not replace the original arithmetic parameter d by 8; it uses d=8 solely as the analytic reference for the d-invariant normalized homogeneous pairing.

## Result

The actual normalized pairing is nonzero. On the requested upper path,

    Ahat_1B = i a,
    0.43379988950215456698453180252831
      < a <
    0.43379988950215456698453180252832.

The real intermediate pairing is

    λloc,1(hhat_B) = −0.069041396726985894987918009658901708677993413547425… .

The validated run used 4096-bit ball arithmetic and Taylor degree 4096, completing 79 ordinary continuation steps. The explicit absolute error bound on this real intermediate pairing is less than 9.615×10^−474. The final JSON ball excludes zero. `verify_output.py` checks both the displayed decimal bracket and that error inequality against the saved ball.

No exact closed form is asserted, and no integer-relation search, fit, word scan, or PSLQ is used.

## Target and path identification

Let λ0<λ1<λB be the three real roots of

    χ(L)=L³−385277200 L²+707092545536 L−17592186044416.

Set rj=1/λj, zB=3rB/4, z1=3r1/4. The requested quantity is

    Ahat_1B = ellhat_1(z1) F(z1,zB) hhat_B(zB),
    ellhat_1 = −2πi λloc,1,
    hhat_U(t)=t¹⁸ v/18!+O(t¹⁹),  v[0]=1,

for the upper polygon zB → zB+i r1/4 → z1+i r1/4 → z1. Here d=8, H=21, D=63, m=2. All 63 coordinates are kept throughout.

The region between that polygon and the real segment contains only the B saddle. The column hhat_B is holomorphic at B, and its local monodromy fixes it. Its continuation along the specified polygon therefore agrees with continuing its analytic germ through B, starting at 5rB/4 (tB=−1/4), and integrating along the real interval to 3r1/4. No other singularity is crossed or enclosed in this deformation. The adjoint row is evaluated directly at t1=1/4. Thus λloc,1(hhat_B) is real and Ahat_1B is purely imaginary on the requested path.

## Exact 63-dimensional basis and rational connection

Put the Newton roots, in this order, equal to

    a = (−3/4, −5/4, −1 repeated 17 times, 1, 1).

Let Nj(θ)=∏_{h<j}(θ−ah), N0=1, and Xj=Nj(θ)U, 0≤j≤20. The block-lower-triangular matrix S mapping Euler jets W to X has rational entries and determinant 1. Exact synthetic division gives

    Q8(θ−1)=N21(θ),
    P8(θ)=Σ_{j=0}^{21} Pnew_j Nj(θ),  Pnew_21=A∞.

The full Newton-state connection is

    X′ = [C0/z + Σ_{i=0,1,B} Ri/(z−ri)] X,

where C0 has diagonal 3×3 blocks aj I and superdiagonal blocks I; Ri has only its final block row, with block j equal to −Πi Pnew_j/λi.

`check_exact_basis.py` verifies these rational identities directly against the current exact transfer. It also checks, over Q[L]/χ, that the residue at z=1/L of (I−zA∞)⁻¹ Pnew_j is exactly −Π(L)Pnew_j/L for every j. The resolvent is strictly proper and its three roots are simple, so matching all residues proves the whole rational partial-fraction identity, with no unverified polynomial remainder.

Next set V=(v0,v1,vB), where each vi is the exact eigenvector with first coordinate 1 specified in the source report. The exact generic identities A∞v=Lv, wv=1 and Π=vw are checked again. Consequently V is invertible, and the dual rows are wi. Apply the blockwise modal change Yj=V⁻¹Xj. Finally write Y=D y, where D is a positive dyadic diagonal matrix. The 63 integer exponents defining D are in `path_balance.json`. Its invertibility is exact; its numerical optimization is irrelevant to validity.

In these coordinates, each saddle residue has only one nonzero row, numbered 60+i. The certified induced infinity norms are approximately

    ||C0||∞ = 33,
    ||R0||∞ = 43630.69494,
    ||R1||∞ = 360.2045921,
    ||RB||∞ = 28.37140586.

The large R0 norm is harmless for feasibility because r0 lies far outside the integration interval. No modes were discarded. The old exact hhat0 and adjoint a0 jets were independently transformed and checked to overlap the newly constructed seeds at all three real embeddings; `normalization-checks.json` records this consistency check. The proof of the normalization itself is the exact basis identity and the local seed formulas below.

## Root enclosure and trusted arithmetic

Each root is enclosed by exact-integer bisection, starting respectively in (25,26), (1810,1811), and (385275364,385275365). The integer polynomial signs at both endpoints are verified. Three disjoint sign-changing intervals for a cubic isolate all roots, and prove their reality and simplicity. Final dyadic endpoints are included in the run JSON.

All subsequent arithmetic is real-ball arithmetic from python-flint 0.9.0 / its bundled Arb implementation. In particular roots, matrix inversion, Taylor coefficients, local errors, and final scalar pairing are enclosed. This is a conventional trusted-library numerical certificate, not a formal proof assistant artifact. Floating-point balancing and step proposals do not enter as trusted numerical bounds: balancing yields an exact dyadic matrix, and every Taylor disk is checked using actual outward-rounded distances.

## Frobenius construction and explicit tail

At saddle i use t=1−z/ri. The Fuchsian residues stay unchanged and the poles are p_origin=1 and pj=1−rj/ri for the three saddles; pi=0. Thus

    y′=(Ri/t + A(t)) y,
    A(t)=Σ_{p≠0} Mp/(t−p).

The canonical exceptional leading vector e has coordinate 60+i equal to 1/D[60+i] and all others zero. Write Ri=e b, so be=−2. The column seed is constructed by

    V1=−(I+Ri) A0 e,
    q=A0 V1+A1 e,
    hhat0=−(I+Ri/2)q.

For n≥1,

    hhat_n = [rhs + Ri rhs/(n+2)]/n,
    rhs=Σ_{k=0}^{n−1} Ak hhat_(n−1−k).

The adjoint series is λloc(t)=Σ yn t^n with y0=y1=0, y2=b/(−2), and for n≥3,

    yn = [−rhs + rhs Ri/(n−2)]/n.

These are the exact source-report recurrences in the explicitly transformed basis. The arithmetic implementation evaluates rational-pole convolutions by a first-order recurrence rather than a quadratic convolution.

For the column use ||·||∞, and for the adjoint row use ||·||1. Both are bounded using induced matrix infinity norms. Let bn bound the norm of the computed nth coefficient. Choose r=1/2, let R=||Ri||∞ and

    A*(r)=Σ_{p≠0} ||Mp||∞/(|p|−r).

For truncation degree N define T=Σ_{n>N} ||yn|| r^n. Summing the coefficient recurrence yields

    [N+1−R−r A*(r)] T
      ≤ r Σ_{p≠0} [||Mp||∞/(|p|(1−r/|p|))]
          Σ_{j=0}^N bj r^j (r/|p|)^(N−j).

The denominator is explicitly checked positive. Since |t|=1/4, the requested evaluation tail is at most 2^(−N−1) times this bound on T. Roundoff/root-ball radii are added separately, using max radius for the column and sum of radii for the row. Convergence on r follows from the regular-singular recurrences and the absence of other poles on that disk.

## Ordinary Taylor continuation and error propagation

At real center c, step h>0, write the full Fuchsian connection as Σ Mp/(z−p). The code computes the degree-N Taylor polynomial of the midpoint column, using normalized step variable x=(z−c)/h. For each pole, its rational convolution coefficients satisfy

    Sp,0 = [h/(c−p)] y0,
    Sp,n = [h/(c−p)] (yn−Sp,n−1),
    y_(n+1) = Σ Mp Sp,n/(n+1).

The actual upper bound hh≥|h| is used to set ρ=2hh. Every step verifies |c−p|>ρ for every pole. On the complex disk |z−c|≤ρ,

    M=Σ ||Mp||∞/(|c−p|−ρ),
    sup ||y(z)||∞ ≤ ||y(c)||∞ exp(ρM).

Cauchy's estimate therefore bounds the omitted terms at h by

    local_tail ≤ ||y(c)||∞ exp(ρM) 2^(−N).

The error E at the start of a step is propagated separately from the midpoint vector, using the rigorous real-segment Gronwall factor

    exp(Σ ||Mp||∞ |log(|c+h−p|/|c−p|)|).

The next error bound is this factor times E, plus the local Taylor tail and the maximum Arb radius in the new midpoint vector. Keeping the scalar bound separate avoids extra interval wrapping; it does not drop any uncertainty.

If the terminal column and adjoint midpoint errors are E and Er, respectively, the final pairing error is bounded by

    E ||row_mid||1 + Er ||column_mid||∞ + E Er,

in addition to the outward-rounded midpoint dot-product error. Multiplication by −2πi is then performed with an Arb enclosure of π.

## Run commands and audit files

Reproduce the certificate from this directory with:

    python certify_pairing.py --bits 4096 --order 4096 --output certificate-4096.json

Dependencies were Python 3.12.14, python-flint 0.9.0, and FLINT 3.6.0. Install the declared python-flint version through its standard package distribution. Symbolic exact checks additionally use SymPy.

The principal scripts are:

- `build_newton.py`: exact rational data generation
- `check_exact_basis.py`: exact basis, projector and partial-fraction checks
- `check_normalization.py`: consistency against the original exact Frobenius seeds
- `certify_pairing.py`: complete ball computation and analytic tail bounds
- `PROVENANCE.json`: SHA-256 hashes of frozen source inputs and calculation scripts, plus dependency/version/command data

A lower-precision exploratory calculation did not certify nonvanishing. The conclusion here uses only the successful 4096-bit enclosing certificate.

## Scope of the conclusion

The exact matched-path homogeneous intertwiner from the source report gives Ahat_ij^d=Ahat_ij^2 for every original fixed admitted d≥2, and M is absent from the dimensionless homogeneous connection and its canonical normalization. Subject to the stated review boundary for that source derivation, the certified Ahat_1B above is therefore the same normalized homogeneous pairing for all such d and M on matched stems. The analytic reference d=8 does not alter the original q-dependent choice of d, scalar restoration, or any arithmetic exponent/cost.

This computation proves one actual cross-saddle pairing is nonzero. It does not compute a source period c_B(q), any other source pairing, an integer clearing word, or lattice membership. It does not by itself prove the requested ultimate injectivity theorem. No conclusion concerning those still-open arithmetic steps is included.

## Frozen audit target

The exact source data are referenced from the sibling transport package. `PROVENANCE.json` records current input and calculation fingerprints, while `../SOURCE_PROVENANCE.json` distinguishes reviewed snapshots and metadata/path-only changes. `MANIFEST.sha256` binds the included scientific subset. Dependency binaries and redundant source copies are not part of this package.
