# 当前证明接口图

> **历史阶段记录，停止追加。** 本文保存截至 R36（2026-10-01）的推导接口与逐轮变化。其中“当前”“下一步”均指当时状态；现行入口为 [当前证明地图](../../research/structural-period/ACTIVE_PROOF_MAP_ZH.md)。
> 整理基线：`87ca73851a71c4a63fe25ce548c8439c68b80745`；原导航页：`research/structural-period/ACTIVE_PROOF_MAP_ZH.md`；原字节 SHA-256：`efd67d35f4ff4e3ab7190e2019f2239380330324c17d8ad905edc186f6331c31`。本阅读副本增加历史标识、换算相对链接，并补齐两处会误作链接的公式分隔符；保留各节数学内容与旧标题。

2026-10-01。**一般主猜想未证。** 本页只组织正在使用的对象与验收条件，不改变 [MAIN](../../proof/MAIN.md) 的原 Rodrigues 条件链或 [BLOCKER](../../proof/BLOCKER.md)。所有“非零”“分母”“曲面”结论须在同一辅助数、同一系数域、同一嵌入协议下合账。

## 1. 原 primitive：同一 P_n、W^nS_n 与 triangle raw a_n(q)

**可用：** [唯一Hermite系数格](../../research/structural-period/PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md)、[原关系下t=0最终非零](../../research/structural-period/PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md)、[实际signed率和有限jet判零](../../research/structural-period/PRIMITIVE_SIGNED_SADDLES_ZH.md)；[好素数精确系数ideal](../../research/structural-period/PRIMITIVE_COEFFICIENT_IDEAL_ZH.md)与[完整modp²算法](../../research/structural-period/PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md)。[kernel子集第二份分母密度](../../research/structural-period/PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md)与实率已经属于同一对象；[外侧第一层](../../research/structural-period/PRIMITIVE_OUTER_FIRST_LAYER_ZH.md)有完整有限域和判据。

**未证：** nonkernel及第一份分母的完整分布、同一实际最小理想与所有嵌入的负净指数。其它嵌入仍含未消period，不能共轭指定嵌入的未知关系。

**下一接口：** [circle exact系数残量](../../research/structural-period/PRIMITIVE_CIRCLE_RELATIVE_FROBENIUS_ZH.md)、[固定初态](../../research/structural-period/PRIMITIVE_RESONANT_INITIAL_TRANSPORT_ZH.md)和[两极点逆传递](../../research/structural-period/PRIMITIVE_SECOND_RESONANCE_LIFT_ZH.md)已接到原多项式；[实际p-Bockstein](../../research/structural-period/PRIMITIVE_ACTUAL_P_BOCKSTEIN_ZH.md)给两态高位降参，[triangle Cartier frame](../../research/structural-period/PRIMITIVE_RELATIVE_CARTIER_FRAME_ZH.md)仍需完整相对边界。[Raw增量的相对链同伦](../../research/structural-period/PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_ZH.md)已给零端点整lift、消去表面第三层；仍须证明实际指定q配对在移动素数窗口中的行为。circle Cartier的核、系数残量非零或有限维运输都不能替代raw配对；普通modp不闭合也不否定p-Bockstein计算。

## 2. 原 primitive 的解析过滤：固定阶 K(n) shift

**可用：** [Dixon–Anderson原moment闭式](../../research/structural-period/PRIMITIVE_DIXON_ANDERSON_ZH.md)、[具体坏群的最小化及原域分离判据](../../research/structural-period/PRIMITIVE_ORE_SEPARABILITY_ZH.md)、[明确的通用target模块](../../research/structural-period/PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md)。[已审偶块／奇det gauge](../../research/structural-period/PRIMITIVE_RELATIVE_EVEN_ZH.md)保持完整指数群与分离答案；relative triangle有显式弦forcing；[两个复pole商的目标排除](../../research/structural-period/PRIMITIVE_Q_POLE_TARGET_EXCLUSION_ZH.md)已把该部分压回ordinary chord，所选cycle零值不等于整个模块消失。偶det的固定平方根未必属于原K，整数端点的接触项须保留。

**已闭合的结构接口（仅 M=2^k≥8）：** [ordinary good-p Katz群](../../research/structural-period/PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_ZH.md)与既有char0/Mellin桥确定同一ordinary对象；[单角tensor／实际Ext](../../research/structural-period/PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_ZH.md)、[M=8补充](../../research/structural-period/PRIMITIVE_M8_PROJECTIVE_EXCLUSION_ZH.md)及[单角完整rate群](../../research/structural-period/PRIMITIVE_SINGLE_ANGLE_RATE_GROUP_ZH.md)先闭单角求值。[全多角projective分离](../../research/structural-period/PRIMITIVE_PROJECTIVE_SEPARATION_ZH.md)排rank-one twist与dual-twist；[联合tensor／实际Ext及真实率](../../research/structural-period/PRIMITIVE_MULTIANGLE_TENSOR_EXT_ZH.md)再给任意固定非零方向的同时忠实、完整rate群非消失与真实最大指数。它们是全n辅助序列的结论，不是原n=0 period的线性无关性。

**已排除的固定滤波：** 对上述同一primitive W^nS_n、最终degree R的全部2幂导子，任何固定阶C(n) rational finite-shift算子若保留period通道 L(1)≠0，就不能改善真实指数率；有bad候选时不能靠这种精确过滤得到小误差。旧[M≥4096的3d[K:Q]预算障碍](../../research/structural-period/PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md)仍只是一种显示证书，不能解释成实际Norm下界。新结构限制也不排除增长阶、新权重、全M新族或其它方法。

**下一未证接口：** 下文第5节的新degree-2 bisector族已另证全M原域显示格与关系下最终非零；真实content和全地方负净量仍须重新计算，不能沿用旧族已关闭的固定滤波。原primitive的完整有限处理想与全嵌入负净指数仍未得到。[最高pole检验](../../research/structural-period/PRIMITIVE_POLAR_WITNESS_ZH.md)的历史边界继续有效：它本身只排−1处额外最高阶witness。target系数存活与误差最终非零始终是不同条件。

## 3. Holonomic／Eisenstein下降：原单一η关系

**可用：** [有理cocycle下降](../../research/structural-period/EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md)、[一般cusp条件](../../research/structural-period/EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md)、[有限dyadic集合中性满射](../../research/structural-period/EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md)。[已审完整共轭乘积](../../research/structural-period/TENSOR_NORM_DESCENT_ZH.md)在原点Q下降；若其输出可填，任意d必杀最高Symᵈ通道。二因子另能推出代数输出；高d不能照搬。在有限 Gal-invariant 微分多项式及有理算子的已审框架内，[强形式单关系条件](../../research/structural-period/TENSOR_FORMAL_SINGLE_RELATION_ZH.md)可推出全次数代数输出；该条件强于仅在实际η处正则。

[互补Hadamard](../../research/structural-period/EULER_HADAMARD_CONVOLUTION_ZH.md)已给完整单一η可填判据及新rank4 companion；首层分母率未降，仅两个parabolic模板获准；[canonical target幂返回](../../research/structural-period/EULER_FULL_MONODROMY_ZH.md)已证仅M整除圈数时origin可填。[inverse-residue三段返回](../../research/structural-period/EULER_POLARIZED_EXCEPTION_EXCLUSION_ZH.md)进一步在m+n≡0 modM下证明B^m A^(Mr) B^n可填恰当且仅当r=0或M|n；任意更长mixed words与其算术下降尚未完成。

**下一接口：** 用[实际period核](../../research/structural-period/TENSOR_ACTUAL_PERIOD_KERNEL_ZH.md)核完整关系空间及真实输出；[具体对称幂算子](../../research/structural-period/TENSOR_SYMMETRIC_POWER_TEST_ZH.md)已证输出非零但仍含目标log，不假定η代数独立，不共轭未知η关系；同时交付真正独立行、逐行分母profile、全部地方曲面与能量。

**已排除的协议：** [仅运输原单关系已知形式后果、其它地方用q-disk的dyadic账本](../../research/structural-period/EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md)在现有 rate-1 分母证书与整数行能量基线下失败。不得扩大成其它曲面或所有下降方法均失败；共轭后的cusp条件仍需逐处重核。总分母率降低不等于一张可用CDT矩阵。

## 4. 其它对象与保留的证书边界

- Brown采用full-grid H_L高极点两参数扩大族：[同一q矩阵](../../research/structural-period/BROWN_SIGNED_TARGET_MATRIX_ZH.md)、[原数域准则](../../research/structural-period/BROWN_NUMBER_FIELD_CRITERION_ZH.md)及[全嵌入CT／fractional Γ](../../research/structural-period/BROWN_CT_FULL_NORM_AND_CONTENT_ZH.md)保持原关系协议。[圆容量精确优化](../../research/structural-period/BROWN_CT_CIRCLE_EXACT_OPTIMIZATION_ZH.md)、[fiber-grid](../../research/structural-period/BROWN_CT_FIBER_GRID_LOCALIZATION_ZH.md)和[联合域大定位强度](../../research/structural-period/BROWN_JOINT_LOCALIZATION_COST_ZH.md)给真实容量成本；后者只限制大κ、整数column的显示证书。[原leading matrix实际秩](../../research/structural-period/BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md)在明确h₀及移动窗口条件下有二维秩主项和第二层D³质量；它不是logΔ下界。正Smith内容、其它层与窗口、实际det消去及全norm负阈值仍开放，不能移植primitive预算
- 旧正幂 H_L^(2n) 的[完整大素数profile](../../research/structural-period/GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md)、[第一层增量](../../research/structural-period/GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md)属于另一具体族，不能转给Brown高极点矩阵或配primitive实率；只在已证特殊化等式处才能运输
- Catalan／Sun [真实termwise gcd](../../research/structural-period/RESIDUAL_TRUE_TERMWISE_GCD_ZH.md)和[完整2部](../../research/structural-period/RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md)已控制相应证书；[odd Gram](../../research/structural-period/RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md)的一般Q(1)、高层Smith及同步增长预算仍开放。普通[M-step杀period纠正](../../research/structural-period/RESIDUAL_MINOR_SELBERG_ZH.md)始终有效
- 量子积分已有真实非零过滤、算术评价与Kummer机制，有限theta连接也已建立；增长扩域次数／原变量整数格下降未闭合。入口见[结构路线历史](../../research/routes/structural-period-bridge.md)。不再把有限代数过滤或函数递推当作指定period的算术下降

## 5. 新 degree-2 bisector：全M同一period的小量

[角平分线Hermite族](../../research/structural-period/PRIMITIVE_BISECTOR_HERMITE_ZH.md)及其[独立审读](../../research/structural-period/PRIMITIVE_BISECTOR_HERMITE_REVIEW_ZH.md)覆盖全部M≥3。新的角适配f_U=X²−U、固定m=3n+1与旧degree-R family不同；完整μ_(2M)截断log使原period系数精确为1，旋转后的半角根从代数公式中消去。原K代数余项有共同格D_n=2T L_m L_(2m−1)，T=2M，所有有限处及全部共轭同时受控。

真实率λ_θ=max{cos⁴(θ/2),4sin⁶(θ/2)/27}∈[1/16,1)，不同本原上半角两两不同；故任意固定非零有理方向在指定关系下有最终非零小量，其它嵌入保持bounded。这里没有共轭未知关系，也没有由此证明period独立。

**剩余算术接口：** 当前非最小显示格logD_n=9n+o(n)，范数成本9h尚未胜过最多log16的主嵌入衰减。已审Beta比率β_n/τ_n=4/binom(6n+2,3n+1)给新rank1 ordinary×circle-dual的明确入口；真实content／累加分母仍未算。任何Hankel续推都须重新核同一辅助数的全成本，不能把rank-one atom不改变N²领先项解释为关系假设带来的收益。

每次新结果进入范数论证前，先核：对象相同；域与所有地方明确；目标系数及误差均满足所需非零；使用实际理想还是显示上界已注明。报告数目不衡量缺口大小。

## 6. R27：同period cofactor、新增cusp与实际下一层

**一般主猜想仍未证明。** 新bisector同period的实际移位cofactor比已给出精确解析误差 exp(−g_K(λ)N+o(N))；真实完整分母ideal、cofactor分子带来的新素数及全部嵌入height预算尚未闭合，不能以N²领先容量冒充关系收益。Euler二倍平均得到一个实际新增target cusp，同一宽度下容量严格增加，但仍未胜过完整成本。Brown原整数B的moving-prime秩、joint-stack首层、精确radical lift与固定D切片均已审定；增长D时实际下一Schur/Bockstein与完整正内容、负范数阈值仍开放。

- [真实signed分布桥](../../research/structural-period/BISECTOR_HANKEL_ANALYTIC_ZH.md)、[移位正定与一次cofactor](../../research/structural-period/BISECTOR_HANKEL_SHIFTED_COFACTOR_OUTLIER_ZH.md)、[精确Jacobi指数](../../research/structural-period/BISECTOR_HANKEL_EXACT_JACOBI_OUTLIER_ZH.md)保持固定非零q及充分大固定K的量词；一般cofactor/投影公式已有文献，不宣称其新颖性
- [新族moving-prime双层](../../research/structural-period/BISECTOR_MOVING_PRIME_DOUBLE_LAYER_ZH.md)只处理所列窗口和首层rank1，不给完整cofactor分母预算
- [实际平均新闭路](../../research/structural-period/EULER_AVERAGED_NEW_TARGET_CUSP_ZH.md)及[正规闭包审查](../../research/structural-period/EULER_RESIDUE_NORMAL_CLOSURE_REVIEW_ZH.md)区分通用差模块rank6、canonical差模块rank4和原Y完整模块，不能混称
- [实际period stack](../../research/structural-period/BROWN_PERIOD_STACK_CONTENT_ZH.md)、[原B小阶Smith与大单位块](../../research/structural-period/BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_ZH.md)、[radical lift](../../research/structural-period/BROWN_RADICAL_LIFT_ZH.md)不以正Gram替换原矩阵；固定D结论不外推增长D。旧R26有限内容文件保持原样

[本轮来源与阅读版指纹](../../research/structural-period/R27_SOURCE_PROVENANCE.json)记录审定版本和编辑范围；MAIN/BLOCKER不变。

## 7. R28：实际算术接口与完整三段词分类

一般主猜想仍未证明。当前新结论是同一 bisector 的固定素数公共 content、整滤波接口及新素理想横截判据，奇 level 全互补参数的三段词完整分类，以及 Brown 实际 A₁ 的异常 Pearson–Cauchy 公式和一个严格余秩反例。精确约分后的 cofactor 分母 ideal、全嵌入净量与增长 D 的 whole-stack 正内容仍开放。

### 同一 bisector 的算术推进

[精确 Beta 增量与公共 content](../../research/structural-period/BISECTOR_BETA_INCREMENT_CONTENT_ZH.md)给每个固定素理想的共同 quadratic content，保留实际原 A_n 和全部 U/V 约消；这不是移动素数或完整比值 height 的估计。[Beta 两状态与整系数滤波](../../research/structural-period/BISECTOR_BETA_STATE_INTEGRAL_FILTER_ZH.md)覆盖所有和为1的整滤波，不依赖 Hankel 逆分子，但尚未给净量优势。[增长阶平方滤波界](../../research/structural-period/BISECTOR_GROWING_SQUARE_FILTER_BOUND_ZH.md)只限制显示 moment 整格及其它嵌入 bounded 的预算，不是实际最小分母下界，也不排除 signed 方法。[新素理想横截判据](../../research/structural-period/BISECTOR_NEW_PRIME_TRANSVERSAL_CRITERION_ZH.md)在 corank1、横截非零处精确给 scalar ratio 和最优滤波系数的完整 pole；满足条件素理想的全局 norm 总和仍未估计。

### Euler：当前应使用最强分类

[全参数三段词分类](../../research/structural-period/EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_ZH.md)及[独立审读](../../research/structural-period/EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_REVIEW_ZH.md)：奇 M≥3、非零 canonical primitive 方向、仅原 η_c=0、任意实 0<β<1 和整数 m,n,r，B^m A^r B^nY 在 origin 经有限覆盖全纯，当且仅当 r=0 且 M|(m+n)，或 r≠0 且 M|m、M|n。因此全部互补参数的 BAB⁻¹ 均排除。

[剩余 period 行](../../research/structural-period/EULER_SIXTH_PARAMETER_REMAINING_PERIOD_ROWS_ZH.md)、[一次 Euler 常数像](../../research/structural-period/EULER_SIXTH_FIRST_EULER_CONSTANT_OBSTRUCTION_ZH.md)、[六分之一完整排除](../../research/structural-period/EULER_SIXTH_PARAMETER_FULL_ORIGIN_EXCLUSION_ZH.md)保留为证明依赖与历史阶段；其当时未闭合的三段词问题已由后续分类解决。该结论不分类偶 level、neutral 改造输入或任意长交错词，更不是全部 Euler 方法的不可能性定理。

### Brown：实际压缩已明确，普适单位捷径有诊断反例

[中心 Cartier 与本原角](../../research/structural-period/BROWN_CENTERED_CARTIER_PRIMITIVE_ANGLES_ZH.md)、[异常 Pearson–Cauchy](../../research/structural-period/BROWN_ANOMALOUS_PEARSON_CAUCHY_ZH.md)及[共同独立审读](../../research/structural-period/BROWN_ANOMALOUS_CENTERED_INDEPENDENT_REVIEW_ZH.md)保持原 signed full-grid、实际角、原格与边界项。[自足前置证明](../../research/structural-period/BROWN_VERIFIED_PEARSON_A1_PREREQUISITES_ZH.md)逐项补齐实际所用 Pearson 边界、carry 与 Schur；未整体审定的旧编译稿不作为前提。将压缩识别为完整实际 A₁ 必须保留 γ_p 为单位及匹配饱和前提；observability 不推出压缩非退化。

[实际余秩诊断](../../research/structural-period/BROWN_ACTUAL_A1_CORANK_INDEPENDENT_REVIEW_ZH.md)用 M=8、D=3、J=6、p=41、q=(1,1) 严格给 rank B=2、rank A₁=13/14；附[完整矩阵证书](../../research/structural-period/BROWN_ACTUAL_A1_CORANK_CERTIFICATE.json)及[独立原弦复算](../../research/structural-period/BROWN_INDEPENDENT_M8_P41_A1_CERTIFICATE.py)。它只反驳无额外条件的“所有原方向、所有窗口 A₁ 均为单位”命题。q=(1,1) 的实际 period 为正，故不能据此反驳以未知关系 Ξ_q=0 为前提的命题；下一 Schur、增长 D 秩与 whole-stack 正内容仍开放。

[本轮来源与阅读版指纹](../../research/structural-period/R28_SOURCE_PROVENANCE.json)保留审定源和编辑范围；MAIN/BLOCKER不变。

## 8. R29：整滤波、有限行与新辅助族

一般主猜想仍未证明。Bisector 已在同一原对象上兼得 quadratic-tail 移动素数单层节约、真实非零小量及有界共轭，并以实际 pivots/CRT 再清一层，但其系数高度及全嵌入费用仍未胜出。Euler 已给完整有限可填准则与忠实 forcing 基、排除有理奇 canonical 的 BABAB，并在同一η关系下构造真实 infinity 固定环；严格增容仍受原root省点预算限制。Brown 新 balanced-pole family 已可在 K₀=0 严格分离原角并控制所有嵌入；实际算术上界与负净量仍缺，不能宣布整个family失败。

### Bisector：算术节约与实际小量须在同一对象合账

[正 binomial tails](../../research/structural-period/BISECTOR_BINOMIAL_TAIL_CANCELLATION_ZH.md)与[交错版本](../../research/structural-period/BISECTOR_ALTERNATING_BINOMIAL_TAIL_ZH.md)确消去移动窗口内原 A 的一层分母，但两者实际误差均指数增长；这里只排除这两个具体 family，不能排除一般 signed 滤波。

[Quadratic tails](../../research/structural-period/BISECTOR_QUADRATIC_TAIL_FILTER_ZH.md)保持 period 系数1，整数系数仅 polynomial 高度；实际误差 F_n∼−9n²J_n 最终非零且趋零，所有其它共轭有界，显示分母 norm 指数从9hr降到8hr。其完整显示预算仍为正，不是实际最小分母下界。

[实际增量可观测性](../../research/structural-period/BISECTOR_ACTUAL_INCREMENT_OBSERVABILITY_ZH.md)对固定非零方向、充分大 good primes 的全部上方素理想给有界长度块内 single-p pivot。[Progression CRT](../../research/structural-period/BISECTOR_PROGRESSION_CRT_SINGLE_LAYER_ZH.md)利用这些实际 pivots 将同一窗口两层都清掉，显示格为 D_r/P_r²，代数非零可精确选择；代价是 O_K 系数 exp(r+o(r)) 高度。指定原关系下只在 λ_id<e⁻¹ 时此估计保证小量，其它嵌入也必须付 max(0,1+logλ_σ)，现有完整证书仍为正。

[独立径向 Beta 族](../../research/structural-period/BISECTOR_INDEPENDENT_RADIAL_BETA_ZH.md)保留原 angular state 与 period，另变径向幂；完整原域余项、全 prime 格、联合 saddle 已定。单角渐近保持正首项；任意固定非零方向的唯一主导率和最终非零目前保证在固定有理 0≤κ<ε_M。径向单项式的显示格预算仍不足；旧 coupled-index 的窗口与 CRT 不自动移植。

### Euler：完整准则与更长单一词形排除

[OC1–OC4 完整可填准则](../../research/structural-period/EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)在奇 canonical level 上适用于任意 word 的同一实际返回，把未知 Euler finite parts 压成有限 forcing／原 period 行；它没有求出全部 word 解，原 η-cocycle 仍保留。

[Primitive torsion 忠实基](../../research/structural-period/EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_ZH.md)证明实际 forcing 的关系完备性和 canonical 奇方向的非零 sector 投影，未将原完整行或双 Euler 行变成自由基。[BABAB 全参数排除](../../research/structural-period/EULER_SHORTEST_TWO_ORIGIN_ALL_PARAMETER_EXCLUSION_ZH.md)据此覆盖奇 M≥3、非零有理奇 canonical c、任意实0<β<1；该单一词形无需额外使用 η_c=0 即不能给可填返回。不能扩大到任意复 c、一般两 origin 幂词或完整稳定子分类。

[非共振 infinity 固定环](../../research/structural-period/EULER_NONRESONANT_INFINITY_FIXED_LOOP_ZH.md)是本轮新增的真实正结果：奇 M、原 canonical 方向、仅原η_c=0、 rational β 且 z^M≠−1，取 N=lcm(2M,ord z)，同一实际 Y 满足(BA)^N Y=Y。β=1/3对所有奇 M可用且不改原Taylor域；新loop严格超出旧子群并严格增容。但新子群全部有限宽origin cusp仍只有root相位1；不填∞时奇M≥5仍有25π/32<e的原省点上界，M=3须另用其原估计。核scale27及good-prime成本保持完整账本，没有得到CDT正净量。

### Brown：区分原 full-grid 与新 balanced-pole family

原 full-grid 的[两个 bulk Pearson 算子](../../research/structural-period/BROWN_TWO_BULK_PEARSON_OPERATORS_ZH.md)保留修正后的(1−R)边界因子，给实际 A、B 恒等式和安全截边下 O_M(D) 边界约束缺损；不推出有限域 rank 或正 Smith 内容。

[Balanced-pole 新辅助族](../../research/structural-period/BROWN_BALANCED_POLE_AUXILIARY_FAMILY_ZH.md)是不同的整数多项式空间，但保留同一原 period。其 period determinant 为显式 shifted central-binomial Hankel 乘积，提供全部可能正内容的上界和 signed 非退化入口。[实际算术窗口](../../research/structural-period/BROWN_BALANCED_POLE_ACTUAL_ARITHMETIC_ZH.md)在 stated 条件下给全负−2层及真实 covolume 下界，说明增强 localization 有线性 K₀ 成本。[整数 Toeplitz 分解与全嵌入 norm 估计](../../research/structural-period/BROWN_BALANCED_POLE_INTEGRAL_FACTOR_AND_NORM_ZH.md)给完整整数等价、所有嵌入的 mixed determinant 上界；参数先固定再令 D 增长。

当前更强的[原角精确最大值](../../research/structural-period/BROWN_BALANCED_POLE_ZERO_RADIAL_LOCALIZATION_ZH.md)已证明 K₀=0 就有严格角排序和signed localization，不需要先加径向shift。[独立K₀=0全嵌入估计](../../research/structural-period/BROWN_BALANCED_POLE_K0_ZERO_NORM_ZH.md)给显式η₀(κ)，足够大但固定有限κ可使其小于1，保留Toeplitz变基及period determinant的全部成本。尚未认证任何合法有限κ的总算术净量为负。

这些算术下界与解析上界不能相加后宣称整个新 family 失败。要形成反证仍须同一新 Γ 的足够好 covolume／分母上界与真实非零估计合账；原 full-grid 的增长维 whole-stack 内容也未因此解决。

[本轮源及阅读版指纹](../../research/structural-period/R29_SOURCE_PROVENANCE.json)保留审定版本和编辑范围；MAIN/BLOCKER不变。未审后续不作为本轮结论。

## 9. R30：精确局部分母与新矩阵边界

一般主猜想仍未证明。Bisector 已给实际 circle/Beta state、固定尺寸增量块及原 angular P 的全素数分母主率，但完整 A 与增长 cofactor ideal 仍缺。单 Euler 的真实 bad-prime 成本与所选phase-1协议限制、固定阶有理微分二择一及偶dyadic完整可填行已审定。Brown 已有直接Γ上界、明确条件下的大κ实际障碍，以及新齐次化tensor矩阵的局部Smith/lift和全部嵌入界；有限κ与窗口外完整费用仍开放。

### Bisector：三个真实对象的分母率不能混用

[完整 angular Frobenius 层](../../research/structural-period/BISECTOR_FROBENIUS_ANGULAR_PRIMITIVE_ZH.md)保留原 μ_T source 与真实 remainder，给全角 pS primitive 及每个固定非零方向、全部上方素理想的 bounded-block single/double-p pivots；完整 A 的 radial 与 angular Cartier 项必须一起保留。

[实际 state 的全素数主率](../../research/structural-period/BISECTOR_ACTUAL_STATE_DENOMINATOR_ZH.md)对 M>3 给 c_S=3+2log2−(3/2)log3−π/(2√3)=1.831476246…，Beta state 及固定尺寸实际增量块的 log denominator norm 主率为 $[K:Q](log108+c_S)n$；M=3另为[K:Q]log432·n。[原 angular P 系数](../../research/structural-period/BISECTOR_ANGULAR_PRIMITIVE_DENOMINATOR_ZH.md)则有2[K:Q]n主率，包括M=3。这些是各自完整 coefficient/state ideal 的渐近，不是逐阶全prime公式，也不能当作积分后完整 A_n、单个增量或增长尺寸 cofactor 的分母率。

### Euler：准确算术障碍与更一般可填准则

[单次 Euler 非共振替代](../../research/structural-period/EULER_SINGLE_EULER_NONRESONANT_ALTERNATIVE_ZH.md)明确换用一次 Euler 对象。对奇 M、原η_c=0及β=a/b满足 b∤2M，实际target和infinity固定环成立，Taylor域不变。[真实 bad-prime 半径](../../research/structural-period/EULER_SINGLE_EULER_EXACT_BAD_PRIME_COST_ZH.md)在p|b、p∤M处精确为p^(−v_p(b)−1/(p−1))；如β=1/4为1/8。核费用变小并未改善移动good-prime首层。

[Phase-1预算界](../../research/structural-period/EULER_SINGLE_EULER_PHASE_ONE_BUDGET_BOUND_ZH.md)仅对已证子群、gcd(b,M)=1、单位finite discs和既有证书协议，结合R≤25π/32<e与C_single≥4给严格负收益上界。它不排除扩大实际稳定子、不同输入或另证finite-place bonus。

[固定有理微分算子二择一](../../research/structural-period/EULER_RATIONAL_DIFFERENTIAL_GOOD_PRIME_OBSTRUCTION_ZH.md)只涵盖固定有限阶、固定数域有理函数系数：若DH≠0，完整Frobenius块保留原good-prime共同分母率1/m₀；若DH=0，则D为Legendre算子的左倍数，输出代数。增长阶算子、随截断变系数或非有理连接不在此结论内。

[偶dyadic完整行E1–E4](../../research/structural-period/EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md)给有限dyadic原模块任意word返回的完整可填判据，保留真实period与+1通道；实际fixed部分须先张成允许seed的群轨道空间再投影。ambient +1非零不等于允许neutral像满射，尚未据此构造非1root相位返回。

### Brown：限定证书障碍与新的tensor空间

[修订后的直接分母](../../research/structural-period/BROWN_BALANCED_POLE_DIRECT_DENOMINATORS_ZH.md)补齐Euler迭代中的binom(t,r)分母，仍给实际balanced Γ的合法上界。[双LCM预算限制](../../research/structural-period/BROWN_BALANCED_POLE_LCM_CERTIFICATE_LIMIT_ZH.md)只判定所命名上界证书不胜出；[端点普遍分母](../../research/structural-period/BROWN_BALANCED_POLE_ENDPOINT_DENOMINATOR_OBSTRUCTION_ZH.md)只针对整个整数多项式模，不能把最坏元素的分母强加给特殊实际entry。

[大κ实际障碍](../../research/structural-period/BROWN_BALANCED_POLE_LARGE_KAPPA_ACTUAL_OBSTRUCTION_ZH.md)这次正确合并实际covolume下界与实际Norm determinant下界，但仅在c_H(q)≠0、L>2H及 r(L−2H)/(H(H+1))>z(1+logL) 的规定条件下，排除充分大固定κ；z是零period实嵌入的实际个数。其余方向、其余H和有限κ仍开放。

[齐次化pole-budget新空间](../../research/structural-period/BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_ZH.md)使所有乘积齐次degree一致，period矩阵严格为K⊗H，并给大素数完整period Smith及特定移动窗口实际A顶层。[饱和radical lift](../../research/structural-period/BROWN_HOMOGENIZED_RADICAL_LIFT_ZH.md)在Hankel及γ单位前提下识别实际第一Schur reduction，正tail至多1；不宣称A₁为单位。[Formal Jacobi及全部嵌入界](../../research/structural-period/BROWN_HOMOGENIZED_JACOBI_INVERSE_AND_NORM_ZH.md)严格支付新basis成本，不将负Jacobi参数当成正测度。局部成本已受控，但窗口外全部费用、全局Γ上界与最终负净量仍未合账。

[本轮来源与阅读版指纹](../../research/structural-period/R30_SOURCE_PROVENANCE.json)保留审定数学版本；MAIN/BLOCKER及既有历史保持不变。未审后续不作为本轮结论。

## 10. R31：新辅助族与完整预算边界

一般主猜想仍未证明。径向Rodrigues小κ真实衰减严格变慢；新全period双极点族已保留原q、完整清分母及prime子列内生非零，但未赢范数。Euler的Kubert已知零period修正覆盖全部原方向，消去dyadic相位而保留奇root与实际算术成本。Brown齐次化tensor已补齐全部有限位上、下界，现行完整充分预算恒正，只否定该证书，不否定实际family。

### Bisector：小κ的严格退步与不同的双极点族

[独立径向Rodrigues整滤波](../../research/structural-period/BISECTOR_RADIAL_RODRIGUES_FILTER_ZH.md)在同一原period上给整系数、完整moving-prime窗口从双层降为至多单层及全prime显示格；显示成本为$[K:Q](9+2κ)n+o(n)$。[真实signed渐近](../../research/structural-period/BISECTOR_RADIAL_RODRIGUES_ASYMPTOTIC_ZH.md)进一步在每个固定M的充分小固定正有理κ、d=κn整数子列上证明角间rate分离、最终非零及bounded代数共轭，但Λκ(U)>λ₀(U)：真实衰减严格更慢。该小κ分支没有范数优势；较大κ、不同参数未被排除。

[全period双极点新族](../../research/structural-period/BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md)重新布置完整M周期pole，使用修正ν权重，严格保留原有理q：E_n(q)=Q_nΞ_q+A_n(q)，Q_n>0，Li₁项消去，D_n=M^(2n+1)L_(Mn)²清掉完整A。它同时给全部嵌入的真实误差与Q_n增长预算；归一化后必须支付D_nQ_n，不能漏掉其numerator primes。

[内生非零子列](../../research/structural-period/BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_ZH.md)对每个固定非零原q选最小非零Fourier指标ℓ，沿p≡1(modM)、n=1+ℓ(p−1)/M，排除有限例外后在每个𝔭|p严格有v𝔭(A_n)=−2。故在原关系假设下，新族自身沿该无限prime子列非零，无需旧族fallback。此处每个n仅强制一个p，贡献为O(log n)，既非线性n的全分母下界，也非获胜norm证书。

### Euler：全方向消去half-mode，奇root与费用仍在

[条件化doubling不变方向](../../research/structural-period/EULER_EVEN_NEUTRAL_NONTRIVIAL_PHASE_LOOP_ZH.md)先得到实际偶level非1相位环；不能把任意未知η_c=0投影成这个子空间。[有限dyadic奇导子界](../../research/structural-period/EULER_DYADIC_INFINITY_ODD_CONDUCTOR_BOUNDARY_ZH.md)仅涵盖同一primitive输入的有限dyadic混合及所述非共振cyclic-span协议；不覆盖任意mixed word或全部Euler period kernel。

[一般两尺度neutral](../../research/structural-period/EULER_GENERAL_DYADIC_NEUTRAL_HALF_MODE_ROW_ZH.md)以有理可逆算子保持同一η_c，forcing中和解唯一；完整scalar固定仍恰需额外非零有理行Δ(c)=0。随后[全方向Kubert修正](../../research/structural-period/EULER_KUBERT_NEUTRAL_EVEN_PHASE_ALL_DIRECTIONS_ZH.md)使用已知distribution零period恒等式去掉该行，覆盖每个原非零奇c，保持原η与selected最小Taylor字段。取奇prime p∤M、N=pM，真实target/infinity阶分别为2N/N；规定奇分母参数给完整Euler非1相位返回。

增大的forcing/torsion level不是Taylor字段增长，也不能折算为rank、覆盖度或范数费用折扣。N-root仍下降并给原容量界R<e；实际首频须用m*重记，good-prime率仍1/m*。对已证参数分母为奇prime ℓ∤pM，精确bad-prime成本2[1+1/(ℓ−1)]logℓ已超过logR；该负预算只限于正文已证参数及原单位finite-disc协议。分母素数落在pM内的情况尚须另核，不扩大断言。

### Brown：完整有限位账本已到位，充分证书仍不胜出

[齐次化tensor全prime预算](../../research/structural-period/BROWN_HOMOGENIZED_FULL_PRIME_BUDGET_ZH.md)把actual top identity扩至所有规定大素数，结合精确prime partition与小素数、prime powers、坏素数成本，给同一真实最大可积格Γ的完整limsup/liminf界。零residue方向χ_h=0被保留；未知单层不能假作单位。

[完整充分预算限制](../../research/structural-period/BROWN_HOMOGENIZED_FULL_BUDGET_LIMIT_ZH.md)证明现行命名表达式F对L≥2、r≥1、κ≥1恒正，甚至所有χ_h=0也如此。这是完整上界证书无法产生负预算，不是实际Γ或实际norm乘积的正下界，不能宣布family不可能。仍需改进实际单层/小素数内容或同一矩阵解析界；未审first-Schur、truncated-boundary及其它扩展不纳入本轮。

[来源与阅读版指纹](../../research/structural-period/R31_SOURCE_PROVENANCE.json)保留精确审定版本及编辑记录。MAIN/BLOCKER及原历史正文保持不变。

## 11. R32：Abel完整格、exchange残差与4D素数分层

一般主猜想仍未证明。多零点Abel族已取得原q完整算术、内生非零、较小显示clearing率及精确contour，但实际n趋∞小量仍缺。Euler exchange已有完整五行残差、squarefree高参数次数排除及p²合法neutral的受限输入像，尚无新固定环。Brown已给实际第一Schur及Jacobi相消，把同一空间的未解析prime band降至p≤4D，并证明原关系条件下首个非零residue满足H≤支撑数−1；实际A₁ rank、Lucas标量零模式及获胜范数预算仍未闭合。

### 多零点Abel族：完整算术进步，不冒充实际小量

[完整算术](../../research/structural-period/BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md)在同一原q及period上允许polynomial part，通过canonical Abel极限得到E=QΞ+A，证明Q非零、全部系数及余项清分母、完整embedding界，并沿规定prime-indexed子列证明实际A内生非零。固定n,N的Abel极限存在不表示n趋∞时误差趋零；额外double zeros也不自动给解析增益。

[conductor交叉格与精确contour](../../research/structural-period/BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_ZH.md)用原实kernel的even Abel moments和monic division得到第二个合法tail格，再取已证clearing整数的gcd/lcm，沿N=n+(n−1)/M子列给log D_sharp/n→2M+logM+ε_M，严格小于旧proper双极点的2M+2logM。这里是显示完整clearing的改进，不是实际最小ideal。修正版明确只有D_mono保证在intrinsic prime处为unit，D_safe的L_(Mn)²不保证unit。

该稿还证明canonical Abel值本身等于精确cotangent导数contour，未丢弃polynomial尾项。真正n渐近仍需原log branches、contour可达性、整条积分及全部embedding控制；形式saddle多项式的任意root不能直接当dominant saddle。period-one归一化的Q numerator成本仍须保留。本轮不纳入未审signed-saddle后续。

### Euler exchange：完整残差、限定排除和真实neutral像

[exchange完整Euler残差](../../research/structural-period/EULER_EXCHANGE_LIFT_COMPLETE_EULER_RESIDUAL_ZH.md)把winding −2的候选word落实为forcing F1–F2及原period/low-log F3–F5。finite congruence identity只控制原forcing作用，不能替代这五条实际条件；当前没有构造新scalar固定环。

[squarefree参数次数障碍](../../research/structural-period/EULER_EXCHANGE_LIFT_SQUAREFREE_PARAMETER_DEGREE_OBSTRUCTION_ZH.md)对规定actual sector、共同奇squarefree level N和非零有理输入，证明两个forcing残差的最高σ³项不能同时消失，因此排除[Q(σ):Q]>3的参数。低次数参数、非squarefree level、扩域修正及其他word不在此结论内；本轮不纳入待审all-σ排除。

[p²合法neutral trace像](../../research/structural-period/EULER_EXCHANGE_P_SQUARE_NEUTRAL_TRACE_IMAGE_ZH.md)预先固定N=p²M及相应word，构造known-zero-period修正并核准其top-new输入恰为t∞⊗原M轴向量像（差一个明确非零标量与可逆重标）。ambient infinity averaging kernel确实存在，却位于另一fiber；其存在不证明残差在合法输入像上有核。仍须解受限像上的完整forcing条件、old层与全部F3–F5。Taylor字段保持不构成forcing cover/rank折扣，实际首频与完整费用仍须另算。

### Brown：actual A₁已可计算，旧预算边界与新cutoff分开

[实际第一Schur公式](../../research/structural-period/BROWN_HOMOGENIZED_ACTUAL_FIRST_SCHUR_ZH.md)在原moving窗口与unit pivot假设下保留全部Cartier项，给真实A₁=γ_H B₁+boundary correction，并用同一家族展示逐entry除权能把低rank forcing放大成满rank矩阵。[Jacobi精确相消](../../research/structural-period/BROWN_HOMOGENIZED_SCHUR_JACOBI_CANCELLATION_ZH.md)进一步恢复原已知unit系数γ_(H−1)：A₁=γ_(H−1)B₁+E，E是原chord上端的incomplete-beta/Cartier deformation。B₁的Jacobi norm为unit不证明实际A₁非退化，实际rank仍未知。

[旧cutoff下的最大Schur节省限制](../../research/structural-period/BROWN_HOMOGENIZED_SCHUR_SAVING_LIMIT_ZH.md)保留p≤4(J+D)的旧clearing费和旧analytic上界，即使大素数达到理论最乐观Schur数据，命名充分表达式仍为正。它不是实际family不可能；也不适用于下一稿新cutoff而无需重算。仅证明O(D) defect不能改善D³主率，方向应是实际大corank/内容节省，而非更高rank。

[同一矩阵的4D cutoff](../../research/structural-period/BROWN_HOMOGENIZED_FOUR_D_CUTOFF_ZH.md)对good p>4D且p²>2m+2，证明真实p²A=η_p B同余、harmonic Lucas块、angular exact Smith及B的0/1/2指数profile。η_p的零状态未被假定，也不能冒认成旧窗口c_h。固定κ时p≤4D完整费用降为8rD³+o(D³)，新全finite-place上界相较旧证书至少节省r(2κ−1)的D³系数；最终参数可行性仍未证明。正tail现在可能为2，不能沿用旧的至多1。

[原关系条件下的首residue](../../research/structural-period/BROWN_RELATION_CONDITIONED_FIRST_RESIDUE_ZH.md)由原triangle period的严格完全单调性及divided differences证明：若同一非零q真的满足Ξ_q=0、支撑数为k，则首个非零c_H满足H≤k−1≤r−1。因此旧高prime partition至少一个χ_h=1，不能将全部已知residue都置零来优化关系方向预算。该结论既不证明一般猜想，也不决定新Lucas η_p或实际A₁ rank。新的conditional maximal-saving后续不在本轮。

[精确来源与阅读版指纹](../../research/structural-period/R32_SOURCE_PROVENANCE.json)保存十对审定版本；MAIN/BLOCKER及全部历史正文保持不变。

## 12. R33：真实渐近、受限排除与cofactor理想

一般主猜想仍未证明。Abel族已在大M、q₁非零的指定分支得到真实raw双saddle增长，不能扩大为归一化不可能；新dense-pole族保留原q并取得完整resultant账本及全方向内生非零。Euler已排除全部奇prime的指定p² trace像对旧exchange的修复，另给修正规范的quadratic twist新像与待解word。Brown新4D预算的最大Schur节省仍不足，另建rank-one圆分ideal空间并证明非零指数小Schur误差及精确算术取消；真实cofactor ideal的线性费用仍未知。

### Abel真实raw增长与不同的dense-pole族

[大conductor signed双saddle](../../research/structural-period/BISECTOR_POLYNOMIAL_PART_LARGE_CONDUCTOR_GROWTH_ZH.md)对充分大M、固定原q且q₁≠0、τ=1+1/M，证明未除Q的canonical Abel E的additive双共轭渐近。指数ρ_M/M趋于(0.064,0.066)内的常数；整数子列及规定intrinsic prime子列的limsup均为ρ_M>1。证明保留完整polynomial tail、连接段、整条竖线、phase非消去和log-weighted prime sum后的partial summation。它不声称每阶增长，不排除更稀疏子列、其它方向或参数，也不证明E/Q不小或归一化预算不可能。

该证明所用[有理证书](../../research/structural-period/certify_large_conductor_saddle.py)以原字节随本轮发布；在仓库根目录运行：

`python3 research/structural-period/certify_large_conductor_saddle.py`

只需Python3标准库，不能使用-O禁用assert。成功退出码为0，并包含两行：

- `Exact rational Rouche and vertical-max certificate PASS`
- `Exact lambda/amplitude non-resonance fallback bounds PASS`

中间浮点打印仅展示，存在性、分支所需符号及区间比较均由Fraction有理断言核验。[审读](../../research/structural-period/BISECTOR_POLYNOMIAL_PART_LARGE_CONDUCTOR_GROWTH_REVIEW_ZH.md)与[来源记录](../../research/structural-period/R33_SOURCE_PROVENANCE.json)记录同一脚本指纹。

[新dense整数pole与scalar filter](../../research/structural-period/BISECTOR_DENSE_POLE_SCALAR_FILTER_ZH.md)先除整个R的真实residue content，用positive-real roots与reciprocity证明所有原角period系数非零且实，再用原实圆分商环adjugate构造固定阶整shift filter。原ν权重及q完整保留。全prime清分母必须计入resultant c，fixed order不使其高度或新prime免费；正文还给真实公共content的大prime carry公式。指定outer-prime子列的完整残数化为非零cotangent组合，故对每个原非零有理q内生非零。归一化实际小量及resultant与完整A的gcd仍待证明；本轮不纳入dense r=4或其它后续分析。

### Euler：trace像确实受阻，twist像尚无新固定环

[p² trace全参数障碍](../../research/structural-period/EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_ZH.md)加上[p=3,5补充](../../research/structural-period/EULER_EXCHANGE_P_SQUARE_SMALL_PRIME_EXTENSION_ZH.md)，对所有奇prime p∤M、共同N=p²M、规定全部signed lifts及σ≠0，证明合法t∞⊗原M轴向量输入不能通过旧exchange的完整F1/F2。复系数也不能修复这一特定输入像；结论不排除任意ambient neutral、其它mixed word或旧pM层。

[修正quadratic twist与diagonal word](../../research/structural-period/EULER_QUADRATIC_TWIST_NEUTRAL_IMAGE_AND_DIAGONAL_WORD_ZH.md)严格使用原η规范与G=F−2F(2τ)，保留twist后的χ(2)、二阶forcing的8因子及真实old-factor X不变性。新输入的target period和half-mode均为已知零，Taylor字段不扩大；p²-new像为tχ⊗实际old向量，Gauss系数域与Taylor域明确区分，真实forcing cover仍须付费。

旧word排除只对pure-axis特例成立，不能套到含imprimitive成分的完整twist像。新diagonal mixed word在gcd(N,3)=1时具有winding −N−3，给完整五行与一条已应用的必要行，但尚无非零解或全排除。finite congruence不是新scalar fixed loop，不能从零period直接宣布容量或CDT增益。未审同conductor orientation后续不纳入本轮。

### Brown：新的限定预算障碍与rank-one exact ideal接口

[4D reduced-cutoff完整平衡](../../research/structural-period/BROWN_HOMOGENIZED_REDUCED_CUTOFF_BALANCE_ZH.md)重新使用新p≤4D费用、0/1/2 Smith profile与原关系条件下的支持敏感residue/capacity界。即使p>4D未知Schur层实现所有允许正内容，保留8r小prime费与当前analytic公式的最乐观命名表达式仍有正gap，至少25−12log2−log5。它只说明该证书的rank-only优化不足，不给实际Γ或norm乘积正下界；更强小prime/解析估计、不同空间及增长κ未被排除。

[新的rank-one圆分ideal辅助空间](../../research/structural-period/BROWN_CYCLOTOMIC_IDEAL_RANK_ONE_AUXILIARY_ZH.md)改变为D+1维空间y^J(c+Φ_Mp)，所有乘积严格只保留原Ξ_q的rank-one系数。对固定κ足够大，整个增长空间在全部实嵌入定号；exterior-root approximation给每个嵌入的非零Schur误差O(ρ^(−2D))。原关系假设下s非零，其他嵌入不擅自共轭未知关系。

修正版以covol(O_K^(D+1))=1的相对归一化得到精确恒等式：|Norm(detA)|covolΓ=|Norm(s)|/Norm(𝔍)，𝔍=O_K+sO_K+Σz_iO_K，z=C⁻¹v。detC的D²因子在恒等式中取消，其新prime与cofactor成本仍可藏在𝔍，不是免费D²优势。Cauchy-square/Borchardt及合法固定degree Christoffel恒等式给实际结构，却不提供Smith或cofactor费用界。真正剩余问题是同一𝔍的完整linear-in-D费用；一般猜想仍未证明，fixed-sign及bilinear后续不纳入本轮。

[精确来源与阅读版指纹](../../research/structural-period/R33_SOURCE_PROVENANCE.json)保存七对审定稿和可运行的必需有理证书；MAIN/BLOCKER及全部历史正文保持不变。

## 13. R34：实际递推、neutral通道与新period空间

一般主猜想仍未证明。临界dense族已有完整余项的共同递推、每个充分晚有界block的rank2及合法positive-binomial改写，但缺实际height/gcd预算。Euler新增同conductor半秩选择与prime affine两行neutral kernel，未取得新mixed固定环。Brown固定sign修正去掉增长shift，bilinear空间把inverse降为固定尺寸整数block；实际harmonic分母层限制当前解析证书。新双积分空间有整unit period与饱和radical，但必须保留corner的多项式衰减mode和完整cofactor module。

### Dense临界族：完整递推、真实block独立与合法quadratic恒等式

[临界telescoper](../../research/structural-period/BISECTOR_DENSE_CRITICAL_TELESCOPER_ZH.md)用61×62整数多项式矩阵和精确非零minor建立宽度至多5的特殊化complex recurrence，逐项支付无穷求和及全部pole residue边界。E、Q、完整T处于同一homogeneous recurrence；原实period gauge与共同归一化K-linear projection再给H、完整D的共同宽度至多10递推。不能宣称每个M的最小阶数恰为5，不能把复递推直接当实五阶。

[实际block independence](../../research/structural-period/BISECTOR_DENSE_CRITICAL_BLOCK_INDEPENDENCE_ZH.md)利用无限moving-prime的完整D/H双层pole排除tail比例，继而对每个充分晚的固定长度block证明实际H、D恰有rank2。非零minor的位置可随N改变；递推系数的polynomial高度不等于迭代minor的小height，也没有给full-A gcd或获胜norm预算。

[well-poised quadratic identity](../../research/structural-period/BISECTOR_DENSE_CRITICAL_QUADRATIC_IDENTITY_ZH.md)在实际终止指标范围核准参数，给H_N(2−V)的严格正整数binomial coefficients及原content的一致性。它变换的是period coefficient，不是完整harmonic companion的cancellation theorem；不能把同一恒等式未经证明转给full E/D。

必需的[精确rank证书](../../research/structural-period/check_dense_telescoper_rank.py)按原字节发布。在仓库根运行：

`python3 research/structural-period/check_dense_telescoper_rank.py`

要求Python3.8或更新标准库，不使用-O。成功退出码0，预期输出：

- `PASS: rank 61 over F_1009 at N=23,z=2; c_0 and c_5 nonzero`
- `recurrence coefficient residues: [258, 806, 894, 237, 252, 1]`
- `deleted column for nonzero 61x61 minor: 61`

这个精确finite-field minor证明整数多项式minor非零；不是从有限值猜测无限递推。[来源记录](../../research/structural-period/R34_SOURCE_PROVENANCE.json)保留执行结果及原脚本指纹。

### Euler：同原η的实际neutral通道，不等于新的固定环

[同conductor even-quadratic选择](../../research/structural-period/EULER_SAME_CONDUCTOR_EVEN_QUADRATIC_NEUTRAL_SELECTION_ZH.md)限M=pM₀、p≡1(mod4)、奇M₀≥3的χ_p sector，明确排除prime-only情形。直接证明intertwiner与真实zero-period companion，保持原完整η及selected Taylor field；只把该sector的forcing rank减半，不把其它sector一起删除。两个cusp固定子空间的principal angles不是α、β自身夹角。

该半秩操作不能救活rational σ下原本非零的forcing行。p=5的shared-field参数则留下具体有理条件2A+5B+J₀B=0，还需F1/F2及原F3–F5同时检验。参数prime已在conductor内，kernel本身成本不等于最终输入的exact local radius；目前没有新mixed固定环或正CDT预算。

[prime affine Bernoulli neutral kernel](../../research/structural-period/EULER_PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL_ZH.md)先消除origin B₃/log²行，再取target B₁行kernel。修正版按fractional-part解释重标Bernoulli值。最终同conductor p、dyadic level4p的合法有理Taylor neutral空间维数为(p−5)/2（p≥5），p=3,5无非零方向，p=7有一维。线性cusp行由真实函数恒等式消失，不向Taylor系数中减π²，也不把未知η按character拆零。受限实际像仍须计算完整mixed-word残差与新算术费用；零period本身不是fixed loop。

### Brown：固定正性、actual harmonic成本与双变量corner

[固定sign correction](../../research/structural-period/BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md)先约去inactive因素，用固定degree Bezout multiplier得到全部实embedding、所有D的positive Gram，原period仅添明确代数项，允许J=0。exterior error与exact cofactor-ideal恒等式继续成立，但new-prime费用并未消失。

[ordinary-Hilbert bilinear空间](../../research/structural-period/BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_ZH.md)保留原period与完整非对称cross rows，给实际ρ^(−D)误差。weighted Galois equivariance与非奇异regulator证明充分大D时代数approximants为Q-basis；这不等于原one-row period无关性，不能共轭未知数值关系。整个growing inverse精确降为固定d×d整数block P_D，log projection付一个LCM，actual cofactor ideal有明确linear-in-D安全上界，但当前常数未胜出。

[不可删除harmonic层](../../research/structural-period/BROWN_BILINEAR_UNAVOIDABLE_HARMONIC_LAYER_ZH.md)从实际Cz_f=v_f直接证明每个√(2D+d)<p≤D至少一个z_f坐标有p分母，从而真实ideal费用至少rD+o(D)。对r≥2，它压过当前仅由一个关系embedding得到的logρ_*<2解析证书，故单独优化P_D content不足。此处actual denominator下界是真实的；“无法胜出”只限当前解析证书，不证明实际误差不能更快或family永久失败。

[双积分period-unit空间](../../research/structural-period/BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md)以x^(Mi)y^(Mj)构造真实square Gram，不增加log period。period矩阵B的rank为2D+1、非零Smith全为1；显式整unimodular链basis给饱和radical(1−(xy)^M)P_(D−1,D−1)。radical block为固定多个ordinary-Hilbert tensor之和，其inverse/Smith不能由单项免费推断。

该radical在物理corner(1,1)消失，Schur complement必须保留确切constrained corner mode，满足cD^(−4h−4)≤λ_corner≤CD^(−4)。至少一个mode不能指数衰减；这也不决定全部增长维数Schur spectrum或determinant。最终相对covolume恒等式保留完整rank-(2D+1) cofactor module及detC新prime；固定sign系数在增长rank预算中也不能当O(1)总费。未审bivariate Szegő及其它后续不纳入本轮。

[审定源、阅读版及运行证书记录](../../research/structural-period/R34_SOURCE_PROVENANCE.json)。MAIN/BLOCKER及全部历史正文保持不变，一般主猜想未证明。

## 14. R35：完整五状态、单period行与双变量算术接口

一般主猜想仍未证明。Dense五辅助现在有真正full-E transfer、零启动实Plücker大素数unit及实际fundamental matrix的全prime线性content/entry界，但尚无获胜的同q scalar isolation。Euler把完整low-log条件分离为有理行和唯一剩余period行，并证明prime axis-affine的全word forcing非消去；没有新固定环。Brown已得含corner的完整D² Schur衰减、full Φ(xy)明确period closure及bilinear tensor-Hilbert接口，但实际cofactor module费用仍未知。

### Dense五状态：实际完整函数与全prime界，尚非scalar norm胜利

[五个完整auxiliaries](../../research/structural-period/BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md)保留harmonic和polynomial Abel tails，修正odd projection正号，得到同原Ξ的五个实period/remainder pairs。对p>5N、p∤M，五个实际period coefficients的local ideal为unit；这尚不控制small-prime exponents、全域Bezout height或同时scalar isolation。

[真正full-state transfer](../../research/structural-period/BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md)从实际rational-function shift及Abel边界推导24步五维矩阵，同时传递完整E、Q、B，而非将angular hypergeometric determinant移植到full E。中心gauge精确消除phase，determinant为显式factorial ratio；prime support与archimedean product分别记账。

[从N=0启动的实Plücker](../../research/structural-period/BISECTOR_DENSE_ZERO_START_PLUCKER_ZH.md)改排moves并单独核准N=0边界，先由generic非共振参数证明矩阵parity，再特殊化到整数N，不假设整数N模块不可约。实际W,D的十个二阶minors在每个p>6N+1、p∤M处共同生成unit ideal。此处真实large-prime transversality不等于小prime高度已sharp，也不是某个固定minor处处unit。

[完整fundamental matrix及全prime content](../../research/structural-period/BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md)补入实际simple-pole代数列（不增加未知log关系），显式给可逆Y_N和detY_N=W_N⁴/[V⁴(4−V)²]。完整列clearing、forward/inverse entry界及primitive化后的共同minor理想均有线性指数上界；五列同时primitive化使determinant除g_N⁵、所选pair的minors除g_N²，不能混用这两个指数。primitive content上界常数约39.3626[K:Q]仍粗，不等于优良Bezout coefficients。正文实际同q scalar测试恰化为Ξ_q+S₀(q)/W_N⁴，完整非零norm清分母后不趋0，明确不能由fundamental inverse直接宣布胜利。其它更好rows未被排除；未审共享五项diagonal及后续height改进不纳入本轮。

### 可运行完整状态核验

以下三份脚本按原字节发布，置于同一目录。需要Python3和SymPy（本轮验证版本1.14.0），不使用-O。仓库根目录分别运行：

- `python3 research/structural-period/check_dense_five_state_transfer.py`
- `python3 research/structural-period/check_dense_zero_start_transfer.py`
- `python3 research/structural-period/check_dense_full_fundamental.py`

后两份明确导入同目录第一份，所有依赖随本轮齐备。第一份核验三个actual Q/B transfer例及factorial determinant；第二份核验N=0,…,4的完整Q/B、determinant、parity及与旧positive-index矩阵一致；第三份逐N=0,…,4打印`funddet N PASS`，核验实际五列determinant。成功均退出0。精确输出、版本和SHA256见[来源记录](../../research/structural-period/R35_SOURCE_PROVENANCE.json)；这些有限exact checks不替代正文all-N证明。

### Euler：原函数不变的gauge、唯一period行及forcing修复边界

[transported low-log接口](../../research/structural-period/EULER_PRIME_AFFINE_TRANSPORTED_LOW_LOG_INTERFACE_ZH.md)核准完整level4p输入及全部尺度因子，把原模块中各η系数显式传播为有理arrays。定义处neutral的η消去不允许删除mixed word新产生的transported period行；只用原η_c=0的形式证书须使常数为0且period coefficient属于原完整c的一维span。

[target-normalized section](../../research/structural-period/EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md)把period从cocycle移入初始homogeneous坐标与origin evaluation。它是坐标变换，实际Taylor函数没有被换成减去period的新函数。仅使用原η_c=0后，完整F3两行和F4为有理条件，最终F5仍恰有一条actual transported η行；不能把它丢掉，也不能因不在已知span就断言其实际值非零。

[axis-affine全word forcing非消去](../../research/structural-period/EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_ZH.md)在已审prime level4p的具体global-odd axis+affine像上，对任意实际β及所有words证明同一个real group-ring row作用后的两部分正交。因此合法affine neutral不能取消原本非零的axis forcing residual，复系数亦不能规避。它不证明axis残差永不为零；base已通过forcing后，affine仍可能影响原low-log/最终period行。复合conductor even-quadratic输入或任意ambient neutral不在该Euler应用范围内。尚无新fixed loop或CDT收益。

### Brown：正确的D²分析阈值与未闭合的actual module

[M-step完整Schur rate](../../research/structural-period/BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md)保留原corner，在每个embedding证明logdet S_G=−C_*D²+o(D²)，C_*=4log2+16G_Cat/π，且operator norm为O(logD/D)。单个polynomial corner mode与整体D² determinant衰减相容。代数norm中实际zero embeddings数z仍未知，仅知至少1；非零period embeddings只付O(D)。真正缺口是actual cofactor-module费用低于zC_*D²，不能重复计入已取消的radical determinant容量。

[full Φ(xy)精确period forms](../../research/structural-period/BROWN_BIVARIATE_EXACT_PERIOD_FORMS_ZH.md)同时计算Li₂和Li₁ coefficient forms；closure要求所有products共同满足条件，不只是单个向量在linear kernel。明确空间E_(K₀)⊕Φ_M(xy)P_(D−1,D−1)的period block是unit permutation，radical不再在corner消失。exterior estimate严格支付D−MK₀的degree费用，不能移植为任意full complement或最优capacity。

[bilinear tensor-Hilbert block](../../research/structural-period/BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md)采用该closure得到q-independent rational positive C及真实非对称Schur remainder。最终修正版用adaptive degree给MK₀<D全范围的uniform O(1/D)残差norm，合法证明eventual invertibility。其完整Hilbert embedding降为O(D)尺寸整数complement P，detP费用只收一次；没有旧log-vector所强迫的harmonic层。

但safe cross-LCM上界即使删除P费用仍不能给负预算；这是命名充分证书限制，不是实际denominator下界或新family不可能。必须控制actual Λ中U_q/A_E的共同相消。D²解析衰减、period closure、integer complement都没有闭合该算术预算；未审组合Frobenius/resolvent后续不纳入本轮。

[精确来源与阅读版记录](../../research/structural-period/R35_SOURCE_PROVENANCE.json)保存十对审定稿及三份原字节可运行脚本。MAIN/BLOCKER及历史正文保持不变；一般主猜想未证明。

## 15. R36：实际Frobenius层、字段门槛与条件carry递归

一般主猜想仍未证明。Dense给出原q实际Frobenius top layer，并在整段moving primes上对p-integral period-one rows证明真实分母下界；higher multiplicity仅获stationary-action与指定证书比较。Euler排除特定shared-five diagonal及独立双参数B A^r B，另明确nonreal修复的field/normalization门槛。Brown确定D=p的实际combined module、全q resolvent非零及条件near-prime carry递归，但unit-minor坏素数与完整同D预算仍未知。

### Dense：真实原q residue及integral-row边界

[完整Frobenius remainder](../../research/structural-period/BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md)在N=pn+r、5r<p、5n<p、p∤M下保留所有harmonic/polynomial tails及实投影ν_p因子。moving double-pole top layer与period向量对齐，故pair minors发生top-layer相消；这不表示每个remainder少一个p分母。

对固定原非零q，可选固定n使代数F_n(q)非零。排除固定坏素数后，在N/(n+1/5)<p≤N/n上，任何在全部𝔭|p均integral、保持period为1的row，都有同一个原q Frobenius residue，实际scalar remainder在每个𝔭|p的valuation恰为−2。因此整段满足integrality时得到对所有充分大N的线性denominator-norm下界及条件下真实非零。允许moving coefficient poles的rows不在结论内；其height与更低层相消仍须计算。primitive除g在此window为unit，不能改掉forced ratio。

Besser的Coleman单位根p²整性只给p-adic remainder与代数D之间的同余，不给D本身p²整性；已核对regulator文献不提供指定实period零向p-adic零的免费运输。

[Higher multiplicity检查](../../research/structural-period/BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md)保持原Li₂目标，证明exact leading phase及一致小角stationary-action展开；先固定偶m再令N趋∞，随后比较m。局部候选gain仅O(mθ^(2/3))，现成L²及粗cofactor clearing随m的费用不利。全m实际fundamental determinant仍是候选，未证明全contour、支配saddle或signed非相消；这不是实际误差渐近或actual-denominator不可能性。

### Euler：特定word排除与实际系数域

[Shared-five diagonal](../../research/structural-period/EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_ZH.md)对最终明确的origin-invariant输入，以√5地方约化、Sym²及primitive-axis支撑分离排除所列diagonal word。原5M₀ conductor需5∤M₀、M₀≥3且M₀≠3；辅助因子可任意但必须保留实际X_old不变性及M₀ primitive-axis因子。它不排除其他words、M₀=3或任意ambient输入。

[独立Euler两参数](../../research/structural-period/EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_ZH.md)直接从完整blocks推导必要F1/F2；在prime odd faithful (+1,−1)模块，对任意非零origin-fixed输入、任意整数r及0<β,γ<1，B A^r B不可能同时通过这两行。包含axis/affine任意complex组合。该结论只需必要条件，不冒充一般双参数完整low-log iff；多origin blocks、不同外侧B powers仍未被排除。

[Noncomplementary字段门槛](../../research/structural-period/EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md)指出complex rows通常无共同real phase；但real correction仍有norm splitting。对rational参数，若实际torsion-array系数域K与parameter field E交于totally real field，则沿共同域下降仍排除affine取消非零axis forcing。这里K必须含原normalization的实际arrays；除去一个algebraic scalar后的较小Taylor field不能直接代入。

真正可能越过该门槛需nonreal correction和非totally-real交域，或受控真实扩域；这些只是必要门槛。Kernel Taylor系数rational不使所有monodromy rows real，也不免除新增scalar扩域、全部embeddings、bad-prime与analytic domains的账本。仍无新fixed loop或预算收益。

### Brown：actual quotient与unit-minor条件

[Combined module](../../research/structural-period/BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md)明确Λ/Λ₀的真实quotient map。D=p且满足全部cutoff/unit条件时，F-weighted Frobenius algebra给Z integral及p²S=−τ_p(q)P_k modp；τ在全部branches非零才得Λ_p=p⁻²O_p^k。不能由integer polynomial coordinates或full Hilbert inverse自动删除cross denominators。

[Resolvent非零](../../research/structural-period/BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_ZH.md)用base4 primitive divisor和每个coordinate的唯一pole，证明R_q(1/4)对所有固定非零rational q非零。于是D=p的τ条件仅排除固定有限素数。作用Galois的是代数resolvent，绝不是未知数值period关系。此diagonal成本只有O(DlogD)，本身不抵消D²解析收益，也不能冒充同一固定D的正密度prime-band下界。

[Saturated carry lattice](../../research/structural-period/BROWN_TENSOR_HILBERT_CARRY_LATTICE_ZH.md)在p²>2D、p>2h+2等假设下给ordinary Hilbert的完整Smith及真实next layer，tensor multiplicities为ρ²、2ρt、t²。加权F(xy)保留所有carry/boundary entries；其O(D)边界与period complement同阶，不能从unweighted rank直接推weighted inverse或Λ的费用。加权denominator再含p的情形也没有被丢弃。

[Near-prime递归](../../research/structural-period/BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_ZH.md)取D=p+e、2e+d<p、2MK₀<p，在实际J_e(F(y/2))与C_e(F)两个determinants为p-units时，经完整三层integral消元得到Smith exponents −2、−1、0及同一combined top residue。实正性只保证某些实矩阵非退化，不保证这两个moving minors为p-units；其失败素数不能当作固定有限坏集删除。

[Weighted minors与look-ahead](../../research/structural-period/BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_ZH.md)保留Christoffel normalization的binomial p-denominator correction及实际Cartier endpoint B_p(x)B_p(y)。在明确endpoint slack下，一元principal unit indices的gap≤d+1，J_e corank≤d；look-ahead改变e，不使原固定e自动unit，也不能移植到二维C_e。至多d个missing residue pivots在length-p local algebra上仍可占O(D)方向，未证明原forcing横截或正比例Schur节省。不能把generic Hasse–Witt非零当成本例所有moving primes的ordinary性。

以上十对稿件的[审定来源与阅读版指纹](../../research/structural-period/R36_SOURCE_PROVENANCE.json)同时保存补充QA指纹；正文一般证明自足，有限QA不替代理论。后续orthogonal-boundary、paired-embedding研究不纳入本轮。完整同q净范数预算及一般主猜想仍未证明。
