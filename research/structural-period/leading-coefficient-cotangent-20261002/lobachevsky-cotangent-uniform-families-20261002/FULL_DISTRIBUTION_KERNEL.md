# Complete rational cotangent-distribution kernel

2026-10-02. This is an all-modulus exact reformulation, not an all-modulus injectivity proof. It retains distribution terms from every prime divisor, so the prime-power fiber argument is not silently transplanted to mixed moduli.

## Theorem

Let N>=3 and let V_N^- be the Q-vector space of odd functions f on Z/NZ. Thus f(-a)=-f(a), and f(0)=0; if N is even also f(N/2)=0. Put D_N(a)=cot(pi*a/N) for a not zero modulo N and D_N(0)=0. For each prime p dividing N define

(P_p f)(a)=f(pa),

and the rational operator

R_N = product_{p|N} (I-P_p/p)^(-1).                    (1)

The factors commute and are invertible over Q. Let U_N^- be the subspace of V_N^- consisting of functions supported on units. Let pi_U be restriction to units, followed by extension by zero.

Then the exact equality of rational kernels is

sum_{a mod N} f(a)D_N(a)=0
       if and only if
pi_U R_N f=0.                                         (2)

In particular this gives all rational odd cotangent relations, not just a sufficient collection of distribution identities.

## Proof

Each P_p is a rational endomorphism of V_N^- and has operator norm at most one for the sup norm. Therefore I-P_p/p is invertible; its inverse is the norm-convergent Neumann series. Since its matrix is rational, the inverse is rational. Distinct P_p commute because multiplication of residue classes does. Consequently

(R_N f)(a)=sum_{m in S_N} f(ma)/m,                     (3)

where S_N is the multiplicative semigroup of positive integers all of whose prime factors divide N. This series is absolutely convergent, because f is bounded and

sum_{m in S_N}1/m=product_{p|N}(1-1/p)^(-1)<infinity.

For real s>1 define H_s(a)=sum_{m in S_N}f(ma)/m^s. Every positive integer factors uniquely as m*u with m in S_N and gcd(u,N)=1. Absolute convergence therefore gives

L(s,f)=sum_{n>=1}f(n)/n^s
      =sum_{u>=1,gcd(u,N)=1}H_s(u)/u^s
      =L(s,pi_U H_s).                                 (4)

The functions f and pi_U H_s are odd periodic functions and hence have mean zero. Expressing their Dirichlet series as finite sums of paired residue-class series shows that these L-functions are continuous at s=1. More explicitly, the basis series for a pair of residues a,-a is

sum_{k>=0}[(kN+a)^(-s)-(kN+N-a)^(-s)],

uniformly convergent in a real neighborhood of 1. The finitely many coefficients H_s(a) converge to H_1(a)=R_N f(a) by dominated convergence in (3). Taking s down to 1 in (4) yields

L(1,f)=L(1,pi_U R_N f).                               (5)

For an odd periodic g, the elementary paired cotangent expansion gives

L(1,g)=pi/(2N) sum_{a mod N}g(a)D_N(a).                (6)

Combining (5) and (6), the left side of (2) vanishes if and only if the cotangent combination with rational, odd, unit-supported coefficients pi_U R_N f vanishes. Primitive cotangent independence, proved or referenced in the companion family note, makes that equivalent to pi_U R_N f=0. This proves (2).

## Consequences for the present coefficient

### Odd M

Let B be the symmetric additive stencil

B=2(E+E^-1)-3(E^3+E^-3)+(E^5+E^-5).

The exact half-grid removal in `UNIFORM_FAMILIES_AND_OBSTRUCTION.md` shows that the actual problem is equivalent to injectivity of the explicit rational square matrix

K_M = pi_U R_M B iota_U : U_M^- -> U_M^-,              (7)

where iota_U extends a unit-supported function by zero. The input coordinates correspond to the admitted q_a by multiplication of the index by 2 and odd extension; both operations are invertible.

Thus (7), with every prime p|M present in R_M, is a finite exact rational formulation of the remaining all-odd-M question. It is not claimed that K_M is positive, symmetric, or uniformly nonsingular. The independent additive-stencil invertibility of B does not prove those properties.

For M=p^k, formula (3) truncates on units to

(R_M h)(u)=sum_{v=0}^{k-1}p^(-v)h(p^v u),

because h(0)=0. This recovers the fiber-constant formula used in the prime-power proof. For mixed M, the other P_l factors must remain: deleting them changes the condition.

### Every M, with no half-grid reduction

Set N=2M and let Q be the even-index odd function whose Laurent polynomial is

Q(X)=sum_{a in A_M}q_a(X^(2a)-X^(-2a)).

Let H=wQ in Q[X,X^-1]/(X^N-1), with

w(X)=X^-5(X^2-1)^4(X^2+1).

The cotangent identity gives

sum_{j mod N} H_j D_N(j)=64 T_M(q).

Consequently, for every M>=3,

T_M(q)=0 if and only if pi_U R_(2M)(wQ)=0.             (8)

This provides an explicit all-M rational operator for checking or studying the criterion. H has only odd-index coefficients. Multiplication by any odd prime preserves that property, while P_2 H=0. Thus the p=2 factor of R_(2M) acts trivially on H and may be omitted in (8). All odd-prime factors must still be retained.

## Scope

Equations (2), (7), and (8) are proved uniformly. They are equivalent kernel characterizations, not proofs that the relevant matrices are nonsingular at all mixed moduli. The local d=2 nonvanishing theorem currently obtained here covers odd prime powers, their doubles, and powers of two. It has no automatic implication for cross-saddle connection coefficients, the original independence conjecture, or CDT arithmetic costs. No physical Xi relation is used.

## Concrete failure of the naive mixed-prime fiber extension

At N=45 the fivefold distribution identity is

D_45(1)+D_45(10)+D_45(19)+D_45(28)+D_45(37)-5D_45(5)=0. (9)

Let f be the odd extension of the displayed coefficient vector: start with coefficients +1 at 1,10,19,28,37 and -5 at 5, then subtract its reflection a->-a. It is a rational odd cotangent relation. However its unit coefficients are not constant on fibers modulo 45/3=15:

f(1)=1, f(16)=0, f(31)=0.

All three indices are units modulo 45. Therefore the prime-power implication “cotangent relation => unit coefficients constant modulo N/p” is false already for N=45 and p=3, even though p² divides N. The missing fivefold distribution contribution is exactly the issue. This is an exact counterexample to that attempted lemma, not a counterexample to the actual sin^4-weighted coefficient.

## A uniform obstruction to extending principal-unit-block invertibility

Even the principal-block lemma used in the prime-power proof does not survive all mixed moduli. The following is a formal Laurent-polynomial identity, with no modular reduction or numerical approximation:

Q(X)=4(X²-X^(-2))+5(X⁴-X^(-4)),

w(X)Q(X)=14(X³-X^(-3))-2(X⁵-X^(-5))
          -11(X⁷-X^(-7))+5(X⁹-X^(-9)).                (10)

For every odd M divisible by 105, Q is a nonzero odd vector supported on units, while wQ is supported entirely on nonunits. Therefore

pi_U B iota_U

is singular for every such M. This is a uniform exact counterexample to extending the prime-power principal-unit-block invertibility lemma to arbitrary odd M.

It does not give a relation for the actual coefficient. The correct operator is pi_U R_M B iota_U, and the nonunit components in (10) contribute through R_M. At M=105 the corresponding cotangent combination is exactly checked to be nonzero. Thus omitting R_M would produce a spurious kernel.
