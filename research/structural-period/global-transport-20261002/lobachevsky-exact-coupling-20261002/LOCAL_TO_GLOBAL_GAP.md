# What the local injectivity theorems do not yet imply about Milnor's conjecture

2026-10-02. Scope analysis from the accepted actual-coefficient and normalized-connection reports. No new period relation or global transport identity is assumed.

## 1. Two different linear maps

The proved local statements concern the rational map

q -> T_M(q),

or equivalently the original-approach d=2 coefficient B_2(0). The original Milnor/Lobachevsky question concerns the physical period functional

q -> Xi_id(q).

To deduce rational period independence directly from local injectivity, one would need a separately proved implication such as

Xi_id(q)=0  =>  B_2(0;q)=0                            (1)

for the same admitted q, branch, and construction. Equivalently one would need the kernel inclusion ker(Xi_id) subset ker(B_2). None of the cotangent or distribution arguments proves (1).

In fact the accepted actual realization explains why (1) is not automatic. Its physical relation has the form

g=a+Xi_id(q)b,

and the b solution is analytic at the 16 singularity. Therefore the local half-part projector E satisfies

Ev_g=Ev_a+Xi_id(q)Ev_b=Ev_a,

whether Xi_id(q) vanishes or not. Setting the physical period to zero does not, by this identity alone, remove the half-part. The new local nonvanishing may therefore coexist with the assumed period relation unless another global condition rules it out.

## 2. The admitted d in the arithmetic construction matters

The original setup permits a sufficiently large fixed d depending on the fixed original q. All costs dependent on this d must be retained.

The new injectivity theorems concern the actual d=2 leading coefficient at order5/2. The accepted full-restoration theorem proves that the order5/2 coefficient cancels identically for every fixed admitted d>=3 on every reachable branch. Hence one cannot substitute the d=2 nonzero coefficient into an argument using a larger q-dependent d.

A route using d=2 would need to justify that the required original arithmetic and analytic construction is valid at d=2 for the same q. A route keeping the original larger d would need the appropriate full half-germ, or its first genuinely nonzero coefficient, and the relevant connection information. The existing lower bound A+t^(7/2)C for d>=3 does not assert C(0)!=0.

## 3. A nonzero local half-vector is not a saddle pairing

The accepted normalization determines a local half-vector e_16 at a point z_16 near16. With the actual full first-order realization and a specified path gamma_16, its basepoint value is

Ev_a=F(z_*,z_16;gamma_16^(-1)) e_16(z_16).

Even when this vector is nonzero, the saddle numbers still require the transported covectors and paths:

c_j=ell_j(Ev_a),
A_ij=ell_i(h_j).

A nonzero vector can lie in the kernel of a particular ell_j. Thus local nonvanishing neither evaluates nor proves nonvanishing of c_j. Substituting B_2(0), a scalar source coefficient kappa, a residue eigenvector, or an asymptotic homogeneous eigenvector for c_j omits the cross-singularity transport.

One must first certify the inherited saddle description on the actual required module, then compute or geometrically identify enough pairings with their normalizations and paths. The accepted reports describe the equivalent adjoint transport equation lambda'=-lambda A_full, but do not solve the boundary-value problem at all required saddles.

## 4. Global continuation needs an integer word, not just complex linear algebra

For the reviewed commutator family, the cancellation condition is

ell_i(v_a)-2 epsilon c_i = 2 sum_j n_j A_ij c_j,
 n_j in Z, epsilon in {0,1}.

Knowing that one or several local coefficients are nonzero does not establish this integer membership condition. Replacing integer n_j by arbitrary complex coefficients would not construct an actual continuation word.

For a sole B-commutator, preserving the physical relation ell_B(v_a)=0 still leaves the requirement

ell_i(v_a)=2n A_iB c_B

at another saddle. Neither the new cotangent independence nor the corrected finite-dimensional kernel criterion certifies that equality.

## 5. Physical embedding, common geometry, and costs

Only Xi_id(q)=0 may be assumed in the original contradiction hypothesis. No Xi_sigma(q)=0 is imposed at another embedding. Algebraic manipulations of the local coefficient do not authorize transporting a vanishing period relation to all conjugate embeddings.

Even a successful collection of local saddle cancellations would still need realization by the actual sheets on one admissible pullback domain. The shared zero generator, path compatibility, scaled singularities and simultaneous regularity remain part of that construction. Holomorphic quadratic lifting at16 alone does not resolve the established two-saddle obstruction.

Finally the original Taylor germ and its arithmetic certification must be retained. Re-expanding a transported branch at a different ordinary point does not automatically preserve its rational coefficients, prefix denominators, determinant-height estimates, or analytic energy budget. The costs involving d, D_n, Q_M, alpha_sigma, B_*=max(2M,13+2d), and the corresponding tau remain unpaid by a local nonvanishing theorem.

## 6. Precisely supported conclusion

The new results prove that certain actual source-approach d=2 local coefficients cannot vanish for nonzero admitted rational directions, in the proved modulus families. The exact coupled criteria help study the remaining modulus families.

They do not establish the missing kernel inclusion (1), compute the needed global connection pairings, construct an integer continuation word and common good-sheet geometry, or certify a positive CDT margin. Consequently the original Milnor/Lobachevsky conjecture remains separate and unproved here.

## Sources read

- `../../leading-coefficient-cotangent-20261002/lobachevsky-actual-half-coefficient-20261002/ACTUAL_LEADING_HALF_COEFFICIENT.md`, especially Sections6–9
- `../../leading-coefficient-cotangent-20261002/lobachevsky-leading-half-independent-audit-20261002/INDEPENDENT_LEADING_HALF_AUDIT.md`
- `../../local-regularity-20261002/lobachevsky-actual-connection-refinement-20261002/REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`, Sections7–8
- `../../local-regularity-20261002/lobachevsky-global-monodromy-20261002/EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`, original fixed-q/fixed-d and physical-embedding scope
