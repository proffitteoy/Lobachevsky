# Independent audit: fixed saddle-and-half-monodromy subgroup

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

2026-10-02 UTC

## Verdict

**PASS for the universal theorem, and conditional PASS for its fixed-target actual-ray corollary.** The whole subgroup, including inverse words and internally formed conjugates, preserves simultaneous vanishing of the fixed saddle rows on `c=0`. The high-frequency alias argument is valid. Neither result supplies a nonzero direction satisfying the original identity-embedding period relation.

The initial draft's unrestricted stem-change sentence required qualification. The author narrowed it during review. **No correction remains outstanding in the final pinned text:** common transport of the state and all local data is harmless, while arbitrary independent stem changes are explicitly outside the fixed-target claim. Section 4 below supplies an exact counterexample explaining why that qualification matters.

### Final frozen sources

From `../lobachevsky-fixed-saddle-subgroup-20261002`:

- `FIXED_SADDLE_SUBGROUP_BOUNDARY.md`: `b62317db59073edad85852ba2e898a207e09ff49676b26f22ab328699ffc26fe`
- `check_subgroup_quotient.py`: `5b1fa9d259c4a53b3afd8f6159a96cf6a33a28900802191dd140fece9aa4e1fe`
- `exact-check-results.json`: `59e74be65c7cdde7d4bc0c932adacb6ea61ea47c560077db6cf3e8110b974833`

The initial manuscript pin supplied for review was `0cf9827bf2e0cda46d91e9751c58310200a3184101193d65fe0a9eb0025d45e7`; the verdict is on the final pin above.

## 1. Direct proof on V, without assuming a faithful quotient

Let `L v = b(v)`, `C = ker(LE)`, and `K = ker(L) intersect ker(LE)`. The assumptions are exactly `E²=E`, `E h_i=0`, and `ell_i(h_i)=0`.

Put `N_i=h_i ell_i`. Then `N_i²=0`, so `T_i=I+N_i` is invertible with inverse `I-N_i`, and its integer powers are `I+nN_i`. Also `R=I-2E` satisfies `R²=I`.

For every v,

- `E T_i^n v = E v`, hence `c(T_i^n v)=c(v)`
- `E R v = -E v`, hence `c(Rv)=-c(v)`

Thus C is preserved by each generator and its inverse. On K every saddle generator and its inverse fixes v pointwise. For the reflection,

`b(Rv)=b(v)-2c(v)=0`, and `c(Rv)=-c(v)=0`.

Therefore K also is preserved by every generator and its inverse. For any word gamma and any v in C,

`b(gamma v)=0` iff `gamma v in K` iff `v in K` iff `b(v)=0`.

This proves the whole-subgroup assertion directly on V. It needs no finite-dimensionality, no independence of rows or image vectors, no invertibility of A, and no assumption that `(b,c)` gives faithful coordinates. Finite word checks below are regressions; the preceding invariant-subspace argument proves all words.

The manuscript's quotient formulas agree with this proof. Since `ell_j(h_j)=0`, the shear `I+n A_:j e_j` has inverse `I-n A_:j e_j`, even if A is singular. Its commutator formula is also exact: `Rh_j=h_j` and `ell_j R=ell_j-2ell_j E` give

`R T_j R T_j^-1 = I-2h_j ell_j E`.

The cross term is zero because both `ell_j h_j` and `E h_j` vanish. Consequently the commutator fixes every vector of C, not only its bad-row coordinates.

## 2. High-frequency corollary

Accept the displayed finite-Fourier/core formula (4) with one finite N and the matched canonical normalization. For a supported upper-half index, `N<a<M/2`. For every harmonic `1<=n<=N`,

`0<n<a<M/2<M-a<M`.

Hence n is congruent neither to a nor to -a modulo M. Every coefficient in (4) is zero, so `c(q)=0`, independently of the values of the unknown coefficients kappa. The stated `M>2N` is consistent; a nonempty upper-half support with `a>N` already forces that inequality. For the relevant integer conductors the prefactor is finite since `M>2` implies `sin(2pi/M) != 0`.

Apply Section 1 to this actual state. The existence of a word in the fixed subgroup clearing all fixed saddle rows is equivalent to their initial simultaneous vanishing: the forward direction is invariant-subspace preservation, and the reverse direction uses the identity word. No extra assumption about word length, integer exponents, or A is needed for this equivalence.

### Dependencies that remain explicit

The abstract theorem requires no Fourier or period input. Its interpretation on the actual core still requires:

1. The actual full-core projection/involution statement and annihilation of the source-free module by E
2. The fixed-stem full-core saddle factorization with source-free image and the stated nilpotence, together with the identification of the bad row with the relevant saddle obstruction
3. The finite-Fourier connection theorem and the canonical scalar/core crosswalk, including their actual-source closure/ordinariness and image-matching assumptions

The independent geometry audit in `../lobachevsky-connection-geometry-independent-audit-20261002/ADDENDA_AUDIT.md` accepts the Fourier and crosswalk deductions conditionally, and `../lobachevsky-actual-saddle-transport-independent-audit-20261002/AUDIT.md` likewise retains the full-source assumptions in the full-core extension. This audit does not promote those assumptions into newly established full-source connection data. In particular it does not evaluate N, kappa, or any initial cross-saddle bad row.

## 3. Exact boundary under Xi_id(q)=0 only

The manuscript correctly does not assume equality at any other period embedding. Its implications should be read in this order:

- `Xi_id(q)=0` by itself does not establish the additional high-support condition, `c(q)=0`, or the vanishing/nonvanishing of every initial saddle row
- Under the stated initial integral regularity and singularity of the comparison b-mode at B, the identity relation implies the initial B bad row is zero; the other rows still need actual connection data
- If one additionally has an admitted high-support direction to which (4) applies, the fixed-subgroup dichotomy holds regardless of whether Xi_id vanishes
- If all its initial rows vanish, the identity word satisfies the simultaneous-row target; no obstruction follows
- If an initial row is nonzero, this excludes only words in the fixed subgroup; a successful full-group word, if any exists, lies outside it

No admitted nonzero period-relation direction has been constructed. The algebra cannot turn the hypothetical identity relation into such a witness, cannot transfer it to other embeddings, and cannot show that a full-group successful word exists or fails to exist. The statement about the remaining puncture generator T_0 uses the separately supplied usual puncture generating system/product relation; it is not an assertion that T_0 is an independent abstract generator or that using it succeeds. Initial T_0-fixity does not imply fixity of later branches.

Scalar restoration, source-point behavior, original direction-dependent d, admissible pullback domain, integer-word and arithmetic costs, and the CDT budget are not discharged by simultaneous saddle-row vanishing. The revised manuscript preserves these boundaries.

## 4. Two sharp limitations, checked exactly

### Dropping c=0 is invalid

Take `V=C^3`, `E=diag(1,0,0)`, `ell=(1,1,0)`, `h=e_3`, and `v=e_1+e_2`. All hypotheses hold and the transvection is nontrivial. But `b(v)=2`, `c(v)=1`, and `b((I-2E)v)=0`. Thus the restriction to C is substantive.

### Arbitrary independent stem changes alter the target

Take `V=C^4`, `E=diag(0,0,0,1)`,

- `h_1=e_2`, `h_2=h_3=e_1`
- `ell_1=x_1+x_4`, `ell_2=x_2`, `ell_3=x_3`
- `v=e_1+e_2`

All three original saddle maps are nontrivial rank-one transvections satisfying the theorem. Here `c(v)=0` but `b(v)=(1,1,0)`.

Change the first and second stems independently by `gamma_1=T_2`, `gamma_2=T_1`, leaving the third unchanged. The conjugated rows are

`ell'_1=ell_1 T_2^-1=ell_1-ell_2`,
`ell'_2=ell_2 T_1^-1=ell_2-ell_1`, and `ell'_3=ell_3`.

All three new rows vanish at v; equivalently every conjugated saddle generator fixes v. Each stem-changing element belongs to the old subgroup. This is no counterexample to the fixed-target theorem: the tested joint kernel has changed. Nor does it claim these independent replacements form a distinguished puncture generating system. It explains why the revised manuscript correctly excludes unrestricted independent stem changes without a separate comparison.

By contrast common transport S of the state and all data replaces `E,h_i,ell_i,v` by `SES^-1, Sh_i, ell_i S^-1, Sv`; it preserves every hypothesis and all b,c values, and conjugates the subgroup. The final manuscript's common-transport statement is therefore valid.

## 5. Independent reproduction

Run `python independent_checks.py` in this directory. It does not import or execute the author's checker. It uses full-state symbolic matrices with arbitrary source rows, then exact nongeneric fixtures with dependent images/rows, singular A, and a nonzero invisible E-direction on C. It verifies C invariance and equality of the simultaneous-row kernels for 804 signed-generator words, including long mixed words. It separately verifies both counterexamples and 314,079 exact primitive-support alias pairs.

Result: **PASS, 2,454 symbolic/matrix assertions**, plus the separately counted alias pairs. Output is retained in `independent-results.json`. The final source hashes matched before and after execution. These regressions neither compute a connection constant nor establish a period relation; the unrestricted theorem and support conclusion rest on Sections 1–2 above.
