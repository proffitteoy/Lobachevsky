# Independent audit: original-Rodrigues scalar and ideal normalization

Date: 2026-10-03. Verdict: **PASS, with the scope distinctions below essential.**

The algebraic identities and the non-improvement result for an integral scaled pair are exact. They need no primality, splitting, class-number, or asymptotic assumptions. An unconstrained multiplier can improve a different, numerator-only certificate; this does not improve the same-pair ideal certificate. No finite computation here proves an infinite-order estimate or Milnor's conjecture.

## Sources and audited claim

The definitions were read directly from the frozen `audit/inputs/MAIN.md` in the previous lean packet. No file in that packet was modified. Let \(K\) be totally real of degree \(r\), \(A=A_m>0\) an integer, \(B=B_m(q)\in K\), and \(b=B/A\ne0\). Under the relation assumption suppose the original bounds are

\[
 |\sigma(b)|\le e_\sigma,\qquad E=\prod_\sigma e_\sigma,
 \qquad C= N\mathfrak d(b)\,E.
\]

For the original main proof,
\(E=Q^r\Delta(M/2+\Delta)^{r-1}\).
All comparisons below **transport these same individual bounds by multiplication**. They do not cover a new approximation family or independently sharper analytic estimates.

The reviewed science report is `SAME_RODRIGUES_PAIR_NORMALIZATION_INVARIANT_ZH.md` with SHA256:

`0c23f64e1a8997802c6bd8d5dacc627a0b1fab80d7ef49fa7f700898ba55083f`

## 1. Exact same-pair invariant

For a nonzero prime ideal \(\mathfrak p\), normalize \(v_\mathfrak p\) to have integer values. If \(t=v_\mathfrak p(b)\), then

\[
 v_\mathfrak p(\mathfrak d(b))=\max(-t,0),\qquad
 v_\mathfrak p(\mathfrak n(b))=\max(t,0),
 \qquad \mathfrak n(b)=(b)\mathfrak d(b).
\]

Set \(I=(A)+(B)\), a nonzero fractional ideal. Its local valuation is

\[
 v_\mathfrak p(I)=v_\mathfrak p(A)+\min(0,t).
\]

Consequently

\[
 I=(A)\mathfrak d(b)^{-1},\qquad
 NI=\frac{A^r}{N\mathfrak d(b)}.
\]

For every \(\alpha\in K^\times\), write \(J=(\alpha)I\). Then

\[
 (\alpha B)J^{-1}=(B)I^{-1}=(b)\mathfrak d(b)=\mathfrak n(b).
\]

This is a nonzero integral ideal since \(B\in I\). The transported conjugate product bound for \(\alpha B\) is

\[
 T_\alpha=|N_{K/\mathbf Q}\alpha|A^rE.
\]

Fractional ideal norms are positive rational numbers and are multiplicative, so

\[
 NJ=|N\alpha|\frac{A^r}{N\mathfrak d(b)},\qquad
 1\le N((\alpha B)J^{-1})\le\frac{T_\alpha}{NJ}=C.
\]

Thus the complete same-pair ideal budget is **identical** for every scalar, including scalars depending arbitrarily on \(m,q\), local data, or the exact original \(B\).

The purely ideal formulation also holds: for any nonzero fractional ideal \(\mathfrak a\),

\[
 (\mathfrak a(B))(\mathfrak a I)^{-1}=(B)I^{-1}.
\]

This version needs no global scalar realizing \(\mathfrak a\), and no principalness condition. One cannot count a branchwise ideal cancellation while dropping its norm transport factor.

### Exact bridge to the previous cancellation factor

Let \(\mathfrak c=\mathfrak n(B)+(A)\), and distinguish its norm \(C_{\rm cancel}=N\mathfrak c\) from the certificate budget \(C\). Since \(A\) is integral, \(a=v_\mathfrak p(A)\ge0\); for \(w=v_\mathfrak p(B)\),

\[
 \min(a,w)=\min(a,\max(w,0))-\max(-w,0).
\]

Therefore

\[
 I=\bigl(\mathfrak n(B)+(A)\bigr)\mathfrak d(B)^{-1},\qquad
 NI=\frac{C_{\rm cancel}}{N\mathfrak d(B)},\qquad
 N\mathfrak d(b)=\frac{N\mathfrak d(B)A^r}{C_{\rm cancel}}.
\]

This is the exact cancellation factor used by the earlier packet. Its split-prime cancellations or determinant constraints already enter the original true denominator through this identity. Applying same-pair normalization afterward cannot count that reduction a second time. The rational and local regressions also check this bridge directly.

## 2. Integral scalar pair: the optimality statement

The conditions \(\alpha A,\alpha B\in\mathcal O_K\) are equivalent to \(J\subseteq\mathcal O_K\). In that case \(NJ\in\mathbf Z_{\ge1}\), and the ordinary integral-element certificate for \(\alpha B\) has budget

\[
 T_\alpha=C\,NJ\ge C.
\]

Equality for a specified \(\alpha\) holds exactly when \(J=\mathcal O_K\). A scalar giving equality exists exactly when \(I\) is a principal fractional ideal. This equality criterion applies to scalar realizations; the ideal \(I^{-1}\) always exists even for nonprincipal \(I\).

This proves the proposed lemma in its correct scope. Strictly, “any product-form certificate” must mean the certificate obtained by transporting the original bounds, not any independently sharpened estimate or a different integer lower bound. When the complete coefficient ideal is retained, §1 gives equality regardless of whether \(J\) is integral.

Units cannot change a transported product: \(|Nu|=1\). They may redistribute the bounds among embeddings. In quotient normalization they also preserve numerator and denominator ideals because all finite valuations of a unit vanish.

## 3. A changed quotient is a different comparison

Use a distinct symbol \(\eta\) for replacing \(b\) by \(c=\eta b\), then using **the true denominator of \(c\)**. The corresponding budget is

\[
 C_\eta=N\mathfrak d(\eta b)|N\eta|E.
\]

Exactly,

\[
 \frac{C_\eta}{C}
 =\frac{N\mathfrak n(\eta b)}{N\mathfrak n(b)}
 =\prod_\mathfrak p(N\mathfrak p)^{\max(t+u,0)-\max(t,0)},
 \quad t=v_\mathfrak p(b),\ u=v_\mathfrak p(\eta).
\]

At any prime where \(t\le0\), the exponent is nonnegative. Hence a local gain is possible only at an original numerator prime \(t>0\), and its negative exponent cannot be less than \(-t\). These statements remain valid at ramified and nonsplit primes: \(N\mathfrak p=p^{f_\mathfrak p}>1\) merely supplies the positive weight.

This is the new pair \((1,\eta b)\), not the same projective pair \((\alpha A,\alpha B)\), whose quotient remains \(b\). In particular, one must not confuse \(\eta\) with \(\alpha\): viewing the scaled numerator \(\alpha B\) as a quotient with first coefficient \(1\) corresponds to \(\eta=\alpha A\).

### Counterexample if the two-integral-coefficients condition is dropped

Over \(\mathbf Q\), take \(A=6,B=4,b=2/3\). Then \(I=2\mathbf Z\), \(N\mathfrak d(b)=3\), and \(N\mathfrak n(b)=2\). With \(\alpha=1/4\), the scaled pair is \((3/2,1)\): only its second coefficient is integral. The raw bound for \(1\) is \((3/2)E=C/2\), which is smaller than \(C\). Its coefficient ideal is \(J=(1/2)\mathbf Z\), and dividing the raw budget by \(NJ=1/2\) restores \(C\) exactly. Equivalently \(\eta=3/2\) changes \(b\) to \(1\), and §3 gives ratio \(1/2\).

More generally, \(\alpha=1/B\) produces \((1/b,1)\), with coefficient ideal \(\mathfrak n(b)^{-1}\). A numerator-only budget can be \(C/N\mathfrak n(b)\), but the complete same-pair ideal budget remains \(C\). This is an exact limit on the reach of the non-improvement claim.

## 4. Independent exact regressions and original-object cross-check

`scalar_normalization_regression.py` uses only integer arithmetic and `Fraction`. It passed:

- 7,200 rational same-pair cases, including 1,432 integral scaled pairs
- 7,200 changed-quotient ratio cases
- 845 local-valuation cases, including negative valuations and nonintegral \(B\)
- Named counterexample and primitive-normalization examples

For additional bounded evidence, `original_object_numerator_check.py` independently reconstructs the **original** \(M=14,m=1,q=(1,-1,1)\) Rodrigues double sum using SymPy polynomial recurrence in \(\mathbf Q[x]/(x^3-x^2-2x+1)\). It uses a resultant for the field norm and HNF for the denominator ideal, a different algorithm from the frozen audit's gcd-of-maximal-minors calculation. The integral-basis fact \(\mathcal O_K=\mathbf Z[2\cos(\pi/7)]\) is the already established input from that audit.

It confirms \(A=129\), \(N(b)=-P/D\), and

\[
\begin{aligned}
P&=19589106380463562346024776461035877875346314247252336938165038600992549808043,\\
D&=5393684826089725885998018930071713843313744845558742081603632791552000000000,\\
N\mathfrak d(b)&=D,\qquad N\mathfrak n(b)=P>1.
\end{aligned}
\]

Thus \(\alpha=1/B\) is also a counterexample to the *overbroad numerator-only* reading for an actual original Rodrigues object: \(\alpha B=1\), \(\alpha A=1/b\notin\mathcal O_K\), raw ratio \(1/P\), complete ideal ratio \(1\). This establishes no relation assumption or asymptotic cancellation claim.

Results are recorded in the adjacent JSON files. These finite regressions support implementation consistency; the general theorem is proved in §§1–3, not inferred from the checks.

## 5. Review of the science report's scope

The science report's ideal invariant, integral-pair equality criterion, arbitrary-quotient ratio, and exact \(M=14\) example are correct. The density corollary is a direct set inclusion conditional on the cited original density theorem: \(T_{\alpha,m}\ge C_m\) implies \(\{m:T_{\alpha,m}<1\}\subseteq\{m:C_m<1\}\). This audit does not independently re-prove the first-active-band density theorem.

The example \(Z_m=cm\) on positive fourth powers and \(0\) elsewhere has partial sums \(O(X^{5/4})\) and infinitely many linear-size terms, so it correctly shows that the stated \(O(X^{7/4})\) average alone cannot yield pointwise \(o(m)\). It is expressly not claimed to model the actual arithmetic defects.

**Stopping point:** same-pair normalization yields no stronger budget. The result neither establishes a new infinite-order numerator estimate nor rules out an infinite sparse winning subsequence for the original budget.
