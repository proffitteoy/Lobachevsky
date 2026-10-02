# Independent focused review: the ray system's four nonzero singular values

2026-10-02. This is a new, narrowly scoped independent review. It is not a full
acceptance of the ray G-function/trace paper, not a recovery of an earlier review,
and not a proof of the original Milnor conjecture.

## Verdict

The argument in Section 9 is valid, subject to one necessary wording qualification:
**zero remains a possible singular point of the differential system on other
analytic-continuation sheets**. The chosen initial Taylor germ is holomorphic at
zero, but arbitrary monodromy followed by return to zero is not covered.

The four possible finite **nonzero** singular values really follow from the exact
rational one-step transfer, not just from a numerical spectrum or asymptotic
coefficient growth. The normalized transfer is entrywise bounded at infinity,
its limit is the claimed block matrix, and the highest differential coefficient
after converting the exact recurrence is explicitly invertible away from those
four values and zero.

The concern that a limit matrix generally supplies only asymptotic exponential
modes does not invalidate this particular proof: the exact rational first-order
vector recurrence supplies the additional structure needed for the differential
equation argument below.

## Sources and recovery status

1. Reviewed ray text, read in full before the environment transition:
   `ACTUAL_RAY_G_FUNCTION_AND_SINGLE_PERIOD_BRANCH_ZH.md`, 31,424 bytes,
   SHA256 `2a8ef38f8c27de414a63667c62b03efe09d87550671da1864d59605904b73812`.
   The full text remains in the reviewer's retained tool-output context, but its
   original local file disappeared with the prior environment. This report does
   not claim byte-identical recovery of that file.
2. Published precursor: [commit e098b0c4e51dcc03fcc463fd9337e5a4dd08e589](https://github.com/proffitteoy/Lobachevsky/commit/e098b0c4e51dcc03fcc463fd9337e5a4dd08e589),
   `ACTUAL_PEARSON_SOURCES_AND_FIXED_PARAMETER_SYSTEM_ZH.md`.
   Its entire 391-line addition was retrieved from the commit's exact diff and
   materialized as `inputs/PEARSON_SOURCE.md`. The resulting 21,788 bytes have
   SHA256 `c6daa03605ab7b11985d9d63f128b872f8328fd64379ee2eae81008defd3805b`,
   matching the frozen source pin in the ray paper. This precursor recovery is
   byte-identical, not a paraphrase reconstruction.

The analysis below independently uses the precursor's exact formulas (3.2)--(4.3)
and (6.2)--(7.6). It takes the previously reviewed Pearson identity as its input;
it does not re-prove the original contour construction.

## 1. Normalize every block, including the source block

Write h=Mk and use the same h at all intermediate points

    (k,2k) -> (k,2k+1) -> (k,2k+2) -> (k+1,2k+2).

For moments write U_e=u_e/h^(2e). Leave each fixed-node source v_r,z_r unscaled
at this stage. The final change from h=Mk to M(k+1) in the moment gauge tends to
the identity and has rational entries, so it does not change the limit.

At an intermediate J=2k+j, where j=0,1,2, set epsilon=1/k and x=hy. The exact
scaled Pearson polynomial for p=x^(2n) is

    P_n(hy)/h^(2n+11)
      = y^4 [ (y-1-epsilon)^6 (y+2+j epsilon) y^(2n)
            - (y+1+epsilon)^6 (y-2-j epsilon)
                                  (y+epsilon)^(2n) ].

It tends coefficientwise to y^(2n)L(y), where

    f(z)=2z^3-5z^2-12z-1,
    L(y)=y^4[(y-1)^6(y+2)-(y+1)^6(y-2)]
        =-4y^4 f(y^2).

The coefficient of y^(2n+10) is exactly

    -8-2 epsilon(6+n-j),

so each of the six supplementary-moment divisions used in the Christoffel step
has a nonzero limiting denominator. This is the normalized form of the exact
coefficient -2M(6N+6+n-J).

For fixed source node r in {1,...,M-1},

    A_-(r)=r^4(r-M(k+1))^6(r+M(2k+j))=O(k^7).

The derivative with respect to the node coordinate is also O(k^7). Consequently
both source coefficients in S(x^(2n)) are O(k^7), while the normalized Pearson
equation is divided by h^(2n+11). Its source row is therefore

    O(k^(-2n-4)).

Induction through the finite supplementary-moment reconstruction shows bounded
homogeneous entries and source entries O(k^-4). No source has been discarded:
this proves that it vanishes in the limiting matrix while remaining present in
the exact finite-k recurrence.

Modulo the homogeneous limiting relation, the five normalized moments are the
dual coordinates of the quotient algebra

    Q[z]/(z^2 f(z)).

## 2. The two Geronimus steps

For J=2k+j, put a=M(J+1), b=M(k+1). The exact Pearson denominator for the
Geronimus solution is

    D=2a^5(a-b)^6.

After division by h^11 it becomes

    2(2+(j+1)epsilon)^5(1+j epsilon)^6 -> 64.

The source update itself has overall scale h^-2, with limiting scalar 1/4;
the derivative off-diagonal, relative to this scale, is O(k^-2). The updated
Pearson source numerator is O(k^5), so division by D gives O(k^-6). Multiplying
the entire Geronimus map by h^2 again yields source-to-moment entries O(k^-4).

For its homogeneous part, the exact relation

    F_new((a^2-x^2)p)=F_old(p)

becomes, in the limit of h^2 times the normalized transfer,

    F_new,scaled((4-z)p)=F_old,scaled(p).

The factor 4-z is invertible in the quotient algebra since f(4)=-1. Thus each
Geronimus limit is the dual of multiplication by (4-z)^(-1). This is also seen
directly from the exact zero-moment formula: L(2)=64, and if

    Q_0(z)=(-4z^2 f(z)-64)/(4-z),

then -Q_0(z)/64 equals (4-z)^(-1) modulo z^2 f(z).

## 3. Christoffel and the final gamma factor

The exact multiplier is (M^2(k+1)^2-x^2)^6. Dividing the normalized Christoffel
map by h^12 gives homogeneous limit multiplication by (1-z)^6. Its source block
tends to the identity, its derivative off-diagonal is O(k^-2), and the finite
supplementary-moment calculation above makes its source-to-moment block O(k^-4).

The raw composed ray transfer has scale h^(12-2-2)=h^8. For the stated fixed d,

    gamma_(k+1)/gamma_k
      = [(4k+2)(4k+3)(4k+4)(4k+5)]/[M^8(k+1)^12]
          *[(k+1)/(k+2)]^(2d),

so h^8 gamma_(k+1)/gamma_k tends to 256. Fixed d affects no limiting eigenvalue.
All gauge factors and exact transfer entries are rational functions of k.

Therefore the full normalized transfer has finite limit with homogeneous block
the dual of multiplication by

    R(z)=256(1-z)^6/(4-z)^2,

source block 256*(1/4)^2 I=16 I_(2M-2), upper-right block zero, and lower-left
block identically zero. In particular, every entry is bounded at infinity.

## 4. Independent exact matrix calculation

In the moment coordinates 1,z,z^2,z^3,z^4, direct quotient reduction gives

    [16, -88, 132144, 1615976, 1061680]
    [ 0,  16, 530752, 6502224, 4270176]
    [ 0,   0, 2135104, 26151808, 17177664]
    [ 0,   0, 8588832, 105201088, 69095968]
    [ 0,   0, 34547984, 423164640, 277941008].

The characteristic polynomial is exactly

    (lambda-16)^2
      *(lambda^3-385277200 lambda^2
                    +707092545536 lambda-17592186044416).

R(0)=16 and R'(0)=-88, so the double zero of the quotient polynomial yields the
claimed nontrivial two-dimensional Jordan block. The other three eigenvalues
are R(u) at the three roots of f(u), hence the three rates used in the paper.
Including the sources, 16 has total algebraic multiplicity 2M.

The independent script `check_section9_exact.py` reproduces these identities and
checks the exact scaled polynomial and source-degree bounds. Its passing output
is `exact-checks.json`. These finite symbolic checks support the derivation;
the all-k asymptotic/block argument is the proof above.

## 5. Why the four-point continuation conclusion follows

Let the exact normalized recurrence be

    Z_(k+1)=T(k) Z_k,    T(k) in Mat_(2M+3)(Q(k)),    T(k)->T_infinity.

Choose a common polynomial denominator Q(k), and put P(k)=Q(k)T(k). Because
every entry of T(k) is bounded at infinity,

    deg P_ij <= deg Q = H,
    P_H = Q_H T_infinity.

For Z(z)=sum_(k>=1) Z_k z^k and theta=z d/dz, summing the exact recurrence gives

    [Q(theta-1)I-zP(theta)]Z(z)=Q(0)Z_1 z.

If a later starting index is used, the right side is still only a polynomial
boundary term. The coefficient of theta^H is exactly

    Q_H(I-zT_infinity).

In ordinary derivative form the highest coefficient is z^H times this matrix.
Away from z=0 and det(I-zT_infinity)=0, the vector equation is an ordinary
analytic differential system. Standard local existence/continuation therefore
continues the chosen solution along any path avoiding those points. The zeros
of the determinant are precisely

    1/Lambda_B, 1/Lambda_1, 1/Lambda_2, 1/16.

This establishes a containing set of possible finite nonzero singularities of
the actual functions. It does not assert that all four are actual singularities
of every solution.

Restoring any fixed moment u_d cannot introduce additional finite nonzero
singularities. The restoration is a row with rational functions of k. Clearing
its denominator gives an equation of the form

    q(theta) a(z)=sum_l p_l(theta) Z_l(z)+polynomial.

The only finite singularity introduced by the scalar Euler operator q(theta)
is zero, since its top ordinary-derivative coefficient is a nonzero constant
times z^(deg q). Thus this step preserves the stated nonzero singular set.

## 6. Required qualification and unresolved scope

The final sentence of the ray paper's Section 9 should explicitly say:

    From the initial Taylor germ at zero, continuation is available along paths
    whose interiors avoid zero and the four displayed nonzero points.

The calculation does not prove that all returned branches at zero are
holomorphic. Nor does deletion of the designated physical branch at 1/Lambda_B
delete the corresponding singularity on every monodromy sheet.

Only the designated relation Xi_id=0 is allowed. The Section 9 calculation is
independent of this relation and introduces no all-conjugates-zero assumption.
The later scaled-trace argument must still use the separate Xi_sigma and actual
chosen branches, exactly as stated in the ray text.

This review does not fully re-audit the all-place denominator proofs, the
uniform saddle/Laplace estimates, the trace-package independence proof, or the
related multivalent energy test. It supplies no positive CDT energy margin.
Even a valid four-point system is only an input: a proof of the conjecture still
needs an authorized theorem application satisfying every arithmetic, common
branch-domain, independence, and strict energy hypothesis. No implication from
failure of one sufficient certificate to failure of the original conjecture is
claimed here.
