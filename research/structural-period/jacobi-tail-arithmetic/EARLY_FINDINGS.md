# Exact moving-tail representations: early checkpoint

This is a research checkpoint, not a proof of favorable content growth or of Milnor's conjecture. Input: reviewed bounded-row package, commit 7d6d0aff6874970e4dd1c2956160ddc928ada9eb.

For m>=1, 0<=J<=3m, N=3m-J, set c_e(j)=binom(3m,j)binom(4m+j-e,3m), e=0,1. Then the actual tails are L0=sum_{j>=J}c_0(j), L1=7sum_{j>=J}c_1(j).

Exact characteristic-zero identity:

sum_{j=J}^{3m}c_e(j) = c_e(J) * _3F_2(1,J-3m,4m+J+1-e; J+1,m+J+1-e; -1).

It is a terminating sum of N+1 terms. This is not an identification with a fixed finite-field hypergeometric datum. Integer parameters all have the same fractional part; naive character matching would lose m,J.

Let P_e(X)=sum_j c_e(j)X^j=P_{3m}^{(m-e,0)}(1+2X). If p>3m+1, let [u]=u^p mod p^2 for u=1,...,p-1 and K_J(X)=sum_{j=J}^{3m}X^{-j}. Orthogonality of (p-1)st roots of unity gives the exact ring identity

sum_{j=J}^{3m}c_e(j) = (p-1)^(-1) sum_{u=1}^{p-1} P_e([u])K_J([u]) mod p^2.

This is a valid mod-p^2 representation but provides no nonvanishing theorem.

A more useful mod-p Euler character-sum representation is being checked. For p>4m+1-e,

P_e(X) = (-1)^(m+1) sum_{t in F_p} t^(4m-e)(1-t)^(p-3m-1)(1+Xt)^(3m) mod p.

Proof: expand in X and 1-t; only exponent p-1 survives the finite-field power sum, then use binom(p-3m-1,m+j-e)=(-1)^(m+j-e)binom(4m+j-e,3m) mod p. The condition avoids an exponent 2(p-1); its endpoint p=4m+1,e=0 has an extra highest-degree term and must not be silently included.

All statements above are algebraic derivations, not inferences from numerical scans. A final report will check precise Greene normalization, the endpoint, and why Dwork unit-root results do not prove the moving zero-set estimate.
