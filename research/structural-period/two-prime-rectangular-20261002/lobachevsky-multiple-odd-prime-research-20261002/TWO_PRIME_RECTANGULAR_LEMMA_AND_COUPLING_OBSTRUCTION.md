# Two-prime rectangular uniqueness and the remaining distribution coupling

2026-10-02. Local continuation after the audited one-odd-prime theorem. The uniform rectangular lemma and weakened-criterion obstruction are accepted by the independent audit. It does not prove actual coefficient injectivity at all two-prime moduli.

## 1. A stronger rectangular lemma

Let m>=1 have at most two distinct odd prime divisors. For any complex function q on Z/mZ set

H_1=(E+2-3E^(-1))q,
H_3=(-3E+2+E^(-1))q,
E q(b)=q(b+1).

Suppose

H_1(b)=0 whenever gcd(4b+1,m)=1,
H_3(b)=0 whenever gcd(4b+3,m)=1.                      (1)

Then q is constant. Thus the exact rectangular map in (1) has kernel consisting precisely of the constants. No unit-support or rationality hypothesis on q is needed.

### Proof

Let d(b)=q(b)-q(b-1). Then H_1(b)=d(b+1)+3d(b) and H_3(b)=-3d(b+1)-d(b). Think of b as the edge connecting the two nodes d(b),d(b+1) in the cyclic graph.

- If both 4b+1 and 4b+3 are coprime to m, both equations in (1) hold and force the two endpoint values to be zero. Call this an anchored edge.
- If exactly one is coprime, the available equation relates the two endpoint values by a nonzero ratio, so zero propagates along the edge.
- If neither is coprime, no equation is imposed. Delete that edge.

Powers of two in m do not affect these conditions. With zero or one odd prime, no edge is deleted and at least one edge is anchored (avoid at most two residue classes modulo that prime). The connected cycle then forces d=0. Suppose the two odd prime divisors are p and r. At a deleted edge, write t=4b+1. Since gcd(t,t+2)=1, one prime divides t and the other divides t+2.

If p,r>=5, both t+4 and t+6 are coprime to m: their differences from t are 4,6, and their differences from t+2 are 2,4. Neither prime can divide any such difference. Hence the next edge b+1 is anchored.

If one prime is 3 and the other is r>=5, there are two cases:

- If r divides t and 3 divides t+2, both t+4,t+6 are coprime to m, so b+1 is anchored
- If 3 divides t and r divides t+2, the pair t+4,t+6 has exactly one unit, so b+1 propagates zero; both t+8,t+10 are units, so b+2 is anchored

In particular, each deleted edge is followed by an anchored edge before another deleted edge occurs. Every connected component left after deleting edges therefore contains an anchor, and zero propagates throughout it. If no edge is deleted, the graph is connected and an anchor exists by CRT: avoid the two forbidden classes for each odd prime. There are p-2 and r-2 permissible classes, both positive. Thus every d(b)=0, so q is constant.

This argument is uniform in m, its dyadic exponent, and the exponents of its odd primes. The integer coefficients 3 and 1 matter only through the invertibility of the two-equation system and the nonzero propagation ratios.

## 2. Why this does not yet extend the actual coefficient theorem

For a rational odd cotangent coefficient vector H modulo N, the exact criterion remains

pi_U R_N H=0,
R_N=product_{p|N}(I-P_p/p)^(-1),
(P_p H)(j)=H(pj).

When H has only odd support, the p=2 factor acts trivially. With one odd prime p, the exact relation gives H=F+G with F periodic modulo N/p and G supported on p-multiples. That single defect decomposition suffices for the audited one-prime proof.

With several odd primes, a necessary but weaker condition is

H=G+sum_p F_p,                                       (2)

where G is supported on nonunits and F_p has period N/p. Indeed, write f=R_N H, so f vanishes on units, and expand H=product_p(I-P_p/p)f. Every nonconstant product of P_p factors has period N divided by that product. Assign such a term to any of its prime factors to obtain (2).

The values of G and F_p in this construction are coupled through the same f. Treating the components in (2) as arbitrary drops essential equations. The following smallest two-odd-prime even example demonstrates that loss exactly.

## 3. Exact M=30 counterexample to the weaker decomposition inference

Take M=30, N=60 and the admitted rational direction

q_1=-5, q_7=-17, q_11=-1, q_13=3.

Let

Q(X)=sum_a q_a(X^(2a)-X^(-2a)),
w=X^5-3X^3+2X+2X^(-1)-3X^(-3)+X^(-5),
H=wQ mod (X^60-1).

For even L and odd a, let e_(L,a)(j) be the L-periodic odd function that is +1 at j=a mod L, -1 at j=-a mod L, and zero otherwise. Define

F_3=14e_(20,1)-50e_(20,3)-5e_(20,7)-12e_(20,9),
F_5=-39e_(12,1).

Define the odd function G modulo60 by these nonzero coefficients in the upper half:

G(3)=45, G(5)=15, G(9)=-5, G(15)=-34,
G(21)=-13, G(25)=48, G(27)=10,

and use G(-j)=-G(j). Every supported index is a nonunit. Exact coefficient comparison gives

H=G+F_3+F_5.                                        (3)

Thus this nonzero primitive q satisfies the weaker necessary decomposition (2).

However the full corrected condition fails:

(R_60 H)(1)=-1081/40 !=0.                             (4)

Consequently this is not an actual cotangent relation. Independently, the original sine-product Laurent polynomial for the same q has nonzero remainder modulo Phi_60:

136X^15+452X^14-56X^12-488X^11-912X^10-488X^9
  +508X^6-452X^4+488X+428.                            (5)

In particular its constant coefficient is 428, so the actual coefficient is nonzero.

This example precisely localizes the present obstruction: rectangular uniqueness survives two distinct odd primes, but the free periodic-plus-nonunit decomposition does not retain the full rational distribution equations. A valid extension must use the coupled operator R_N itself, or prove an equivalent additional condition.

## 4. Verification and boundary

The standalone companion checker verifies the channel identities, sample exact rectangular ranks, all coefficients of (3), the rational inverse calculation (4), and the original-product remainder (5). These finite checks accompany the uniform graph proof; they do not prove actual coefficient injectivity for arbitrary mixed moduli.

No actual-coefficient counterexample, original Milnor/Lobachevsky independence proof, connection calculation, or CDT bound is asserted. No physical Xi relation is used.
