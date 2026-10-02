# Independent audit: actual normalized cross-saddle pairing

2026-10-02. **PASS for the stated homogeneous pairing**, with a harmless serialization clarification below.

The independently audited result is

\[
\widehat A_{1B}=i a,\qquad
0.43379988950215456698453180252831<a<
0.43379988950215456698453180252832.
\]

It concerns the actual full 63-dimensional homogeneous d=8 reference companion, its stated canonical normalization, and its specified upper polygon. The previously independently audited homogeneous intertwiner then gives the same normalized pairing for every original fixed admitted integer d>=2 and every M, on matched stems. This use of d=8 does not change the original arithmetic d, scalar restoration, or arithmetic costs.

This audit does **not** evaluate c_B(q), any other source period, an integer cancellation word, lattice membership, or the original period/injectivity theorem. The full-source extension remains a separate matter; no full-source assumption is needed to compute this homogeneous pairing.

## 1. Reviewed target and reproducibility

The reviewed certificate used Python 3.12.14, python-flint 0.9.0 and FLINT 3.6.0. Arb outward rounding is a trusted software component; this is not a formal proof-assistant artifact.

The original audit verified 36 manifest entries, 35 calculation files, 11 frozen/source pairs, 26 nested provenance pins, and 37 archive files. Those are historical review checks, not the inventory of this reduced publication. The reviewed archive SHA-256 was `1ec6dd163a09f6da576f8cede218900ff7be01de7e8f36539f6111da30ce1669`; the archive and duplicate source bodies are not included. Current input and output fingerprints are in `../SOURCE_PROVENANCE.json` and the package provenance.

The independent interval run completed all 79 steps and reproduced every numerical field of the reviewed certificate. Its mathematical implementation and saved numerical fields are preserved; elapsed-time metadata is excluded.

From this directory, reproduce with:

```text
python ../lobachevsky-certified-saddle-pairing-20261002/certify_pairing.py --bits 4096 --order 4096 --output ../lobachevsky-certified-saddle-pairing-independent-audit-20261002/independent-rerun-4096.json
python independent_checks.py
python verify_rerun.py
```

The independent symbolic checker imports no author Python module. It reconstructs exact Newton data and alternative local seeds, checks interval-disk guards, and verifies published source fingerprints. Its original archive/copy checks are replaced by checks of this scientific subset and its sibling inputs; every mathematical assertion remains unchanged. The separate verifier compares all numerical fields and checks the interval, error budget and serialization widening.

## 2. Exact basis and connection

From the serialized actual A_0(k), exact rational calculation gives

\[
A_8(k)=\left(\frac{k+1}{k+2}\right)^{16}A_0(k),\quad
Q_8(k)=\frac{k^2(k+2)^{17}(4k+7)(4k+9)}{16},\quad H=21.
\]

The Newton roots are exactly `(-3/4,-5/4,-1 repeated 17 times,1,1)`. With N_0=1 and N_{j+1}=(theta-a_j)N_j, independent polynomial reconstruction verifies

\[
N_{21}(\theta)=Q_8(\theta-1),\qquad
P_8(\theta)=\sum_{j=0}^{21}P_j^{\rm new}N_j(\theta),\qquad
P_{21}^{\rm new}=A_\infty.
\]

The serialized 21-by-21 coefficient matrix T is precisely the lower-triangular Newton transformation with diagonal 1 and determinant 1. The full state change is T tensor I_3; no coordinates are omitted.

For X_j=N_j(theta)U, the identity theta X_j=a_j X_j+X_{j+1} gives the C_0/z part. The final Newton equation is

\[
(I-zA_\infty)X_{21}=z\sum_{j<21}P_j^{\rm new}X_j.
\]

Consequently the bottom-row rational contribution is `(I-z A_infinity)^(-1) P_j^new`. Independently taking its residue with the exact adjugate and determinant derivative gives, in Q[L]/chi,

\[
\mathop{\rm Res}_{z=1/L}(I-zA_\infty)^{-1}P_j^{\rm new}
=-\Pi(L)P_j^{\rm new}/L
\]

for all 21 blocks. The resolvent is strictly proper, its poles are simple, and its determinant has exactly the stated cubic reciprocal roots. Therefore residue matching proves the complete partial-fraction identity, without an omitted polynomial part.

The exact eigenvector and dual-row formulas satisfy A_infinity v=L v, w A_infinity=L w, wv=1, and Pi=vw=Pi^2. Distinct eigenvalues imply w_i v_j=0 for i!=j, so the modal matrix V is invertible and its inverse has rows w_i. An independent ball determinant also excludes zero at the three real embeddings.

The positive dyadic diagonal D has precisely 63 integer exponents, ranging from -9 to 6. It is exactly invertible. Under X=(I tensor V)D y, C_0 has the implemented diagonal a_j and superdiagonal D_{j+3}/D_j; saddle residue i has only row 60+i, with entry

\[
-(V^{-1}P_j^{\rm new}V)_{ik}\,D_{3j+k}/(L_iD_{60+i}).
\]

These are exactly the formulas used by the numerical code. Its matrix infinity norms are valid: maximum absolute row sum for C_0 and absolute sum of the single residue row for R_i. Floating-point balancing has no authority over the numerical result; the only retained output of balancing is this exact D.

## 3. Seeds and reciprocal normalization

The source homogeneous construction has already passed its separate audit at `../lobachevsky-actual-saddle-transport-independent-audit-20261002/`. The present audit independently checks its relation to the numerical coordinates and more seed coefficients than the frozen normalization checker checks.

In Newton coordinates, at t=1-z/r and r=1/L,

\[
(I-(1-t)A_\infty/L)^{-1}=\Pi/t+G_0+G_1t+\cdots.
\]

Instead of the author's adjugate-series recurrence, this audit uses the group inverse

\[
B=I-A_\infty/L,\quad G_0=(B+\Pi)^{-1}-\Pi,\quad
G_1=-G_0(A_\infty/L)G_0.
\]

All inverses and identities are checked exactly in Q[L]/chi. The regular coefficients in the t-connection are then

\[
A_n=-C_0+\text{bottom row }(-G_nP_j^{\rm new}/L),\quad n=0,1,
\]

while R has bottom blocks `-Pi P_j^new/L`. Writing R=e b gives be=-2, with e's final block equal to v. Thus m=2, and the normalized seed formulas are

\[
V_1=-(I+R)A_0e,\quad q=A_0V_1+A_1e,\quad
\widehat h_0=-(I+R/2)q,\quad a_0=-b/2.
\]

Exact reconstruction checks R hhat_0=0, a_0 e=1, and every one of the 378 entries in hhat_0,hhat_1,hhat_2 and a_0,a_1,a_2 against the original exact jets transformed by T and T^{-1}. This is exact equality in the cubic field, not overlap of rounded balls. Conserved-pairing coefficients vanish exactly through the supplied orders.

The first nonzero hhat_0 block is block 18 and equals v. Since theta=-(1-t)D_t and 18 is even, this gives

\[
\widehat h_U(t)=v\,t^{18}/18!+O(t^{19}),\quad v_0=1.
\]

Modal and dyadic changes are constant. They take e to the coordinate vector with component `1/D[60+i]`, and b to `D[60+i]` times the numerical residue row. Therefore the code's adjoint leading coefficient `-D[60+i]*row/2` has the correct reciprocal scale. The code starts its full adjoint power series at y_2=a_0, with y_0=y_1=0; it does not omit t^2.

The positive local loop preserves orientation under the complex-linear coordinate t=1-z/r. Since `(m-1)!=1`, the canonical row is exactly `ellhat=-2*pi*i*lambda_loc`. Both the sign and the 2*pi factor are correct.

## 4. Path and reality

The three exact integer sign-changing isolators `(25,26)`, `(1810,1811)`, `(385275364,385275365)` isolate all three simple positive roots of chi. The saved 4160-bit dyadic intervals were independently checked with exact integer polynomial signs and lie within those isolators.

Consequently

\[
0<3r_B/4<r_B<5r_B/4<3r_1/4<r_1<r_0.
\]

The requested upper polygon starts at 3r_B/4 and ends at 3r_1/4, at intermediate height r_1/4. Between this polygon and the corresponding real route, B is the only possible puncture. The hhat_B germ is holomorphic at B and fixed by its local monodromy. Filling that puncture is therefore valid for this particular column. Its upper-polygon continuation agrees with the analytic germ at 5r_B/4 followed by real continuation to 3r_1/4.

This argument does not assert that the full fundamental matrix can be continued through B or that every solution is path-independent. It uses the specific analytic monodromy-image column. The endpoints at t_B=+1/4 and -1/4 lie inside its local analytic disk. Neither 0 nor r_1 nor r_0 is crossed or enclosed in the deformation.

The adjoint at saddle 1 is evaluated directly at t_1=1/4. Both local series and the real continuation are real, so lambda_loc,1(hhat_B) is real. Multiplication by -2*pi*i gives the stated purely imaginary pairing on the specified upper path.

## 5. Independent derivation of the Frobenius tail

Use the vector infinity norm for columns and row 1-norm for adjoints. The same induced matrix infinity norm is valid in both cases:

\[
\|My\|_\infty\le\|M\|_\infty\|y\|_\infty,
\qquad \|uM\|_1\le\|u\|_1\|M\|_\infty.
\]

At saddle i, the t-equation has residue R_i at zero and regular poles p with constant matrices M_p. The coordinate change leaves all residues unchanged. For every regular pole,

\[
M_p/(t-p)=-\sum_{k\ge0}M_p t^k/p^{k+1}.
\]

Let b_n be the true norm of coefficient y_n, and let R>=||R_i||_infinity. Both the primal and adjoint coefficient equations imply, away from the seeded resonance and hence for every n>N=4096,

\[
(n-R)b_n\le\sum_{k+j=n-1}\sum_p
\frac{\|M_p\|_\infty}{|p|^{k+1}}b_j.
\]

Fix r=1/2 and let T_K=sum_(N<n<=K)b_n r^n. Sum this inequality only through finite K. Contributions with j>N are bounded by r A_*(r)T_K, where

\[
A_*(r)=\sum_p\frac{\|M_p\|_\infty}{|p|-r}.
\]

For j<=N, sum the remaining geometric series starting at k=N-j. This yields

\[
[N+1-R-rA_*(r)]T_K\le
r\sum_p\frac{\|M_p\|_\infty}{|p|(1-r/|p|)}
\sum_{j=0}^N b_jr^j(r/|p|)^{N-j}.
\]

The denominator is strictly positive. The right side is independent of K, so monotone convergence proves the existence and the same bound for T=sum_(n>N)b_n r^n. Thus this argument also establishes absolute convergence at r; it need not assume that an infinite tail is already summable.

For |t|=1/4, each omitted term gains at most `(|t|/r)^(N+1)=2^(-N-1)`. This proves exactly the code's evaluation-tail formula. The inner finite sum is correctly computed by `ss=ratio*ss+b_n*r^n`.

All other poles in both used local disks have absolute distance greater than 1/2. The denominators are approximately 4035.6263 for the B column and 3364.8980 for the saddle-1 row. The resulting analytic tails are about 6.819e-2461 and 7.373e-2464, respectively. The larger retained root/rounding radii are separately included, about 7.298e-1227 and 1.291e-1189 in their respective norms.

The rational-pole state recurrence used to generate these coefficients is also correct: if S_n is the coefficient of y(t)/(t-p), then `S_n=-(y_n-S_(n-1))/p`. The column inverse `(nI-R)^(-1)=(I+R/(n+2))/n` and row inverse `(nI+R)^(-1)=(I-R/(n-2))/n` follow from R^2=-2R and apply at every unseeded positive index.

## 6. Ordinary Taylor tail and global error

At center c and step h, put x=(z-c)/h and f_p=h/(c-p). The normalized equation is `dy/dx=sum_p M_p f_p/(1+f_p x)y`. Its exact convolution recurrence is

\[
S_{p,0}=f_p y_0,\quad
y_{n+1}=\frac1{n+1}\sum_pM_pS_{p,n},\quad
S_{p,n+1}=f_p(y_{n+1}-S_{p,n}).
\]

This agrees with the implementation. It was also independently compared with direct rational convolution using exact rational test matrices.

Let hh be the outward upper bound on |h|, rho=2hh, and d_p the outward lower bound on |c-p|. Every actual step verifies d_p>rho. An independent reconstruction of all proposed steps verifies all 79 guards, with minimum d_p/rho greater than 2.0000005. The final step is explicitly selected as `end-c`; the loop does not terminate prematurely merely because uncertain centers overlap the end.

On the complex disk of radius rho,

\[
\|A(z)\|_\infty\le M=\sum_p\frac{\|M_p\|_\infty}{d_p-\rho}.
\]

Integrating along radial lines and using Gronwall gives `sup ||y(z)||_infinity <= ||y(c)||_infinity exp(rho M)`. Cauchy's coefficient estimate, followed by summation of the geometric tail at |h|<=rho/2, gives

\[
\sum_{n>N}\|y_n\|_\infty|h|^n
\le \|y(c)\|_\infty e^{\rho M}
\frac{(1/2)^{N+1}}{1-1/2}
=\|y(c)\|_\infty e^{\rho M}2^{-N}.
\]

There is no missing factor of two or step-size power.

For propagation of a preexisting infinity-norm error E along the real segment, the exact integral of each pole norm is

\[
\|M_p\|_\infty
\left|\log\frac{|c+h-p|}{|c-p|}\right|.
\]

All poles lie outside each segment; the implementation selects a positive ratio greater than 1 according to which side of c the pole lies and bounds its complete interval logarithm outward. Its unused preliminary `q` assignment does not enter any bound. The error update `E_new=amp*E+local_tail+rounding_radius`, followed by an outward upper endpoint, is valid.

Each new midpoint vector is the exact midpoint of its computed ball vector. Taking the maximum component radius covers the discarded column enclosure; summing component radii covers the discarded row enclosure. The separate scalar error is therefore legitimate and avoids repeated interval wrapping without dropping uncertainty. Algebraic-root and uncertain-center effects remain in all interval coefficient operations and bounds. Floats select a candidate dyadic step only; all acceptance guards and error estimates use enclosing balls.

Finally, for midpoint column v and row u with errors E and E_r,

\[
|(u+\delta u)(v+\delta v)-uv|
\le E\|u\|_1+E_r\|v\|_\infty+EE_r.
\]

The code retains the dot-product rounding enclosure in addition to this budget and then multiplies by an Arb enclosure of -2*pi. The fresh rerun confirms the same final positive imaginary bracket.

## 7. Serialization clarification

The computed propagated scalar error budget is approximately

`9.6141594673818098912626181235358838e-474`.

The raw midpoint dot-product enclosure, plus an outward radius for that budget, reconstructs a real pairing ball with radius

`9.61415949401269065944484632974e-474 < 9.615e-474`.

This independently verifies the explicit absolute-error claim, including dot-product rounding and the radius constructor's outward rounding.

Default human-readable Arb string serialization rounds the final decimal midpoint and widens its printed radius. Consequently the `lambda_pairing` string, read back as a ball, has radius approximately `4.2100000097e-473`, while the serialized imaginary ball has radius about `8.07e-473`. Both are valid wider enclosures and prove the displayed bracket. The <9.615e-474 statement should be read as the computational error budget, or the reconstructed raw-midpoint enclosure, rather than the radius of the coarser human-readable `lambda_pairing` string. `verify_rerun.py` checks these distinctions explicitly. This is a reporting nuance, not a nonvanishing or rigor defect.

## 8. Scope and stopping boundary

The certificate establishes one actual canonically normalized homogeneous cross-saddle pairing, on one precisely identified path. The separate source homogeneous audit justifies its all-d/M transfer on matched paths. The reference degree does not become a replacement for any q-dependent admitted arithmetic degree.

No source coefficient c_B(q) was computed. No other cross-saddle pairings, integer relations, integer clearing words, common admissible pullbacks, denominator estimates, or positive energy margins are supplied by this audit. In particular `Ahat_1B!=0` alone is not an integer cancellation argument and is not the original injectivity theorem.

Audit outputs are local to this directory:

- `independent_checks.py`, `independent-checks.log`, `independent-check-results.json`
- `independent-rerun-4096.json`, `independent-rerun-4096.log`
- `verify_rerun.py`, `rerun-verification.json`, `rerun-verification.log`

No mathematical correction is required within the stated homogeneous scope.
