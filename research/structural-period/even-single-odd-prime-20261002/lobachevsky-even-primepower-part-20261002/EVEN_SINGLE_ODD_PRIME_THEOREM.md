# Actual coefficient injectivity when there is at most one odd prime divisor

2026-10-02. Uniform local theorem, accepted by the independent audit. The only object considered is the original-approach d=2 leading coefficient, not the original Milnor/Lobachevsky conjecture, global connection coefficients, or CDT costs. No physical Xi relation is assumed or transported.

## Theorem

Let p be an odd prime, e>=1, k>=1, and M=2^e p^k. For

A_M={a:1<=a<M/2, gcd(a,M)=1},

put

T_M(q)=sum_{a in A_M}q_a sum_{r=1}^{M-1}
        sin(2*pi*a*r/M) sin(pi*r/M)^4 cos(pi*r/M).

Then T_M(q)=0 for rational q implies q=0.

Together with the audited odd-prime-power and dyadic results, this proves injectivity for every M>=3 having at most one distinct odd prime divisor. In particular the new cases include 4p^k, 8p^k, and all higher dyadic multiples. Moduli with two or more distinct odd prime divisors remain outside this theorem.

The accepted coefficient is

B_2(0)=[8 sqrt(2) M^4/(3*pi^4 sin(2*pi/M))] T_M(q),

so it is nonzero for every nonzero admitted rational q in these families.

## 1. Accepted inputs and exact coefficient model

We use the audited elementary cotangent reduction and complete rational distribution kernel from:

- `../../leading-coefficient-cotangent-20261002/lobachevsky-cotangent-uniform-families-20261002/FULL_DISTRIBUTION_KERNEL.md`
- `../../leading-coefficient-cotangent-20261002/lobachevsky-cotangent-primepower-independent-audit-20261002/AUDIT.md`

For N=2M, write D_N(j)=cot(pi*j/N) when j is nonzero modulo N, and D_N(0)=0. If f is rational and odd on Z/NZ, then

sum_j f(j)D_N(j)=0  iff  (R_N f)(u)=0 for all units u,

where

R_N=product_{ell|N, ell prime}(I-P_ell/ell)^(-1),
(P_ell f)(u)=f(ell*u).

These rational operators include every prime divisor. The theorem follows from smooth-part factorization of the Dirichlet series and classical primitive cotangent independence. No root-of-unity normal-basis assumption is used.

In Q[X,X^(-1)]/(X^N-1), put

Q(X)=sum_{a in A_M}q_a(X^(2a)-X^(-2a)),

w(X)=2(X+X^(-1))-3(X^3+X^(-3))+(X^5+X^(-5)),
H(X)=w(X)Q(X).

The exact identity is

sum_{j mod N}H_j D_N(j)=64 T_M(q).                    (1)

Q is odd under j->-j. Since every admitted a is odd, Q is supported only on indices j=2 mod4. It vanishes whenever p divides j. H is odd and supported only on odd indices.

## 2. The two-channel stencil

Write N=4m, where m=2^(e-1)p^k, and let q(b)=Q_(4b+2) for b in Z/mZ. Define

H_1(b)=H_(4b+1),   H_3(b)=H_(4b+3),
E q(b)=q(b+1).

A direct coefficient calculation gives

H_1=(E+2-3E^(-1))q,
H_3=(-3E+2+E^(-1))q.                                 (2)

Equivalently, for d(b)=q(b)-q(b-1),

H_1(b)=d(b+1)+3d(b),
H_3(b)=-3d(b+1)-d(b).                                (3)

The two channels satisfy the range identity

(3E+1)H_1+(E+3)H_3=0.                               (4)

This follows either directly or by factoring the operators in (2) as

E^(-1)(E-1)(E+3),   -E^(-1)(E-1)(3E+1).

Unlike the singular square principal-unit block at mixed odd moduli, (2) gives two output channels for one input channel.

## 3. A rectangular uniqueness lemma

Let m be any multiple of an odd prime p. Suppose q is any complex function on Z/mZ, and form H_1,H_3 by (2). Assume

H_1(b)=0 whenever p does not divide 4b+1,
H_3(b)=0 whenever p does not divide 4b+3.              (5)

Then q is constant.

Proof. Put alpha=-1/4 and beta=-3/4 in F_p. At every b whose residue is neither alpha nor beta, both equations in (3) vanish, and hence d(b)=d(b+1)=0.

For p>=5 the two bad classes alpha,beta are not adjacent: alpha-beta=1/2 is neither 1 nor -1 modulo p. Thus, for each b, at least one of b or b-1 is good, giving d(b)=0.

For p=3, alpha=2,beta=0, so the good class b=1 gives d(3t+1)=d(3t+2)=0. At b=3t, the first equation in (5) is available and gives d(3t+1)+3d(3t)=0. Thus d(3t)=0 as well. In all cases d=0 and q is constant. This proves the lemma.

The lemma requires no primitive support or oddness hypothesis on q. If q has sum zero, the constant is zero.

## 4. The corrected distribution condition and prime-power descent

Because H has only odd-index support, P_2 H=0. Its distribution condition therefore reduces legitimately to

(R_p H)(u)=0 for every odd u with p not dividing u,
R_p=(I-P_p/p)^(-1).

Thus on those units,

H(u)=-sum_{v>=1} p^(-v) H(p^v u).                    (6)

The right side is rational, odd, and periodic modulo L=N/p: multiplication of a shift by L by p^v is a multiple of N. Define the resulting L-periodic function F on all indices by the right side of (6). It has only odd-index support. Then

H=F+G,                                               (7)

where G has support only on odd multiples of p. No prime divisor has been omitted: 2 acts trivially on H, and p is the only odd prime in N.

Suppose k>=2. Then L is divisible by p, so for every unit u both u and u+L are units, and (6) gives H(u+L)=H(u). Put l=L/4 and

Delta q=(I-E^l)q.

The two stencil channels of Delta q vanish at their respective unit positions. By Section 3, Delta q is constant. Its sum is zero because it is a translation difference, so Delta q=0. Therefore Q and H are L-periodic.

They descend to Qbar,Hbar modulo L, with Hbar=w Qbar. Oddness, support at 2 mod4, and vanishing at p-multiple input positions are all preserved. The cotangent distribution identity, including the zero fiber, gives

sum_{t=0}^{p-1}D_N(u+tL)=pD_L(u).

Consequently a zero relation at N gives a zero relation at L. This reduces k by one while retaining e. Induction reduces the theorem to k=1.

## 5. The base case k=1, p>=5

Now m=lp with l=2^(e-1), so gcd(l,p)=1. Decompose H=F+G as in (7). In the two-channel notation, F_1,F_3 are l-periodic, while

G_1 is supported on b=alpha mod p,
G_3 is supported on b=beta mod p.

Apply the range identity (4). It says

(3E+1)G_1+(E+3)G_3 = -[(3E+1)F_1+(E+3)F_3].          (8)

The right side is l-periodic. The left side is supported on the four residue classes

{alpha,alpha-1,beta,beta-1} modulo p.

These four classes are distinct for p>=5. There is a residue class outside them. A function on Z/(lp) which is l-periodic and vanishes on an entire residue class modulo p is zero: use the Chinese remainder theorem with gcd(l,p)=1. Therefore both sides of (8) are zero.

Moreover the two pairs {alpha,alpha-1} and {beta,beta-1} are disjoint. Evaluating the left side at b=alpha gives G_1(b)=0, because its shifted term vanishes there and the G_3 terms have disjoint support. Likewise evaluation at b=beta gives 3G_3(b)=0. Thus G_1=G_3=0, and H=F is L-periodic.

Apply Section 3 again to Delta q=(I-E^l)q; both of its channels vanish identically. Delta q is constant and has sum zero, hence q is l-periodic. But q(b)=0 when p divides 2b+1. Every l-periodic fiber contains such a b, by gcd(l,p)=1. Thus q=0. This proves the base case for p>=5.

## 6. The base case k=1, p=3

Here m=3l with l=2^(e-1). The primitive-support condition is q(b)=0 for b=1 mod3. In the decomposition (7), G_1 can be nonzero only at b=2 mod3, and G_3 only at b=0 mod3.

Decompose into eigenspaces of E^3. For lambda^l=1, the lambda-block consists of functions with f(b+3)=lambda f(b), and is described by coordinates b=0,1,2. There is a unique z satisfying z^l=1 and z^3=lambda, because gcd(3,l)=1. An l-periodic function in this block has coordinates proportional to (1,z,z^2).

Write the primitive-supported input as (A,0,C). The unit values of H_1, at b=0,1, must agree with the l-periodic F_1; similarly the unit values of H_3, at b=1,2, agree with F_3. From (2) these conditions are

-(3+2z)A+(1+3z/lambda)C=0,
-(3lambda+z)A+(2+3z)C=0.                            (9)

Substitute lambda=z^3. The exact determinant is

(3/z)(z^4-2z^3-z^2-2z+1)
  =(3/z)(z^2+z+1)(z^2-3z+1).                        (10)

It is nonzero for every dyadic root of unity z. The first factor could vanish only at a primitive cube root. For the second factor, |z|=1 would imply z+z^(-1)=3, impossible because this real sum lies in [-2,2]. Hence A=C=0 in every block, proving q=0.

## 7. Completion and boundary

The base cases and Section 4 prove the theorem for every e>=1,k>=1 and every odd prime p. The argument is exact and uniform; finite computations in the companion checker are implementation regressions, not a substitute for these steps.

The corrected distribution operator was essential to obtain (6). This proof cannot be applied unchanged when N has a second odd prime divisor: the additional P_ell factor produces further defects and invalidates the one-prime decomposition used here. General moduli with at least two odd prime divisors remain unresolved.
