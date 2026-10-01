# 当前证明接口图

2026-10-01。**一般主猜想未证。** 本页只组织正在使用的对象与验收条件，不改变 [MAIN](../../proof/MAIN.md) 的原 Rodrigues 条件链或 [BLOCKER](../../proof/BLOCKER.md)。所有“非零”“分母”“曲面”结论须在同一辅助数、同一系数域、同一嵌入协议下合账。

## 1. 原 primitive：同一 P_n、W^nS_n 与 triangle raw a_n(q)

**可用：** [唯一Hermite系数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)、[原关系下t=0最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)、[实际signed率和有限jet判零](PRIMITIVE_SIGNED_SADDLES_ZH.md)；[好素数精确系数ideal](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)与[完整modp²算法](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)。[kernel子集第二份分母密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)与实率已经属于同一对象；[外侧第一层](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)有完整有限域和判据。

**未证：** nonkernel及第一份分母的完整分布、同一实际最小理想与所有嵌入的负净指数。其它嵌入仍含未消period，不能共轭指定嵌入的未知关系。

**下一接口：** [circle exact系数残量](PRIMITIVE_CIRCLE_RELATIVE_FROBENIUS_ZH.md)、[固定初态](PRIMITIVE_RESONANT_INITIAL_TRANSPORT_ZH.md)和[两极点逆传递](PRIMITIVE_SECOND_RESONANCE_LIFT_ZH.md)已接到原多项式；[实际p-Bockstein](PRIMITIVE_ACTUAL_P_BOCKSTEIN_ZH.md)给两态高位降参，[triangle Cartier frame](PRIMITIVE_RELATIVE_CARTIER_FRAME_ZH.md)仍需完整相对边界。[Raw增量的相对链同伦](PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_ZH.md)已给零端点整lift、消去表面第三层；仍须证明实际指定q配对在移动素数窗口中的行为。circle Cartier的核、系数残量非零或有限维运输都不能替代raw配对；普通modp不闭合也不否定p-Bockstein计算。

## 2. 原 primitive 的解析过滤：固定阶 K(n) shift

**可用：** [Dixon–Anderson原moment闭式](PRIMITIVE_DIXON_ANDERSON_ZH.md)、[具体坏群的最小化及原域分离判据](PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[明确的通用target模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。[已审偶块／奇det gauge](PRIMITIVE_RELATIVE_EVEN_ZH.md)保持完整指数群与分离答案；relative triangle有显式弦forcing；[两个复pole商的目标排除](PRIMITIVE_Q_POLE_TARGET_EXCLUSION_ZH.md)已把该部分压回ordinary chord，所选cycle零值不等于整个模块消失。偶det的固定平方根未必属于原K，整数端点的接触项须保留。

**可用与未证：** [普通弦/圈constituent排除](PRIMITIVE_ORDINARY_MODULE_ZH.md)、[全部2幂导子的单lobe C(n)忠实性](PRIMITIVE_CHORD_MONODROMY_ZH.md)及[ordinary Ind/Mellin不可约](PRIMITIVE_INDUCED_IRREDUCIBILITY_ZH.md)已证；[完整形式trace Ext非分裂](PRIMITIVE_INTEGER_ORBIT_EXT_ZH.md)不能自动传给指定cycle quotient。[圈的char0 convolution/PV群](PRIMITIVE_CIRCLE_CHAR0_MELLIN_BRIDGE_ZH.md)已在中央单峰条件下确定；仍缺tensor求值、实际坏quotient定位及误差非零。[最高pole检验](PRIMITIVE_POLAR_WITNESS_ZH.md)仅关闭−1处额外一阶的witness。target系数存活和误差非零是两项不同条件；residue为0不排除同构target子商，pointwise矩阵谱不决定完整微分模块。

**已排除的证书：** [M≥4096仍沿用3d[K:Q]上界的全部固定阶滤波证书](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)不能得负值。它不是实际Norm下界，不排除更小真实理想、新权重或增长阶算子。

## 3. Holonomic／Eisenstein下降：原单一η关系

**可用：** [有理cocycle下降](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[一般cusp条件](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[有限dyadic集合中性满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)。[已审完整共轭乘积](TENSOR_NORM_DESCENT_ZH.md)在原点Q下降；若其输出可填，任意d必杀最高Symᵈ通道。二因子另能推出代数输出；高d不能照搬。在有限 Gal-invariant 微分多项式及有理算子的已审框架内，[强形式单关系条件](TENSOR_FORMAL_SINGLE_RELATION_ZH.md)可推出全次数代数输出；该条件强于仅在实际η处正则。

[互补Hadamard](EULER_HADAMARD_CONVOLUTION_ZH.md)已给完整单一η可填判据及新rank4 companion；首层分母率未降，仅两个parabolic模板获准；[canonical target幂返回](EULER_FULL_MONODROMY_ZH.md)已证仅M整除圈数时origin可填，未判任意mixed words。

**下一接口：** 用[实际period核](TENSOR_ACTUAL_PERIOD_KERNEL_ZH.md)核完整关系空间及真实输出；[具体对称幂算子](TENSOR_SYMMETRIC_POWER_TEST_ZH.md)已证输出非零但仍含目标log，不假定η代数独立，不共轭未知η关系；同时交付真正独立行、逐行分母profile、全部地方曲面与能量。

**已排除的协议：** [仅运输原单关系已知形式后果、其它地方用q-disk的dyadic账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)在现有 rate-1 分母证书与整数行能量基线下失败。不得扩大成其它曲面或所有下降方法均失败；共轭后的cusp条件仍需逐处重核。总分母率降低不等于一张可用CDT矩阵。

## 4. 其它对象与保留的证书边界

- Brown采用full-grid H_L高极点两参数扩大族：[同一q的signed矩阵](BROWN_SIGNED_TARGET_MATRIX_ZH.md)及[原数域范数充分条件](BROWN_NUMBER_FIELD_CRITERION_ZH.md)已证，尚未达到全norm阈值；该族实际分母ideal须独立核算
- 旧正幂 H_L^(2n) 的[完整大素数profile](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[第一层增量](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)属于另一具体族，不能转给Brown高极点矩阵或配primitive实率；只在已证特殊化等式处才能运输
- Catalan／Sun [真实termwise gcd](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)和[完整2部](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)已控制相应证书；[odd Gram](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)的一般Q(1)、高层Smith及同步增长预算仍开放。普通[M-step杀period纠正](RESIDUAL_MINOR_SELBERG_ZH.md)始终有效
- 量子积分已有真实非零过滤、算术评价与Kummer机制，有限theta连接也已建立；增长扩域次数／原变量整数格下降未闭合。入口见[结构路线历史](../routes/structural-period-bridge.md)。不再把有限代数过滤或函数递推当作指定period的算术下降

每次新结果进入范数论证前，先核：对象相同；域与所有地方明确；目标系数及误差均满足所需非零；使用实际理想还是显示上界已注明。报告数目不衡量缺口大小。
