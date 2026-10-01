# 原数域单关系 determinant 准则独立审读

2026-10-01。初审源 BROWN_NUMBER_FIELD_CRITERION_ZH.md 的 SHA256 为 894327067d8840d31719f1a560ac9f0f6ad1fc2eafd2c87e66570e345a29f9da；修订源 ce3d7c37d9b17e3ab181b2b16f783ef6249b678bcdfb23e61e4fafcc6c882154 已读回，所需有理性/维数限定及中性表述均已落实。最终源 85245962fee062e61d52ad75b60f72e1cc1004d3ddfe4f9d7d25f1ac5666a596 仅增加首段审定标识和链接，已读回核准。主准则通过，适用范围如下。

## 1. 单关系与整数范数

逐式核验了 coefficient lattice 的有限指数性、非自由 O_K 模也可用 Z 格处理、AΛ 的同空间 covolume 及 discriminant 抵消。在唯一指定关系 Ξ_id=0 下，原矩阵非退化给 detA≠0；I·|Norm detA| 是实际满格指数，因而至少为1。其它嵌入完全保留 G_σ−Ξ_σσ(B)，未使用未知 period 关系的共轭。

因此该报告的充分条件 (0.2) 确能反证指定关系。它仍是条件：没有给出当前 H_L 族达到严格阈值的证明。

## 2. 清分母和真实矩阵界

模整数 d 的 Smith 像大小公式正确，零因子也按约定处理；B 非整时必须用堆叠矩阵。determinant-only integral ideal 给另一合法整数范数，报告没有把它与 coefficient lattice 无证相等。

signed Andréief 由有限展开及 Fubini 得出；取 total variation 后的双 Vandermonde 界正确。非退化是另一项需要实际几何证明的输入。

其它嵌入的 row-Hadamard 界保留两部分，完整混合 minor 恒等式的指标、符号及组合系数均正确。不能只保留全 G 和全 B 两项。

## 3. 目标变量存活

定号对称 G=A+ΞB 下，G^(-1)B 相似于实对称矩阵；负定时先整体换符号。其非零特征值数量为 rank B，故 det(A+TB) 次数恰为 rank B。证明正确且无需猜测特征值符号。它只确认形式目标没有被完全消去，不证明 Ξ≠0。

## 4. Brown 引理的限定

核对原作者 arXiv v1 和 Oxford ORA 正式版的 Lemma7.8 原文，Q_N=(1/2)I_N、d_N=1 确实满足所显示的衰减及整数多项式条件，却不能给 period span 维数大于1。这里的反例针对该单独一般引理的字面陈述，不否定论文主容量准则或其具体应用。

若要以 q^(D_N) 清除假想 period 分母，必须明确是在反设所有 ξ 有理。进一步把该反设等同于 period span 维数1，需要列表包含1或一个已知非零有理数。修订稿已补明此限定；当前原数域精确零关系论证完全不依赖这条修复。

## 5. 保留边界

本审读没有认证另稿中 signed Gram 的全部几何构造，也没有认证 I_N 的渐近、原模块容量或全部嵌入净量。H_L 高极点扩大族不得与 W^nS_n primitive 的率和有限处理想混用。发布时须保持这些未证输入清楚可见。
