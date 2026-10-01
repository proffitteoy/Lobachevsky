# Milnor 猜想：Lobachevsky 函数有理点值

## 当前研究状态（2026-10-01 更新）

一般主猜想仍未证明。新有理增广 Padé 族的全阶非零子式、显式全素数证书、精确边界核和跨阶转移已分别复核；目前仍缺目标分支满足范数门槛的绝对余项衰减及真实渐近连接。方法的待证充分条件不应称为原猜想等价的“唯一最后一步”。

- [新路线与审稿导航](research/structural-period/README.md)包含系数域/量词审计、指定证书的失败范围及新有理构造
- [跨阶转移及 recessive 判据](research/structural-period/affine-transfer/AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md)已配独立审稿；真正衰减子空间和连接泛函尚未算出
- [星形 RH 接口与精确条件补证](research/structural-period/rh-interface/STAR_RH_NORMALITY_INDEPENDENT_REVIEW_ZH.md)处理完整矩阵与合法 F 投影的区别，不提供现成渐近结论

以下保留历史路线与各轮记录；各结论须按对应原文和独立补证的范围使用。

**一般有理角的主猜想 B 尚未证明。** 一条历史证明路线整理在 [proof/MAIN.md](proof/MAIN.md)：有理约化 → 固定 Rodrigues 完整代数和 → 非零整数范数判据 → 待证的完整分母理想估计。该路线的量词与尚待证明的充分条件记录在 [proof/BLOCKER.md](proof/BLOCKER.md)。

[当前进度与方法总览](research/methods-overview.md)说明已有结论、证书障碍和可继续推进的对象；[数学推进接口](docs/research-main-direction-action.md)直接列出每个构造的固定输入、已有输出、待交付估计及验收条件。[简短状态](research/status.md)同步维护证明状态。

2026-09-30 材料已统一接入，最新两轮补充实际 Rodrigues 的素数幂增长精度、稳定完整分子及精确局部分母等式，并核查证明闭合条件。自动性与非退化直接推出无关性的一般桥接已被显式反例否定；原构造特殊预算仍开放。此前 Hankel、合流矩、二维 Mellin 和投影各自的构造、证书与剩余接口继续保留。

问题定义与出处见[问题说明](docs/problem.md)，用户原稿见[猜想命题](猜想命题.md)。[历史导航](archive/README.md)、[提交来源记录](history/README.md)和[实验索引](experiments/README.md)保留原稿、可复算代码与冻结结果；[文献目录](literature/README.md)标明审读边界。项目约定见 [AGENT.md](AGENT.md)。

2026-09-30 追加：[原解析证书的正首项与准确预算](proof/lemmas/06-sharp-rodrigues-certificate.md)已独立核验；完整分母理想的无限阶估计仍未证明。

当前研究重点：[一般关系的结构性后果与跨实现桥梁](research/routes/structural-period-bridge.md)。已建立关系依赖的量子径向必要条件，并精确排除若干不成立的桥接；主猜想及最终跨实现步骤仍未证明。

2026-09-30 续推：[任意圆分方向的正定非退化 Nahm 实现](research/structural-period/POSITIVE_NAHM_REALIZATION_ZH.md)已建立，并得到收敛整系数级数；指定复扇区的全阶隔离与算术求值仍未完成，主猜想保持未证。

2026-09-30 再续推：[新的一变量量子积分](research/structural-period/CONVERGENT_STATE_INTEGRAL_ZH.md)已严格实现上半圆根、实小参数方向的真实目标主导及非零性。原变量整数格、周期比值算术性与最终关系反证仍未完成。

2026-09-30 算术续推：[同一非零过滤量子周期的评价及Kummer类](research/routes/structural-period-bridge.md#8-同一非零量子周期的算术评价及精确kummer次数)已建立。关系假设下得到代数性，但固定幂后的扩域次数仍随素数增长，尚无最终矛盾。

2026-09-30 模双续推：[真实双递推、自对偶完成与共同基准](research/routes/structural-period-bridge.md#9-双递推对称完成与共同基准的实际测试)已独立审定。共同基准归一化仍保留既有的增长Kummer次数；实际算术连接和主猜想仍未证明。

2026-09-30 q级数续推：[实际块及theta正规化](research/routes/structural-period-bridge.md#10-实际q级数块与theta正规化的明确连接缺口)已审定。得到收敛正规化候选及其固定S Taylor格，但尚未证明它等于原指定积分，主猜想保持未证。

2026-09-30 新机制核验：[CM转移、有限刚性及参数族连接](research/routes/structural-period-bridge.md#11-cm转移有限刚性与实际连接的三项独立测试)已分别审定。相关限制均保留对象与版本范围；没有获得指定周期关系的最终矛盾。

2026-09-30 递推接口：[完整双递推、ML边界与有理最小阶](research/routes/structural-period-bridge.md#12-完整双递推ml修正与有理最小阶)已审定。原非零积分的有理q差分最小阶已确定；物理连接与特化值算术问题仍开放。

同一接口的[实际不规则扇区](research/structural-period/QUANTUM_IRREGULAR_SECTOR_ZH.md)已证明原积分在指定复参数后裔方向有正规化候选遗漏的非零增长分量；尚未判定原N=0特化值。

2026-09-30 实际连接：[带显式F₀权重的双边Jackson连续平均](research/structural-period/QUANTUM_BILATERAL_JACKSON_ZH.md)已审定。固定anchor有整系数双边块；原积分的连续平均尚未转成有限算术连接，主猜想仍未证。

2026-09-30 有限连接：[真实积分的D项显式模双theta配对](research/structural-period/FINITE_QUANTUM_THETA_PAIRING_ZH.md)已审定，整数μ有固定圆分q系数和固定Puiseux整数T格，每项满足双系统。根单位联合径向次数下降仍开放，主猜想未证。

2026-09-30 解析边界：[整μ双解唯一性及谱网格不可整插值](research/structural-period/QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_ZH.md)已审定。局部全阶投影虽保持双网格递推，无法保留原连续双系统的μ整性；[根单位联合边界](research/structural-period/QUANTUM_ROOT_UNITY_PAIRING_ZH.md)仍只给整体交叉连接，尚无新算术下降或主猜想证明。

2026-09-30 两项正向结果：[全部后裔det有限乘积与小点联合独立](research/routes/structural-period-bridge.md#16-后裔行列式有限乘积与共同单位小点独立)已分别严审。它们不等价于单目标period下降，也未证明原主猜想。

2026-09-30 新接口：[Eisenstein连接、外幂周期与G函数算术门槛](research/routes/structural-period-bridge.md#17-eisenstein连接外幂周期与g函数算术门槛)已审定。精确连接及受限反检没有完成单目标period下降；主猜想仍未证。

2026-09-30 新结果：[几何任意固定关系方向最终非零、完整量子 Smith 与低分母辅助](research/routes/structural-period-bridge.md#18-几何关系方向非零量子根点-smith-与低分母辅助)已审定。新增非零性不替代同一辅助数的全嵌入真实分母净量；主猜想仍未证。

2026-09-30 新输入：[完整几何素数层、实际薄群模板与真实残余 minor 主项](research/routes/structural-period-bridge.md#19-完整几何素数层真实薄群模板与残余-minor-主项)已独立审定。真实求和后分母信息、正模板导数与完整 determinant 相对误差均取得进展；它们尚未闭合同一辅助数的所有地方净量，主猜想仍未证。

2026-09-30 范围纠正与补充：[普通 M-step 已恒等杀掉目标 period；本原系数格和实际预算边界](research/routes/structural-period-bridge.md#20-m-step-范围纠正本原系数格与真实预算边界)。其非零 minor 不再被解释为关系检测器。Catalan 已审 Selberg 定理保留；主猜想和完整净量仍未证。

2026-09-30 新结果：[真实半周期主项、本原条件性非零与剩余成本](research/routes/structural-period-bridge.md#21-真半周期主项本原条件性非零与同一对象的剩余成本)。普通 M-step 的消去纠正保留，新半周期已通过独立审定；所有嵌入与真实分母的净量尚未闭合。

2026-09-30 结构进展：[signed真实率的有限判定、完整dyadic矩阵及不同几何对象的范围](research/routes/structural-period-bridge.md#22-signed率的有限判定完整dyadic矩阵与两类几何对象)。这些有效分类、精确赋值和真实解析修复尚未给同一对象的全范数负净指数，主猜想仍未证。

2026-09-30 同对象接口：[primitive局部分母、原moment目标模块与dyadic全共轭账本](research/routes/structural-period-bridge.md#23-同一本原族的局部分母与目标模块)已独立审定；第一份完整密度、实际目标分离与全范数净量仍开放，一般主猜想未证。

2026-10-01：[当前证明接口图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md)及[相对运输与实际period核](research/routes/structural-period-bridge.md#24-同一本原族的相对运输与实际-period-核)已接入。实际系数p-Bockstein不等于raw配对；具体对称幂输出仍有目标log，一般主猜想与完整范数净量保持未证。

2026-10-01：[ordinary单lobe、原增量链同伦与互补Hadamard](research/routes/structural-period-bridge.md#25-单lobe忠实性原增量链同伦与互补hadamard)已审定。ordinary忠实性尚不包含circle-dual tensor或实际坏quotient；相对同伦只消去虚增层，Delta杀period后的累加与原完整norm净量仍未闭合。

2026-10-01：[圈的群比较桥、ordinary不可约及Brown同方向矩阵](research/routes/structural-period-bridge.md#26-圈的群比较桥ordinary不可约与同一方向矩阵)已审定。抽象GL群不等于指定tensor period忠实；Brown合法范数准则尚未达到阈值，主猜想仍未证明。

2026-10-01：[全2幂原primitive固定滤波边界与Brown真实容量、最高层秩](research/routes/structural-period-bridge.md#27-全2幂原族的固定滤波边界与brown真实容量最高层秩)已审定。原degree-R族的固定阶保period滤波不能改善真实指数；新权重、增长阶及其它方法未被排除。Brown真实content与全norm负阈值、一般主猜想仍未证明。

同轮补充：[新的degree-2角平分线Hermite族](research/structural-period/PRIMITIVE_BISECTOR_HERMITE_ZH.md)已审定，覆盖全M的原period小量、原K显示格、最终非零及bounded conjugates。它改变了辅助族；当前9h显示预算仍未得到负范数净量。

2026-10-01：[R27同period cofactor、Euler新增cusp与Brown实际下一层](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#6-r27同period-cofactor新增cusp与实际下一层)。一般主猜想仍未证明；完整分母ideal、全嵌入预算和增长D的下一Schur仍待闭合。

2026-10-01：[R28 实际算术接口与奇 level 全参数三段词分类](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#7-r28实际算术接口与完整三段词分类)。主猜想、完整 cofactor ideal 及增长 D whole-stack 内容仍未闭合；Brown 余秩反例只否定无条件普适单位捷径。

2026-10-01：[R29 同对象整滤波、完整可填有限行与新 balanced-pole 族](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#8-r29整滤波有限行与新辅助族)。实际小量和算术节约已有同对象交集，但全素数／全嵌入净量未闭合，一般主猜想仍未证明。

2026-10-01：[R30 实际state/P分母主率、Euler限定障碍与齐次化tensor新空间](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#9-r30精确局部分母与新矩阵边界)。完整A/cofactor理想、有限κ及所有窗口费用仍未闭合，一般主猜想未证明。

2026-10-01：[R31 小κ真实渐近、原q双极点族、全方向Kubert修正与完整tensor预算](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#10-r31新辅助族与完整预算边界)。原猜想未证明；已证新接口尚未闭合完整范数净量。

2026-10-01：[R32 Abel完整格、exchange残差、实际Schur相消与4D素数分层](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#11-r32abel完整格exchange残差与4d素数分层)。一般主猜想仍未证明；完整实际小量、受限neutral残差像及获胜norm预算尚未闭合。

2026-10-01：[R33 大M真实signed渐近、dense scalar filter、受限Euler排除与rank-one cofactor理想](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#12-r33真实渐近受限排除与cofactor理想)。一般主猜想仍未证明；新空间的完整cofactor费用尚未闭合。

2026-10-01：[R34 dense完整递推及block独立、同conductor neutral与新Hilbert/双积分空间](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#13-r34实际递推neutral通道与新period空间)。一般主猜想仍未证明，真实cofactor/gcd及完整范数预算尚未闭合。

2026-10-01：[R35 完整五状态、单period剩余行、prime forcing非消去与双变量Hilbert接口](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#14-r35完整五状态单period行与双变量算术接口)。一般主猜想仍未证明；同q scalar isolation和完整actual cofactor预算尚未获胜。

2026-10-01：[R36 原q Frobenius分母、Euler字段门槛与条件carry递归](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#15-r36实际frobenius层字段门槛与条件carry递归)。一般主猜想仍未证明；尚无新fixed loop或完整预算胜利。
