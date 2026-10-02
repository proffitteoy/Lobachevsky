# Independent audit: actual homogeneous saddle transport and normalized seeds

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

Date: 2026-10-02 UTC

## Verdict and qualifications

**PASS for the explicit homogeneous construction and its claimed invariance.** The exact transfer, true-dimensional differential companion, residue calculation, forced resonance, scalar pole absence, normalized primal/adjoint germs, and matched-path invariance of the homogeneous pairings are valid. The supplied exact data for `d=2,8,9` pass independent reconstruction and recurrence checks.

**Section 8 passes as a conditional structural argument, with its stated hypotheses retained.** The actual finite rational source closure and source ordinariness at all three saddles are not newly supplied as an expanded full matrix in this package. The full-core monodromy statement and the ensuing identities for actual cyclic source pairings must therefore continue to carry those assumptions and their inherited review status. This audit does not convert them into an independently computed full-source connection.

No cross-saddle pairing `A_iB`, source pairing `c_j`, numerical transport integral, or integer cancellation word has been evaluated. Nothing here proves the original conjecture, a common admissible pullback, or a positive CDT energy margin. The original direction-dependent admitted `d`, scalar restoration, and arithmetic costs remain in force.

No mathematical correction is required within that scope. In particular, the proof never replaces the three recurrence coordinates by a three-dimensional differential equation: the homogeneous connection dimension is

\[
3H_d=3\max(21,2d+5).
\]

## Sources and independent methodology

Main source:

`../lobachevsky-actual-saddle-transport-20261002/ACTUAL_HOMOGENEOUS_SADDLE_TRANSPORT.md`

SHA-256: `eadbd668c5b3952e78640ce36bb29e6ccf627d60e7846be88fe66afe01ebac3a`

The original review hash-checked all 21 output witnesses before and after computation. The publication provenance retains the scientific witnesses and omits redundant execution logs; the staged checker verifies the retained witnesses. The original Pearson source identities, its published audit helper, and the prior restoration/refinement note were also read as relevant inputs. No author Python module was imported or executed, and no source file was modified. 

The independent computation differs materially from the author's implementation:

- It constructs the full **five-moment** symbolic Pearson transfers and proves the high-three quotient closes before comparing the derived ray matrix
- It expands the saddle inverse using the group inverse of `I-A_infinity/lambda`, rather than the author's adjugate-series formula
- It solves the pre-resonance bottom-block equations by ordinary exact `3x3` elimination, rather than using the author's rank-one inverse formula
- It checks the supplied primal and adjoint jets directly against their full recurrence equations and an independently reconstructed resonance obstruction

The infinite conclusions below follow from the audited formulas and arguments, not from the author's 611+162 checks or this audit's finite regressions.

## 1. Actual rational transfer and all-parameter normalization

The original five-moment Geronimus step uses the new Pearson polynomial `P_new=x^4 B(x)`, its value `2a^5(a-b)^6` at `x=a`, and the quotient by `a^2-x^2`. Reconstructing all five output moments gives a matrix whose bottom three rows have zero entries in the first two columns. Extracting that quotient agrees identically with the source's reduced `J(N,J)` formula.

Likewise, the source-free Pearson recurrence is divisible by `x^4`, so the recovered moments `u_5,...,u_10` depend only on `u_2,u_3,u_4`. Applying the full Christoffel multiplier `(b^2-x^2)^6` and taking the bottom three rows reproduces the displayed `N(N,J)` quotient. The symbolic composition of these full-transfer quotients gives **all nine** serialized rational entries of `A_0(k)` exactly, without interpolation.

The monic least common denominator is indeed

\[
Q_0(k)=\frac{k^2(k+1)^{16}(k+2)(4k+7)(4k+9)}{16}.
\]

The maximum pole at `k=-1` has order 16 and is realized by the final diagonal entry. Its numerator is nonzero at both `k=-1` and `k=-2`; the other listed denominator factors likewise have noncancelled witnesses. Multiplication by `((k+1)/(k+2))^(2d)` therefore gives the claimed reduced denominator and numerator for every integer `d>=2`, not only the tested values:

\[
Q_d=\frac{k^2(k+1)^{\max(16-2d,0)}(k+2)^{2d+1}(4k+7)(4k+9)}{16},
\quad
P_d=P_0(k+1)^{\max(2d-16,0)}.
\]

Their common degree is `H_d=max(21,2d+5)`, with leading matrices `1` and `A_infinity`, respectively.

### Why M cancels

Under `x=M x_tilde`, the raw `J` step has entries scaling as `M^(2e-2f-2)` and the raw `N` step as `M^(2e-2f+12)`. The two `J` steps and one `N` step therefore contribute `M^(2e-2f+8)`. The two moment gauges remove `M^(2e-2f)`, and the gamma ratio contributes `M^-8`. This proves exact cancellation for arbitrary fixed `M`. The shift `x+M` scales to `x_tilde+1`, so it does not obstruct the homogeneity argument.

This is a dimensionless computation of the actual transfer, not a replacement of the original arithmetic problem by `M=1`. The original fixed `q` enters initial and source data, not this source-free transfer matrix.

## 2. The full companion and its singular points

For `U(z)=sum_(k>=1)U_k z^k`, the recurrence implies

\[
[Q_d(\theta-1)I-zP_d(\theta)]U=Q_d(0)U_1z=0.
\]

The shift by `theta-1`, the factor `z`, and the initial term are all correctly placed. The factor `k^2` in `Q_d` kills the possible boundary polynomial.

With `W=(U,theta U,...,theta^(H-1)U)`, the differential dimension is `3H`; the leading block is `I-zA_infinity`. The superdiagonal and bottom-block formulas in the source follow directly from `D_z=z^-1 theta`. Both supplied companion coefficient files, for dimensions 63 and 69, agree with an independent polynomial reconstruction.

The only possible finite poles are `z=0` and the roots of `det(I-zA_infinity)`. The displayed cubic is the exact characteristic polynomial of `A_infinity`. It is irreducible and has three simple positive real roots. Rational isolators verified exactly are

\[
(25,26),\quad(1810,1811),\quad(385275364,385275365).
\]

There are no hidden additional finite poles from the normalization. Extra Euler solutions remain in the nonminimal companion; they are neither discarded nor mistaken for recurrence coordinates.

## 3. Residue, trace, and exceptional exponent

At a saddle `r=1/lambda`, use `t=1-z/r`. Then `d/dt=-r d/dz`. The superdiagonal blocks become `-I/(1-t)`, and the bottom row becomes

\[
\frac1{1-t}(I-(1-t)A_\infty/\lambda)^{-1}C_j(r(1-t)).
\]

Since `lambda` is simple, the inverse has leading term `Pi/t`. Thus the residue is exactly the bottom row `(Pi D_0,...,Pi D_(H-1))`, with all other rows zero. Its rank is at most one.

Writing `Q_d(k)=k^H+q k^(H-1)+...` and `P_d(k)=A_infinity k^H+(A_1,d+q A_infinity)k^(H-1)+...` shows directly that the trace of the bottom-right residue block is

\[
-H-\operatorname{tr}(\Pi A_{1,d})/\lambda.
\]

The independently recovered `A_1,0` agrees with the displayed matrix. The three exact trace identities with `A_infinity^j`, `j=0,1,2`, imply `tr(Pi_i(A_1,0+3A_infinity))=0` for each spectral projector by an invertible Vandermonde system in the distinct eigenvalues. No commutation of `A_1,0` with `A_infinity` is assumed. Therefore

\[
\rho=2d+3-H,\qquad m=-\rho=H-2d-3\ge2.
\]

The nonzero trace proves the residue really has rank one. The supplied eigenvector/projector formulas are valid in the exact cubic field; `wv=1`, `Pi=vw`, `v_1=1`, `v_3=v_2^2`, and `u=v_2` satisfies `2u^3-5u^2-12u-1=0`. In particular `u` never vanishes. The denominators in those field formulas are nonzero at every embedding.

Thus `R=e b`, `be=rho`, and `R^2=rho R`. Its eigenspaces are the one-dimensional exceptional line and the `(3H-1)`-dimensional zero eigenspace.

## 4. Adjoint solution, forced resonance, and all scalar branches

### The adjoint

The row `lambda_loc=t^m sum a_n t^n` has leading equation `a_0R=-m a_0`. The choice `a_0=b/rho` gives `a_0e=1`. The positive-index equations and their inverses are exactly

\[
a_n((m+n)I+R)=-\sum_{j<n}a_jA_{n-1-j},
\quad
((m+n)I+R)^{-1}=\frac{I-R/n}{m+n}.
\]

They are nonsingular for every `n>=1`, so the normalized adjoint is unique. These are true differential recurrences, not merely an eigenrow choice.

The analytic primal solutions are uniquely parametrized by `ker R`: at each positive degree, `nI-R` is invertible. There are therefore `3H-1` independent analytic solutions. Pairing any of them with the adjoint gives a constant tending to zero at `t=0`, hence zero identically.

### The exceptional solution and resonance sign

For leading vector `t^rho e`, the pre-resonance recurrence has inverse

\[
((\rho+n)I-R)^{-1}=\frac{I+R/n}{\rho+n},\qquad1\le n<m.
\]

At `n=m`, the zero-eigenspace component of the forcing is precisely

\[
H_0=(I-R/\rho)q.
\]

The sign is correct: applying `D_t-R/t-A(t)` to `H(t)log t` contributes `H(t)/t`, which cancels the resonant obstruction with this choice. The remaining range component is absorbed into the exceptional meromorphic vector.

Because each analytic superdiagonal coefficient is `-I`, the minimal nonzero derivative block of `V_n` is `H-1-n`, with coefficient `(m-1-n)!v/(m-1)!`. At resonance the first nonzero block of the forcing is therefore

\[
s=H-1-m=2d+2,
\qquad -v/(m-1)!.
\]

The projection involving `R` changes only the final block and cannot cancel that earlier block. Hence the logarithmic obstruction is nonzero for every saddle and every `d>=2`.

Since `theta=-(1-t)D_t` and `s` is even, the moment coordinate of the analytic logarithmic image satisfies

\[
H_U(t)=-\frac{v}{s!(m-1)!}t^s+O(t^{s+1}).
\]

This conclusion uses the full derivative state: the leading information can sit in a high derivative block even when the first few Taylor coefficients of the moment coordinate vanish.

The negative-power terms of the exceptional vector have `n<m`; their first possible nonzero derivative block is at least `H-m=s+1>0`. They therefore never reach the `U` block. All moment components of every local solution have the form analytic plus analytic times `log t`, with no scalar pole. The logarithmic coefficient has order at least `s`.

The usual power-series majorant argument applies: the recurrence inverses are `O(1/n)` for large indices and the regular coefficient matrix is analytic in its disk. The analytic, adjoint, and post-resonance series converge locally. Combined with the independent analytic solutions, the exceptional solution supplies the missing dimension and has exactly one logarithm.

For a positive local loop, `log t` gains `2pi i`, so

\[
T_r-I=H\otimes(2\pi i\lambda_{\rm loc}).
\]

This proves nontrivial rank-one unipotent monodromy on the displayed homogeneous realization. It is not inferred from the location of a singularity alone.

## 5. Reciprocal normalization and supplied jets

The adjoint pairs to 1 with the normalized exceptional solution: its leading product is `a_0e=1`, and the conserved pairing cannot change. It pairs to zero with `H`, which is analytic. Therefore the reciprocal rescaling

\[
\widehat h=-(m-1)!H,
\qquad
\widehat\ell=-\frac{2\pi i}{(m-1)!}\lambda_{\rm loc}
\]

preserves `T-I=widehat h tensor widehat ell` and gives

\[
\widehat h_U(t)=\frac{v}{(2d+2)!}t^{2d+2}+O(t^{2d+3}),
\qquad\widehat\ell(\widehat h)=0.
\]

The two signs and the `2pi i` factor are consistent. No unknown original period coefficient is used to fix this scale.

Independent exact reconstruction verifies the entire resonance obstruction and every supplied entry of `a_0,a_1,a_2` and `widehat h_0,widehat h_1,widehat h_2` for:

- `d=2`: `H=21`, dimension 63, `m=14`, leading image derivative block 6
- `d=8`: `H=21`, dimension 63, `m=2`, leading image derivative block 18
- `d=9`: `H=23`, dimension 69, `m=2`, leading image derivative block 20

The Laurent inverse coefficients, primal and adjoint recurrence residuals, and conserved pairing coefficients all vanish exactly in the cubic field. Selecting any of its three real embeddings gives the corresponding saddle. These are local normalized seeds, not cross-saddle connection values.

## 6. Ore intertwiner and global homogeneous pairings

Set `n=2d-4`, `eta=min(n,12)`. The constant and `z` parts of

\[
L_2(\theta+1)^n=\theta^\eta L_d
\]

are verified by separate polynomial identities. The necessary noncommutative rule is `theta z=z(theta+1)`; commuting `theta` through `z` without this shift would be wrong.

The identity holds for all `d` by two elementary exponent cases. For `n<=12`, the powers of `k` in `Q_d(k-1)` compensate `k^eta`, and `P_d=P_0`. For `n>=12`, `eta=12` and `P_d=P_0(k+1)^(n-12)`. Both yield the same constant part and the same shifted `z` part. The finite code checks are regressions for this exact all-`d` calculation.

Thus `P=(theta+1)^n` maps solution germs of `L_d` to those of `L_2` and commutes with continuation on every permitted path. Its induced map between derivative companions is legitimate even when additional derivatives must be reduced using the differential equation. No injectivity or surjectivity on the full nonminimal solution spaces is required; Euler kernel directions may remain.

The canonical saddle image is not killed. Its lowest moment term has order `2d+2`, and applying the even-order operator `P` gives the nonzero leading term `v t^6/6!`. Local monodromy intertwining places this vector in the target rank-one image. Since the target canonical generator has the same leading term, the proportionality constant is exactly 1:

\[
P\widehat h_j^d=\widehat h_j^2.
\]

Using the two rank-one factorizations then gives `widehat ell_j^d=widehat ell_j^2 P`. This implication remains valid in the presence of a kernel of `P`; vectors in that kernel are automatically annihilated by the appropriate row.

After matched continuation stems, the same identities hold at a common basepoint. Therefore

\[
\widehat\ell_i^d(\widehat h_j^d)
=\widehat\ell_i^2(\widehat h_j^2).
\]

The normalized homogeneous connection and its canonical leading coefficients contain no `M`, proving the claimed `M` independence as well. Saddle labels and stems remain part of the data. Different stems change the transported monodromy representation; the theorem does not erase path dependence.

All 162 directly represented jet coordinates in the supplied `d=8,9` intertwining witnesses were independently checked. The global invariance itself follows from the exact differential identity and normalization, not from those finite jets.

## 7. Section 8: conditional full-core extension and restoration

### 7.1 What must remain assumed

The full-source claims require the actual finite rational source closure, including parameter-derivative channels, and a realization ordinary at all three saddles. These inputs are not expanded into a new full-source matrix in this package. They retain their previous review status.

Subject to those inputs, clearing the exact moment and source transfer by a common polynomial produces the same moment companion structure. The source derivatives reduce through an ordinary source system. Only the moment bottom row acquires the singular inverse leading matrix; its residue is again `e b_full`, with `e` confined to the final moment block. Source columns cannot contribute to the trace, so `rho=2d+3-H` remains valid.

The source equations do not depend on the moments. Starting the exceptional solution with the moment-only vector `e` therefore keeps every source coordinate zero. The forced-resonance argument survives exactly, and its image is source-free. Extra polynomial boundary coordinates are ordinary as well. Enlarging the clearing polynomial increases the companion order and changes `m`, but leaves `s=H-1-m=2d+2` and the canonically normalized moment image unchanged.

Thus the rank-one conclusion is a valid structural implication of the specified source hypotheses. It is not a theorem about arbitrary source extensions or a replacement for checking those hypotheses on the actual full closure.

### 7.2 Restoration does not annihilate the bad direction

The limiting Pearson polynomial is exactly

\[
x^4[(x-1)^6(x+2)-(x+1)^6(x-2)]
=-4x^4(2x^6-5x^4-12x^2-1).
\]

The leading reconstruction coefficient is nonzero. On the eigenline with normalized moments `(1,u,u^2)`, the cubic relation therefore extends the moment sequence to `u^(d-2)` at every fixed reconstruction index. This proves `R_(d,infinity)v=u^(d-2)!=0` uniformly in fixed `d`.

For local restoration, a proper Euler fraction is an ordinary inverse problem at a nonzero saddle. Applied to an analytic-plus-holomorphic-log germ, its logarithmic coefficient is integrated at least one extra order; its homogeneous Euler kernels are analytic and create no new local monodromy. The absence of scalar poles proved above is essential here, since integrating a pole could otherwise create another logarithm.

Accordingly the constant leading part of the rational restoration row supplies the first logarithmic term. Applying `-M^(2d)theta^(2d)` to the canonical image produces

\[
-\frac{M^{2d}u^{d-2}}2\,t^2+O(t^3),
\]

which is nonzero. This concerns the induced monodromy image; it is not permission to choose arbitrary Euler integration constants when applying a rational operator to an isolated analytic vector. The fixed actual boundary data are retained, and analytic kernel additions do not alter this logarithmic coefficient.

Thus scalar and core bad-row kernel conditions agree under the stated actual restoration. The original fixed `d` and its costs are not replaced by `d=2` or `d=8`.

### 7.3 Actual cyclic pairings

For the actual basic moment/source sequences, changing `d` only changes their common `(k+1)^(-2d)` factor. Hence `(theta+1)^(2d-4)` maps the actual `d` germs coefficientwise to the corresponding `d=2` auxiliary germs, including parameter-derivative sources. It continues on matched paths and commutes with `E_16=(I-T_16)/2`.

On the continuation-cyclic modules generated by those germs, the conditional full-core rank-one result and the nonzero canonical image mapping yield the stated row identities. If a local monodromy acts trivially on a particular cyclic submodule, both corresponding row restrictions vanish, so the argument does not assume every ambient image is actually reached by every input germ.

The resulting identities for `widehat ell_j(E_16 v_a)` and `widehat ell_j(v_a)` are therefore valid **conditional statements**. They neither compute the values nor license changing the original admitted arithmetic degree.

## 8. Paths, convergence disks, and stopping boundary

The transport formula

\[
\widehat A_{iB}=\widehat\ell_{i,\mathrm{loc}}(z_i)
F(z_i,z_B;\text{matched stems})
\widehat h_{B,\mathrm{loc}}(z_B)
\]

has the correct orientation: the vector moves from the B endpoint through the common basepoint to the i endpoint, where the local row acts. Equivalently the row transports by the adjoint equation. The connection, endpoints, loop orientation, and chosen stems are all necessary data.

For the B embedding, the other saddle locations in the `t` coordinate are `1-lambda_B/lambda_i`. The exact root isolators above show their absolute values exceed 1; `z=0` corresponds to `t=1`. Thus the regular matrix coefficients are analytic for `|t|<1`, and the stated Frobenius constructions converge there. At other saddles, the nearest singularity distance must be used as the source says.

No numerical or exact cross-saddle evaluation is included. In particular a source leading coefficient, an eigenvector, a residue row, or a local Taylor jet is not being misidentified as `A_iB` or `c_B`. No integer relation or continuation word has been certified.

## 9. Reproduction

Run from this directory:

```text
python independent_checks.py
```

The checker reports 26 exact verification groups, including symbolic full-five-moment transfer derivation, all denominator and asymptotic data, the two companion exports, exact root isolators and residue trace certificates, all supplied primal/adjoint jets at three degrees, and 162 intertwining coordinates. Results are saved in `independent-check-results.json`.

These exact computations corroborate the audited mathematical proof. The source-closure and source-ordinariness conditions remain explicit, and the unresolved global transport and arithmetic steps remain unresolved.
