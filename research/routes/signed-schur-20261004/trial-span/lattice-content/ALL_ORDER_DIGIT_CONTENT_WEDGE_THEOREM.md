# All-order digit content and a proved trial-lattice enlargement

2026-10-04. Independent verification of the product-polynomial construction and exact content theorem. This is an all-order proof, not an inference from the two permitted diagnostic degrees. It proves a divisor of the saturation index, not the full saturation index.

## 1. Exact nonconstant content of shifted Legendre

For n>=1 set

L_n(t)=P_n(2t-1)=sum_(r=0)^n (-1)^(n+r) binom(n,r)binom(n+r,r)t^r,

and let c_n be the positive gcd of its nonconstant coefficients. Then

**c_n is squarefree, and p divides c_n exactly when every base-p digit of n is either 0 or p-1.**

In particular 2 divides c_n exactly once, and c_n divides n(n+1).

Proof. Write A_r=binom(n,r)binom(n+r,r). If a base-p digit n_i lies in {1,...,p-2}, choose r=p^i. Lucas' coefficient criterion gives p∤binom(n,r), and n+r has no carries in base p, so the factorial valuation formula gives p∤binom(n+r,r). Hence p∤c_n.

Conversely suppose all digits of n are 0 or p-1. For any r>=1, either p divides binom(n,r), or every digit r_i is at most n_i. In the latter case, at the lowest nonzero digit of r we have n_i=p-1, so addition n+r has a carry. Thus p divides binom(n+r,r). Consequently p divides every A_r.

To show the valuation is exactly one, let h be the highest nonzero base-p digit of n and choose r=p^h. The first binomial is a p-adic unit; adding r to n creates exactly one carry, from position h to the previously zero position h+1. Hence v_p(A_r)=1. These statements also apply to p=2. Finally A_1=n(n+1), proving c_n|n(n+1). The only tools used here are the binomial coefficient congruence from the base-p expansion of (1+z)^n, and the factorial valuation identity, equivalently the carry formula.

For the trial column g_0=L_(2K)(-1)-L_(2K)(t), its constant coefficient is an integer linear combination of the nonconstant coefficients. Thus content(g_0)=c_(2K). Since g_0=(1+t)p_0 and 1+t is primitive, content(p_0)=c_(2K) as well.

Write

δ_K=c_(2K)/2 = product of the odd primes p for which all base-p digits of 2K belong to {0,p-1}.

This is an explicit exact formula. In particular δ_K is odd and squarefree.

## 2. The product belongs to the same plus trial span

Put N=2K, t=XY, d=X-Y, u=1-t. The plus polynomials are

P_j=u^(2j) T_(2j)(d/u) P_(N-2j)^(4j,0)(2t-1), 0<=j<=K.

On polynomials in t,d define

L=t(1-t)∂tt -2td∂td +(1-t-d²)∂dd +(1-2t)∂t -2d∂d.

Its highest-degree part acts on homogeneous degree h as -h(h+1). In the coordinates t,z=d/(1-t), it separates as

L=t(1-t)∂tt +(1-2t)∂t +(1-t)^(-1)[(1-z²)∂zz-z∂z].

The Chebyshev and Jacobi equations therefore give L P_j=-N(N+1)P_j. The eigenpolynomials of degree at most N that are even in d have dimension K+1: each homogeneous top part of degree N even in d has a unique lower-degree completion, because the eigenvalues h(h+1), 0<=h<N, differ from N(N+1). The P_j have linearly independent top parts, triangular in the even powers of d. They consequently form a basis of this space.

Now set

F_K(v)=P_K^(-1/2,0)(2v-1),  W_K(X,Y)=F_K(X²)F_K(Y²).

The quadratic transformation is

F_K(v)=(-1)^K P_(2K)(sqrt(1-v)),

so F_K lies in Z[1/2][v], and F_K(0)=(-1)^K.

Under t=XY,d=X-Y, the operator identity is

(X+Y)L = H_X+H_Y,
H_X=X(1-X²)∂XX+(1-2X²)∂X,

with the analogous H_Y. The Jacobi equation gives

H_X F_K(X²)=-N(N+1)X F_K(X²).

It follows that L W_K=-N(N+1)W_K. Furthermore W_K is symmetric in X,Y and is a polynomial of degree at most N in t,d, even in d. Indeed pair X^(2r)Y^(2s) with its transpose and use X²+Y²=d²+2t; the resulting total degree in t,d is at most 2max(r,s)<=2K. Therefore

W_K=sum_(j=0)^K a_j P_j.

All a_j are dyadic rationals. To see this directly, restrict Y=0: P_j(X,0)=T_(2j)(X), so the coefficients a_j are exactly the Chebyshev coefficients of (-1)^K F_K(X²). The change between T_0,T_2,...,T_(2K) and 1,X²,...,X^(2K) is triangular with diagonal powers of two, hence invertible over Z[1/2].

## 3. Exact odd content of F_K and the square gain

The change v↔1-x² is unimodular on even polynomials, and x↔2t-1 is invertible over Z[1/2]. Both preserve the submodule of constants. The quadratic transformation therefore identifies the nonconstant coefficient ideals of F_K and L_(2K) over Z[1/2]. Thus

F_K(v)=(-1)^K+δ_K A_K(v),  A_K in Z[1/2][v], A_K(0)=0.

Let rem_R mean the canonical pure-axis remainder modulo R=1+XY, and set g(P)=rem_R(P)-P. This map annihilates every pure-axis polynomial. Expanding the product shows

W_K=1+(-1)^K δ_K[A_K(X²)+A_K(Y²)]+δ_K² A_K(X²)A_K(Y²),

and consequently

g(W_K)=δ_K² g(A_K(X²)A_K(Y²)) in δ_K² Z[1/2][X,Y].

The trace at Y=0 is congruent to 1 modulo δ_K. Inverting the dyadic Chebyshev change of basis gives

a_0≡1 (mod δ_K), and a_j≡0 (mod δ_K) for j>=1.

In particular a_0 is a unit modulo δ_K² in Z[1/2].

Choose integers u_j, j>=1, satisfying BOTH

u_j ≡ a_j/a_0 (mod δ_K²),  u_j≡0 (mod 2).

Such lifts exist by the Chinese remainder theorem. If δ_K=1, simply choose u_j=0. Then

G_K=g_0+sum_(j=1)^K u_j g_j

has integer coefficients and is divisible by δ_K²: modulo δ_K² it equals a_0^(-1)g(W_K). It is also divisible by 2 because g_0 is even and every u_j is even. Thus

**h_K=[g_0+sum_(j=1)^K u_j g_j]/(2δ_K²) belongs to Z[X,Y].**

Every g_j is divisible by R. As division by R is monic chain division, h_K/R also has integer coefficients. Equivalently the same replacement applies directly to the p_j=g_j/R.

## 4. Exact index of the new lattice and rank

For K>=1 the g_j, 0<=j<=K, are linearly independent. Indeed a relation among them would make a plus eigenpolynomial a pure-axis polynomial B=b_0+sum b_j(X^(2j)+Y^(2j)). In the equation

(H_X+H_Y)B=-N(N+1)(X+Y)B,

the coefficient of X^(2j)Y forces b_j=0 for every j>=1, since the left side is pure-axis. The remaining constant is also zero. Independence of the P_j finishes the argument.

Therefore replacing the first column g_0 by h_K and retaining g_1,...,g_K gives an integer basis of the **same rational span**. The original lattice is contained in this new lattice with exact index

**M_K=2δ_K².**

Consequently M_K divides every full-size coefficient minor of the original columns and divides their saturation index. This does not claim that the new lattice is saturated.

The same theorem holds for the p_j. Abstractly, multiplying every column by the fixed nonzero polynomial A_1=X²-Y² preserves the index, but this does **not** automatically apply to the original minus family: its frozen pure-axis boundary representatives create additional terms.

Precisely, put A_j=X^(2j)-Y^(2j), let the original overall degree be k, and put K=k-1. For j>=1 the original minus correction satisfies

g_j^-=A_1 g_j^(+,K)+λ_j R(t-1)A_(j-1).

This follows from A_1 S_j=A_(j+1)-t² A_(j-1), whereas the frozen minus boundary is A_(j+1)-A_(j-1). For j=0 we separately have g_0^-=A_1 g_0^(+,K); for j=1 the extra term vanishes because A_0=0. For j>=2 it is generally nonzero. Therefore M_(k-1) must not be multiplied in automatically for the original minus family.

There is a safe, weaker combined-family factor. For k>=2, g_0^- has exact content c_(2k-2), since A_1 is primitive. The entire plus family and this nonzero antisymmetric column are linearly independent; extend them to an independent subset of the original integer columns. Apply the plus replacement and divide g_0^- by c_(2k-2). This gives an integer basis of the same selected full rational span, with exact enlargement index M_k c_(2k-2). For k=1 the minus family is zero, and only M_1 applies.

The rational basis change reduces the Gram determinant by M_K²; over the quadratic coefficient field it reduces its norm by M_K⁴. This statement is exact, but by itself does not establish a new quadratic asymptotic saving: δ_K divides K(2K+1), hence log M_K=O(log(K+1)).

## 5. The permitted diagnostics

For K=1, c_2=6 and δ_1=3, hence M_1=18, matching the supplied exact saturation index. The product coefficients are (a_0,a_1)=(1,-3)/4. One possible even lift is u_1=6 modulo 9, yielding (p_0+6p_1)/18=1.

For K=2, c_4=10 and δ_2=5, hence M_2=50. The product coefficients are (9,-20,35)/64. Even lifts u_1=20 and u_2=40 work modulo 25. This proves index 50, while the supplied saturation index is 100; the remaining factor 2 is deliberately not claimed by this theorem.

No new degrees, prime scans, or large matrices were used.
