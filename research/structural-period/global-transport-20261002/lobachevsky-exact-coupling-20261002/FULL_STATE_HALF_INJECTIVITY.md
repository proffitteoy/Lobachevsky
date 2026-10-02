# The full original-approach half-vector is already injective for every M and d

2026-10-02. Elementary consequence of the accepted source normalization. This is a full-state statement, not a scalar restored-coefficient theorem or a global period theorem.

## Statement

For every M>=3, every fixed admitted d>=2, and every nonzero original rational direction q on upper-half primitive indices, the original normalized approach has

Ev_a != 0

in the actual full coupled realization. More precisely, the map from q to the leading half-vector of its value-source coordinates is injective. No restriction on the prime factorization of M is needed. The proof also works for arbitrary real or complex q on all upper-half Fourier indices.

## Proof

The accepted normalized source formula gives, at xi_r=r/M and beta=2d-3/2, the leading half-coefficient in the value-source coordinate r as

eta_(v,r)=c(r) kappa_(xi_r,d),

where

c(r)=sum_a q_a sin(2*pi*a*r/M)/sin(2*pi/M),
kappa_(xi,d)=4 Gamma(-beta)/sqrt(2*pi) [sin(pi*xi)/(pi*xi)]^5.

Every kappa_(xi_r,d) is nonzero: -beta is a nonintegral half-integer, Gamma has no zero or pole there, and 0<xi_r<1. Also sin(2*pi/M)!=0 for M>=3.

For upper-half indices 1<=a,b<M/2, finite Fourier orthogonality gives

sum_(r=1)^(M-1) sin(2*pi*a*r/M)sin(2*pi*b*r/M)
  =(M/2) delta_(a,b).

Indeed product-to-sum reduces this to complete exponential sums at a-b and a+b. Only a-b=0 is zero modulo M; a+b lies strictly between0 andM. Therefore

q_a=[2 sin(2*pi/M)/M] sum_(r=1)^(M-1)c(r)sin(2*pi*a*r/M).

Thus all c(r) can vanish only when q=0. Since every kappa is nonzero, the full vector (eta_(v,r)) is injective in q. This vector is the source projection of the full local half-vector Ev_a, so Ev_a cannot vanish for nonzero q.

No statement is made that this particular leading source normalization remains the same after arbitrary windings around0 or16. The assertion concerns the original source approach, including detours around points ordinary for the source module.

## Why this matters for the global research target

The nonzero full half-vector needed as input to the normalized connection problem does not require the new d=2 scalar cotangent-injectivity theorems. It was already guaranteed uniformly by the source normalization and Fourier orthogonality, for the original admissible q-dependent large d as well.

The d=2 scalar theorem is stronger in a different direction: one particular fully restored scalar coefficient detects q in its proved modulus families. For d>=3 that scalar coefficient cancels identically, although the full source half-vector is still nonzero.

The missing global information remains the pairing of this known nonzero vector with transported saddle covectors, c_j=ell_j(Ev_a), and the corresponding integer-word conditions. A nonzero full vector does not imply a nonzero pairing. Nor does it relate the physical period kernel to a local half-coefficient kernel.

## Accepted inputs

- `../../local-regularity-20261002/lobachevsky-actual-connection-refinement-20261002/REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`, source normalization and full coupled realization
- `../../leading-coefficient-cotangent-20261002/lobachevsky-actual-half-coefficient-20261002/ACTUAL_LEADING_HALF_COEFFICIENT.md`, restored scalar d>=3 cancellation
