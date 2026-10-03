# Independent audit of the third-band confluent determinant

Date: 2026-10-03. Scope: the five-state determinant and its arithmetic degree/height consequences. This does not settle the original normalizer or smaller-prime-band terms.

## Verdict

The proposed coefficient is correct, including its sign and factor 4. The stated hypotheses suffice. Arbitrary second and higher Laurent coefficients of the three source ratios, and arbitrary Laurent perturbations of the top-left two-state block, cannot alter the leading coefficient. A finite-dimensional forcing-response argument proves this without a formal diagonalization, a formal difference-equation normal form, or an unproved nonresonance assertion.

For the given parameters the determinant vanishes to **exactly order three** at infinity for every positive strictly increasing four-gap pattern. Its integer-cleared numerator has degree exactly `d S - 3`, not `d S`, where `S=2(a+b+c+d_gap)`. Its leading nonzero integer coefficient has logarithmic height `O(H)`. Thus the proposed `O(H^5)` bad-prime log-product and the resulting `11/6` averaged exponent are consistent with this determinant package.

An independent exact-arithmetic check has verified 60 finite-product determinant identities and 15 confluent Schur identities for all four-gap patterns bounded by 6. It includes arbitrary top-block coefficients through order three, distinct arbitrary second/third source coefficients, and a deliberately degenerate equal-beta case.

## 1. Precise hypotheses and notation

Let

\[
A(x)=\begin{pmatrix}
0&1&0&0&0\\
u(x)&v(x)&1&1&1\\
0&0&\rho_1(x)&0&0\\
0&0&0&\rho_2(x)&0\\
0&0&0&0&\rho_3(x)
\end{pmatrix},\qquad \ell=(1,0,0,0,0),
\]

where all entries are rational functions regular at infinity, with

\[
u(x)=1+O(x^{-1}),\quad v(x)=v_0+O(x^{-1}),\quad
v_0=186623/432,
\]
\[
\rho_t(x)=\lambda\left(1+\beta_t x^{-1}+\gamma_t x^{-2}
+O(x^{-3})\right),\qquad \lambda=-27/256.
\]

The three beta parameters are distinct; the gamma parameters are unrestricted. Put

\[
r_+=432,\quad r_-=-1/432,\quad D=r_+-r_-,\quad
P(z)=z^2-v_0z-1,
\]
\[
V_\beta=\prod_{1\le i<j\le3}(\beta_j-\beta_i),\quad
\mu_+=r_+^2,\quad\mu_-=r_-^2,\quad z=\lambda^2.
\]

Write `d_gap` for the fourth gap to avoid confusing it with a denominator degree. For `1<=a<b<c<d_gap<=H`, let `n=(0,2a,2b,2c,2d_gap)` and

\[
\Phi_n(x)=A(x+n-1)\cdots A(x),\quad\Phi_0=I,\qquad
\Delta(x)=\det[\ell\Phi_{n_i}(x)]_{i=0}^4.
\]

Then

\[
\boxed{\displaystyle
\Delta(x)=\frac{L_{a,b,c,d_\mathrm{gap}}}{x^3}+O(x^{-4}),\qquad
L_{a,b,c,d_\mathrm{gap}}=
-\frac{4 V_\beta}{D P(\lambda)^3}
\det[\mu_+^k,\mu_-^k,z^k,kz^k,k^2z^k]_{k=0,a,b,c,d_\mathrm{gap}}.}
\tag{1}
\]

In particular the coefficients of orders zero, one and two are all zero. These are finite-gap Laurent identities; no uniform asymptotic remainder estimate for growing gaps is required.

## 2. Source products, including the shift correction

Set `epsilon=1/x` and fix a finite maximum time `N`. Starting in source coordinate `t` with value one, its value at time `j` is

\[
Z_t(j;x)=\prod_{i=0}^{j-1}\rho_t(x+i).
\]

The additive shifts matter at second order:

\[
\rho_t(x+i)=\lambda\left[1+\beta_t\epsilon+
(\gamma_t-i\beta_t)\epsilon^2+O(\epsilon^3)\right].
\]

Consequently, including `j=0`,

\[
Z_t(j;x)=\lambda^j\left[1+j\beta_t\epsilon+
\left(j\gamma_t+\binom j2\beta_t(\beta_t-1)\right)\epsilon^2
+O(\epsilon^3)\right]. \tag{2}
\]

The coefficient is `beta_t(beta_t-1)`, not `beta_t^2`. This shift correction changes only a term linear in beta and therefore disappears in the decisive third-order wedge, but retaining it makes the proof exact.

Introduce finite input vectors, indexed by `0<=j<=N-2`,

\[
s_0(j)=\lambda^j,\quad s_1(j)=j\lambda^j,\quad
s_2(j)=j(j-1)\lambda^j.
\]

With `b_t=beta_t(beta_t-1)/2`, formula (2) reads

\[
Z_t=s_0+\epsilon\beta_t s_1+
\epsilon^2(\gamma_t s_1+b_t s_2)+O(\epsilon^3). \tag{3}
\]

## 3. A common response operator controls every top-block perturbation

For arbitrary finite forcing input `w(j)`, solve

\[
y_{j+2}=u(x+j)y_j+v(x+j)y_{j+1}+w(j),\qquad y_0=y_1=0.
\]

Let `R_epsilon` be the linear map from that input to the five observed outputs at the chosen times. Its entries are formal power series regular at epsilon zero. Crucially, it is the **same map for all three sources**. It contains every Laurent perturbation of `u` and `v`; none has been dropped.

The three source columns of the observation matrix are therefore `R_epsilon Z_1`, `R_epsilon Z_2`, `R_epsilon Z_3`. The first two columns, denoted `H_1(epsilon),H_2(epsilon)`, are the homogeneous responses with respective initial conditions `(y_0,y_1)=(1,0)` and `(0,1)`.

Perform determinant-preserving column operations on the source columns:

\[
\widetilde Z_2=Z_2-Z_1,
\qquad
\widetilde Z_3=Z_3-Z_1-
\frac{\beta_3-\beta_1}{\beta_2-\beta_1}(Z_2-Z_1).
\]

By (3),

\[
\widetilde Z_2=\epsilon(\beta_2-\beta_1)s_1+O(\epsilon^2),
\]
\[
\widetilde Z_3=\epsilon^2\left[\eta s_1+
\frac{(\beta_3-\beta_1)(\beta_3-\beta_2)}2s_2\right]
+O(\epsilon^3), \tag{4}
\]

where the unrestricted number `eta` is the corresponding divided difference of gamma. The coefficient of `s_2` follows by the elementary quadratic divided-difference identity for `b(beta)=beta(beta-1)/2`.

The transformed observation determinant has source columns of orders at least `0,1,2`, respectively. It thus vanishes through order two. At order three only the constant parts of `H_1,H_2,R_epsilon` occur. The `eta s_1` term is killed by the preceding `s_1` column. Therefore

\[
[\epsilon^3]\Delta=
\frac{V_\beta}2\det[H_1(0),H_2(0),R_0s_0,R_0s_1,R_0s_2].
\tag{5}
\]

This explicitly proves every requested robustness claim:

- Arbitrary gamma values disappear because their only contribution at this order lies in the already occupied `R_0s_1` direction
- All higher source coefficients appear too late
- Every positive-order term of the response operator appears too late
- Every positive-order term of either homogeneous output column appears too late
- No formal source eigenvectors, formal gauges, or source-source division by beta differences beyond the displayed finite column operation are needed

## 4. Constant response and the factor/sign audit

The two constant homogeneous output sequences are

\[
f_n=\frac{-r_-r_+^n+r_+r_-^n}{D},\qquad
h_n=\frac{r_+^n-r_-^n}{D}.
\]

Their change-of-basis determinant from `[r_+^n,r_-^n]` to `[f_n,h_n]` is `-1/D`.

The constant response to source `t^j` is the sequence `g_n(t)` satisfying

\[
g_0=g_1=0,\qquad g_{n+2}=v_0g_{n+1}+g_n+t^n.
\]

Since `P(lambda) != 0`,

\[
g_n(t)=\frac{t^n-\frac{t-r_-}{D}r_+^n
-\frac{r_+-t}{D}r_-^n}{P(t)}.
\tag{6}
\]

Linearity and differentiation of the input give

\[
R_0s_0=g_n(\lambda),\qquad
R_0s_1=\lambda g'_n(\lambda),\qquad
R_0s_2=\lambda^2g''_n(\lambda),
\]

each restricted to the observed times. Modulo the homogeneous columns and, successively, the earlier source columns, these three columns reduce to

\[
\frac{\lambda^n}{P(\lambda)},\qquad
\frac{n\lambda^n}{P(\lambda)},\qquad
\frac{n(n-1)\lambda^n}{P(\lambda)}.
\]

All differentiations of `1/P` are lower triangular contributions and hence cannot affect the determinant. Formula (5) is thus

\[
[\epsilon^3]\Delta=-\frac{V_\beta}{2D P(\lambda)^3}
\det[r_+^n,r_-^n,\lambda^n,n\lambda^n,n(n-1)\lambda^n].
\tag{7}
\]

At `n=2k`, the last two columns are `2k z^k` and `(4k^2-2k)z^k`. Adding the penultimate column to the last, then factoring 2 and 4, supplies a factor 8. Together with the `1/2` in (7), this gives the coefficient `-4` in (1). This also independently fixes the sign.

## 5. Strict nonvanishing and a positive Schur factor

The nodes satisfy `0<mu_-<z<mu_+`. Define the partition

\[
\nu=(d_\mathrm{gap}-4,c-3,b-2,a-1,0).
\]

All parts are nonnegative and nonincreasing. The ordinary alternant/Schur identity, coalescing three middle nodes, gives

\[
\boxed{\displaystyle
W:=\det[\mu_+^k,\mu_-^k,z^k,kz^k,k^2z^k]
=2z^3(z-\mu_-)^3(\mu_+-\mu_-)(\mu_+-z)^3
s_\nu(\mu_-,z,z,z,\mu_+)>0.} \tag{8}
\]

For clarity, the derivative-column confluent determinant has columns `[f(z),f'(z),f''(z)]`, so the coalescence contributes `2!`. Passing from derivatives to `[z^k,kz^k,k^2z^k]` supplies `z^3`. Moving the final `mu_+` column to the front requires four swaps, hence no sign change. A Schur polynomial is strictly positive on positive arguments, including repeated ones.

Alternatively, a zero determinant would give a nonzero polynomial supported on at most five exponents `0,a,b,c,d_gap`, with roots at `mu_+,mu_-` and a triple root at `z`. This contradicts the bound of four positive roots, counted with multiplicity, for a polynomial with at most five nonzero terms. Either proof avoids assuming distinct source eigenvalues.

Here `P(lambda)>0`, so `sign(L)=-sign(V_beta)`. At the minimal gaps `(1,2,3,4)` the Schur factor is 1, and exact simplification yields

\[
\frac{L_{1,2,3,4}}{V_\beta}
=-\frac{76035170448936180645722878921875}
{158456325028528675187087900672}.
\tag{9}
\]

## 6. Resonance audit and limits of the statement

The only spectral requirements used by this calculation are:

1. The two top-block roots are distinct, so `D != 0`
2. Neither top-block root equals lambda, so `P(lambda) != 0`
3. The three squared nodes are distinct positive numbers, for the even-gap nonvanishing argument
4. The three beta parameters are distinct, so `V_beta != 0`

All four hold for the displayed constants and the proposed arithmetic specialization. There is no condition excluding integer differences of the beta parameters. Such a condition could arise in an unnecessarily strong formal normal-form argument but has no role here.

The exact common unit source couplings in the second row and diagonal source subsystem are part of the hypotheses. Arbitrary varying or source-dependent couplings, or source-to-source off-diagonal entries, are not covered by the proof. Likewise, distinct beta parameters alone would not guarantee this particular even-lag formula for arbitrary limiting constants if squared homogeneous/source nodes collided. None of these excluded situations occurs in the proposed matrix.

If two beta parameters coincide, formula (1) still correctly gives zero at order three, but it no longer proves nonvanishing; higher source coefficients may decide the first surviving order. The check script deliberately verifies this degenerate case rather than silently treating it as covered by exact-order-three nonvanishing.

## 7. Integer clearing and logarithmic height

Let the rational matrix be fixed and choose `q(x) in Z[x]` with `A(x)=N(x)/q(x)` and integral polynomial `N`, where `deg q=d_0` and `deg N_ij<=d_0`. Denote its nonzero leading coefficient by `q_d`. Set

\[
Q_n(x)=\prod_{j=0}^{n-1}q(x+j),\qquad
S=2(a+b+c+d_\mathrm{gap})\le8H,
\]
\[
F(x)=Q_{2a}(x)Q_{2b}(x)Q_{2c}(x)Q_{2d_\mathrm{gap}}(x)\Delta(x).
\]

Clearing each noninitial observation row separately proves `F in Z[x]`. From the exact first nonzero Laurent coefficient,

\[
\deg F=d_0S-3=O(H),\qquad
[x^{d_0S-3}]F=q_d^S L_{a,b,c,d_\mathrm{gap}}\in\mathbb Z\setminus\{0\}.
\tag{10}
\]

For the alternant in (1), one column has entries at most `mu_+^H`, two columns have entries at most 1, and the final two are at most `H` and `H^2`. Its permutation expansion consequently gives

\[
|W|\le120 H^3\mu_+^H.
\]

Thus for a constant depending only on the fixed matrix,

\[
1\le|q_d^S L|\le C H^3\max(1,|q_d|)^{8H}432^{2H},
\qquad\log|q_d^S L|=O(H). \tag{11}
\]

There are `binom(H,4)=O(H^4)` gap patterns. Multiplying the certified leading nonzero integers over these patterns and over finitely many fixed rational matrices therefore produces a bad-prime integer with logarithm `O(H^5)`. This argument avoids the larger `O(H log H)` height of arbitrary lower polynomial coefficients.

As in the prior two-source argument, all roots/poles of shifted transfer denominators must be avoided before interpreting a cleared-polynomial zero as an observation determinant. The finite-gap Laurent proof need not provide a uniform remainder bound to certify (10) or (11).

## 8. Consequences and scope of the arithmetic extension

Given the already specified actual swapped interval, nonzero source states, finitely many residue-class matrices, and removal of bounded endpoint/singularity positions, the familiar short-gap counting step now uses five successive zeros. At most four zeros per parity block remain uncharged. Each of `O(H^4)` patterns contributes at most `O(H)` starting residues. It gives

\[
N_{e,p,\mathfrak P}\ll_M p/H+H^5,
\qquad\log|E_H|\ll_M H^5.
\]

The discarded singularity blocks contribute only `O_M(H)`, absorbed in `H^5`. In a dyadic prime range `(P,2P]`, the weighted sum is therefore

\[
O_M(P^2/H+PH^5),
\]

including bad-prime costs through the log-product bound. Taking `H` comparable to `P^(1/6)` yields `O_M(P^(11/6))`, hence `O_(M,q)(X^(11/6))` after the finite dyadic sum, with coefficient-norm exceptions charged separately just as before.

Exactly two active weights use the existing two-source argument and exponent `9/5`; exactly one uses `7/4`; no active weights give exact zero valuation difference. The factor 36 in the third-band integral weights introduces only fixed prime exceptions 2 and 3, in addition to the already present prime 7 and fixed transfer/unit exceptions. There is no justification here for discarding the old normalizers, any smaller prime band, or any Archimedean cost.

## 9. Reproducible independent checks

Files alongside this report:

- `verify_triple_confluent.py`: exact rational truncated-series matrix products and direct determinant permutation expansion
- `exact_check_results.txt`: saved output

Run:

`python verify_triple_confluent.py --max-gap 6`

The direct determinant check is computationally independent of the proof's source-column subtractions. It retains full finite products of the shifted matrices through order three, allowing arbitrary order-one, order-two and order-three top-block perturbations and source coefficients. The Schur check uses Jacobi–Trudi complete symmetric functions, rather than fitting a determinant ratio.
