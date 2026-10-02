# Independent audit: odd semiprime even-order injectivity

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

Date: 2026-10-02 UTC

## Verdict

**PASS. No mathematical defect or correction was found.** The proof establishes rational injectivity of the stated actual local coefficient for

\[
M=pr\quad\text{and}\quad M=2pr,
\]

where \(p,r\) are distinct odd primes and at least one of \(\operatorname{ord}_p(r)\), \(\operatorname{ord}_r(p)\) is even. The quadratic-reciprocity corollary for two primes congruent to \(3\pmod4\) is valid. The proof works without an exceptional small-prime case, including \(p=3\) and \(p=5\).

This is a uniform local-coefficient theorem. It does not prove the original Milnor/Clausen/Lobachevsky independence conjecture, compute a global connection coefficient, or imply any CDT statement. Higher prime exponents and pairs with both orders odd are outside this theorem. The proof uses the accepted cotangent-kernel and doubling results; their precise role is checked below.

An optional strengthening of the determinant computation is

\[
\det_{\mathbb F_p}(rA_{rr}-\sigma_r)=
\begin{cases}
2^{(p-1)/d}&d=\operatorname{ord}_p(r)\text{ even},\\
0&d\text{ odd}.
\end{cases}
\]

Thus this particular reduction modulo \(p\) works exactly when that order is even. Failure of this modular certificate is not singularity over \(\mathbb Q\).

## 1. Sources and independence

Read without modifying the three frozen files in `../lobachevsky-odd-pq-coupling-20261002`:

- `EVEN_ORDER_SQUAREFREE_THEOREM.md`, SHA-256 `7d2240dca9819bce9bef903636b567c77e65c544b1cfeac1aa4d931968ac3c13`
- `check_modular_face_determinant.py`, SHA-256 `c3791b649e00cf04fab3a5692fbfff83dd1f2a91ebcd07dd1b3b00576c33ccad`
- `modular-face-check-results.json`, SHA-256 `cbf921e72ed5ed0f663219feb5abf8ad9d86e52426453aaf8257614d426a43f7`

All three supplied hashes match before and after the independent checks. The canonical coupling note in that directory was also read. For the accepted inputs, this audit read `FULL_DISTRIBUTION_KERNEL.md` and `UNIFORM_FAMILIES_AND_OBSTRUCTION.md` in `../../leading-coefficient-cotangent-20261002/lobachevsky-cotangent-uniform-families-20261002`, and the preceding cotangent/prime-power independent audit.

The new checker `independent_checks.py` neither imports nor executes the author's checker. In particular it constructs \(W_s\) by monic integer polynomial division, forms cyclic convolution kernels before extracting face entries, verifies complete polynomial-basis similarity rather than just determinants, and independently checks the actual trigonometric coefficient by its original finite-sum polynomial. 

## 2. The accepted reduction really is the actual coefficient

For odd \(N\), the cited exact reduction identifies the rational kernel of the admitted scalar local coefficient with

\[
\pi_U R_N B_N Q=0,
\qquad R_N=\prod_{\ell\mid N}(I-P_\ell/\ell)^{-1},
\quad (P_\ell f)(j)=f(\ell j),
\]

where \(Q\) is odd and supported on units. The admitted upper-half rational coordinates map bijectively to this odd unit space by multiplication of the index by \(2\) and odd extension. The additive symbol is exactly

\[
w(X)=X^{-5}(X^2-1)^4(X^2+1)
=X^5-3X^3+2X+2X^{-1}-3X^{-3}+X^{-5}.
\]

The half-grid removal uses the invertible characteristic-zero Galois operator \(2I-\sigma_{2^{-1}}\). The complete cotangent kernel uses all prime factors and primitive cotangent independence, itself a consequence of classical Dirichlet \(L(1,\chi)\ne0\). These are established inputs, not a new normal-basis assumption about primitive roots of unity. The proof retains both \(p\)- and \(r\)-distribution factors throughout.

The only zeros of \(w\) are \(1,-1,i,-i\). On a cyclic group of odd order the only possible zero mode is the constant mode, absent from the odd subspace. Therefore \(B_N,B_p,B_r\) are all invertible over \(\mathbb Q\), including for primes \(3\) and \(5\).

The exact tests additionally expand the ORIGINAL sine-product polynomial, independently of this reduction, at 16 moduli. They corroborate the input normalization and support conventions without being substituted for the uniform accepted reduction.

## 3. Exact coupled faces and the resolvent

Set \(H=B_NQ\) and \(f=R_NH\). For \(N=pr\), vanishing on units leaves only the two faces, and oddness kills their sole intersection, the origin. Thus uniquely

\[
f=i_pF_p+i_rF_r,
\quad F_p(a)=f(pa),\quad F_r(b)=f(rb).
\]

The four pullback identities are

\[
P_p i_pF_p=L_rF_p,\qquad P_r i_rF_r=L_pF_r,
\qquad P_p i_rF_r=P_r i_pF_p=0.
\]

For example, \((P_p i_rF_r)(j)\) can be nonzero only if \(r\mid j\), where its argument in \(F_r\) is \(pj/r\equiv0\pmod p\). That value is zero by oddness. Similarly \(P_{pr}f\) is the constant value \(f(0)=0\). Hence direct expansion yields exactly

\[
H=i_pF_p+i_rF_r-p^{-1}L_rF_p-r^{-1}L_pF_r.
\]

There is no omitted mixed face or independent arbitrary defect. The canonical CRT note is compatible with this parameterization after its indicated invertible face rescalings. This step genuinely uses the squarefree, two-prime hypothesis.

## 4. Cancellation before any modular reduction

For odd \(s\), polynomial factorization gives

\[
W_s(X)=\frac{w(X^s)}{w(X)}
=X^{-5(s-1)}S_s(X^2)^3S_s(X^4).
\]

This is an integral symmetric Laurent polynomial. Its total mass is \(s^4\); its support consists of even exponents between \(-5(s-1)\) and \(5(s-1)\). The formula follows from the geometric-sum identity; no evaluation or division at a root is involved in forming it.

Insertion satisfies \(i_pB_r=w(E_N^p)i_p\), hence

\[
B_NW_p(E_N)i_p=i_pB_r.
\]

Periodic lifting commutes with \(B\). With \(G_p=B_r^{-1}F_p\) and \(G_r=B_p^{-1}F_r\), these characteristic-zero identities yield

\[
Q=W_p(E_N)i_pG_p+W_r(E_N)i_rG_r
-p^{-1}L_rG_p-r^{-1}L_pG_r.
\]

The only inverses of \(B\) occur here over \(\mathbb Q\). The subsequent matrix is formed from integer stencils and permutations; no inverse of \(B_p\), \(B_r\), or \(B_N\) is ever taken over \(\mathbb F_p\). This distinction is essential, and the proof observes it correctly.

## 5. Integral matrix and block reduction

On the \(p\)-face \(j=pa\), the lift \(L_rG_p\) is \(G_p(pa)=\sigma_pG_p(a)\). The other lift is \(G_r(0)=0\). Multiplication of that equation by \(p\), and of the analogous \(r\)-face equation by \(r\), gives

\[
C=
\begin{pmatrix}
pA_{pp}-\sigma_p&pA_{pr}\\
rA_{rp}&rA_{rr}-\sigma_r
\end{pmatrix}.
\]

The standard odd delta bases are integral, so every displayed block has integer entries. Modulo \(p\), the top right vanishes, while the top left is the actual signed permutation \(-\sigma_p\). Multiplication by \(p\) permutes the signed nonzero residue pairs modulo \(r\), since \(p\ne r\); its determinant is \(\pm1\), also in characteristic \(p\). Consequently

\[
\det(C)\equiv\det(-\sigma_p)\det(rA_{rr}-\sigma_r)\pmod p.
\]

No assertion about the lower-left block is needed. A nonzero determinant modulo \(p\) proves that the integer determinant is nonzero, hence that \(C\) is invertible over \(\mathbb Q\). There is no need to reduce a rational kernel vector whose denominators might involve \(p\).

## 6. Convolution mass and valid polynomial filtration

Write \(W_r=\sum_s c_sX^s\). Restriction to the \(r\)-face after insertion at that face keeps precisely \(r\mid s\); its shift is \(s/r\pmod p\). This remains true under cyclic wrap-around because \(N=pr\) is divisible by \(r\). Thus \(A_{rr}\) is symmetric cyclic convolution on \(\mathbb Z/p\mathbb Z\).

Every nonidentity \(r\)-th root \(z\) has \(z^2\ne1\), so \(S_r(z^2)=0\). Together with \(W_r(1)=r^4\), root-of-unity inversion over characteristic zero gives mass \(r^3\) in each exponent class modulo \(r\). In particular

\[
\sum_{r\mid s}c_s=r^3.
\]

This is an exact integer identity. Its proof does not divide by \(r\) in characteristic \(r\), or by \(p\) in characteristic \(p\).

Every function \(\mathbb F_p\to\mathbb F_p\) has a unique interpolating polynomial of degree at most \(p-1\). If the function is odd, \(F(-x)+F(x)\) is a degree-at-most-\(p-1\) polynomial vanishing at all \(p\) points, hence identically zero. Since \(p\) is odd, its even coefficients vanish. Thus the odd functions have the basis

\[
x,x^3,\ldots,x^{p-2}.
\]

A symmetric convolution preserves oddness. Translating a degree-\(j\) polynomial preserves degree and its leading coefficient; summing the weighted translates multiplies that coefficient by the convolution mass. Therefore \(rA_{rr}\) preserves the odd-degree filtration and has diagonal \(r\cdot r^3=r^4\). No quotient of polynomials of degree \(\ge p\), factorial division, or distinctness of eigenvalues is required. The permutation is diagonal in the same basis:

\[
\sigma_r x^j=(rx)^j=r^jx^j.
\]

The exact characteristic-\(p\) determinant is consequently

\[
\prod_{j=1,3,\ldots,p-2}(r^4-r^j).
\]

If \(d=\operatorname{ord}_p(r)\) is even, vanishing of a factor would require \(d\mid(4-j)\), impossible because \(4-j\) is odd. This also covers negative \(4-j\). For \(p=3\) the basis is just \(x\); in the covered residue class the determinant is \(2\pmod3\). For \(p=5\) the basis is \(x,x^3\); there is again no special case.

For the optional closed form, when \(d\) is even the multiset of \(r^j\) with odd \(1\le j\le p-2\) consists of the roots of \(t^{d/2}+1\), each repeated \((p-1)/d\) times. Evaluating at \(t=r^4\) gives \(2^{(p-1)/d}\). When \(d\) is odd, these odd powers run through the entire order-\(d\) subgroup, each repeated \((p-1)/(2d)\) times; \(r^4\) belongs to that subgroup, so the product is zero. This additionally justifies the source checker's stronger `if and only if` test.

## 7. Conclusion, doubling, and reciprocity

Nonsingularity of \(C\) forces both \(G\)'s to vanish, then both \(F\)'s, then \(f,H,Q\). The input bijection gives zero admitted rational coefficients. Exchanging the primes supplies the alternate even-order hypothesis.

The accepted doubling argument is applicable to every odd \(m\): averaging the original polynomial at \(\zeta_{4m}\) under the Galois automorphism \(\zeta\mapsto-\zeta\) retains precisely even summation indices and produces the \(m\)-level polynomial. The odd upper-half units modulo \(2m\) give a signed bijection with primitive pairs modulo \(m\). Thus injectivity at \(m=pr\) implies injectivity at \(2pr\); no additional hypothesis is introduced.

If a Legendre symbol is \(-1\), Euler's criterion makes the corresponding multiplicative order even. For distinct \(p,r\equiv3\pmod4\), quadratic reciprocity says \((r/p)(p/r)=-1\), so exactly one is \(-1\). This proves the stated infinite-family corollary. Both-order-odd examples \((3,13),(5,11),(7,37)\) are correctly outside the certificate. Their exclusion is not a counterexample claim.

## 8. Independent exact regression results

Run:

```text
python independent_checks.py
```

Machine-readable results are in `independent-results.json`. All arithmetic is exact.

- **164 oriented prime pairs:** every ordered distinct pair among primes \(3\) through \(43\), plus \((3,101),(101,3),(5,103),(103,5),(47,53),(53,47),(97,101),(101,97)\). Integer quotient stencils, all residue-class masses, full block determinant formulas, signed permutation blocks, monomial evaluation-basis invertibility, full triangularized matrices, diagonal entries, and the closed determinant formula pass
- **8 exact rational full-resolvent/face tests:** \((3,5),(5,3),(3,7),(7,3),(3,13),(5,7),(5,11),(7,11)\). Direct rational inverses verify the complete resolvent; exact matrix multiplication verifies both cross-term vanishings, both lifts, the cancelled Green identities, and the entire integral coupled matrix. The actual primitive operator also has full rational rank in every tested pair
- **16 ORIGINAL-coefficient tests:** \(M=15,21,33,35,39,55,65,77\) and their doubles \(30,42,66,70,78,110,130,154\). Direct binomial expansion of the original sine-product polynomial modulo \(\Phi_{2M}\) gives full rational column rank, with no cotangent evaluation, resolvent, or coupled-face construction used in this test
- All three source hashes remain unchanged

The finite ranks at uncovered \(M=39,55\) and their doubles are useful regression examples only. They do not extend the uniform theorem to all odd-order pairs. The uniform PASS rests on Sections 2–7 above, not extrapolation from these computations.
