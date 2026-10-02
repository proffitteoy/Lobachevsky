# Uniform cotangent reduction, prime and dyadic families, and the remaining composite obstruction

2026-10-02. Local mathematical result. This concerns only rational nonvanishing of the accepted original-approach d=2 coefficient. It does not prove the original Clausen/Lobachevsky independence problem, any connection coefficient, or a positive CDT margin. No physical relation Xi_id(q)=0 is used or transported.

## 1. Quantity and exact cotangent reduction

For M>=3 let A_M={a:1<=a<M/2, gcd(a,M)=1}, and let

T_M(q)=sum_{a in A_M}q_a sum_{r=1}^{M-1}sin(2*pi*a*r/M) sin(pi*r/M)^4 cos(pi*r/M).

The accepted S(M,q) is T_M(q)/sin(2*pi/M), a nonzero scalar multiple. Hence their rational kernels coincide.

For odd j, including negative j,

sum_{r=1}^{M-1}sin(j*pi*r/M)=cot(j*pi/(2*M)).

This follows by a finite geometric sum: for x=exp(j*pi*i/M), x^M=-1, sum_{r=1}^{M-1}x^r=(1+x)/(1-x)=i*cot(j*pi/(2*M)). There is no pole because j is odd. Also

sin(theta)^4 cos(theta)=(2cos(theta)-3cos(3theta)+cos(5theta))/16.

Writing C_M(j)=cot(j*pi/(2*M)), one obtains

32 T_M(e_a)=2[C_M(2a+1)+C_M(2a-1)]
             -3[C_M(2a+3)+C_M(2a-3)]
              +[C_M(2a+5)+C_M(2a-5)].                 (1)

Thus the relevant symmetric additive stencil has Laurent symbol

w(X)=2(X+X^-1)-3(X^3+X^-3)+(X^5+X^-5)
    =X^-5 (X^2-1)^4 (X^2+1).                         (2)

All its complex zeros are 1,-1,i,-i.

## 2. Classical cotangent independence: exactly the theorem used

For n>=3, the numbers cot(pi*u/n), 1<=u<n/2, gcd(u,n)=1, are linearly independent over Q. This is the k=1 case of the Chowla–Okada–Wang theorem; it does not assert independence of primitive powers of a root of unity.

Primary sources verified online:

- Tadashige Okada, *On an extension of a theorem of S. Chowla*, Acta Arithmetica 38 (1981), 341–345, DOI 10.4064/aa-38-4-341-345. Publisher record: https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/38/44/103051/on-an-extension-of-a-theorem-of-s-chowla
- Kai Wang, *On a theorem of S. Chowla*, Journal of Number Theory 15 (1982), 1–4, DOI 10.1016/0022-314X(82)90078-6. Publisher: https://www.sciencedirect.com/science/article/pii/0022314X82900786 ; author-uploaded text: https://www.researchgate.net/publication/289996607_On_a_Theorem_of_S_Chowla

For completeness, its k=1 proof uses only standard Dirichlet L(1,chi) nonvanishing. Put zeta=exp(2*pi*i/n). The element i*cot(pi*u/n)=-(zeta^u+1)/(zeta^u-1) lies in the anti-real subspace K^- of K=Q(zeta), of Q-dimension phi(n)/2. Its Galois conjugates are indexed by the units. For every odd Dirichlet character chi modulo n, the character resolvent is a nonzero constant times

sum_{u mod n}chi(u)cot(pi*u/n)=(2n/pi)L(1,chi),

as follows by pairing residue classes u and -u in the Dirichlet series. The L-value is nonzero, including for imprimitive chi. Character diagonalization therefore shows that the conjugates span K^- and gives the stated independence. This is a basis theorem about cotangents, with its hypotheses verified; it is not a roots-of-unity normal-basis assumption.

## 3. Odd M: an invertible field operator removes the half-grid

For odd M set D_M(j)=cot(pi*j/M) for j not 0 modulo M, and D_M(0)=0. Let k be the inverse of 2 modulo M. The elementary half-angle identity gives, for odd j,

C_M(j)=2D_M(j)-D_M(k*j).                               (3)

This also holds when j is 0 modulo M, since then C_M(j)=cot(odd*pi/2)=0. For rigor with fields, apply (3) to i*C and i*D. On Q(zeta_M)^-, the map D_M(j)->D_M(k*j) is the restriction of the finite-order Galois automorphism sigma_k. Thus 2I-sigma_k is invertible: its eigenvalues have the form 2-omega with |omega|=1.

Consequently, T_M(q)=0 is equivalent to

sum_a q_a [2(D_M(2a+1)+D_M(2a-1))
             -3(D_M(2a+3)+D_M(2a-3))
              +(D_M(2a+5)+D_M(2a-5))]=0.             (4)

Work in V_M^-={f in Q[Z/MZ]: f(-u)=-f(u)}. The stencil operator B with symbol w preserves V_M^- and is invertible there for every odd M. Indeed cyclic shifts diagonalize over C; (2) has no nontrivial odd-order root of unity as a zero, and the only remaining zero, 1, belongs to the constant rather than odd subspace.

## 4. Uniform theorem for every odd prime M

For M=p odd prime, the cotangent map

A_p: V_p^- -> Q(zeta_p)^-, f -> sum_u f(u) i*D_p(u)

is an isomorphism by Section 2. The polynomial Q(X)=sum_a q_a(X^(2a)-X^(-2a)) is an arbitrary odd vector, because multiplication by 2 permutes the nonzero residues modulo p. The left side of (4) is A_p(BQ)/(2i). Hence a relation implies BQ=0 and then Q=0, so q=0.

**Therefore the accepted d=2 leading coefficient is nonzero for every nonzero admitted rational q and every odd prime M.**

## 5. Uniform theorem for every power of two M>=4

Let M=2^k, k>=2, n=2M, and use Q(X)=sum_a q_a(X^(2a)-X^(-2a)) in Q[X,X^-1]/(X^n-1). Q is even-exponent and anti-invariant under X->X^-1. Therefore H=wQ is odd-exponent and anti-invariant. Every odd exponent is primitive modulo n. By Section 2, the cotangent evaluation

H -> sum_{j mod n} H_j i*cot(pi*j/n)

is injective on the space of such H. Equation (1) identifies this evaluation with 64i*T_M(q). Thus T_M(q)=0 implies wQ=0 in the cyclic group algebra.

Evaluate at every n-th root x of unity. Unless x is 1,-1,i,-i, equation (2) gives Q(x)=0. At each of the four exceptional roots, x^2 is 1 or -1, so x^(2a)=x^(-2a) term by term and Q(x)=0 as well. Hence Q vanishes at all n distinct roots of X^n-1, so Q=0 in the group algebra and q=0.

In fact this proof proves independence even if all upper-half a are admitted, not only those coprime to M.

## 6. Doubling an odd modulus preserves injectivity

Let m>=3 be odd, M=2m. Write the accepted Laurent polynomial

P_M(q;X)=sum_{r=1}^{M-1} sum_a q_a
 (X^(2ar)-X^(-2ar))(X^r-X^(-r))^4(X^r+X^(-r)).

At zeta=exp(pi*i/M), P_M(q;zeta)=64i*T_M(q). Since M is even, tau:zeta->-zeta is a Galois automorphism of Q(zeta). Every monomial in the r-th summand has parity r. Therefore

(P_M(q;zeta)+tau(P_M(q;zeta)))/2
  =sum_{r even} (the original r-th summand)
  =P_m(q';zeta^2).                                      (5)

Here q' is obtained from the original admitted indices a odd with 1<=a<m by reducing modulo m and replacing a by m-a with a minus sign when needed. These a give exactly one signed representative of each pair {u,-u} in (Z/mZ)^*: one of u and m-u is odd and the other even. Thus q->q' is a signed bijection.

If T_{2m}(q)=0, then (5) gives T_m(q')=0. If injectivity holds for m, it forces q'=0 and therefore q=0.

**In particular every M=2p with p odd prime is covered, and any future odd-modulus theorem automatically covers its double.** The separate prime-power proof in ../lobachevsky-cotangent-primepower-20261002/ extends this to M=p^e and M=2p^e for every odd prime p and every e>=1.

## 7. The precise remaining odd-composite obstruction

For odd M let U_M^- be the odd vectors supported on units modulo M. Section 2 makes A_M|U_M^- an isomorphism. Let R_M=ker(A_M) inside V_M^-; its dimension is

(M-1-phi(M))/2.

The reduction in Section 3 proves the exact equivalence

T_M is injective on admitted primitive q
  <=> B(U_M^-) intersects R_M only at 0.                 (6)

The factor 2 in exponents merely permutes U_M^-. Full-space invertibility of B proves no such transversality by itself. Cotangent distribution supplies nonzero R_M whenever M is composite; for example at M=9,

D_9(1)+D_9(4)-D_9(2)-3D_9(3)=0.

Thus no proof may silently replace A_M by an isomorphism on the full odd cyclic space. The prime proof does not extend that way, and primitive roots of unity need not constitute a rational normal basis at composite M.

This note and its companion prime-power argument do not establish (6) for odd M with two or more distinct prime factors. They do not establish general M divisible by 4 with an odd prime factor, either. No counterexample to the actual sin^4-weighted problem is asserted. This is a rigorous uniform-family result and an explicit algebraic obstruction for the unresolved cases, not an all-M theorem.
