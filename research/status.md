# 当前研究状态

整理：2026-10-18；线路③本次核查基线 `c1415b6`。其余路线沿用原有结果，线路③继续完成原边界配对、局部 Smith 反射、半周期修正与新坐标 Jacobi 商的完整核算。主猜想仍未证明。本页只记当前结论，过程见[历史记录](../history/README.md)。

## 目标与原主证明

目标是全部有理角 Lobachevsky 值的预期有理线性关系，定义见[问题说明](../docs/problem.md)。固定目标数族、系数域和非零有理方向，只在指定实嵌入假定原周期为零。

[MAIN](../proof/MAIN.md)保持有理约化 → 原 Rodrigues 完整和 → 完整误差及最终非零 → 整数范数这一条条件链。[BLOCKER](../proof/BLOCKER.md)仍缺同一完整和的真实分母净量沿无限子列趋零；最新限制没有改变这一量词。

## 已建立的输入与确切停点

| 同一对象 | 当前可用的输出 | 尚未完成 |
|---|---|---|
| [原 Rodrigues](structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 原初值、最终非零、局部算法、稀疏获胜阶限制；N=12 带内一重／二重约消质量必须至少约82.67%／65.34% | 这些渐近必要条件未排除无限稀疏子列；仍需同阶全部有限处及归一化成本 |
| [原域 Mellin 商，固定 m=0](structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同商强 Schur 率约7.437563；原 n=1 实例精确识别 cutoff 29 外全部分母范数，局部边界耦合判据 | 全阶 scalar 二次分母仍缺；必要 prime-mass 二择和所有新素数费用继续保留 |
| [饱和有理内部与 Jacobi 商](routes/saturated-edge-jacobi-20261018/REPORT_ZH.md) | 全负质量与清整二次最优性；原边界联合 Fitting 控制、完整局部反射、合法半周期注入；指定 N12 旧权新坐标 c=1 商上界约226.961314，指定率约5.683850 | 原商仍缺无限子列充分净抵扣；新商亦未有足量真实共同理想，两个对象的预算不混用，猜想未证明 |
| [全局 source 与完整 B 配对](structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整 source 返回、规范 Euler 提升、反射相邻关系及无损共振滤波；完整 B 有限部公式，单反射对的数值评价；局部耦合新增 $(11,17),(11,19)$ 全指数家族 | 全部原方向的配对与认证、返回分量的算术 Taylor、合法整数 word、共同叶及 CDT 全费用 |
| [辅助矩形与修正余切](routes/exact-continuation-20261004/README.md) | 矩形系统任意模数的完整核及有理基；m=105 核恰九维；实际 K21 无正定自伴内积的精确证书，K105 可逆 | 稳定性判据未覆盖范围的完整 corrected coupling；全模数实际系数单射性。辅助核不等于实际余切核，不排除非对称方法 |
| [完整 Schur／Jacobi 算术](structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 连续内部、统一理想、真实共同因子；tensor 同一原商的无截断精算与完整分母公式 | 固定关系方向的足够约消与本族全嵌入证书；十四个有限精算样本不提供无限估计 |
| [共同周期／moving 辅助数](structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | 共同 Apéry 周期、多源 PV／Wronskian 独立性；trace 与低 type logs；精确 transport 费用；实际 x-Hankel 非零与完整整数化 | 原关系带来的全局解析优势、合法单值 maps 和能量；原十五行及明确稀疏单 period 族受同 rank 基线支配 |
| [角平分线／dense](structural-period/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 同周期小量、完整五状态、基本解矩阵及实际 Frobenius 层 | 有净收益的周期分离行、移动极点与全域高度 |
| [Euler](structural-period/ACTIVE_PROOF_MAP_ZH.md#euler) | 完整原点条件、剩余周期行、受限词族排除和真实系数域门槛 | 新实际可填闭路及全地方曲面／能量费用 |
| [Brown 双线性矩阵](structural-period/ACTIVE_PROOF_MAP_ZH.md#brown) | 周期闭合、真实共同模、对角及条件近素数层 | 同阶 moving minors 的单位条件、共同模全素数费用和本族预算 |
| [N12 周期对齐行列式](structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 任意阶局部块非零；真实分母下界 $48/13$；整个逐项绝对值核方法的限制 | 须利用实际相位抵消或改变辅助构造，并证明同一对象的完整负预算 |
| [一般自然周期矩阵](structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 全部固定方向首活跃指标、完整 Schur 恒等式、秩一／位移递推；真实二重约消及二次必要门槛；[完整局部更新与持续一维核平方定律](routes/natural-schur-local-20261013/REPORT_ZH.md) | 当前 Gram 证书下的无限子列线性阶约消与全部素数费用；有限实例不提供渐近频率 |
| [密集零点／半周期整体导数](structural-period/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel) | 同一原周期身份、全处局部界及明确参数下无限非零子列；两类现有平方证书均有障碍 | 本族更强解析界或真实局部内容；不把既有证书限制外推为所有构造失败 |
| [Legendre 子空间压缩与穿孔插值](structural-period/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](structural-period/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 共同核与完整谱；有限圆分乘积、增长阶滤波统一非零、二次幂采样整化；精确正矩 | 同一非零代数整数的真实全共轭乘积须小于 1；有限处分母已解决的子族仍未闭合 |

[密集整数零点高矩族](routes/dense-zero-hankel-20261013/REPORT_ZH.md)保持原周期，已有完整粗整性、局部子式界及条件性无限非零子列；主嵌入的全局 majorant 仍缺。[平方参数障碍](routes/dense-budget-20261015/REPORT_READABLE_ZH.md)排除本族现有 mixed-minor／仿射 majorant 证书的全部合法平方参数。[半周期整体导数族](routes/arithmetic-frontier-20261018/REPORT_ZH.md)已补齐全处界及明确条件下的无限非零子列；其现有平方证书也对全部合法参数失败。直接半周期 Gram 消除一次周期后的容量限制已证，完整负预算仍缺。

Hankel、一般滤波参数的二维 Mellin、合流矩、投影、primitive、量子及几何路线继续可复用，见[方法总览](methods-overview.md)。本轮没有更换 MAIN 的构造。

原 source 的[完整返回](routes/full-source-return-20261006/REPORT_READABLE_ZH.md)和[实际完整配对公式](routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#full-pairing)已补齐，不再列为未知形式。三维齐次 Taylor 扇区的规范 B 行已评价为 $(1,2\zeta(3),4\zeta(5))$，不能用于未处理的对数、负幂或 Euler 分量。[数值评价](routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#scope)只覆盖 raw 单源和权 $+1,-1$ 的 $1/3,2/3$ 对；N12 的其他源对未算，没有一般非零定理。原 $d$ 的 Euler 核、Taylor 阵列和全部算术费用继续保留。

原 source 的局部耦合已由[相位回代](routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)覆盖 $M=2^e11^a17^b$、$2^e11^a19^b$ 的全部 $e,a,b\ge1$；$(11,13)$ 仍未覆盖。完整反射返回的非零有理微分修复已被[原点限制](routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)排除，原 $a_q$ 上的固定微分操作及显式有限零判据是另一接口。$d=8$ 到 $d=2$ 的指定半整数像交织保持本输入的配对规范，不更换原方向的算术参数。

[双绕行探针](routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)给145阶递推和支撑斜率上界；实际 seed、顶边非零及整数消去词未解决。现存结构证据为43项旧版本，原稿47项所指v2未附。实际92维子系统的1024／4096-bit结果均为 `INCOMPLETE_TRANSPORT`，没有最终B配对非零证书，也未判定 $L_{16}\varphi_B$。版本与试跑范围见[整理记录](../history/docs/local-research-organization-2026-10-18.md#evidence-boundary)。

## 后续贡献的交付位置

在[推进接口](../docs/research-main-direction-action.md)选择固定对象。原 Rodrigues 接入完整子列估计；Mellin 接入同一 m=0 商的真实分母门槛；饱和新商接入本商约消及解析界；新 Schur／Jacobi 接入方向专属共同理想；共同周期／Hankel 接入原关系专属全局解析优势；transport 接入原 source 的实际配对、word 和全费用。已补齐的非零性与 source closure 不再列为待证。

## 证据与限制

本批只整理已有本地运行产物，未执行研究生成器、验收器或运输程序。52份原件的现存哈希、41条版本绑定（36匹配、5处旧版本差异）和9份阅读版见[静态清单](../history/docs/local-research-organization-2026-10-18.json)；历史“通过／重放”陈述保留其原日期与版本。

此前[两轮接入](../history/docs/schur-hankel-two-intake-2026-10-09.md)完整重建自然矩阵的1044与2194局部分支、二重约消和228压缩算例，46451个精确叶字段及772个展示浮点一致；新增70项完整符号验收。全部228证书大于1、有限约消不提供无限阶增长；[统一收据](routes/schur-hankel-20261009/INTAKE_REPLAY.json)保存来源、正文保持和无ZIP恢复。

此前[五路线验证器](routes/five-routes-20261005/checks.py)的六组检查已在外部隔离副本完整重放，除 Python 版本外全部结果字段一致；原件哈希、五个冻结来源及量词限制见[接入记录](../history/docs/five-routes-intake-2026-10-05.md)。后续[双变量与精算包](routes/continuation-20261005/REPORT_READABLE_ZH.md)的两个验证器及矩阵重建也已通过，1102个整数残差全零，精确结果与冻结记录一致；[新接入记录](../history/docs/continuation-intake-2026-10-05.md)保存来源及可复算布局。融合限制已覆盖六组固定阶数的全部整数方向与全部有理系数，未覆盖所有阶数或代数无理系数。[核心算术核验](../history/docs/core-arithmetic-intake-2026-10-05.md)另复算完整费用、14个小素数层、实际缺陷秩136及精确乘积公式；两个内部行列式也已全量精确重算并与冻结证书一致，原始输入按哈希复用。[条带与 CRT 核验](../history/docs/strip-reduction-intake-2026-10-05.md)另验证1102个条带／重构整数等式及1102个原矩阵等式，重建八份整数数据，48项模素数行列式交叉检查通过，原完整辅助数和全部真实分母保持。新条带行列式由全阶身份与已验收原det恢复，没有重新独立做大整数行列式计算。一般量词仍按提交正文的推导及其条件使用。之前的[source／tensor](../history/docs/source-coupling-intake-2026-10-04.md)、[方法融合](../history/docs/method-fusion-intake-2026-10-04.md)和[五包核验](../history/docs/auxiliary-period-intake-2026-10-04.md)保留原证据，不重复执行。[核格与块递推核验](../history/docs/kernel-lattice-intake-2026-10-05.md)另验收两块饱和核、整基双向生成式、单位换基、完整边界理想及18项展示浮点，七份 JSON 的3477个精确叶字段一致；四个有限域分支各核对3249项投影和1083个原源坐标。默认路径验收交付基，没有从零生成全部基，也未重构 K 上完整152维末端矩阵。本地复算不独立审定全阶数学。

- 有限核验、固定精度自动性、矩阵非退化和等价改写均不证明点值无关。
- 指定实周期关系不能作 Galois 共轭，也不能免费运输成有限处零关系。
- 原 Rodrigues 的稀疏获胜阶限制与平方约消质量门槛均不排除无限稀疏子列；整个整数的高度收费未解决选带费用。
- 饱和商解析界的提升属于同一新商；固定模型常数及原六组融合限制不外推到其他对象或全部阶数；质量必要条件不能倒读为已获得约消，固定阶共同理想为单位和非零缺陷秩也不证明全阶分母下界；条带维数下降和 CRT 坐标的线性费用也不降低已知真实分母，全部 S 方程与32个角落约束继续保留。固定原条带坐标的核格高度下界及固定实例的大素数费用均已验收；公共行因子在完整 gcd 内只计一次。递推块阶数固定，但块大小和状态维数增长，末端行列式费用仍待控制。
- Mellin 的压缩满秩只限制参考 Jacobi 边界修正的直接移植；Brown cofactor module 的费用仍不能冒充该商的 scalar 分母。
- 全字词的齐次盲区与固定有限探针目录的有理盲区有不同量词；均不是主猜想反例。双奇素因子稳定性在写明范围内已接通 corrected coupling；其余范围及全局配对仍开放。
- 新 Pi_s 仍杀掉齐次周期方向；Pi_0 保留它。群代数重构不等于单一合法 continuation word，系数范数不等于解析或能量界；实际展开 word 的范数下界943717.4也不是 CDT 能量下界，比较反例不是实际 source 反例。

[此前 source 接入与复算](../history/docs/source-three-intake-2026-10-06.md)通过114项前置检查、128项返回／Euler检查、290项滤波与配对检查和187项评价检查，共719项；9项95位返回诊断、75位共振导数和45位前置诊断另计。四份运输输出只重新分析，两套 ODE 模型从实际更新重建，没有本机 GMP 路径重放或独立有限部求积。数值设置间一致不构成误差界，Gamma 常数未获原数域认证；原猜想、N12 完整无关性和 CDT 净预算继续开放。

## 原追加节的历史位置

<a id="n12-的整数-tensor-jacobi-候选2026-10-04"></a>

- [历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md#n12-的整数-tensor-jacobi-候选2026-10-04)

<a id="2026-10-04-已发布的完整辅助数研究"></a>

- [历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md#2026-10-04-已发布的完整辅助数研究)

