# Independent audit: first active prime band and the original MAIN budget

Date: 2026-10-03. This audits the written `FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md`, against the original `proof/MAIN.md`, `proof/BLOCKER.md`, original numerator identities, positive certificate asymptotic, and inherited one-source short-gap estimate. It is separate from the actual-third-band theorem.

Frozen author-file SHA-256: `f1b1ba0872f4f568903f90addf159044bc992362367b4a5293a575cec19cab6c`.

## Verdict and scope

**The written corollary is accepted for every fixed even M>=10 and fixed nonzero integer direction q in the original MAIN basis**, under the inherited exact telescoper/one-source argument and the inherited positive two-sided asymptotic of the original fixed error certificate. All seven sections, including the M=18 nonunit-normalizer example, have been checked.

Writing `N_m(q)` for exactly MAIN's original net quantity, the number of orders `m<=X` at which `N_m(q)<1` is `O_(M,q)(X^(3/4))`. In fact there is a positive constant `delta` such that `N_m(q)>=exp(delta m)` outside a set with that same counting bound.

This is a density obstruction for the original construction. It does **not** rule out an infinite sparse subsequence with net quantity tending to zero, settle MAIN's conditional blocker, exclude every possible relation direction, or prove Milnor's conjecture. No period relation is assumed in the denominator lower bound.

The field must remain `K=Q(zeta_M+zeta_M^(-1))`, of degree `r=phi(M)/2`. Replacing it by a direction-dependent smaller field would change the norm degree and the original MAIN criterion; it is outside this statement. Similarly, the `+r` cutoff, the complete original finite sum, and the fixed rational certificate are retained.

## 1. Exact MAIN normalization verified

The supplied MAIN defines

\[
B_m(q)=\sum_{j=0}^{3m}\binom{3m}{j}\binom{4m+j}{3m}s_{m+j}(q),
\quad b_m(q)=B_m(q)/A_m,
\]

where `A_m` is a positive rational integer. It defines the finite height by the **unnormalized** logarithm of the denominator ideal norm:

\[
H_{\rm fin,m}(q)=\log N\mathfrak d(b_m(q)).
\]

There is no division by the field degree. The original net quantity is

\[
\mathcal N_m(q)=N\mathfrak d(b_m(q))Q^r\Delta_{M,m}
(M/2+\Delta_{M,m})^{r-1},\qquad Q=\|q\|_1.
\]

The supplied BLOCKER states the positive first asymptotic of that same fixed certificate,

\[
\Delta_{M,m}\sim c_M m^{-(r+1)/h}\log m\,4096^{-m},\qquad c_M>0.
\tag{1}
\]

This gives both an upper and lower asymptotic; an upper `O` estimate alone would not support the claimed obstruction. For fixed `M,q`, (1) implies

\[
\log\mathcal N_m(q)=H_{\rm fin,m}(q)-m\log4096+O_{M,q}(\log m).
\tag{2}
\]

The certificate source `06-sharp-rodrigues-certificate.md` was read directly. Its (S3) gives this positive asymptotic for the unchanged certificate and identifies

\[
c_M=\frac{M\sqrt5\,\pi}{2h^2\,12^{s_{\rm cert}}|\Gamma(1-s_{\rm cert})|}>0,
\qquad s_{\rm cert}=(r+1)/h\in(0,1).
\]

The source obtains the leading term from a finite sum of nonnegative terms with a unique smallest parameter; there is no leading cancellation. Its (S4) gives the precise budget expansion used in (2). These are explicit inherited analytic results for the same original objects; this arithmetic audit does not claim a new independent proof of all preceding Rodrigues/Gamma asymptotics.

## 2. The first active index exists among 1,...,r

Let `I_M={a:0<a<M/2, gcd(a,M)=1}`, of size `r`, and put `theta=2 pi/M`. In the designated real embedding,

\[
U_q(t)=\sum_{a\in I_M}q_a\frac{\sin(at\theta)}{\sin\theta}.
\]

For positive integer `t`,

\[
\sin(at\theta)=\sin(a\theta)\,\mathsf U_{t-1}(\cos(a\theta)),
\]

where `mathsf U_n` is the Chebyshev polynomial of the second kind, of degree `n` with leading coefficient `2^n`. The numbers `cos(a theta)` are pairwise distinct because `0<a theta<pi`; all `sin(a theta)` and `sin theta` are nonzero.

Thus the `r x r` matrix of the coefficients of `q_a` in `U_q(t)`, `1<=t<=r`, has determinant

\[
\frac{\prod_{a\in I_M}\sin(a\theta)}{(\sin\theta)^r}
2^{r(r-1)/2}\prod_{a<b}\bigl(\cos(b\theta)-\cos(a\theta)\bigr)\ne0.
\]

Consequently a nonzero direction cannot have all `U_q(1),...,U_q(r)` vanish. Define

\[
t_*:=\min\{t\ge1:U_q(t)\ne0\};\qquad 1\le t_*\le r.
\tag{3}
\]

This index is not MAIN's different error-asymptotic index `k_*` in the shifted interval `r<k<=r+h`. The proof of (3) uses the actual primitive-index basis, without introducing an auxiliary vector family or reducing the field.

For even `M`, `phi(M)<=M/2=h`, hence `r<=h/2`.

## 3. The actual first active band contains one surviving source

Write `t=t_*` and use the band

\[
T_m/(t+1)<p\le T_m/t,\qquad T_m=4hm+r.
\tag{4}
\]

It has `floor(T_m/p)=t`. For `p` coprime to `M` and `p>t`, one has `T_m<(t+1)p<=p^2`, and `t` is a unit at `p`. All prior circular weights vanish exactly by (3). The exact numerator decomposition therefore reduces to

\[
S_0=\frac{U_q(pt)}{t^2}f_0(m,a_t)
=\frac{u_p\sigma_p(U_q(t))}{t^2}f_0(m,a_t).
\tag{5}
\]

Outside primes dividing the fixed nonzero norm of `U_q(t)`, the coefficient in (5) is a unit at every branch. No cancellation among different tail terms remains, because those other coefficients are identically zero before reduction.

Primes `p<=t`, `p|M`, norm exceptions, and the fixed rational-function exceptional primes are fixed finite sets for fixed `M,q`. Each such prime appears in (4) for only finitely many `m`, with `m=O_M(p)`. They can be charged explicitly rather than being declared absent.

## 4. Swapped interval and source unit condition for M>=10

For fixed `p`, (4) is exactly

\[
\left\lceil\frac{tp-r}{4h}\right\rceil\le m\le
\left\lceil\frac{(t+1)p-r}{4h}\right\rceil-1,
\tag{6}
\]

with the usual intersection with `1<=m<=X`. The cutoff is `a_t=ceil((tp-r)/h)`, held fixed while `m` advances. The inequality `a_t<=4m` follows exactly from `tp<=T_m`.

The gap between the cutoff and the largest possible `m` has positive linear leading term

\[
a_t-m\ge\frac{(3t-1)p-3r}{4h},
\]

up to harmless strict endpoint conventions. Thus for all sufficiently large fixed-band primes, `m<a_t`. Unlike the three-cutoff third-band proof, there is no asymptotic near-contact of a smaller first cutoff: only the retained cutoff `a_t` matters.

Furthermore,

\[
3m+a_t<\frac{(7t+3)p}{4h}-\frac{7r}{4h}+1
\le\frac{7t+3}{4h}p+1.
\tag{7}
\]

The coefficient of `p` is strictly below one for every proposed conductor:

- For M=10, `h=5,r=2,t<=2`, so it is at most `17/20`
- For M=12, `h=6,r=2,t<=2`, so it is at most `17/24`
- For h>=7, `t<=r<=h/2`, so it is at most `7/8+3/(4h)<1`

After removing a fixed finite prime set, all numerator and denominator factorial arguments of the boundary source lie in `[0,p-1]`. Thus the boundary is a unit in every branch. All interval positions are below `p`, because their upper linear coefficient is `(t+1)/(4h)<1`.

For a fixed reduced residue class of `p` modulo `h`, the specialization `a_t mod p=(s_t-r)/h=kappa` is exact. It cannot equal zero, since that would imply `h|t` while `1<=t<=r<h`; likewise it cannot equal one. Therefore the specialized `B_0` is a nonzero rational function. At its nonsingular positions the actual single source is nonzero, allowing the inherited three-state observation argument.

## 5. One-source averaged defect

The inherited one-source short-gap proof applies unchanged after the interval and unit checks above. For fixed `M`, there are only finitely many possible `t<=r` and residue-class rational matrices. The three-state observation determinant has certified leading coefficient of log-height `O_M(H)`, there are `O(H^2)` gap patterns, and the bad-prime logarithmic product is `O_M(H^3)`.

Thus at nonexceptional primes the zero count is

\[
N_p\ll_M p/H+H^3.
\]

In a dyadic range `(P,2P]`, the good-prime and bad-prime costs together are `O_M(P^2/H+PH^3)`. Taking `H` comparable to `P^(1/4)` gives `O_M(P^(7/4))`. Since band primes are at most `T_X/t=O_M(X)`, the dyadic sum is `O_M(X^(7/4))`.

Define a nonnegative defect `Z_m` as follows:

- At a good prime in (4), charge `r tau_p(f_0(m,a_t)) log p`
- At every excluded prime in (4), charge the full possible missing baseline `2r log p`

Here `tau_p(n)=min(v_p(n),2)`, with value 2 at zero. The good-prime charges are bounded by first-layer zero supports, and all excluded fixed primes have bounded total support in `m`. Consequently

\[
\sum_{m\le X}Z_m=O_{M,q}(X^{7/4}).
\tag{8}
\]

Defining the exceptional charges this way permits use of the complete prime-counting function in the following lower bound. Omitting excluded primes without restoring these charges would not give the exact displayed baseline.

## 6. Original numerator and normalized denominator heights

The exact original-numerator identity gives, at a good prime and every branch,

\[
d_{\mathfrak p}(B_m)=2-\tau_p(f_0(m,a_t)).
\]

Summing `log N mathfrak p=f_mathfrak p log p` over all branches uses `sum f_mathfrak p=r`, hence the band alone gives

\[
H_{\rm fin}(B_m)\ge
2r\left[\vartheta(T_m/t)-\vartheta(T_m/(t+1))\right]-Z_m.
\tag{9}
\]

This includes all rational primes in the theta difference; bad-prime missing contributions have been charged in `Z_m`. Other prime bands can only add nonnegative denominator height, so no estimates for them are needed for this lower bound.

For every finite place, the original normalizer is integral, so

\[
v_{\mathfrak p}(B_m/A_m)=v_{\mathfrak p}(B_m)-v_{\mathfrak p}(A_m)
\le v_{\mathfrak p}(B_m).
\]

Therefore `d_mathfrak p(B_m/A_m)>=d_mathfrak p(B_m)` and

\[
H_{\rm fin,m}(q)\ge H_{\rm fin}(B_m).
\tag{10}
\]

This is valid also when `p|A_m` and at primes beyond the truncation. An integer normalizer cannot cancel a pole of the numerator. The same statement remains true with the convention `d(0)=O_K` if an original numerator happens to be zero; the defect in (9) then absorbs the full band baseline. No assertion of nonzero `b_m` is required for this height lower bound.

By the prime number theorem, for fixed `M,t`,

\[
2r\left[\vartheta(T_m/t)-\vartheta(T_m/(t+1))\right]
=\frac{8rh}{t(t+1)}m+o_M(m).
\]

Combining with (9)–(10),

\[
H_{\rm fin,m}(q)\ge C_{M,t}m+o_M(m)-Z_m,
\qquad C_{M,t}=\frac{8rh}{t(t+1)}.
\tag{11}
\]

All factors of `r` and 2 agree with MAIN's unnormalized ideal-norm height.

The written theorem's prime-number-theorem citation was checked against [NIST DLMF §27.12](https://dlmf.nist.gov/27.12). Its asymptotic for `pi(x)`, followed by `vartheta(x)=pi(x)log x-integral_2^x pi(u)du/u`, yields the required `vartheta(x)~x`. No arithmetic-progression prime distribution is used.

## 7. Strict exponential gap above the MAIN threshold

Since `t<=r<=h/2`,

\[
C_{M,t}\ge\frac{8h}{r+1}\ge\frac{16h}{h+2}
\ge\frac{80}{7}>11>\log4096.
\tag{12}
\]

The first inequality uses `t(t+1)<=r(r+1)`. The last bound is valid for all `h>=5`. Set `gamma=C_{M,t}-log4096>0`. Equations (2) and (11) imply

\[
\log\mathcal N_m(q)\ge\gamma m-Z_m+o_{M,q}(m).
\tag{13}
\]

For sufficiently large `m`, a winning order `mathcal N_m(q)<1` therefore requires `Z_m>gamma m/2`. On a dyadic interval `Y<m<=2Y`, (8) bounds the number of such positions by

\[
\frac{2}{\gamma Y}\sum_{m\le2Y}Z_m=O_{M,q}(Y^{3/4}).
\]

Summing dyadically proves

\[
\boxed{\#\{m\le X:\mathcal N_m(q)<1\}=O_{M,q}(X^{3/4}).}
\tag{14}
\]

More generally, choose any fixed `0<delta<gamma`. Equation (13) shows that positions with `log mathcal N_m(q)<delta m` also force a positive linear defect for all sufficiently large `m`, giving the same counting bound. This yields the exponential-growth-off-an-exceptional-set formulation in the verdict.

## 8. Remaining qualifications

1. The order of quantifiers is fixed M, then fixed nonzero q, exactly as in MAIN. Norm exceptions are not uniform when q varies with m
2. The first-active-band argument is a lower bound for the actual original denominator height. It does not need or estimate old/new content ratios or their signs
3. The two-sided asymptotic of the actual fixed certificate is essential to pass from height to a lower bound on the original net quantity
4. M=10 and M=12 need their explicit `r=2` source-unit checks. The rough `r<=h/2` source-unit bound alone is insufficient at h=5 or 6
5. Small primes `p<=t` must be charged as fixed exceptions before applying the p-squared local formula
6. The Chebyshev determinant establishes existence of t among 1,...,r in the original primitive basis; it is not an assumption that U_q(1) is nonzero
7. The exceptional count `O(X^(3/4))` allows infinitely many exceptional orders, including very sparse subsequences tending to infinity. Thus it cannot refute MAIN's subsequence allowance or prove the original conjecture

## 9. Written theorem and explicit defect checked

The written theorem's §5 defines `Z_m` with the truncated-tail charge at every safe prime and the full `2r log p` charge at **every** excluded prime in the band. This establishes the displayed complete-theta baseline for all `m>=1`, including the finite initial orders. It does not leave excluded primes hidden inside an asymptotic formula.

The written single-source observation determinant has the correct constant factor `-1/(D P(lambda))` multiplying the three-node alternant. Its cleared polynomial has `O_M(H)` degree and a nonzero leading coefficient of log-height `O_M(H)`, exactly as needed for the `O_M(H^3)` bad-prime log-product. The inherited `AVERAGED_UPPER_HALF_THEOREM.md` was read directly, including its actual-state nonvanishing argument and coefficient-height/root-count steps. The new band rechecks every changed interval and boundary-unit hypothesis.

The statement that one can remove a zero-density set so that `Z_m/m` tends to zero is also valid. An explicit strengthening follows from (8): on `Y<m<=2Y`, the number of positions with `Z_m>m^(7/8)` is `O_(M,q)(Y^(7/8))`. Thus the union of those positions has zero density and outside it `Z_m/m<=m^(-1/8)`. This does not assert pointwise convergence on every order.

## 10. Independent M=18 normalizer example

The written example was independently recomputed in the full cyclotomic coefficient ring

`Q[w]/(w^6-w^3+1)`, with `w=zeta_18`,

rather than by importing the author's cubic-ring checker. The calculation reconstructs the entire original `B_19` from all its original partial sums before taking any local residue.

For `q=(1,-1,1)`, the resulting exact checks are:

- `t_*=3`, `T=687`, `p=193`, `a_3=64`, tail start `j=45`
- `A_19=28564 mod 193^2=193*148`, hence `v_193(A_19)=1`
- `f_0(19,64)=46 mod 193` and `818 mod 193^2`
- `U_q(3)=3(theta^2-1)` and `N_(K/Q)(U_q(3))=-81`

For the norm, multiplication by `3(theta^2-1)` in the basis `(1,theta,theta^2)` has columns `(-3,0,3)`, `(3,6,0)`, `(0,3,6)`; its determinant is `-81`. This is independent of the author's resultant computation.

In the cyclotomic basis `(1,w,...,w^5)`, the complete original numerator gives

\[
193^2 B_{19}\equiv
(12689,12689,12689,0,24560,0)\pmod{193^2}.
\]

Direct computation of `U_q(3p) f_0(19,64)/9` gives the identical vector. Since `p` divides neither the norm `-81` nor the integer tail residue 46, this source is a unit at every branch. The exact numerator identity therefore gives `v_mathfrak p(B_19)=-2`; subtracting `v_mathfrak p(A_19)=1` gives `v_mathfrak p(b_19)=-3` at every branch. Merely checking a nonzero full-ring residue would not by itself establish all-branch unitness; the norm and tail checks supply that missing implication.

The independent script and results are `independent_M18_normalizer_example.py` and `independent_M18_normalizer_example.json`.

## 11. Author-checker review and evidence labels

The author script `check_first_active_band.py` was inspected and rerun as a **review run**, not counted as an independent implementation. Its 232,179 exact assertions passed. The review output is in `author_first_active_checker_review_run.txt`.

Its finite Chebyshev determinant checks test the symbolic formula through degree five; the general proof is the leading-coefficient/Vandermonde argument. Its conductor and prime scans test only their displayed finite ranges; the uniform theorem rests on §§2–6 of the written proof. Its original-numerator example reconstructs the full sum rather than trusting only the tail formula. The explicit weight norm and nonzero integer tail ensure the displayed all-branch valuation claim, in addition to its coefficient-ring congruence check.

Independent evidence is separately labeled: the sixth-degree cyclotomic example above, the 148,257 assertions from `independent_full_checks.py`, the exact certificate-leading checks, and the independent confluent determinant checks. The author review run has not been relabeled as any of these independent calculations.

## Source hashes

The following files were read directly:

- `FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md`: SHA-256 `f1b1ba0872f4f568903f90addf159044bc992362367b4a5293a575cec19cab6c`
- `check_first_active_band.py`: SHA-256 `4c2ebdb71a7fb2f561e86c56c05a8025796a28041c3de95b3280534a58111a7e`
- `proof/MAIN.md`: SHA-256 `25149092a3532a79b81e2dbdcfe7520b312c5033dad65e250c647cabdb7fc760`
- `proof/BLOCKER.md`: SHA-256 `54fa3d8ca4385de6c8caf6f7c83d565148ea838bf1feef75ac7c957807c13bb9`
- `input/06-sharp-rodrigues-certificate.md`: SHA-256 `92953565dd6c848204e8ecf3498baedc86ad4236c6efce53c2d821b030d31015`
- `input/AVERAGED_UPPER_HALF_THEOREM.md`: SHA-256 `e8cfb5841b29c47d753e7b1cb95c3490e9c36799653068216602588fb6feb526`
- `input/BOUNDED_ROW_MOVING_PRIME_CONTENT_ZH.md`: SHA-256 `2d9aa4b6ee9678943465a99cafad28a0c4ef89488c26a526a3ecdef78f9d680f`
- `input/ACTUAL_SECOND_BAND_THEOREM.md`: SHA-256 `f82f5434bc93254454d1e3c172d393bc442a6c4e6e3974bae019f3c288043efe`
- `audit/independent_M18_normalizer_example.py`: SHA-256 `a481c21ce8b3588db6ac51ae4ddcd0c3c915f9faca38248b03eb0105ca7e463d`
- `audit/independent_M18_normalizer_example.json`: SHA-256 `d86d55e3df8de232f23396b5ac7450481041e7bd753f5f9b8fec7a852835775c`

The exact polynomial certificate hashes and their independently checked leading terms are recorded in `FULL_THIRD_BAND_AUDIT.md`. The frozen written theorem, its checker, its exact example, and its declared inherited analytic scope are accepted as specified above.
