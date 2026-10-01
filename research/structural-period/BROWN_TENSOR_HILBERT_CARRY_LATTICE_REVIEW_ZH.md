# Tensor-Hilbert saturated carry lattice：独立复核

2026-10-01。结论：通过，正文无需修改。

被审文件：`BROWN_TENSOR_HILBERT_CARRY_LATTICE_ZH.md`。
SHA256：`62d223420a3267726ac57609a48417695fa808fe3a821d027cfcb5f2263ff8af`。

## 1. 完整 unweighted Smith，不只是 leading rank

全程保留：p 为 odd prime，p²>2D，D=hp+s、0≤s<p、p>2h+2。H_D 最大 denominator为2D−1，故 pH_D p-integral。

按 i=r+ap 分组后，pH 的非零 residue只能来自 r+s′+1=p（这里 s′为另一 residue index）。block entries正是 1/(a+b+1)。各 block最大 denominator≤2h+1<p，任意 square minor的 Cauchy determinant分子差也小于 p，所以这些 maximal minors都是 units。rectangular pairing的 rank为两个 carry counts的较小者。

count h+1 的 residues为 r<s；其 partner p−1−r 的 count只有 h，当且仅当 r<min(s,p−s)=t。因而恰有 t 个一维 radicals，且全部位于正文所列低 residues r=0,…,t−1；这同时涵盖 s≤p/2 和 s>p/2 两种情形。rank为 D−t=ρ。

monic shifted Legendre L_h 的 coefficients以 binom(2h,h) 为归一化分母，而 p>2h+2使相关 factorial及 moment denominators均 p-units。其 h 个 orthogonality equations准确杀掉 partner block。w_r=x^rL_h(x^p) 的最高项系数为1，以它替换 x^(r+hp) 是 Z_(p)-unimodular triangular change，因此得到实际 saturated lift，未将仅模 p 的 kernel当成原格的整基。

取其余 monomials为 U，pH 在 U 上的 restriction是 nondegenerate quotient pairing，故 A 为 unit。因 w_r 是 pH reduction 的 radical，H(U,W)、H(W,W) 均 p-integral。这给精确 block形状 (3)。

W×W entries中 1≤r+s′+1≤2t−1<p，故 reduction为 L_h(1)²/(r+s′+1)。L_h(1)=1/binom(2h,h) 为 unit，且 H_t 的 Cauchy determinant为 unit（2t≤p−1）。消去 p^−1 pivots的 p-integral block congruence给实际 Schur C−pBᵗA^−1B，其 reduction仍是同一 unit block。

因此完整 Smith exponents确为 −1 共ρ个、0共t个。h=0时 L₀=1，D<p/2 的情形 U为空、H_D全为unit；t=0时 W为空，全部为−1。这些端点没有被排除或误用 factorial determinant。

## 2. Tensor multiplicities 与未修正 W×W

把上述 p-integral congruence的两个因素作 tensor product，可得到完整 exponents −2、−1、0，multiplicities分别为ρ²、2ρt、t²，和为D²。这里使用的是已经证明的完整一变量 profile，故不是从 tensor leading rank猜测 next layers。

未作 Schur correction时，W⊗W 的 restriction就是两个原 W-Gram的 tensor product，其 reduction为 L_h(1)^4 H_t⊗H_t。消去 U pivots后的 unit statement也由 tensor congruence保证，但不把这两个不同矩阵混称为同一 exact matrix。

## 3. 每个 weighted carry entry 与 precision

实际 C_F是 Σ f_a T_a⊗T_a，因为 F(xy)=Σf_ax^ay^a，double integral分离。此为 characteristic-zero 恒等式，并未对加权和交换 inversion。

任意当前 basis element都写成 x^rP(x^p)：U 中是单项式，W 中是固定 L_h。对另一元素 x^sQ(x^p)，a+r+s+1=kp+v 的 Euclidean division直接给所有 denominators p(b+c+k)+v。因此 (8) 同时涵盖 high residues、k=1、k=2以及更大 crossing，没有丢掉 wrap terms。

v≠0时每个 denominator是 p-unit；因为 basis coefficients p-integral，几何展开 (9) 的 remainder valuation≥N，逐有限项求和保持此精度。v=0时 k≥1，所以 denominator不为零；式子精确为 p^−1倍 carry pairing。

重要边界：正文没有声称这个 carry pairing本身一定 p-integral。如果 d 很大、b+c+k 又含 p，weighted entry可有额外负层。仅 p²>2D 控制的是 unweighted H_D，不自动给 p²>2D+d 或 weighted entries 的 −1下界。当前 (7)–(9) 仍全正确，因为它们保留完整 denominator；任何进一步 weighted valuation theorem必须另列所需假设。

p≈D 的固定 band且原 M、d固定时，h bounded；P,Q 的次数也 bounded。但 weighted sum的 inverse与 actual combined quotient仍未计算，不能由此 bounded local algebra自动获得全局 rank或成本。

## 4. Interior 与 boundary 的精确尺寸

若0≤a≤d且r+a<t，则 x^aw_r=w_(r+a)，没有 residue wrap。这是在原 polynomial lattice中的精确恒等式。共同 interior r<t−d 对所有这些乘子保持 W；失败者限于最后 min(d,t) 个 W coordinates。t<d 时确实全部 W都可能是 boundary。

tensor情形中，由这一 W-invariance失效产生的 exceptional span包含于 W_boundary⊗P_(D−1)+P_(D−1)⊗W_boundary，其维数≤2dD。这里是相对于 W filtration的 boundary；U相关的所有 weighted entries仍应按 (8)计算，不能说已由不加权 profile决定。

对 interior W vectors，把乘子移到 W侧后可使用原 H(W,P) 的 integrality；但 boundary与更广泛的 weighted Schur elimination尚无这样的结论。2dD 是 O(D)，与当前 period complement k=O(D)同阶，不能在目标 k×k Schur问题中当作 negligible perturbation。特别不能由 unweighted tensor multiplicities直接推断 C_F^−1 或 Λ 的 valuations。

## 5. 独立检查与认证范围

脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足），SHA256 `f1395c8992ffe472555509a6cc01a9174a256c3017aa8b537215452f3f17f904`。

在满足全部假设的171个 p,D cases中，精确检查 pH rank、Hilbert determinant valuation、实际 monic-Legendre radical的全部 cross integrality及 W×W next-layer reduction。另作294个 weighted carry/boundary/precision检查，包括 k=2和 carry denominator再含 p 的情况。

通过内容是：完整 unweighted Smith、saturated radical lifts、实际 next unit layer、tensor multiplicities，以及保留全部边界的 weighted finite carry formulas。未证明 weighted inverse、combined quotient、正密度 moving-prime band profile或足以比较 exterior error的全局 arithmetic上/下界。
