# Full Φ(xy) period forms 与 closed complement：独立复核

2026-10-01。结论：通过，正文无需修改。

被审文件：`BROWN_BIVARIATE_EXACT_PERIOD_FORMS_ZH.md`。
SHA256：`1893a2114babc6d67a0f2dfbcfd4fe792d3dbbe9499f049eae418d3f2df688c8`。

## 1. 每个 root 的 Li₂、Li₁ 系数

对 primitive ζ（M≥3），kernel 的 moment series 为 Σ_(n≥1)ζ^n/[(n+a)(n+b)]。该 series 绝对可积并绝对收敛。若 a=b，平移 index 得

ζ^−a[Li₂(ζ)−Σ_(n=1)^a ζ^n/n²]。

若 a≠b，partial fractions 给

{ζ^−a[Li₁(ζ)−Σ_(n=1)^a ζ^n/n]
−ζ^−b[Li₁(ζ)−Σ_(n=1)^b ζ^n/n]}/(b−a)。

两个 Li₁ series 分别只条件收敛，但 ζ≠1，Dirichlet convergence 足以合法作有限相减。故正文 (1) 的系数、分母 b−a 及所有 inverse-root conventions 均正确；代数 remainder 完全由显示的 finite sums 组成。

对 monomial 令 d=a−b，在 xy=ζ^−1 上 restriction 为 ζ^−b x^d。因此 d=0 的 Laurent coefficient 正是 ζ^−a；d≠0 时 ζ^−b(1−ζ^−d)/d 恰等于原 Li₁ coefficient。线性组合给 (2)。这是 component xy=ζ^−1，不是 xy=ζ；两者不可误换。

原二次 kernel 的精确 partial fraction 是

1/[(1−ζu)(1−ζ^−1u)]
=[ζ/(1−ζu)−ζ^−1/(1−ζ^−1u)]/(ζ−ζ^−1)。

乘原 qθνθ 后，两 root 的 weights 为 ±qθ/(2i sinθ₁)。共轭配对的 Li₂ term 恢复 qθCl₂(θ)/sinθ₁，即同一原 period，ν 没有丢失。

## 2. Product closure 是 bilinear 条件

在每个 component 上，乘 P(xy) 把所有 Laurent coefficients 同时乘 P(ζ^−1)，所以同时乘 Dζ、Lζ。完整 Φ_M(xy) 因而杀掉两种 forms；固定 sign multiplier 仅需在 active roots 上为 1，便保留原 active period coefficients。非active roots 没有原 period 权重。

同一原 period 的 coefficientwise 条件应对所有 fg 检查。正文把它写成共同 symmetric bilinear forms 的 totally isotropic 条件，准确地区分了“单个 f 的 linear kernel”和“所有产品的 closure”。这只是一个稳健充分条件，不是所有已知 logarithmic relations 下的必要条件；正文未偷用这些额外 relations。

## 3. 明确直和、unit period matrix 与饱和 radical

在 component xy=ζ^−1 上，E_(K₀) 的各 basis elements 为 x^(Mℓ)，−K₀≤ℓ≤K₀，因为 ζ^M=1。不同 Laurent powers 线性独立，所以 E 与 ΦP rectangle 的交为零。

任意两个 complement basis elements 相乘后的 Laurent exponent 仍为 M 的倍数，故全部非constant项的 Lζ coefficient 为零。constant term恰发生在权重 ℓ 与 −ℓ 配对时，其值为 1，与 ζ 无关。任何含 Φ 的 cross 或 radical product 则 Dζ=Lζ=0。因此显示的 B=diag(P_(2K₀+1),0) 完整正确，所有非零 Smith factors 均为 1。

在明确选定的 integer basis lattice 中，B 的 kernel恰为最后 D² 个坐标，故 radical 整且饱和，没有遗失 prime-dependent index。其 basis 是 Φ(xy)x^iy^j，0≤i,j<D；乘 Φ 注入，且 complement 的 Laurent powers 又证明全 basis 独立。

新 radical 与旧 (1−(xy)^M) rectangle 不同。Φ_M(1)≠0；其复零 locus xy=ζ^−1 不与实际 square 的 xy∈[0,1] 相交。因而没有偷偷保留一个 root1 physical-corner constraint。

## 4. Genuine exterior approximation 与 MK₀ 费用

在全部实 embeddings 下，已审 sign-corrected measure 非负且在 square 内除固定 algebraic 零集外正。故所有这些独立 polynomial basis 的 Gram 与 Schur 均正定。

取 n=D−1−MK₀。若 MK₀≤ηD、固定 η<1，则充分大 D 时 n≥0。对任何 complement basis f，其一坐标 degree 至多 MK₀，另一坐标为 0；故 f(x,y)q_n(xy) 两坐标的 degree 均≤D−1。这精确证明相应近似项落在指定 radical rectangle，而非只落在一个未收费的更大空间。

1/Φ 在适当 ellipse 内解析。对任意固定 1<ρ<ρ_*，选略大的中间 ellipse 后截断 Chebyshev series，得到 sup|1−Φq_n|≤Cρ^−(D−MK₀)。每个 f 在 square 上 sup≤1，所以该 residual 的实际平方积分≤Cρ^−2(D−MK₀)，constants 包括固定 M,q 和该 embedding 的实际 measure。

对单位 Euclidean complement vector，Cauchy–Schwarz 给其组合 residual 额外至多 k=2K₀+1 的平方系数。由 Schur 最小性质，S_G≤Ckρ^−2(D−MK₀)I，得到正文 norm bound；取 k 维 determinant 给 (6)。这里 rank 与 degree loss 都已支付，没有把 rank1 结论直接放大。

K₀≥1 时附加 log determinant 成本 O(k log k)=O(K₀ logD)。K₀=0 时直接先取 ρ′∈(ρ,ρ_*)，由更强 ρ′^−2D bound 吸收固定常数，便得到充分大 D 的显示上界；因此原式在这一 rank1 endpoint 也成立。若不使用这个 ellipse 余量，通常应把 remainder 写成 O((K₀+1)logD)。

本文只给解析 upper，不声称最优 rate 或所有 eigenvalues 的 matching lower asymptotic。

## 5. 固定 sign 与实际 cofactor 成本

R_q^+−R_q 是固定 polynomial，故使用 sign correction 只改变代数 moments，不改变同一原 period。它的系数可在固定 K 中统一清分母，但该固定乘子在 growing rank 的 lattice/index 中仍需付费；不能宣称其总费用 O(1)。正文 §5保留了这些费用。

radical weight Φ_M(u)²R_q^+(u) 是固定 polynomial，因 active Φ 整除完整 Φ_M。其 ordinary step-one tensor-Hilbert representation 合法。固定 polynomial degree 的 full Hilbert embedding只增加 O(D) 个 complement coordinates，但这仍是 growing-dimensional inverse 问题；不能沿用一变量固定尺寸 block 的 arithmetic bound。

因此没有证明 actual cofactor-module cost 低于解析收益，也没有去掉 detC 产生的新 primes。结论仅是同一原 period 的显式 closed growing space、unit period Smith，以及已支付 MK₀ 费用的 exterior approximation。

## 6. 独立核查

脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足）。
SHA256：`86d413e9b5712d1073e03e85fd154eaa0f4ca4bd74cfdea572278f9b521cccc0`。

对 M=3,4,5,6,7,8 作600个 exact full-Φ annihilation / complement product-closure 检查；另以直接 complex double integrals 对4个 diagonal/off-diagonal cases核对 Li₁、Li₂ 及 finite remainder 的全部符号。实际 partial-fraction root pairing亦作精确检查。通用结论由前述 identities给出，未从数值外推 arithmetic 或 capacity。
