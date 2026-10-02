# Independent audit: the local-to-global gap and all-word 16-half-part blindness

Publication note: the source fingerprints quoted in this report identify the reviewed originals. Navigation and reproducibility-only transformations and current file fingerprints are recorded in `../SOURCE_PROVENANCE.json`. The mathematical verdict and its stated dependencies are unchanged.

2026-10-02. Independent report. The reviewed file is `../lobachevsky-exact-coupling-20261002/LOCAL_TO_GLOBAL_GAP.md`. This audits the logical interface to the accepted local theorems, not the original arithmetic or unreviewed saddle hypotheses.

## Verdict

**PASS, with three scope clarifications and one stronger proved lemma.** The reviewed report correctly separates the actual d=2 local coefficient from the physical period, retains the q-dependent fixed d, distinguishes a local half-vector from transported saddle pairings, and preserves the integer-word, common-geometry and arithmetic obligations. It makes no unwarranted proof of Milnor's conjecture.

The clarifications are:

1. On any domain where B_2 is already Q-injective, the proposed inclusion ker(Ξ_id) ⊆ ker(B_2) is **logically equivalent to Q-injectivity of Ξ_id on that domain**. Calling the inclusion a missing bridge is accurate; treating it as automatically a weaker theorem is not.
2. The integer condition displayed in the report belongs to the specified commutator family and depends on the inherited saddle hypotheses. It is not a criterion for every possible global continuation word.
3. “16” is the monodromy label; its point in the generating-function variable is r_16=1/16. All local approaches, projectors and transports below use this point.

The stronger statement is that **the entire family of 16 half-parts after arbitrary reachable continuation words is independent of the formal period coefficient X in a+Xb**, with M,q,d held fixed. Its exact meaning and limits are proved next.

## 1. All-word blindness theorem

Fix an admitted M, original q and admitted fixed d≥2. Work in the actual finite first-order linear realization, with its source jets, polynomial boundary coordinates and Euler restoration coordinates. Let v_a,v_b be its actual initial-germ vectors at a regular basepoint. Choose a fixed approach to r_16, denote the corresponding based local monodromy by T_16, and put E=(I−T_16)/2 on the actual generated module.

Let ρ be continuation along based words avoiding the registered singularities. For every reachable word w and every constant scalar X, or indeterminate X after extending scalars to C[X],

    E ρ(w)(v_a+Xv_b) = E ρ(w)v_a.                    (A)

In particular, after transporting to the fixed local 16 disk, every finite or infinite half-integer Puiseux jet of ρ(w)(a+Xb) equals that of ρ(w)a. This holds separately for every actual embedding without imposing any period relation there.

### Proof, including the full-vector issue

The accepted full-extension theorem proves every continued scalar b_d branch holomorphic at r_16. In the actual realization this also applies to v_b, rather than only to its target scalar output: its source coordinates are zero; its homogeneous high-three-moment equation has ordinary highest derivative matrix at r_16; polynomial boundary coordinates are analytic; derivatives of these moment germs are analytic; and each inverse Euler restoration is ordinary at this nonzero point and has analytic homogeneous solutions. Thus no hidden auxiliary coordinate of the actual b-vector contributes 16 monodromy.

Continuing first by any w produces another reachable b-vector. Local continuation around r_16 fixes that vector. Consequently

    (I−T_16)ρ(w)v_b=0,

and (A) follows by linearity. Transport between the basepoint and local disk preserves the equality. Taking any half-jet coefficient preserves it as well. This uses the all-branches theorem, not merely analyticity of the original b branch. It does **not** require E and ρ(w) to commute. ∎

Equivalently, define the monodromy-invariant orbit span

    V_b = span_C{ρ(w)v_b : w reachable}.

Then E annihilates V_b, and every map Eρ(w) factors through the quotient by V_b. Every conjugate ρ(w)^−1 T_16 ρ(w) fixes v_b and in fact V_b pointwise. An arbitrary linear pairing applied after Eρ(w), including a genuinely transported saddle covector, is still X-independent.

### Exactly what this theorem excludes

At fixed q, the data consisting solely of these half-parts cannot distinguish the different members of the formal affine family a+Xb. In particular no calculation of such half-parts alone can use the equality X=0 to change a nonzero half-part into zero. The physical coefficient X=Ξ_id(q) must be selected by additional global information.

This is **not** a proof that no global bridge can exist. Full analytic jets at 16 need not be X-independent; other singularities and global boundary conditions can detect b. Nor is it a theorem that there is no set-theoretic function from half-jet data to Ξ(q): on a B_2-injective family the half-jet already determines q, so Ξ(q) is tautologically a function of that datum. What the accepted local results lack is an independently justified global rule for this physical function or for the selected coefficient X.

A simple abstract countermodel to the purported local implication is a_q(t)=q t^(5/2), b(t)=1, Ξ(q)=0, g_q=a_q+Ξ(q)b. Every b branch is analytic and B_2(q)=q is injective, yet Ξ is identically zero. This is not a model of the original global period construction; it proves only that the displayed local hypotheses do not logically entail the desired inclusion.

## 2. The kernel statement has the full conjectural strength on injective families

Let V_M be the admitted rational direction space at a fixed modulus, and regard B_2:V_M→C and Ξ_id:V_M→R as Q-linear maps. If B_2 is injective on V_M, then

    ker(Ξ_id) ⊆ ker(B_2)
       ⇔ ker(Ξ_id) ⊆ {0}
       ⇔ Ξ_id is Q-injective on V_M.                  (B)

The same reasoning applies to any specified subspace where B_2 is proved injective. It neither presumes nor proves B_2-injectivity at other moduli. The reviewed report's phrase “such as” is appropriate: a global argument could establish period independence without factoring through B_2 at all.

A useful wording refinement is “Q-linear local map,” rather than “rational map,” since the latter can mean a rational function in algebraic geometry. The nonzero normalization between the cyclotomic coefficient map and B_2 does not affect their kernels.

## 3. Fixed d, coefficient cancellation and branch scope: PASS

The accepted actual-coefficient theorem and independent audit prove:

- At d=2, on the original source approach,

      B_2(0) = (8√2 M^4)/(3π^4)
        · Σ_(r=1)^(M−1) c(r) sin^4(πr/M) cos(πr/M).

- For **every fixed admitted d≥3 and every reachable branch**, the coefficient of t^(5/2) is identically zero. The target has the lower-bound form A(t)+t^(7/2)C(t), without a claim that C(0) or the entire half-germ is nonzero.

The all-branch cancellation is an identity on the whole leading source space, not a consequence of fixing the original source normalization after arbitrary windings. This supports the reviewed report's warning exactly.

The original construction chooses a sufficiently large fixed d after fixing q, potentially depending on q and the embeddings. One cannot exchange that quantifier for “d=2 works for every q,” nor substitute a d=2 coefficient into a proof performed at a larger d. Conversely, the d≥3 cancellation proves neither absence of a higher half-part nor vanishing of any period. The blindness theorem (A) applies at each admitted fixed d independently of these leading-order distinctions.

## 4. Normalized saddle transport and integer words: PASS with conditional labels

For a chosen local half-vector e_16 at z_16 near 1/16 and matched path γ_16, the normalized connection report supplies

    Ev_a = F(z_*,z_16;γ_16^−1)e_16(z_16).

If the inherited rank-one saddle description is certified on the actual required module, the relevant quantities are

    c_j=ℓ_j(Ev_a),       A_ij=ℓ_i(h_j).

The path-normalized covectors are part of these definitions. Nonzero e_16, Ev_a, B_2 or κ does not imply c_j≠0; a covector can annihilate a nonzero vector. An asymptotic matrix eigenvector cannot replace the transported vector or covector. The adjoint equation λ′=−λA_full is the correct equivalent transport procedure, not a solved connection coefficient.

The reviewed commutator family's cancellation equation is

    ℓ_i(v_a)−2εc_i = 2Σ_j n_j A_ij c_j,
    n_j∈Z, ε∈{0,1}.

The integers are essential. Complex linear solvability is not an actual word. Under the original physical relation ℓ_B(v_a)=0 and the required rank-one assumptions, the sole B-commutator preserves that relation; clearing another saddle requires the stated exact equality ℓ_i(v_a)=2n A_iB c_B. None of the local injectivity results proves it. Failure of this family would not exclude a different global word; success would still need the common pullback and arithmetic steps.

There is an additional useful warning for a genuine period bridge: **even complete evaluation of the c_j alone does not automatically recover Ξ**. These pairings inspect only Ev_a. The analytic-at-16 component (I−E)v_a can acquire nontrivial saddle data after transport and must be retained.

## 5. Physical period extraction and a concrete next global theorem

### 5.1 Conditional initial-saddle equivalence

Under the inherited actual rank-one/single-log B hypotheses, write T_B=I+h_B⊗ℓ_B with h_B≠0. The initial physical g is analytic at B, while the actual b has a nonzero logarithm there. Hence (T_B−I)v_b≠0, so β_B:=ℓ_B(v_b)≠0. Applying ℓ_B to g=a+Ξ_id(q)b gives

    Ξ_id(q)=−ℓ_B(v_a)/β_B,
    Ξ_id(q)=0 ⇔ ℓ_B(v_a)=0.

One may normalize ℓ̃_B=ℓ_B/β_B and h̃_B=β_B h_B, preserving T_B and making ℓ̃_B(v_b)=1. With c_B=ℓ_B(Ev_a), the decomposition

    ℓ_B(v_a)=ℓ_B((I−E)v_a)+c_B

shows that Ξ_id(q)=0 forces only

    ℓ_B((I−E)v_a)=−c_B,

not c_B=0. The analytic-at-16 sector can precisely cancel the half-sector after transport to B. This is where the initial physical period information can survive despite (A). No initial B-regularity assertion is being made for arbitrary continued g branches.

For an independent **actual physical B-connection certificate**, at the original admitted fixed d and on the original-germ paths, the required content is:

1. Construct/certify the actual full realization and the B-saddle obstruction functional L_B, including the relevant source, boundary and Euler coordinates. Rank-one notation may be used only after its hypotheses are verified.
2. Prove on the specified physical approach that the actual g is B-regular, so L_B(v_g)=0, and that β_B:=L_B(v_b) is nonzero, with its normalization fixed.
3. Give a genuine global connection representation for L_B(v_a), retaining both the normalized half-vector and the actual analytic-at-16 initial data. A normalized adjoint solution transported to the original basepoint, or an exact convergent integral with controlled boundary terms, would qualify. Merely defining L_B(v_a) as an unknown connection constant would not evaluate it.

These statements imply the exact extraction formula

    Ξ_id(q) = −L_B(v_a)/β_B
            = −[L_B(Ev_a)+L_B((I−E)v_a)]/β_B.          (C)

The algebraic implication is already proved by applying L_B to g=a+Ξ_id(q)b. The analytic certification and global evaluation are the research task, not a new assumed premise. The inherited original sheet-access input states g is B-holomorphic and gives a nonzero leading logarithm for b; those statements remain inherited, not independently certified by the accepted local coefficient reports.

This certificate is narrower and testable without claiming a winning word or a CDT margin. It also explicitly exhibits the information omitted by half-jet-only arguments. To finish period independence one would still need to prove that the numerator in (C) has trivial rational kernel on the admitted q-space, or derive another genuine global contradiction from its vanishing. On already B_2-injective families, replacing this with (B)'s inclusion has not reduced its logical strength.

### 5.2 Next transport-and-integer-membership target

For the original fixed q and its admitted sufficiently large fixed d, certify the required saddle hypotheses and actually evaluate the path-normalized c_B=ℓ_B(Ev_a) and A_iB=ℓ_i(h_B), together with the initial ℓ_i(v_a). Exact adjoint transport or a geometric intersection computation is the relevant work. No d=2 substitution is allowed.

Under Ξ_id(q)=0, the sole B-commutator already preserves ℓ_B(v_a)=0 because A_BB=0. For one further saddle with A_iB c_B≠0, its cancellation is equivalent to the **exact integer condition**

    ℓ_i(v_a)/(2 A_iB c_B) ∈ Z.                          (D)

If A_iB c_B=0, cancellation occurs in this family if and only if ℓ_i(v_a)=0 already. To clear several saddles with a sole B-commutator power, all nonzero-denominator ratios must equal the **same** integer n; every zero-denominator row must already vanish. Nonzero c_B alone is insufficient, even when all A_iB are nonzero. Reciprocal rescaling of (h_B,ℓ_B) leaves A_iB c_B, and therefore (D), unchanged.

A successful normalized transport-and-integer-membership theorem would close a genuine part of the global sheet problem. It would still leave actual common-sheet geometry, the original arithmetic/analytic costs and a positive CDT margin to be established. Failure of (D) would exclude only this word family, not all global continuation possibilities.

## 6. Embeddings, common geometry and cost ledger: PASS

Only the original physical Ξ_id(q)=0 is an available contradiction hypothesis. No other Ξ_σ(q)=0 follows from it. Algebraic conjugation of local coefficients does not transport the transcendental physical relation.

Componentwise nonzero-point monodromy, conditional on scaled-value separation, does not decouple the shared zero generator or construct simultaneous good sheets on one admissible pullback domain. Quadratic holomorphic lifting at 1/16 alone does not affect the inherited two-saddle obstruction.

Transport must not silently replace the original arithmetically certified Taylor germ by a new expansion at another point. All original prefix-denominator and height requirements remain, including fixed-q-dependent d, D_n, Q_M, α_σ and

    B_*=max(2M,13+2d),
    τ=(1−m^−2)(2B_*+4d).

No local coefficient theorem pays these costs or establishes a positive CDT margin.

## Source anchors and verification scope

- Reviewed gap report: §§1–6, especially lines 15–37, 41–67 and 71–81.
- `ACTUAL_LEADING_HALF_COEFFICIENT.md`: §§1, 6–9; its all-d restoration identity and original-approach d=2 formula.
- `INDEPENDENT_LEADING_HALF_AUDIT.md`: §§6–9, especially the all-branch cancellation at lines 202–206 and scope at line 237.
- `REGULARITY_AND_NORMALIZED_CONNECTION_DATA.md`: result at lines 7–13; §§5–8, especially full-vector normalization/transport at lines 176–188, word condition at lines 190–195 and cost boundary at lines 199–207.
- `INDEPENDENT_QUADRATIC_COVER_REGULARITY_AUDIT.md`: verdict at lines 7–19, certifying every reachable b branch analytic and separating the global review boundary.
- `EXACT_THREE_MOMENT_QUOTIENT_AND_FULL_16_MONODROMY_ZH.md`: §§3, 6–8, for ordinary homogeneous/Euler realization, formal-X splitting, all-branch monodromy and fixed-q/fixed-d costs.
- Its pinned input `ACTUAL_LOCAL_MONODROMY_AND_SHEET_ACCESS_ZH.md`: §§1–3, especially lines 103–108, used only to identify the inherited physical B condition and the next certification task.

`../SOURCE_PROVENANCE.json` records the reviewed-source and publication-byte fingerprints. This audit is a proof/logic check; no numerical monodromy, word search or additional finite rank tests are offered as evidence for a global claim.
