# 一般关系的结构性后果与跨实现桥梁

更新：2026-09-30。目标始终是对所有分母排除非零有理关系。本文记录直接由假定关系产生的约束，以及已严格排除的接法；不再以改善误差或增加有限扫描作为主要研究输出。**主猜想未证明。** 原 [MAIN](../../proof/MAIN.md) 与 [BLOCKER](../../proof/BLOCKER.md) 保留其条件性状态，本路线没有替换它们为已闭合证明。

## 1. 真正从固定关系得到的全局后果

固定偶数 $M$ 及非零整数方向 $q$，反设指定实嵌入的 $\sum_aq_a\Lambda(\pi a/M)=0$。

[Hodge 关系审查](../structural-period/HODGE_BRIDGE_ZH.md)明确给出指定嵌入的权重二有理 Hodge 分裂。这里的圆分 Bloch 类属于完整域 $\mathbb Q(\zeta_M)$；不能和逼近构造的实子域混淆，也不能把一个坐标为零说成全调节子向量为零。

[量子径向定理](../structural-period/QUANTUM_RADIAL_BRIDGE_ZH.md)将同一个 $q$ 绑定到反对称根单位量子乘积。假设关系使其在每个充分大素数 $\ell\equiv1\pmod M$ 的所有本原 $\ell$ 次单位根处存在实际非零径向极限 $C_\eta$。这些是未除去发散因子的真实极限。

同一极限满足

$$
C_\eta^\ell=\pm P_\eta(\beta)^{-1},\qquad
[\mathbb Q(\zeta_M,\eta,C_\eta):\mathbb Q(\zeta_M,\eta)]=\ell,
$$

其中 $\beta$ 是由 $q$ 定义的非挠整 Bloch 类。次数结论使用 CGZ 有限 Kummer 检测器的单射性，而非假设实—有限处消失可以自动传播。

因此得到一个确定的全局必要图景：指定复坐标消失，而几乎所有有限检测器非零，真实径向常数呈无界素数次数。**目前这不是矛盾。**

## 2. 哪一条独立输入才会成为矛盾

若能从原关系和此特定对象的额外结构证明存在固定整数 $b>0$，使 $C_\eta^b\in\mathbb Q(\zeta_M,\eta)$ 对无限多个充分大 $\ell$ 成立，就会与上面的素数次数矛盾。现有材料没有证明这种固定次幂下降；把它列出不是将原问题变成已知结论。

CGZ 在 Nahm 和中的下降依赖独立的模性。对这里的实际反对称乘积，[精确模异常定理](../structural-period/ANTISYMMETRIC_MODULAR_ANOMALY_ZH.md)已经证明：任何非零 $q$ 都留下有限深度内的非零高阶 cusp 项，即使乘任意 $w^c$ 也不能成为相应亚纯权零模函数或有限模函数域代数扩张。原关系只取消首作用量，不能消掉整个异常。附录给 Zhang 的完整 $S$ 变换。

因此直接调用该乘积模性取得下降的接法被排除。换成对称 Siegel/Jacobi 乘积会同时抹掉目标反对称 Bloch 类；这种形式完成不保留原问题。

## 3. 其他结构路线的精确边界

- [直极限](../structural-period/DIRECT_LIMIT_ZH.md)：规范分布提升重写同一个全局向量；求值核的全部单位稳定性与目标本身等价，不能免费假设。已有全部形式关系与有限层完整矩阵非退化仍不足以强迫单求值单射
- [连续性](../structural-period/CONTINUITY_BOUNDARY_ZH.md)：除 $\pm1$ 外，实际函数的 profinite 单位扭曲不保留实圆上的连续延拓；普通整数乘法也不能任意穿过所有分歧层的分布关系
- [函数关系](../structural-period/FUNCTIONAL_PROPAGATION_ZH.md)：端点关系不成为径向族恒等式，monodromy 不产生新虚部关系，de Jeu 分类保留原来的算术常数特化
- [Hodge 与变分](../structural-period/NORMAL_FUNCTION_LIMITS_ZH.md)：DG 的全忠实性使用全部嵌入；权重二非分歧本已成立。直接符号族不形成所需的 rank-2 primitive 变分；零点代数性容许孤立点，单点上混合 Ax–Schanuel 没有额外约束
- [高阶算术交积](../structural-period/ARITHMETIC_INTERSECTION_SCOPE_ZH.md)：Burgos–Goswami把Milnor用作条件性输入；完整调节子与循环层配对没有提供所需的单嵌入正性
- [模性反例范围](../structural-period/NAHM_COUNTEREXAMPLE_SCOPE_ZH.md)：一般有理主作用量并不保证 Nahm 和模性，且该外部反例不能越权替代对本乘积的专门论证
- [Mahler 刚性](../structural-period/MAHLER_RIGIDITY_ZH.md)：有全分母有符号编码，但属于圆分系数有理函数。标准正 Jensen 修复产生严格正额外项，取系数域范数会丢失原方向；一个无限素数族上范数零量对应原来的严格正周期组合，故不能据此做零量下降

这些结论限定的是写明假设的具体接法，不是对全部未来方法的不可能性定理，也不是主猜想的反例。

## 4. 后续验收与来源

新的实质贡献必须给出由固定关系推出的额外算术约束，并独立证明所需跨实现运输或忠实正周期实现。单纯重命名单射性、假设核稳定、让期望的模性/下降成为前提，均不闭合证明。

本目录报告已逐项交叉复核，均保留原文版本、定理及实际阅读范围。2026 年 KRS 结构同构确定符号／动机模型，不能被写成指定数值 period 映射已单射。这里没有新的数值扫描，也没有声称完成主猜想。
