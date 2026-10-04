# 第二 image 条件与真实四层抵扣接口

2026-10-04。以下为同一实际 Schur 矩阵的严格局部引理。第一 image 条件已在全剩余类带成立；第二 image 已对全部 Frobenius 低角证明，对其它臂的第二 radical 仍待完整核验。因此本文件的四层全带结论暂为明确条件命题。

设 O 为 DVR，uniformizer p，顶部大小s，A_i=p²D_i 为原各 source 的整内部矩阵，Y_i=p²E_i。原 scaled top 是

p²T=C−Σ_i w_i Y_iᵀ A_i⁻¹Y_i，C整，w_i∈O。

## 引理

假定每个 source 均满足：

(i) Y_i modp 属于 A_i modp 的像；
(ii) 消去 A_i 的 leading unit 后，内部剩余为 pG_i、cross 为 pZ_i，且 Z_i modp 属于 G_i modp 的像。

将所有 A_i 的 Smith 指数 h_(i,j) 合并，则

v_p den(detT) ≤2s + sum_(j≤s) largest max(h_(i,j)−4,0)。 (1)

无需 scaled top 的 residue 为单位，也无需内部剩余矩阵的 determinant 为单位。

## 证明

(i) 允许在 O 上消去 h=0 单位块，且使其余 cross 含p。(ii) 允许继续消去 pG_i 中 h=1 的块，其余 cross 含p²。两个消元对顶部的贡献均整：第一步无负指数，第二步 cross²/internal 至少含p。

余下内部矩阵为 p²H_i，其 Smith 指数为 h−2；cross 为 p²X_i。因此 scaled top 精确写成

C′−p² Σ_i w_i X_iᵀ H_i⁻¹X_i，C′整。

对 H_i 作左右 Smith 基变换，不要求对称对角化。将全部 source 的 Smith 方向合并，右式为整矩阵加有限个 rank-one 项，单项系数赋值为4−h_(i,j)。s阶 determinant 的多线性/Cauchy–Binet 展开中，每个方向至多使用一次，且只能使用至多s个方向。故其负赋值不超过最大的至多s个 max(h−4,0)之和。再除去 p^(2s)，即得(1)。积分权 w_i 只能提高单项赋值。

## 已证的部分与下一精确对象

GENERAL_CORNER_EFFECTIVE_PAIRING_ZH.md 及全类补稿证明 Frobenius 低角属于 G_i modp 的 radical，而且 Z_i 在该整个角上的 pairing 为零。因此第二 image 的障碍只可能来自其它非中央臂的第二 radical及其实际交互，不能再归因于尚未计算的中央 unit inverse。

一旦对全部其它臂也证 Z_i 灭其第二 radical，由对称配对的 image=radical-annihilator 就得到(ii)，可立刻应用(1)，不必先证明 displayed H_corner 单位或先估其高度。反之，单独证明 H_corner 单位并不等同于(ii)。

(1) 中的 h 是原 p²D_i 的指数；不要与 p=L+1 进度稿的末端二阶矩阵 Ĥ 指数混淆。全 source 合并后只取顶部s项，不能每个 source 各自取s项再把它误称同一精确截断。

## 非零但低秩的第二 boundary：可直接使用的中间上界

即使(ii)尚不成立，仍可消掉全部 h=0,1 的单位层。其余内部为 p²H、cross为 pZ。将全部 source 的 cross 纵向合并为Z；顶部权重在左侧乘整块对角矩阵，不降低任何 minor 的赋值。令 t=rank(Z modp)。只把尚余 h≥2 的 Smith 指数降序列为 h₁≥⋯≥h_N，则实际上界为

v_p den(detT) ≤2s+max_(0≤j≤min(s,N)) {Σ_(l=1)^j(h_l−2)−2max(j−t,0)}。 (2)

证明：剩余 scaled top 为 C′−Z_left H⁻¹Z_right。rank t 意味着每个 j 阶 cross minor 至少被 p^max(j−t,0) 整除。Smith 左右整基变换保持此性质。对顶部 determinant 作不用 C′⁻¹ 的 Cauchy–Binet/Laplace 展开，两侧 minor 一共抵扣2max(j−t,0)，而内部最多贡献最大的j个 h−2。取包括j0在内的最大值即得(2)。这不是把每个source的rank相加后当精确共同rank；t须取实际共同边界图像。

更精确地，若 a_j=v_p I_j(Z)（a₀=0；零理想取+∞），可把(2)中的2max(j−t,0)替换为2a_j。左侧乘整权矩阵不降低该下界，实际左右不相同也可分别保留两组 determinantal-ideal 赋值。它仍是保所有内部深层素数的 upper，不声称等于实际标量分母。

因而其它臂即使留有非零第二 boundary，若能严格算出它的小rank或其 minors，也能产生量化的真实共同抵扣；不必先假定第二 image 全部成立。

## 已发现的范围边界：第二 image 不能直接全剩余类化

唯一已有惯性端点 p=29,k=3,L=36 在实际原矩阵上的两层计算给：A1 的 h0-unit rank85，h1-unit rank8，第二 radical维数22，其实际 residual boundary rank为2；A7 的对应 ranks为75、22，第二 radical维数18，residual boundary为零。两 source 共轭给相同结果。因此全带第一 image 与有效低角定理成立，不推出全带第二 image。

这不只依赖消元程序的秩输出。certify_second_image_inert_witness.py 保存两个原坐标 left-kernel证书 v，每个都逐原矩阵列验证

vᵀ(p²D)=0 modp²，但 vᵀ(p²E)/p modp 非零。

首个证书的 v modp 为 y²⁴t⁸(2+zt+t²)，第二个交换x,y；其余 lift 系数全部在 JSON 中保留。两个 cross 分别在 boundary chain −1、+1 上等于4，其余为零。由于原 p²D 对任意整解的像都被该 v 消去，这严格证明 A1 的第二 image 失败。

文件为 check_second_image_inert_endpoint.py、SECOND_IMAGE_INERT_ENDPOINT_CHECKS.json、certify_second_image_inert_witness.py、SECOND_IMAGE_INERT_WITNESS_CERTIFICATES.json。只复核既有 p29 端点，没有 prime 扫描；完整115阶矩阵仅在模p²上构造，未做大有理逆。

故(1)继续保持条件命题；在这个端点，合并两 source 后可以实际使用(2)的 t=2 版本。此诊断不反驳 p≡1 子带可能成立的第二 image，也不撤回全剩余类两层上界。
