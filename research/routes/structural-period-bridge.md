# 一般关系的结构性后果与跨实现桥梁

整理：2026-10-04；基础推导保留 2026-09-30 的数学范围。目标始终是对所有分母排除非零有理关系。本文记录直接由假定关系产生的约束，以及已严格排除的接法；不再以改善误差或增加有限扫描作为主要研究输出。**主猜想未证明。** 原 [MAIN](../../proof/MAIN.md) 与 [BLOCKER](../../proof/BLOCKER.md) 保留其条件性状态，本路线没有替换它们为已闭合证明。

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

各报告保留原文版本、定理及对应审读范围；本次整理复用既有来源，没有重新审定全部报告。2026 年 KRS 结构同构确定符号／动机模型，不能被写成指定数值 period 映射已单射。这里没有新的数值扫描，也没有声称完成主猜想。

## 当前构造与后续接口

基础桥梁随后发展为真实量子积分与模双连接，再形成 primitive、角平分线、Euler 和 Brown 等辅助构造。它们共用原目标，但没有合并成一条闭合证明。

当前可用结论按对象维护在[证明地图](../structural-period/ACTIVE_PROOF_MAP_ZH.md)；待交付命题只在[推进接口](../../docs/research-main-direction-action.md)维护。连续条件链继续在 MAIN，原 BLOCKER 保留。

| 构造 | 当前阅读位置 |
|---|---|
| 原 Rodrigues | [原对象的稀疏阶限制、实际初值与选带算术](../structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) |
| 原域 Mellin 商 | [固定 m=0 的 Schur 率与完整分母](../structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) |
| 饱和内部方法融合 | [同一新商的 Schur 界与完整分母、有限成品融合](../structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) |
| 全局 transport | [source 重构、完整局部耦合及原周期行](../structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) |
| 新 Schur／Jacobi | [全素数上界、统一理想与方向专属约消](../structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) |
| 共同周期与 moving 辅助数 | [PV／trace 独立性与全局解析接口](../structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) |
| 角平分线与 dense | [完整状态与实际分母](../structural-period/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) |
| Euler | [单一原关系、可填条件与字段门槛](../structural-period/ACTIVE_PROOF_MAP_ZH.md#euler) |
| Brown | [周期闭合、共同模及移动 minors](../structural-period/ACTIVE_PROOF_MAP_ZH.md#brown) |
| 量子、几何、primitive 及其他输入 | [保留路线及准确限制](../structural-period/ACTIVE_PROOF_MAP_ZH.md#retained) |

## 历史推导与旧链接

[完整发展记录](../../history/docs/structural-period-development-2026-10-01.md)保存原 §§1–27 和 R27–R36，区分当时的结论与后来解决的接口。以下仅保留旧节锚点；不在本路线页追加轮次日志。

<a id="5-后续两条结构审查"></a>

- [历史：5. 后续两条结构审查](../../history/docs/structural-period-development-2026-10-01.md#5-后续两条结构审查)

<a id="6-正定-nahm-实现与真正的扇区选择接口"></a>

- [历史：6. 正定 Nahm 实现与真正的扇区选择接口](../../history/docs/structural-period-development-2026-10-01.md#6-正定-nahm-实现与真正的扇区选择接口)

<a id="7-一变量真实周期已经证明的目标主导与仍缺的算术运输"></a>

- [历史：7. 一变量真实周期：已经证明的目标主导与仍缺的算术运输](../../history/docs/structural-period-development-2026-10-01.md#7-一变量真实周期已经证明的目标主导与仍缺的算术运输)

<a id="8-同一非零量子周期的算术评价及精确kummer次数"></a>

- [历史：8. 同一非零量子周期的算术评价及精确Kummer次数](../../history/docs/structural-period-development-2026-10-01.md#8-同一非零量子周期的算术评价及精确kummer次数)

<a id="9-双递推对称完成与共同基准的实际测试"></a>

- [历史：9. 双递推、对称完成与共同基准的实际测试](../../history/docs/structural-period-development-2026-10-01.md#9-双递推对称完成与共同基准的实际测试)

<a id="10-实际q级数块与theta正规化的明确连接缺口"></a>

- [历史：10. 实际q级数块与theta正规化的明确连接缺口](../../history/docs/structural-period-development-2026-10-01.md#10-实际q级数块与theta正规化的明确连接缺口)

<a id="11-cm转移有限刚性与实际连接的三项独立测试"></a>

- [历史：11. CM转移、有限刚性与实际连接的三项独立测试](../../history/docs/structural-period-development-2026-10-01.md#11-cm转移有限刚性与实际连接的三项独立测试)

<a id="12-完整双递推ml修正与有理最小阶"></a>

- [历史：12. 完整双递推、ML修正与有理最小阶](../../history/docs/structural-period-development-2026-10-01.md#12-完整双递推ml修正与有理最小阶)

<a id="13-原积分的双边jackson连续平均"></a>

- [历史：13. 原积分的双边Jackson连续平均](../../history/docs/structural-period-development-2026-10-01.md#13-原积分的双边jackson连续平均)

<a id="14-显式d项模双有限theta配对"></a>

- [历史：14. 显式D项模双有限theta配对](../../history/docs/structural-period-development-2026-10-01.md#14-显式d项模双有限theta配对)

<a id="15-整双解唯一性与局部谱网格的整插值障碍"></a>

- [历史：15. 整双解唯一性与局部谱网格的整插值障碍](../../history/docs/structural-period-development-2026-10-01.md#15-整双解唯一性与局部谱网格的整插值障碍)

<a id="16-后裔行列式有限乘积与共同单位小点独立"></a>

- [历史：16. 后裔行列式有限乘积与共同单位小点独立](../../history/docs/structural-period-development-2026-10-01.md#16-后裔行列式有限乘积与共同单位小点独立)

<a id="17-eisenstein连接外幂周期与g函数算术门槛"></a>

- [历史：17. Eisenstein连接、外幂周期与G函数算术门槛](../../history/docs/structural-period-development-2026-10-01.md#17-eisenstein连接外幂周期与g函数算术门槛)

<a id="18-几何关系方向非零量子根点-smith-与低分母辅助"></a>

- [历史：18. 几何关系方向非零、量子根点 Smith 与低分母辅助](../../history/docs/structural-period-development-2026-10-01.md#18-几何关系方向非零量子根点-smith-与低分母辅助)

<a id="19-完整几何素数层真实薄群模板与残余-minor-主项"></a>

- [历史：19. 完整几何素数层、真实薄群模板与残余 minor 主项](../../history/docs/structural-period-development-2026-10-01.md#19-完整几何素数层真实薄群模板与残余-minor-主项)

<a id="20-m-step-范围纠正本原系数格与真实预算边界"></a>

- [历史：20. M-step 范围纠正、本原系数格与真实预算边界](../../history/docs/structural-period-development-2026-10-01.md#20-m-step-范围纠正本原系数格与真实预算边界)

<a id="21-真半周期主项本原条件性非零与同一对象的剩余成本"></a>

- [历史：21. 真半周期主项、本原条件性非零与同一对象的剩余成本](../../history/docs/structural-period-development-2026-10-01.md#21-真半周期主项本原条件性非零与同一对象的剩余成本)

<a id="22-signed率的有限判定完整dyadic矩阵与两类几何对象"></a>

- [历史：22. Signed率的有限判定、完整dyadic矩阵与两类几何对象](../../history/docs/structural-period-development-2026-10-01.md#22-signed率的有限判定完整dyadic矩阵与两类几何对象)

<a id="23-同一本原族的局部分母与目标模块"></a>

- [历史：23. 同一本原族的局部分母与目标模块](../../history/docs/structural-period-development-2026-10-01.md#23-同一本原族的局部分母与目标模块)

<a id="24-同一本原族的相对运输与实际-period-核"></a>

- [历史：24. 同一本原族的相对运输与实际 period 核](../../history/docs/structural-period-development-2026-10-01.md#24-同一本原族的相对运输与实际-period-核)

<a id="25-单lobe忠实性原增量链同伦与互补hadamard"></a>

- [历史：25. 单lobe忠实性、原增量链同伦与互补Hadamard](../../history/docs/structural-period-development-2026-10-01.md#25-单lobe忠实性原增量链同伦与互补hadamard)

<a id="26-圈的群比较桥ordinary不可约与同一方向矩阵"></a>

- [历史：26. 圈的群比较桥、ordinary不可约与同一方向矩阵](../../history/docs/structural-period-development-2026-10-01.md#26-圈的群比较桥ordinary不可约与同一方向矩阵)

<a id="27-全2幂原族的固定滤波边界与brown真实容量最高层秩"></a>

- [历史：27. 全2幂原族的固定滤波边界与Brown真实容量、最高层秩](../../history/docs/structural-period-development-2026-10-01.md#27-全2幂原族的固定滤波边界与brown真实容量最高层秩)

<a id="r27-同period与实际下一层2026-10-01"></a>

- [历史：R27 同period与实际下一层（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r27-同period与实际下一层2026-10-01)

<a id="r28-实际接口2026-10-01"></a>

- [历史：R28 实际接口（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r28-实际接口2026-10-01)

<a id="r29-整滤波与完整有限行2026-10-01"></a>

- [历史：R29 整滤波与完整有限行（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r29-整滤波与完整有限行2026-10-01)

<a id="r30-精确分母与矩阵边界2026-10-01"></a>

- [历史：R30 精确分母与矩阵边界（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r30-精确分母与矩阵边界2026-10-01)

<a id="r31-新辅助族与完整预算边界2026-10-01"></a>

- [历史：R31 新辅助族与完整预算边界（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r31-新辅助族与完整预算边界2026-10-01)

<a id="r32-abel完整格exchange残差与4d分层2026-10-01"></a>

- [历史：R32 Abel完整格、exchange残差与4D分层（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r32-abel完整格exchange残差与4d分层2026-10-01)

<a id="r33-真实渐近受限排除与cofactor接口2026-10-01"></a>

- [历史：R33 真实渐近、受限排除与cofactor接口（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r33-真实渐近受限排除与cofactor接口2026-10-01)

<a id="r34-实际递推neutral通道与新period空间2026-10-01"></a>

- [历史：R34 实际递推、neutral通道与新period空间（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r34-实际递推neutral通道与新period空间2026-10-01)

<a id="r35-完整五状态与双变量算术接口2026-10-01"></a>

- [历史：R35 完整五状态与双变量算术接口（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r35-完整五状态与双变量算术接口2026-10-01)

<a id="r36-实际frobenius与条件carry接口2026-10-01"></a>

- [历史：R36 实际Frobenius与条件carry接口（2026-10-01）](../../history/docs/structural-period-development-2026-10-01.md#r36-实际frobenius与条件carry接口2026-10-01)
