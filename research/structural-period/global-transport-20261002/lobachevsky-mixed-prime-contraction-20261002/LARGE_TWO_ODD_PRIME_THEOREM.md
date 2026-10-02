# A uniform even-modulus theorem with two sufficiently large odd prime factors

2026-10-02. Reviewed proof package. The input is the audited complete rational cotangent-distribution criterion. This note retains the full resolvent; it does not replace its tails by arbitrary periodic defects. It does not resolve the remaining odd mixed-prime moduli.

## Theorem

Let p and r be distinct odd primes, p,r>=5, and let

M=2^e p^a r^b,  e,a,b>=1.

Assume

(p-11)(r-11)>110.                                      (1)

Then the actual d=2 local coefficient is rationally injective on the admitted primitive directions. More strongly, for any rational coefficients c_j indexed by odd integers 1<=j<M/2 (without requiring coprimality to p or r),

sum_j c_j sum_{s=1}^{M-1} sin(2*pi*j*s/M)
              sin(pi*s/M)^4 cos(pi*s/M)=0

implies every c_j=0.

Examples of uniform covered families are all dyadic multiples of 17^a 31^b, 19^a 29^b, 13^a 67^b, and p^a r^b for any two distinct primes p,r>=23. Exponents are arbitrary positive integers. These examples are consequences of (1), not finite-modulus computations.

## 1. A quantitative two-prime rectangular lemma

Let m be a positive integer whose odd prime divisors are exactly p,r>=5; powers of 2 and prime exponents are arbitrary. For any complex function q on Z/mZ put

d(b)=q(b)-q(b-1),
H_1(b)=d(b+1)+3d(b),
H_3(b)=-3d(b+1)-d(b).

Let

D=max_b |d(b)|,
delta=max( {|H_1(b)|: gcd(4b+1,m)=1}
           union {|H_3(b)|: gcd(4b+3,m)=1} ).

Then

D <= (5/2) delta.                                      (2)

Proof. Choose b with |d(b)|=D. If 4b+1 is a unit, then

|H_1(b)| >= 3D-|d(b+1)| >= 2D.

If 4b-1 is a unit, the same bound follows from H_3(b-1). Thus either case already gives D<=delta/2.

In the remaining case neither 4b+1 nor 4b-1 is a unit. Since their difference is 2 and both primes are odd, one of p,r divides 4b+1 and the other divides 4b-1. No prime can divide both, and there are no other odd prime divisors of m.

It follows that 4b+3,4b+5,4b+7 are all units. Indeed their positive differences from 4b+1 are 2,4,6, and from 4b-1 are 4,6,8. A prime at least 5 divides none of these differences. Hence both channels at b+1 are bounded by delta. Solving their two equations gives

d(b+1)=(3H_1(b+1)+H_3(b+1))/8,

so |d(b+1)|<=delta/2. The available channel H_3(b) then yields

D=|d(b)| <= |H_3(b)|+3|d(b+1)| <= (5/2)delta.

This proves (2). The argument also proves that the unit sets in the definition are nonempty.

## 2. The exact resolvent estimate

Set N=2M=4m and form the odd coefficient function Q by

Q(X)=sum_j c_j(X^(2j)-X^(-2j)) mod (X^N-1).

Because all j are odd, Q has support only at indices 2 mod4. Put q(b)=Q_(4b+2), and let

H=wQ,
w=2(X+X^-1)-3(X^3+X^-3)+(X^5+X^-5).

The exact channel identities are

H_(4b+1)=H_1(b),  H_(4b+3)=H_3(b),

with d,H_1,H_3 as in Section 1. In particular H has only odd-index support and

||H||_infinity <= 4D.                                (3)

The complete cotangent-distribution theorem gives, for rational Q, the exact implication from vanishing of the displayed local coefficient to

(R_N H)(u)=0 for every unit u mod N,
R_N=product_(ell|N) (I-P_ell/ell)^(-1),
P_ell H(j)=H(ell*j).

Here P_2 H=0, including after the commuting odd-prime operators. The only active prime factors are p and r. The absolutely convergent Neumann expansion is consequently

0=H(u)+sum_(i,j>=0, i+j>0) H(p^i r^j u)/(p^i r^j).

Taking absolute values, then the maximum over units, and using (3), gives

delta <= 4D tau,
tau=(1-1/p)^(-1)(1-1/r)^(-1)-1
    =(p+r-1)/((p-1)(r-1)).                            (4)

Every mixed term is retained in (4), including terms that need not vanish when the dyadic factor is present. No independence or freedom of periodic components is assumed.

Combining (2) and (4),

D <= 10 tau D.                                       (5)

Condition (1) is exactly 10tau<1, because

(p-1)(r-1)-10(p+r-1)
   =pr-11p-11r+11
   =(p-11)(r-11)-110.

Thus D=0. Consequently q is constant. Oddness of Q says q(-b-1)=-q(b), so this constant is zero. Therefore Q=0, and all c_j=0. This proves the theorem.

## 3. Boundary and unresolved cases

This is a uniform actual-coefficient theorem for the even families in (1). It does not assert odd-modulus injectivity at p^a r^b: the two-channel argument uses 4|N, equivalent to 2|M. The known odd-to-double implication cannot be reversed without additional proof.

The strict inequality is the sufficient condition delivered by this norm argument; failure of the inequality is not evidence of a kernel. In particular it leaves families involving 3,5,7, or 11 untouched. This theorem has no automatic implication for the original Milnor/Lobachevsky independence conjecture, cross-saddle connection coefficients, or CDT arithmetic costs.
