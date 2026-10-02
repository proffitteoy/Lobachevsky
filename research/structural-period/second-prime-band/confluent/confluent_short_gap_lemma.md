# Confluent short-gap determinant: exact first Laurent coefficient

## Statement and conventions

Let

\[
 A(x)=\begin{pmatrix}
 0&1&0&0\\
 u(x)&v(x)&1&1\\
 0&0&\rho _1(x)&0\\
 0&0&0&\rho _2(x)
 \end{pmatrix},\qquad \ell=(1,0,0,0),
\]

where the entries are rational functions regular at infinity and

\[
 u(x)=1+O(x^{-1}),\quad
 v(x)=v_0+O(x^{-1}),\quad v_0=\frac{186623}{432},
\]
\[
 \rho_t(x)=\lambda\left(1+\frac{\beta_t}{x}+O(x^{-2})\right),
 \quad \lambda=-\frac{27}{256},\quad \beta_1\ne\beta_2.
\]

Set \(\Phi_0=I\) and \(\Phi_n(x)=A(x+n-1)\cdots A(x)\). For integers
\(1\le a<b<c\le H\), define

\[
 \Delta_{a,b,c}(x)=\det\begin{pmatrix}
 \ell\Phi_0(x)\\ \ell\Phi_{2a}(x)\\
 \ell\Phi_{2b}(x)\\ \ell\Phi_{2c}(x)
 \end{pmatrix}.
\]

The same first-coefficient statement holds for the reversed product convention, or for any fixed finite sequence of additive shifts at each given gap. For the integer degree/height bounds below, the displayed integer shifts are used.

Put

\[
 s_1=432^2,\qquad s_2=432^{-2},\qquad
 s_3=(27/256)^2,
\]

and let \(s_\mu\) denote the ordinary four-variable Schur polynomial for the partition

\[
 \mu=(c-3,b-2,a-1,0).
\]

This is a partition of nonnegative integers, including at the smallest gaps \((a,b,c)=(1,2,3)\). Then

\[
 \boxed{\displaystyle
 \Delta_{a,b,c}(x)=\frac{C_{a,b,c}}x+O(x^{-2}),\qquad
 C_{a,b,c}=\frac{46897456405219363125}{2251799813685248}
 (\beta_2-\beta_1)
 s_\mu(s_2,s_3,s_3,s_1).}
\]

In particular, the limit at infinity is zero, but its first Laurent coefficient is nonzero. For real coefficients, its sign is exactly the sign of \(\beta_2-\beta_1\).

The \(1/x\) terms of \(u,v\), and the individual common part of the \(1/x\) terms of the two \(\rho_t\), do not affect this coefficient. No assumption of four distinct limiting transfer eigenvalues is made.

## 1. The only first-order contribution to the invisible column

Write

\[
 A(x)=A_0+x^{-1}A_1+O(x^{-2}).
\]

For each fixed nonnegative integer \(j\), the same coefficient \(A_1\) occurs in
\(A(x+j)=A_0+x^{-1}A_1+O(x^{-2})\). Consequently

\[
 \Phi_n(x)=A_0^n+x^{-1}
 \sum_{j=0}^{n-1}A_0^{n-1-j}A_1A_0^j+O(x^{-2}). \tag{1}
\]

This formula also shows why reversal of the product convention does not change the answer.

Let \(d=e_4-e_3\). The special form of the coupling gives

\[
 A_0d=\lambda d,\qquad \ell A_0^m d=0\quad(m\ge0).
\]

Thus the third and fourth columns of the limiting observation matrix coincide, and its determinant vanishes. Subtract column 3 from column 4 before expanding the determinant. The new fourth column has constant coefficient zero, so the coefficient of \(x^{-1}\) is obtained using just the zeroth-order first three columns and the first-order fourth column. In particular, first-order changes in those first three columns cannot contribute.

If \(u_1,v_1\) denote the unspecified \(1/x\) coefficients of \(u,v\), then

\[
 A_1d=\lambda(\beta_2 e_4-\beta_1 e_3).
\]

The terms \(u_1,v_1\) do not appear. Define

\[
 g_n(\lambda)=\ell A_0^n e_3=\ell A_0^n e_4.
\]

Using (1), the first-order fourth entry in observation row \(n\) is

\[
 \lambda(\beta_2-\beta_1)
 \sum_{j=0}^{n-1}\lambda^j g_{n-1-j}(\lambda)
 =\lambda(\beta_2-\beta_1)g_n'(\lambda). \tag{2}
\]

For the final equality, regard the common bottom eigenvalue as a variable \(t\); differentiating \(\ell A_0(t)^n e_3\) yields precisely the displayed sum. Alternatively, differentiate the scalar recurrence for \(g_n(t)\) in the next section. This identifies and controls all potentially troublesome \(u,v\) perturbations, rather than discarding them.

## 2. Reduction to an actual confluent alternant

The eigenvalues of the top-left \(2\times2\) block are

\[
 r_+=432,\qquad r_-=-1/432,
 \qquad D=r_+-r_->0.
\]

Let

\[
 P(t)=t^2-v_0t-1=(t-r_+)(t-r_-).
\]

The first two observation columns at the limit are

\[
 f_n=\ell A_0^n e_1=
 \frac{-r_-r_+^n+r_+r_-^n}{D},\qquad
 h_n=\ell A_0^n e_2=\frac{r_+^n-r_-^n}{D}.
\]

The forcing column satisfies

\[
 g_0(t)=g_1(t)=0,\qquad
 g_{n+2}(t)=v_0g_{n+1}(t)+g_n(t)+t^n,
\]

and hence, since \(P(\lambda)\ne0\),

\[
 g_n(t)=\frac{t^n-\frac{t-r_-}{D}r_+^n
                 -\frac{r_+-t}{D}r_-^n}{P(t)}. \tag{3}
\]

The determinant of the change of basis from columns \(r_+^n,r_-^n\) to \(f_n,h_n\) is \(-1/D\). Modulo those two columns, (3) is \(t^n/P(t)\). Modulo those two columns and \(g_n(\lambda)\), equation (2) is

\[
 \frac{\beta_2-\beta_1}{P(\lambda)}\,n\lambda^n.
\]

It follows that

\[
 C_{a,b,c}=
 -\frac{\beta_2-\beta_1}{D P(\lambda)^2}
 \det\big[\,r_+^n,\ r_-^n,\ \lambda^n,\ n\lambda^n\,\big]
 _{n=0,2a,2b,2c}. \tag{4}
\]

All four columns in (4) are needed: the fourth is the confluent column. Passing to even gaps gives

\[
 C_{a,b,c}=-\frac{2(\beta_2-\beta_1)}{D P(\lambda)^2}W,
 \qquad
 W=\det\big[\,s_1^k,s_2^k,s_3^k,k s_3^k\,\big]_{k=0,a,b,c}. \tag{5}
\]

## 3. Strict positivity of the confluent generalized Vandermonde

The relevant nodes obey \(0<s_2<s_3<s_1\). The alternant identity for increasing exponents \(0,a,b,c\) is

\[
 \det[x_j^{k_i}]_{i,j=1}^4
 =\prod_{1\le i<j\le4}(x_j-x_i)\,s_\mu(x_1,x_2,x_3,x_4),
 \qquad (k_1,k_2,k_3,k_4)=(0,a,b,c). \tag{6}
\]

This is an algebraic identity, not a transfer-matrix argument with assumed distinct eigenvalues. Evaluate (6) at \((s_2,s_3,s_3+\varepsilon,s_1)\), divide by \(\varepsilon\), and let \(\varepsilon\to0\). The result is the confluent determinant with columns in the order
\([s_2^k,s_3^k,k s_3^{k-1},s_1^k]\). Therefore, after multiplying its derivative column by \(s_3\) and moving its last column to the first (three transpositions),

\[
 \boxed{\displaystyle
 W=-s_3(s_3-s_2)^2(s_1-s_2)(s_1-s_3)^2
 s_\mu(s_2,s_3,s_3,s_1)<0.} \tag{7}
\]

A Schur polynomial has nonnegative integer coefficients and at least one monomial; consequently it is strictly positive whenever all its arguments are positive. Repetition of the middle argument is harmless. This proves the claimed nonvanishing without importing a distinct-eigenvalue conclusion into the confluent setting.

Combining (5) and (7) gives a positive prefactor times \(\beta_2-\beta_1\). It simplifies using

\[
 (s_1-s_2)/D=r_++r_-=v_0,
\]
\[
 \frac{(s_3-s_2)^2(s_1-s_3)^2}{P(\lambda)^2}
 = (\lambda+r_-)^2(\lambda+r_+)^2.
\]

Thus

\[
 C_{a,b,c}=2(\beta_2-\beta_1)\lambda^2v_0
 (\lambda^2+v_0\lambda-1)^2
 s_\mu(s_2,s_3,s_3,s_1).
\]

Finally,

\[
 \lambda^2+v_0\lambda-1=-3050775/65536,
\]
\[
 2\lambda^2v_0(\lambda^2+v_0\lambda-1)^2
 =46897456405219363125/2251799813685248.
\]

At gaps \((1,2,3)\), \(\mu=0\), so the Schur factor is exactly 1. This is also a useful exact sanity check on the sign and factor 2.

## 4. Integer clearing, exact degree, and coefficient height

Assume now that all transfer entries lie in \(\mathbb Q(x)\), with the transfer functions fixed independently of \(H\). Choose any common denominator \(q(x)\in\mathbb Z[x]\setminus\{0\}\) such that

\[
 N(x)=q(x)A(x)\in M_4(\mathbb Z[x]).
\]

Because every entry has a finite limit at infinity, \(q\) may and will be chosen with
\(d=\deg q\) and \(\deg N_{ij}\le d\). Let \(q_d\ne0\) be its leading coefficient. The distinct \(\beta_t\) force \(d\ge1\). Define

\[
 Q_n(x)=\prod_{j=0}^{n-1}q(x+j),\qquad Q_0=1,
\]
\[
 S=2(a+b+c)\le6H,\qquad
 F_{a,b,c}(x)=Q_{2a}(x)Q_{2b}(x)Q_{2c}(x)\Delta_{a,b,c}(x).
\]

Clearing each observation row separately shows directly that

\[
 F_{a,b,c}(x)\in\mathbb Z[x].
\]

The exact expansion already proved gives

\[
 \boxed{\displaystyle
 \deg F_{a,b,c}=dS-1,\qquad
 [x^{dS-1}]F_{a,b,c}=q_d^{S} C_{a,b,c}\in\mathbb Z\setminus\{0\}.} \tag{8}
\]

Thus degree is \(O(H)\), and the leading nonzero coefficient is certified explicitly. No unspecified lower coefficient or generic-nonvanishing argument is being used.

Here are quantitative bounds that also avoid estimating a large Schur polynomial. In (5), every entry in column 1 has absolute value at most \(s_1^c\), every entry in columns 2 and 3 has absolute value at most 1, and every entry in column 4 has absolute value at most \(c\). The determinant expansion has 24 terms, so

\[
 |W|\le24c\,s_1^c,
\]
\[
 |C_{a,b,c}|\le
 \frac{48|\beta_2-\beta_1|}{D|P(\lambda)|^2}\,c\,432^{2c}.
\]

Writing the fixed prefactor in this bound as \(M\), equation (8) yields

\[
 1\le |[x^{dS-1}]F_{a,b,c}|
 \le M H\,|q_d|^{6H}432^{2H}.
\]

Its logarithmic height is therefore \(O(H+\log H)=O(H)\), with effective constants depending only on the fixed transfer functions. This remains valid when \(q\) is nonminimal or \(F\) has extraneous denominator-clearing factors.

For completeness, the entire cleared polynomial has logarithmic height \(O(H\log H)\). Let \(B\ge1\) bound the coefficient \(\ell^1\)-norms of \(q\) and all \(N_{ij}\). For \(0\le j<2H\),

\[
 \|N_{ij}(x+j)\|_1\le B(1+2H)^d.
\]

A product of \(n\) such four-dimensional matrices has entry norms bounded by
\([4B(1+2H)^d]^n\). The first observation row is \(\ell\), so only six terms occur in its remaining \(3\times3\) determinant expansion. Hence

\[
 \|F_{a,b,c}\|_1\le6[4B(1+2H)^d]^S,
\]

which proves the asserted full-polynomial height bound.

### Qualifications needed for uniformity

- The asymptotic statement is exact for every finite choice of gaps; no uniform remainder estimate for growing \(H\) is needed for the polynomial degree or leading coefficient conclusions.
- The \(O(H)\) constants require the rational transfer functions (and therefore \(\beta_t,q,d,B\)) to be fixed. If these themselves vary in another parameter, their degree and coefficient heights must be included explicitly in the bounds above.
- The integer-clearing assertion presupposes rational coefficients over \(\mathbb Q\). For rational functions over a larger field, the same determinant formula holds, but integer clearing needs the corresponding arithmetic hypotheses.
- Values where any \(q(x+j)=0\) must be excluded when translating a zero or nonzero assertion about \(F(x)\) back to the original transfer determinant.
