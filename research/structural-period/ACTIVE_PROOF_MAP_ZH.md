# 当前证明地图：固定对象、可用结论与剩余接口

整理：2026-10-02；R36 阶段及后续远端材料已同步，最新材料基线 `b479de5`（2026-10-02）。**一般主猜想未证。** 本页按方法组织当前可用输入；连续条件性证明仍在 [MAIN](../../proof/MAIN.md)，原主线缺口仍在 [BLOCKER](../../proof/BLOCKER.md)。历史轮次见[阶段接口记录](../../history/docs/structural-period-proof-map-2026-10-01.md)，全部文件见[主题目录](README.md)。

## 后续研究的对象与停点

后续 35 个研究提交全部保留。新有理增广 Padé、跨阶转移、signed Schur 核、定向投影及 ray／sheet 的来源见[主题目录](README.md)；[原目标缺口图](ray-sheet-research/ORIGINAL_TARGET_GAP_MAP_ZH.md)保留原单嵌入关系与范围明确的审查状态。原 Rodrigues 的[实际有界行内容](bounded-row-content/README.md)、[上半区间平均定理](moving-tail-zero-counts/README.md)和[第二区间全分支平均定理](second-prime-band/README.md)仍缺正常化分子及完整全素数净预算。

这些原稿和审读以远端版本同步，本次未重新独立审定。下文按对象保留 R36 的详细接口；后续实际行内容的补充任务见[推进接口](../../docs/research-main-direction-action.md#actual-row-content)。

## 共同目标与证明协议

从一个固定的非零有理方向出发，只假定其指定实周期为零。不同稿中的周期记号及归一化须依其定义核对；共同乘非零因子才保持同一有理关系。逼近阶数随构造增长，关系方向保持固定。

要形成证明，必须在同一个全局代数对象上同时得到：目标周期保持、关系假设下非零、指定嵌入小量、其余嵌入界、完整有限处成本，以及非零整数范数小于一。局部算术、解析率和审读结论都保留原对象与参数范围。

<a id="bisector-dense"></a>

## 角平分线与 dense：已知完整状态，尚缺获胜的周期分离

### 已有输入

[角平分线 Hermite 族](PRIMITIVE_BISECTOR_HERMITE_ZH.md)换成角适配的二次权重，保持原周期系数为一，给原域代数余项、关系假设下最终非零小量及有界共轭。它是新辅助族，不能继承旧高次 primitive 的滤波禁阻或分母。

由 Hankel、Beta、径向 Rodrigues 到 dense 双极点的变化与准确费率保存在[历史记录](../../history/docs/structural-period-proof-map-2026-10-01.md)。这些构造各有自己的实际误差和费用。当前 dense 的有效输入集中为：

| 输入 | 支持内容 | 范围或限制 |
|---|---|---|
| [五个完整辅助函数](BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md) | 原周期与完整代数余项，保留 harmonic 和 polynomial tails | 周期系数局部为单位不控制所有小素数和全域行高度 |
| [完整五状态递推](BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md)、[零启动](BISECTOR_DENSE_ZERO_START_PLUCKER_ZH.md) | 同一完整函数、周期系数、余项的递推；实际二阶 minors 的大素数单位理想 | 一组 minors 生成单位理想不使某个固定 minor 处处为单位 |
| [完整基本解矩阵与 content](BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md) | 显式行列式、正反向 entries 和全素数线性指数粗界 | 现成 scalar inverse 测试未得到范数趋零；更好分离行仍开放 |
| [实际 Frobenius 余项](BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md) | 完整高极点层与原方向的实际 residue | 在明确移动窗口，局部整的周期系数一行保留赋值 −2；允许行系数有移动极点的情形未覆盖 |

### 当前确切停点

固定原方向后，可选固定基阶并去除固定坏素数，在相应移动素数窗口得到局部整行的真实线性分母成本。二阶 minors 的高层相消与单一余项的分母仍是两件事。原始有限处 polylog 整性只给同余，不能把指定实周期为零运输成有限处周期为零。

需要在同一原方向上构造周期系数为一的实际分离行，核其非零误差、所有嵌入、行系数的新极点及完整余项理想，证明整数范数矛盾。[高重数候选](BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md)目前只有作用量和指定证书比较，尚非全轮廓的实际误差渐近。

<a id="euler"></a>

## Euler：原单一周期关系与实际可填闭路

这里“可填”指指定分支在原点经过有限覆盖后全纯。函数重设初始坐标不能删除原函数实际产生的周期行。

### 当前可用的结构

- [奇 level 完整原点判据](EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)、[偶二幂完整判据](EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)与[原函数的 gauge 及剩余周期行](EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md)在各自范围区分有理条件和仍需处理的 transported 周期行。只用原单一关系时，该行必须属于已知关系的允许张成，不能因其不在已知张成就宣称实际值非零。
- [奇 level 全参数三段词分类](EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_ZH.md)、[axis-affine forcing](EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_ZH.md)、[shared-five 指定词排除](EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_ZH.md)及[独立双参数的一个 origin block](EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_ZH.md)各限定输入、level、词型和参数，不合并为全部 Euler 方法失败。
- [非互补参数的系数域门槛](EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md)要求使用实际归一化的系数域。对有理参数，若其与参数域的交域全实，已有下降仍排除 affine 修复非零 axis forcing；真正越过这条门槛需核非实修正或受控扩域。

### 当前确切停点

尚无带完整原点条件的新有效固定闭路，也没有因此获胜的算术曲面预算。下一步须给出完整 word、全部残差行和最后周期行，证明只使用原关系即能可填，再核独立行、原域或扩域、所有地方的分母和能量。任意长词、不同外侧幂及适用范围之外的输入仍开放。

<a id="brown"></a>

## Brown：双变量周期闭合与真实共同模

### 当前对象及输出

[完整双变量周期 forms](BROWN_BIVARIATE_EXACT_PERIOD_FORMS_ZH.md)先核全部 products 的周期闭合；[双线性 tensor-Hilbert 矩阵](BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md)取同一原方向、完整圆分权重、整数补空间及真实非对称 Schur 余项。其周期块为单位置换，充分大阶行列式非零，解析和有限处使用该稿自己的定义。

[共同模的精确 quotient](BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md)保留同一矩阵中两项的实际相消，不能由 Hilbert 逆的整性直接删除交叉分母。[圆分 resolvent 非零](BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_ZH.md)保证固定非零有理方向的对角局部主项仅有有限坏素数；此处取共轭的是代数 resolvent。

[carry 格](BROWN_TENSOR_HILBERT_CARRY_LATTICE_ZH.md)、[近素数递归](BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_ZH.md)及[weighted minors 的 look-ahead](BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_ZH.md)已给条件下实际层与一元单位指标间隔，仍保留所有边界项。

### 当前确切停点

近素数递归依赖两个实际 moving determinants 为有限处单位；实正性不能替代这一条件，改变阶数的 look-ahead 不能使原阶数自动单位。对角局部成本也不能替代同一固定阶的全素数预算。

需要控制真实共同模的所有地方费用及归一化成本，并与该矩阵自己的全部嵌入余项合账。[另一 M-step 矩阵的完整二次 Schur 率](BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md)保留为独立结果；未建立特殊化关系时，不能与双线性矩阵的共同模直接配对。旧高极点矩阵、单变量 bilinear 及新双变量矩阵同样分开。

<a id="retained"></a>

## 仍可复用的其他路线

| 方法 | 可复用内容 | 当前边界 |
|---|---|---|
| 原高次 primitive | 目标模块、signed 实率、指定二幂范围的实际 tensor／Ext 忠实性、局部两层算法 | 同族固定阶保周期滤波限制保留；完整有限处理想与全范数尚未获胜 |
| 量子周期／模双 | 真实非零积分、算术评价、有限 theta 连接及 Kummer 次数 | 次数仍增长，原变量整数格与固定次幂下降未完成 |
| Hodge／regulator／几何 | 指定关系的跨实现必要约束、范围明确的实现障碍 | 全调节子结构不证明指定数值坐标单射 |
| 原 Hankel／Mellin／投影 | 完整构造、非零性、归一化及局部成本算法 | 各自完整净量仍开放，见[方法总览](../methods-overview.md) |

原 primitive、几何高极点、Catalan residual 的详尽适用范围见[历史接口记录 §§1–5](../../history/docs/structural-period-proof-map-2026-10-01.md)；跨实现推导见[结构路线](../routes/structural-period-bridge.md)。数值实例仅作诊断，不组织一般目标。

## 证据入口与维护

[主题目录](README.md)列出全部正文、审读和代码；[R35 来源](R35_SOURCE_PROVENANCE.json)保存完整状态脚本的复算记录，[R36 来源](R36_SOURCE_PROVENANCE.json)保存最新十对稿件及 QA 指纹。使用某结论时，应连同对应审读范围核对。本次整理复用这些来源，没有新增独立数学审定。

具体贡献交付到[推进接口](../../docs/research-main-direction-action.md)。新结果进入相应方法段；按轮次描述的过程只进入历史，未闭合内容不改写为已证。

## 旧节链接的历史定位

以下锚点保留旧引用，正文已归入历史页；其中的开放状态均以本页和推进接口为准。

<a id="1-原-primitive同一-p_nwns_n-与-triangle-raw-a_nq"></a>

- [历史：1. 原 primitive：同一 P_n、W^nS_n 与 triangle raw a_n(q)](../../history/docs/structural-period-proof-map-2026-10-01.md#1-原-primitive同一-p_nwns_n-与-triangle-raw-a_nq)

<a id="2-原-primitive-的解析过滤固定阶-kn-shift"></a>

- [历史：2. 原 primitive 的解析过滤：固定阶 K(n) shift](../../history/docs/structural-period-proof-map-2026-10-01.md#2-原-primitive-的解析过滤固定阶-kn-shift)

<a id="3-holonomiceisenstein下降原单一η关系"></a>

- [历史：3. Holonomic／Eisenstein下降：原单一η关系](../../history/docs/structural-period-proof-map-2026-10-01.md#3-holonomiceisenstein下降原单一η关系)

<a id="4-其它对象与保留的证书边界"></a>

- [历史：4. 其它对象与保留的证书边界](../../history/docs/structural-period-proof-map-2026-10-01.md#4-其它对象与保留的证书边界)

<a id="5-新-degree-2-bisector全m同一period的小量"></a>

- [历史：5. 新 degree-2 bisector：全M同一period的小量](../../history/docs/structural-period-proof-map-2026-10-01.md#5-新-degree-2-bisector全m同一period的小量)

<a id="6-r27同period-cofactor新增cusp与实际下一层"></a>

- [历史：6. R27：同period cofactor、新增cusp与实际下一层](../../history/docs/structural-period-proof-map-2026-10-01.md#6-r27同period-cofactor新增cusp与实际下一层)

<a id="7-r28实际算术接口与完整三段词分类"></a>

- [历史：7. R28：实际算术接口与完整三段词分类](../../history/docs/structural-period-proof-map-2026-10-01.md#7-r28实际算术接口与完整三段词分类)

<a id="8-r29整滤波有限行与新辅助族"></a>

- [历史：8. R29：整滤波、有限行与新辅助族](../../history/docs/structural-period-proof-map-2026-10-01.md#8-r29整滤波有限行与新辅助族)

<a id="9-r30精确局部分母与新矩阵边界"></a>

- [历史：9. R30：精确局部分母与新矩阵边界](../../history/docs/structural-period-proof-map-2026-10-01.md#9-r30精确局部分母与新矩阵边界)

<a id="10-r31新辅助族与完整预算边界"></a>

- [历史：10. R31：新辅助族与完整预算边界](../../history/docs/structural-period-proof-map-2026-10-01.md#10-r31新辅助族与完整预算边界)

<a id="11-r32abel完整格exchange残差与4d素数分层"></a>

- [历史：11. R32：Abel完整格、exchange残差与4D素数分层](../../history/docs/structural-period-proof-map-2026-10-01.md#11-r32abel完整格exchange残差与4d素数分层)

<a id="12-r33真实渐近受限排除与cofactor理想"></a>

- [历史：12. R33：真实渐近、受限排除与cofactor理想](../../history/docs/structural-period-proof-map-2026-10-01.md#12-r33真实渐近受限排除与cofactor理想)

<a id="13-r34实际递推neutral通道与新period空间"></a>

- [历史：13. R34：实际递推、neutral通道与新period空间](../../history/docs/structural-period-proof-map-2026-10-01.md#13-r34实际递推neutral通道与新period空间)

<a id="14-r35完整五状态单period行与双变量算术接口"></a>

- [历史：14. R35：完整五状态、单period行与双变量算术接口](../../history/docs/structural-period-proof-map-2026-10-01.md#14-r35完整五状态单period行与双变量算术接口)

<a id="15-r36实际frobenius层字段门槛与条件carry递归"></a>

- [历史：15. R36：实际Frobenius层、字段门槛与条件carry递归](../../history/docs/structural-period-proof-map-2026-10-01.md#15-r36实际frobenius层字段门槛与条件carry递归)
