# Sharper corrected-resolvent contraction: the factor 7

2026-10-02. This addendum strengthens the first proof’s sufficient condition. All notation is as in LARGE_TWO_ODD_PRIME_THEOREM.md.

## Strengthened theorem

Let p,r>=5 be distinct primes and M=2^e p^a r^b with e,a,b>=1. The actual local coefficient is rationally injective for all odd input indices whenever

(p-8)(r-8)>56.                                      (1)

This includes 2^e 11^a 29^b, 2^e 13^a 23^b, and every pair of distinct primes p,r>=17. As before, no primitive-support restriction among the odd input indices is needed. This theorem still concerns even M only.

## The stronger channel inequality

Let delta be the largest absolute value of the available unit output channels, and let H consist of both complete channels. Then

||H||_infinity <= 7 delta.                          (2)

The earlier maximum-node proof establishes D=||d||_infinity <=(5/2)delta. We now estimate every output edge b; write t=4b+1.

1. If both t,t+2 are units, both outputs are at most delta.
2. If exactly one is a unit, eliminate it from the two channel equations. If H_3(b) is available, then

   H_1(b)=(8/3)d(b)-(1/3)H_3(b).

   Thus |H_1(b)|<=(8/3)(5/2)delta+delta/3=7delta.
   If H_1(b) is available, the identity

   H_3(b)=-(8/3)d(b+1)-(1/3)H_1(b)

   gives the same estimate.
3. If neither is a unit, one prime divides t and the other divides t+2. The pairs t-4,t-2 and t+4,t+6 are both unit pairs: their differences from t and t+2 have absolute value among 2,4,6, none divisible by a prime at least 5. Hence edges b-1 and b+1 are anchors. Inverting their two channel equations gives |d(b)|,|d(b+1)|<=delta/2. Both missing channel values are consequently at most 2delta.

These exhaust all edges and prove (2).

## Full-resolvent contraction

For an actual zero relation, the complete Neumann expansion with every p^i r^j term retained gives

|H(u)| <= tau ||H||_infinity for every unit u,
tau=(p+r-1)/((p-1)(r-1)).

Therefore

delta <= tau ||H||_infinity <=7tau delta.

Condition (1) is equivalent to 7tau<1, since

(p-1)(r-1)-7(p+r-1)
 =pr-8p-8r+8
 =(p-8)(r-8)-56.

It follows that delta=0, whence the quantitative rectangular lemma gives d=0. Oddness then gives q=0. The original proof's coefficient reduction and rationality requirements apply unchanged. No asymptotic approximation, finite-rank extrapolation, or free-defect decomposition is used.

## Scope

The factor 7 is the proven channel bound here; no optimality claim is made. Failure of (1) is not a counterexample. Original Milnor/Lobachevsky independence, global connection coefficients, and CDT remain separate.
