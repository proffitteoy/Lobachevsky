# 完整 bivariate Schur rate：独立复核

2026-10-01。结论：通过，正文无需修改。

被审文件：`BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md`。
SHA256：`feeabce8847024174a4b514ce4a091673bb498fb493a985dfe727e13dea0dd0d`。

已核读最终基础源 `BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md`，SHA256 `e11839b27f55126a5f881374defd792648e161c722ac0436639f37df6bf5ae65`；其独立 review SHA256 为 `eff5096b21b7d3e8b85397feb6d773f979ee2cbe1d681ecdf18f0489364fa4d7`。以下使用相同的 actual measure、饱和 chain-difference basis、unit permutation P_k 和精确 cofactor-module identity。

## 1. 固定零点的 norm-equivalence

令 α=1/M。实际密度与 arcsine-product 密度的比为常数乘

X^(α−1/2)Y^(α−1/2)√(1−X)√(1−Y) R_q^+((XY)^α)。

R_q^+ 是固定 rational/algebraic 函数，在实 interval 上无 pole、非负且仅有有限阶零点。将 u=0 的零点并入 X、Y 的固定幂，u=t>0 的零点改写成 XY=t^M；因 |u^M−t^M|≤M|u−t|，可从下方用固定整数幂 product 控制。平方根 endpoint 因子也可由 1−X、1−Y 从下方控制。故正文所列 product 型 lower bound 合法，对每个 embedding 分别成立。

arcsine probability 下正交基为 1、√2T_n(2X−1)，其 degree≤D reproducing kernel 至多 2D+1。因此 bidegree≤D 的 sup² 至多 (2D+1)² 倍 L² norm，给实际 finite-measure upper O(D²)。

对于 product 的 sublevel set，X、Y 及 endpoint 因子的坏集是短区间；arcsine 质量 O(√ε)。|XY−t|<ε、t>0 时先限制 X≥t/2，再对 Y 条件积分，短区间估计仍统一成立。有限个固定幂因素用 union bound 得 Cε^δ，δ>0。取 ε 为足够高的 D 负幂，使坏集上的 p² norm 至多总量一半，则实际 norm 至少 cD^−A 倍 arcsine norm。此证明没有假设 weight 处处有正下界，允许固定 sign correction 的所有实零点。

## 2. 先取 Schur，再付维数费用

在相同 complement/radical coordinates 下，Schur 二次型是固定 complement vector 时对 radical coordinates 取最小值。故 positive quadratic-form order 在取此最小值后保持：

cD^−A S_ω ≤ S_G ≤ CD² S_ω。

随后 determinant 的维数是 k=2D+1，所以 logdet 的误差只有 O(k logD)=O(D logD)。若先比较整个 (D+1)² 维 determinant 再分别相减，确实会得到无用的较大误差；正文采用的顺序避免了这一问题。有限多个 embeddings 可分别选固定 constants 后统一，不改变 D² 主系数。

## 3. Arcsine compression 与谱

arcsine 是 probability normalization，monic Chebyshev norm 精确为 h₀=1、h_n=2·16^−n。因而 detH_n=2^(n−1)16^−n(n−1)/2，其中 n=1 也正确。

radical 为 (1−XY)P_(D−1,D−1)。在该 polynomial space 的 orthonormal tensor basis 中，其 Gram 是 P(I−T)²P，T 为乘 XY。PTP=J_D⊗J_D，故

C_orth=(I−J_D⊗J_D)²+PT(I−P)TP。

第二项是 B*B 型 positive correction。乘 XY 只将 degree<D tensor space送入 degree≤D，故离开原空间的 image 维数至多 (D+1)²−D²=2D+1；其 norm≤1。

J_D 的 eigenvalues 是 shifted Gauss–Chebyshev nodes x_i。设 A_D=I−J_D⊗J_D，其最小 eigenvalue 为 1−x₁²≥cD^−2。于是

0≤logdetC_orth−logdet(A_D²)
≤(2D+1)log(1+CD⁴)=O(D logD)。

这严格证明 (5)；没有使用未知 inverse 的低 rank 猜测，也没有调用 multivariate Szegő theorem。

node Riemann sums 只在 X=Y=1 有 logarithmic singularity。由 1−x_ix_j≥c[(i−1/2)²+(j−1/2)²]/D²，corner shells 的 normalized logarithmic tail 由 O(ε²|logε|)+o(1) 控制。截去 corner 后普通 Riemann convergence，再令 ε→0，得到 (6)。

## 4. 饱和 basis 与精确 Catalan 常数

完整 tensor determinant 是 (detH_(D+1))^(2(D+1))；radical monomial-to-orthonormal 变换给 detC_mon=(detH_D)^(2D)detC_orth。chain basis unimodular，故两者比值确为 detS_ω，没有额外 index。

代入 detH 的精确乘积，前两个 factor 的 log 比值恰为 −12D²log2，连低阶项也相消。

先对 X 积分，得到 2log[(1+√(1−Y))/2]。再令 Y=(1+cosθ)/2，化成

I=(16/π)∫₀^(π/4)log cos t dt。

log cos 的 Fourier series 积分（或先作 Abel regularization）给该积分为 −(π/4)log2+G_Cat/2。因此 I=−4log2+8G_Cat/π，最终

−12log2−2I=−4log2−16G_Cat/π。

所以 C_*=4log2+16G_Cat/π，数值约 7.4375631867328817199。本文无需假设全 Schur eigenvalues 同速衰减；此 determinant rate 与一个 polynomial corner mode 完全相容。

## 5. Tail representatives 与全部 embeddings

沿 weight-d chain，相邻差之和将起点 representative 精确改成最后 monomial；其改变属于同一个饱和 radical，故 Schur coordinates 不变。正 d 的 tail 为 X^D Y^(D−d)，负 d 对称，d=0 仅计一次。

R_q^+ 在 [0,1] 有界，故密度≤C X^(α−1)Y^(α−1)。tail Gram trace 于是至多

C/(2D+α)·[1/(2D+α)+2Σ_(j=0)^(D−1)1/(2j+α)]。

这是 O(logD/D)。Schur 是同一 complement vector 的最小值，所以 S_G≤tail Gram，且 ||S_G||₂≤trace。角点的 polynomial mode 未被错误删除。

代数 Schur 在 σ 下严格为 S_(G,σ)−ΞσP_k。P_k 是 norm 1 的 unit permutation，而不是 positive identity。若 Ξσ≠0，factor 出 −ΞσP_k 后，余项距 I 的 operator norm 为 O(logD/D)，因此 log absolute determinant 为 klog|Ξσ|+O(k·logD/D)=klog|Ξσ|+O(logD)。若 Ξσ=0，则该 embedding 的 Schur 就是 positive S_G，使用已证 −C_*D² rate。

有限所有 embeddings 求和给正文 (2)，z 是实际零 period 的数目。没有对未知原关系作 Galois 共轭，也没有假设 z=r。指定关系存在时 A=G_id 正定，故 detA、detS 非零，完整 norm 有定义。

## 6. 精确算术目标与边界

基础源的格 Γ 和 relative covolume 明确定义，故其 rank-k finite-module identity适用。代入本稿解析 rate，完整表达式确为

log(|Norm(detA)|covolΓ)=−zC_*D²−logcovol(𝔍)+o(D²)。

这里 cofactor module 仍含 UC^−1，保留 detC 所带的全部新 prime ideals。没有证明 −logcovol𝔍 的任何所需 D² upper，更没有把原 radical D³ determinant 的容量重复当成收益。若仅知一个 zero embedding，足够的算术目标是带固定正余量的 coefficient<C_*；临界相等时本稿的 o(D²) 不决定结果。

固定 q 和 sign correction 的 constants 在本稿解析 norm comparison 中只引起 O(D logD)，但它们在 actual finite-place module 中的费用没有因此消失。其后续成本须按真实增长 rank 另算。

## 7. 独立检查

脚本 独立精确核算（辅助脚本指纹见本轮来源记录；正文证明自足），SHA256 `dff1c58d43d824bf9c40af44437625530319fba234122cdbd0e4c2ee4f5877bc`。

对 D=1,2,3 精确构造 arcsine full Gram、chain complement 与 radical，验证 Schur determinant 比值、2^(−12D²) 精确归一化，以及 Jacobi tensor compression 加 positive boundary correction的 determinant。另作高精度 Catalan integral 核查；一般 asymptotic 结论由以上秩界与 uniformly integrable Riemann sums 证明，不由数值外推。

最终认证：所有 embeddings 的完整 Schur determinant rate、operator-norm 衰减及正确 cofactor-module 阈值成立。没有未证 multivariate Szegő 前提，没有 actual arithmetic upper，也没有最终 period 猜想结论。
