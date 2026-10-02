# Independent audit: actual full source closure and full-core saddle theorem

Date: 2026-10-02 UTC

## Verdict and advancement over the prior audit

**PASS. No mathematical gap or required correction was found within the stated scope.** The package supplies an explicit finite rational closure for the actual value and parameter-derivative sources, includes the required truncated-source boundaries and inverse-Euler states, and proves that the whole source subsystem is ordinary at all three saddles.

This resolves the source-closure and source-ordinariness dependencies retained in Section 8 of the previous homogeneous transport audit, for every original `M>=3`, every direction `q`, and every fixed integer `d>=2`. The full-core rank-one unipotent saddle conclusion, pole-free moment form, nonvanishing restored mode, and actual continuation-cyclic degree comparison now have those particular dependencies discharged.

The unchanged-order full core is also globally Fuchsian in the displayed gauge. The concrete `M=3,d=2` matrix has dimension 188, and **all 855 nonzero entries** independently match the rebuilt moment, source, boundary, and Euler-chain blocks. The audit verified more than the pole pattern alone.

The generic-complex-parameter construction is valid at noninteger parameters, with the two-location sign and derivative convention as stated. Removability at integer parameters after `E_16` still uses the separate existing finite-polynomial-principal-part result; it is not proved merely by this ambient companion. The degree comparison remains a statement about actual continued germs and matched paths, not an indiscriminate componentwise map between every auxiliary realization.

No connection pairing, integer cancellation, finite-type bound, common pullback, or positive energy margin is computed here. The original admitted degree and arithmetic costs remain. No period-vanishing hypothesis is used by the closure argument.

## Frozen sources and independence

Main manuscript:

`../lobachevsky-full-source-closure-20261002/ACTUAL_FULL_SOURCE_CLOSURE.md`

SHA-256: `97872486a4883443c60fb4d159266e18b56bc03dbc366f816c90d6cfb8611395`

Concrete matrix:

`../lobachevsky-full-source-closure-20261002/full-companion-M3-d2.json`

SHA-256: `10b449ff349161c54b7777cd22b46805106a98698e47c8d0d53c79697b793c45`

The original audit verified all 14 reviewed output-file hashes before and after the exact calculations; the published scientific subset has its own current fingerprints. The preceding homogeneous audit and the relevant original Pearson and universal-crosswalk formulas were inspected. No author code was imported or executed.

The independent implementation starts from the original **seven-coordinate** state `(u_0,...,u_4,value,raw derivative)`, derives its sourced transfers, and only then takes the high-three/source quotient. It separately reconstructs the entire sparse exported differential matrix and compares its rational forcing output to the independently derived transfer.

## 1. Actual sourced transfer, including intermediate source updates

For a single source position, the full Geronimus formula uses the new Pearson polynomial `x^4 B(x)`, its value `a^4 D` at `x=a`, and its quotient by `a^2-x^2`. The identity

\[
\frac{x^4B(x)-a^4D}{a^2-x^2}
=x^4Q_2(x)-D(x^2+a^2)
\]

is exact. Substituting the full zero-moment formula and applying the two relations that recover `u_1,new` and `u_2,new` cancels precisely the old `u_0` and `u_1`. The resulting formula is

\[
u_{2,\mathrm{new}}
=\frac{S_{\mathrm{new}}(1)-F_{\mathrm{old}}(x^4Q_2)}D.
\]

The source in this equation belongs to the new parameter `J+1`. Therefore it must be evaluated on the updated source pair `C_J(value,derivative)`. This gives exactly the stated `K_J` block. The sign of the derivative update `2xi/g^2` and the row `sigma_phi=(phi+xi phi',xi phi)` are correct.

For the Christoffel step, the original Pearson polynomials are divisible by `x^4`. Thus the high-moment reconstruction has no hidden dependence on the first two moments. At every recovered moment, the source row includes both the value and raw derivative, evaluated at the old parameters. Multiplication by `(b^2-x^2)^6` then gives the stated moment block and source product-rule block, whose derivative entry is `-12xi(b^2-xi^2)^5`.

These identities prove closure of the **sourced** high-three quotient for arbitrary input coordinates. They do not merely establish its source-free subspace. The finite circuit uses exactly two Geronimus steps and six Pearson recovery steps in the Christoffel transfer; it specifies a rational matrix for every fixed parameter, rather than positing an unknown differential equation.

The normalized composition has the correct order `N(k,2k+2) J(k,2k+1) J(k,2k)`. All intermediate source updates are retained. Independent symbolic reconstruction at `xi=1/3` reproduces every entry of the serialized `5x5` ray witness; a separate reconstruction at `xi=2/3` supplies the second forcing block used to check the full matrix.

### The factor M in the derivative channel

At the ray, `r_(k,2k)(Mx)=M^(8k)R_(k,2k)(x)`, so differentiation in the original variable gives `M^(8k-1)R'`. Hence the dimensionless source coordinates are exactly

\[
(S,T)=(\gamma_k v,\;M\gamma_k z).
\]

Using `gamma_k z` without the factor `M` would be incorrect. The moment gauges and gamma ratio cancel the remaining powers of `M` in both `A_d` and `B_d`. The independent checker also verifies this normalization directly on raw seven-state transfers at several nonunit values of `M`. This scaling leaves the actual node positions, original coefficients, formal parameter, and arithmetic problem intact.

## 2. Value and parameter-derivative differential closure

The product-rule source transfer has lower-right block

\[
\begin{pmatrix}\tau_d&0\\\partial_\xi\tau_d&\tau_d\end{pmatrix}.
\]

The polynomials `q_s,p_s` have common degree `n=2d+16`, with leading coefficients 16 and 256. Their parameter derivatives have degree at most `n-2`. Consequently the leading differential coefficient is exactly

\[
l_n=16(1-16z),\qquad\partial_\xi l_n=0.
\]

The leading coefficient's independence of the parameter is essential: differentiating the source equation does not create a new top-order denominator or a hidden additional leading term. The displayed `2n`-dimensional companion simultaneously governs `S` and `T=partial_xi S`; it keeps every required derivative of both channels.

The complete `k=0` boundary is correct. One has `S(0)=1`, `T(0)=0`, and `q_s(-1)=partial_xi q_s(-1)=0`, so

\[
L_sS=0,\qquad L_sT=-(\partial_\xi L_s)S.
\]

Every source companion entry has denominator dividing `z(1-16z)` and numerator of degree at most one in `z`. This holds for every fixed complex parameter, without division by that parameter. Thus all source solutions, not just the original Taylor branch, are ordinary at every finite point other than 0 and `1/16`.

The saddle eigenvalue polynomial has nonzero values at 0 and 16, with

\[
\chi(16)=-6377336274944.
\]

Its roots are distinct by the previous exact audit. None of their reciprocals is a source singularity. Source value and parameter derivative are therefore ordinary at every saddle on every continued branch.

## 3. Truncation, rational Euler multipliers, and retained kernels

The moment recurrence starts at `k=1`, whereas the source series includes its constant term. Introducing `c_r'=0` and using `S_r-c_r` is therefore necessary. Summing the recurrence gives exactly

\[
L_dU=z\sum_r Q_d(\theta)B_d(\theta,\xi_r)(S_r-c_r,T_r)^t,
\]

with rational multipliers interpreted coefficientwise on `k>=1`. The separate initial moment term is zero because `Q_d(0)=0`; that does **not** eliminate the source truncation term.

The coefficient denominators have the stated safe factors. For `0<xi<1`, their roots are nonpositive: fixed roots from the gamma, gauge and Pearson factors, and roots `(-1±xi)/2`, `(-2±xi)/2` from the source factors. No denominator meets a positive coefficient index.

Partial fractions therefore yield a finite collection of exact chains

\[
z y_1'=\alpha y_1+f,\qquad
z y_j'=\alpha y_j+y_{j-1}.
\]

Their actual Taylor solutions have coefficients `f_k/(k-alpha)^j` for `k>=1`. When `alpha=0`, the prescribed zero constant coefficient is necessary and is explicitly retained. The ambient system still includes all homogeneous Euler kernels. Repeated poles and coalescing poles produce longer or merged chains, not missing solutions.

At a nonzero saddle, `1/z` is analytic. Every such chain is an ordinary system there, even though its homogeneous solutions can have nontrivial monodromy around zero. This correctly separates local saddle ordinariness from global behavior around the origin.

The source bound `B_d=O(k^-4)` gives

\[
\deg\operatorname{polynomial\ part}(Q_dB_d)\le H_d-4
=\max(17,2d+1)<2d+16=n.
\]

Thus its entire polynomial part is read directly from already present source jets. No differentiated source equation needs to be solved again, and no extra factor `(1-16z)^-1` is introduced into the forcing row. The complete forcing is `zGZ` with `G` constant in `z`.

## 4. Why the degree and denominator arguments are uniform

The source degree estimate survives all transfers. In the Geronimus step the source row has growth at most `k^7`, the source update is `O(k^-2)`, and the denominator is of order `k^7`. The resulting source moment entry in row `e` is `O(k^(2e-6))`.

For Pearson recovery of `u_j`, the direct fixed-node source has growth at most `k^7`, division by `kappa` removes one power, and the polynomial coefficient bound supplies the induction `O(k^(2j-4))`. The Christoffel multiplier then gives `O(k^(2e+8))` in row `e`.

After two Geronimus steps, the source coordinates are `O(k^-4)` and accumulated moment forcing is `O(k^(2e-8))`. Applying Christoffel makes both contributions `O(k^(2e+4))`. The gamma ratio contributes `O(k^-8)` and the output moment gauge contributes `O(k^-2e)`, proving `B_d=O(k^-4)` for every fixed degree and location. No finite sample is used to infer the exponent.

The safe common denominator follows directly from the denominators of the three raw transfers and the two normalizations. Its degree is

\[
6+26+2d+2+6+8(M-1)=2d+8M+32.
\]

Coincident factors still count with their multiplicities, so they do not change this product's degree. The safe denominator is divisible by `Q_d`: in particular the needed extra `(k+2)` factor is supplied by the Pearson factor `4k+8`. All positive coefficient indices lie in the legal cone.

For any monic clearing polynomial divisible by `Q_d`, the moment numerator has exact degree `H` and leading matrix `A_infinity`, while each source numerator has degree at most `H-4`. Hence the leading moment block remains `I-zA_infinity`. The enlarged operator is `E(theta-1)L_d`, so it contains the original homogeneous logarithmic solution. This justifies the enlarged local rank-one conclusion. The separate global-Fuchsian claim concerns the **unchanged-order** realization, where `G` is constant; it need not be inferred for every enlarged elimination gauge.

## 5. Full-core residue, monodromy, and scalar restoration

The source block has no moment feedback and is ordinary at a saddle. Only the final moment derivative row contains the inverse of `I-zA_infinity`. With `t=1-z/r` and spectral projector `Pi=vw`, the full residue therefore has the form `e b_full`, where `e` occupies only the last moment block.

More explicitly, if the source coupling is `(I-zA_infinity)^-1 G` in the z-connection, its t-residue is `-Pi G/lambda`. This appends source entries to the row but does not affect its contraction with `e`. The homogeneous residue calculation remains

\[
b_{\rm full}e=2d+3-H_d=-m<0.
\]

Thus the full residue has exactly rank one. Since `nI-R_full` is invertible for every positive integer `n`, there are `D_full-1` convergent analytic solutions, parametrized by its zero eigenspace.

The invariant subspace `Z=0` contains the previously audited homogeneous logarithmic solution. That solution is not analytic, so together with the analytic solutions it spans the full solution space. It follows that the full local monodromy is nontrivial rank-one unipotent, with **exactly the same source-free canonical image**. This argument proves more than rank one of the residue; it supplies the nontrivial variation and excludes extra logarithmic rows from source or Euler directions.

All moment coordinates of the exceptional homogeneous solution have no scalar pole. The other basis vectors are analytic. Therefore every full-core moment solution is analytic plus a holomorphic logarithmic coefficient times `log t`, again with no scalar pole.

The fixed-degree restoration uses rational rows with ordinary Euler inverse realizations at a saddle. Because there are no scalar moment poles, these inverses introduce no new logarithmic row. Source restoration terms remain analytic there. The nonzero limiting row `R_(d,infinity)v=u^(d-2)` then gives the canonical restored image

\[
-\frac{M^{2d}u^{d-2}}2t^2+O(t^3).
\]

The same sign, scale and nonvanishing found in the previous audit remain valid. Analytic Euler kernel additions do not change this induced logarithmic image. Thus restoration does not annihilate the unique bad direction or create another one.

## 6. Global Fuchsian property and the concrete export

In the unchanged-order gauge:

- source companion rows have denominator `z(1-16z)` and at most linear numerators
- Euler rows have denominator `z`
- moment rows use the simple-pole inverse of `I-zA_infinity` and at most an additional `1/z`
- moment-to-source coupling is `(I-zA_infinity)^-1G`, with `G` constant

The saddle roots are simple and disjoint from 0 and `1/16`. All finite poles are therefore simple. Since `A_infinity` is invertible, its resolvent is `O(1/z)` at infinity; the remaining blocks also have that decay. In the coordinate `w=1/z`, the transformed connection consequently has at most a simple pole. Thus the entire unchanged-order system is Fuchsian in this gauge for every fixed `M,d`.

For the exported example, the independent reconstruction verifies:

- 63 moment coordinates
- two 40-coordinate value/derivative source blocks
- two retained constant boundary coordinates
- 43 Euler-chain coordinates
- total dimension 188

The checker reconstructs all source and Euler rows from the polynomial source equation and metadata, not merely from their pole sets. It recovers the forcing output `G` by multiplying the exported coupling by `I-zA_infinity`, proves that every entry is constant, reconstructs its rational coefficientwise action, and compares it exactly with independently derived `Q_d B_d` for both `xi=1/3` and `xi=2/3`. The constant columns are verified to subtract the polynomial part's constant coefficient, and each value Euler chain is verified to be driven by `S-c`.

Every moment block also matches the previously audited polynomial companion. The complete support and all 855 rational entries agree. Separately, all 855 denominators divide the allowed squarefree finite-pole polynomial, and each numerator has lower degree than its denominator. These reproduce the 2,565 entrywise pole/infinity assertions independently.

## 7. Degree comparison and generic universal parameter

### Actual continued germs, not arbitrary auxiliary coordinates

Changing `d` changes the common source and moment coefficient factor by `(k+1)^(-(2d-4))`. Thus `P=(theta+1)^(2d-4)` maps actual core and basic source germs to their degree-2 counterparts. Analytic continuation on matched paths preserves these identities, and `P` commutes with `E_16`.

The local full-core rank-one image is source-free and canonically normalized. The already proved nonzero image identity `P hhat_(r,d)=hhat_(r,2)` therefore yields the bad-row identities on actual continuation-cyclic modules. No isomorphism of whole auxiliary state spaces or their dimensions is asserted.

The forcing shift is correct. Since `B_d/B_2=((k+1)/(k+2))^(2d-4)` and `V_d/V_2=(k+1)^(-(2d-4))`, their product scales by `(k+2)^(-(2d-4))`. Consequently `P(zF_d)=zF_2`, whereas `PF_d=F_2` would generally be false. All boundary indices are carried with this same coefficient convention.

### Two-source universal crosswalk

For rational `0<xi<1`, the two source weights `+1/2` at `xi` and `-1/2` at `1-xi` form an odd residue-pair sequence. Its finite odd Fourier expansion may contain nonprimitive frequencies; the original contour/Pearson identities remain valid by linearity on that full finite odd Fourier space. This step does not impose a period relation or claim that the auxiliary sequence is one of the original primitive arithmetic directions.

The even Cauchy moment has reflection `J_(e,k)(1-xi)=-J_(e,k)(xi)`. Combining the two weights with the actual identity `u_tilde=-sum c J` gives `u_tilde=-J_(e,k)(xi)` and hence the displayed normalized universal moment with its negative sign. The derivative source at the second location is the derivative in its own variable before evaluation at `1-xi`; it is not the negative derivative of a composite function. At `xi=1/2`, the coincident weighted pairs cancel, as does the universal moment.

Coefficientwise holomorphy in the open strip and the identity theorem extend the rational-location identities to that strip. The Bernoulli/trigamma coefficient specification then gives meromorphic continuation in the parameter. This provides a genuine universal-germ extension, rather than inferring one from a fixed finite conductor's sampling span.

The source companion's leading coefficient is independent of complex `xi`, so it remains ordinary at the saddles for every fixed parameter. For generic noninteger parameters, the Euler roots may be positive or nonreal, but positive integer roots can occur only at integer parameter values in the displayed denominator list. Thus coefficientwise inverses on `k>=1` exist at all noninteger parameters. Coalescing roots can be merged or treated by cascaded factors; they do not introduce new actual parameter singularities.

The claimed extension through integer points **after** `E_16` depends on the separately established finite-polynomial-principal-part/removability theorem. This audit accepts that as a separate input, not a consequence of the ambient source companion. No Fourier cutoff, finite-type estimate, or global connection value is newly certified here.

## 8. Reproduction and stopping boundary

Run:

```text
python independent_checks.py > independent_checks.out
```

The checker completed **27 reported exact groups**: symbolic sourced transfers at two locations, raw-M derivative/gauge normalization, generic source equations and their boundaries, denominator/order checks, complete reconstruction of the 188-dimensional export, all 2,565 entrywise pole/infinity assertions, and correctly shifted degree comparisons. Outputs are in `independent-check-results.json` and `independent_checks.out`.

These finite checks corroborate the all-parameter algebraic and analytic arguments above. The package closes the specified source dependencies of the prior audit while leaving numerical transport, pairing evaluations, integer continuation words, original arithmetic costs, and the conjecture itself unresolved.
