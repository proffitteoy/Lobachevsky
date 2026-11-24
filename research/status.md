# 当前研究状态

2026-10-20 的十路线整合基于 `86d2fc3`（本地已合入 PR #4），涵盖13个压缩包、8份单独报告及已拉取PR，完成来源／恢复核验和5项经代码审查的精确复算。主猜想仍未证明。本页只记当前结论，过程见[历史记录](../history/README.md)。

## 目标与原主证明

目标是全部有理角 Lobachevsky 值的预期有理线性关系，定义见[问题说明](../docs/problem.md)。固定目标数族、系数域和非零有理方向，只在指定实嵌入假定原周期为零。

[MAIN](../proof/MAIN.md)保持有理约化 → 原 Rodrigues 完整和 → 完整误差及最终非零 → 整数范数这一条条件链。[BLOCKER](../proof/BLOCKER.md)仍缺同一完整和的真实分母净量沿无限子列趋零；最新限制没有改变这一量词。

## 已建立的输入与确切停点

在同一混合流形上，给两类尖点分别取不同的素数阶，可以独立改变两个锥角。在所得同一闭流形上，用延拓同一个原域嵌入的忠实稠密共轭，除以覆盖次数后的体积能逼近原体积差两侧的一个固定区间。因而即使观察到两侧的体积符号，仍需单独判定未填中心的值。[两类尖点独立填充的证明](routes/common-closed-surface.md#two-cone-orders)

十二分角的混合流形已有一族闭双曲循环覆盖，能在填充后实现指定的域共轭，且它在整个闭流形群上忠实、像稠密。若原体积差为零，这些共轭体积从两侧以完整体积倒数的量级趋于零。对照中，$5_2$ 结有一列闭双曲分支覆盖，其几何体积与覆盖度 $n$ 成正比，正的忠实稠密共轭体积却只有 $O(n^{-2})$。因此没有适用于全部闭双曲流形的倒体积统一正下界。原混合流形在全部尖点完整时的指定体积差仍待证非零。[混合流形的闭覆盖](routes/common-closed-surface.md#closed-cone-covers) · [$5_2$ 的构造与证明](routes/closed-small-galois-volumes.md)

在无穷多座两两不共度的混合流形中任选一座。对固定区间 $[-V_G,V_G]$ 中的每个数，该流形的基本群都有一个忠实且像稠密的表示，以此数为有向体积。只须让有界数目的尖点离开原抛物结构，其余尖点保持完整。这批流形原本的指定域共轭表示都有严格正体积。同时固定所有外围幺幂条件时，指定表示的特征是孤立点。在两类尖点上同时作长 Dehn 填充，两种表示的体积改变量之比趋于一个二次无理数，因此任何固定有理系数的非平凡线性关系在这些填充上最终不成立。一般的未填流形上，指定体积差仍待判定。[忠实零体积与整个区间](routes/common-closed-surface.md#faithful-zero-deformation) · [全尖孤立与填充](routes/common-closed-surface.md#cusp-deformation-test)

2026-11-24，在八字结补空间与 Borromean 环补空间的有限盖中构造了同一张闭全测地曲面，两侧各沿它切开仍连通。取两类固定块各 $a,b$ 份沿环拼接，完整双曲结构的体积为 $aV_E+bV_G$，全群忠实且像稠密的域共轭表示的有向体积为 $aV_E-bV_G$。比较两种体积可证 $a/b$ 不同的拼接流形没有共同有限双曲覆盖。两种尖点的模数域也排除了使有向体积变号的整体对称。真共轭表示在基本类上的体积是否可能恰为零，仍未决定。[共同切面与有向体积](routes/common-closed-surface.md#signed-hybrid) · [不共度证明](routes/common-closed-surface.md#commensurability)

对充分大的 $m$，实际未填的辫轴尖端与已填的短核管可取等面积截面。两块的体积差占总亏损的 $1-O(m^{-2})$，外部体积差为正且量级为 $m^{-3}$。沿整个截面光滑拼接原度量会要求两种外围 holonomy 共轭，取有限盖后它们的核仍有不同的秩。[短核附近的体积亏损](routes/turks-head-cone-periods.md#core-cusp-comparison)

2026-11-23 的[十二分角 Turk’s head 研究](routes/turks-head-volume.md)给出实际体积与剪拼的两个结论。若 $V_m,V_{2m},V_{3m}$ 都能写成正理想四面体和正理想八面体体积的非负有理组合，则在 $m$ 充分大时，共同分母至少为 $c m$。对 $m\ge17$，即使免费使用所有圆分形状，链环补空间的整数有符号理想四面体表示仍至少需要 $4m$ 个圆分域外的块，循环覆盖给出的表示达到下界。$v_8/v_3$ 的无理性仍开放。

2026-11-24 的[理想剖分刚性](routes/turks-head-volume.md#regular-cell-gap)给出与块数无关的体积间隙。对充分大的 $m$，$T_m$ 的每个拓扑理想三角剖分至少用 $4m+1$ 块；任何一列正向几何理想三角剖分的最小二面角都趋于零。填充核的短闭测地线迫使真实剖分出现退化形状。

在 Borromean 环补空间中，目标是构造总亏损 $\delta=nv_3-2dv_8\to0$ 的完整整数链，从而证明十二分角的 $v_8/v_3$ 无理。小亏损迫使某条边的绕数至少为 $c/\delta$。对标准绕数 $k$ 的边星，已能配好向外增长的多层四面体并保持总亏损趋零。要将它闭合为 $\delta=O(1/k)$ 的循环，任何补法至少共需 $c k^{7/5}$ 块。[整数链与边绕数](routes/turks-head-volume.md#borromean-integral-cycles) · [多层构造](routes/turks-head-volume.md#borromean-star-collar) · [完整补法的块数下界](routes/borromean-star-face-matching.md#arbitrary-completion-growth)

四条轴 $(\infty,0),(0,1),(1,1/k),(1/k,\infty)$ 的截断边长给出了更具体的目标。若能用正向四面体完成配对，并使其余边的带权截断长度之和为零，则整链亏损自动为 $\pi/(6k)+O(k^{-3/2})$。最后一条轴在一个尖点截面上的尺度迫使完整链至少用 $c k^3$ 块；每个中心的尖点链接中，完整六价三角网的半径也必须有界。四颗星之间的全局配面仍开放。[四轴与体积预算](routes/borromean-edge-length-balance.md#four-axes) · [尖点面积下界](routes/borromean-star-face-matching.md#small-cusp-scale) · [六价圆盘限制](routes/borromean-edge-length-balance.md#cusp-link-annuli)

轴端点 $1/q$ 与绕数 $k$ 可独立选取。取 $k=q^2$，四条中心边已在一条连通正向开放链中首尾组成四边形，源中有两条不交换的真实配面闭路，总块数 $O(k)$、亏损 $O(1/k)$。仍有外面未配，完整循环的带权边长条件待证。m2 坐标下的群归属现可由三个奇偶量判定。附件所给八块模型的 $32$ 条有向面记录也已逐项核对，可作度数一、固定正亏损的闭链对照。[四星连通构造](routes/borromean-edge-length-balance.md#connected-four-stars) · [矩阵判据与八块对照](routes/borromean-matrix-audit.md)

[锥角闭路与实际体积](routes/turks-head-cone-periods.md)给出 $E_m=2\delta_{2m}-\delta_m$ 的全部四个回程实部，其中只有原值趋零。对 $m\ge34$，其剪拼类恰需 $20m$ 个圆分域外的四面体。固定 $K$，对 $m\le M$，允许高度至多 $M^K$ 的有理系数时，能把 $E_m$ 表成两个标准体积的阶数至多为对数的固定次幂。无限稀疏子列与不受限的系数仍开放。

同稿第 5–9 节的两个端点 Dirichlet 矩给出单侧有理逼近。相邻两阶消元后，约分体积形式的大小等价于显式正数乘 $q_n/n$。对每个固定 $K>0$，$n\le X$ 中满足 $q_n\le n^K$ 的阶数只有 $O_K(1+\log\log X)$ 个。固定 $a\ge2$、$p$ 遍历充分大素数时，有 $q_{ap-1}\gg_a ap-1$。是否存在 $q_n=o(n)$ 的无穷稀疏子列仍开放。更宽的整数窗口另有权重下界和五组有限证书。[小分母计数与分支点](routes/turks-head-reduced-denominators.md) · [素数子列](routes/turks-head-prime-descent.md)

| 同一对象 | 当前可用的输出 | 尚未完成 |
|---|---|---|
| [原 Rodrigues](structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 每阶原完整和的有理基、最小域稳定、首活跃指标限制；首带联合约消账本 | 同一无限稀疏子列的完整分母净量；有限扫描不排除该子列 |
| [原域 Mellin 商，固定 m=0](structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | PR #4：同商全阶余项与临界 $n\log n$ 门槛、全有限处耦合及精确位移 | 同一无界子列的 scalar 分母上界；交流稿的后续数值未复现 |
| [饱和有理内部新商](structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 全阶负 Smith 主项、完整二次账本、实际边界共同理想；N12必要抵扣约6274.166462 | 同商充分约消；新半周期候选缺九份程序／日志，不当作已复现定理 |
| [全局 source 与完整 B 配对](structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整新稿的双探针、23／20维结构、整数返回和21行两列LCM | canonical最终附件未提供；原关系到全局好纤维及严格CDT收益仍缺 |
| [辅助矩形与修正余切](routes/exact-continuation-20261004/README.md) | 矩形系统任意模数的完整核及有理基；m=105 核恰九维；实际 K21 无正定自伴内积的精确证书，K105 可逆 | 稳定性判据未覆盖范围的完整 corrected coupling；全模数实际系数单射性。辅助核不等于实际余切核，不排除非对称方法 |
| [完整 Schur／Jacobi 算术](structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 连续内部、统一理想、真实共同因子；tensor 同一原商的无截断精算与完整分母公式 | 固定关系方向的足够约消与本族全嵌入证书；十四个有限精算样本不提供无限估计 |
| [共同周期／moving 辅助数](structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | 一重LCM实际首Hankel的无限非零、完整Padé极点包相消、无二次移动权重费用 | 同一首Hankel的严格负全共轭率；trace零与统一绝对值容量不足 |
| [角平分线／dense](structural-period/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 同周期小量、完整五状态、基本解矩阵及实际 Frobenius 层 | 有净收益的周期分离行、移动极点与全域高度 |
| [Euler](structural-period/ACTIVE_PROOF_MAP_ZH.md#euler) | 完整原点条件、剩余周期行、受限词族排除和真实系数域门槛 | 新实际可填闭路及全地方曲面／能量费用 |
| [Brown 双线性矩阵](structural-period/ACTIVE_PROOF_MAP_ZH.md#brown) | 周期闭合、真实共同模、对角及条件近素数层 | 同阶 moving minors 的单位条件、共同模全素数费用和本族预算 |
| [N12 周期对齐行列式](structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 真实分母下界48/13及绝对值方法限制；新增原首块相位分解与全阶围道上界 | 同一有符号对象的相位收益和完整负预算，不能拼接不同测试方向 |
| [一般自然周期矩阵](structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 一般N、每个固定非零有理方向的充分大阶非零；完整局部更新与相位输入 | 同一无限子列的真实全处费用与相位衰减；有限区间不提供渐近率 |
| [密集零点／半周期整体导数](structural-period/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel) | 同一原周期身份、全处局部界及明确参数下无限非零子列；两类现有平方证书均有障碍 | 本族更强解析界或真实局部内容；不把既有证书限制外推为所有构造失败 |
| [Legendre 子空间压缩与穿孔插值](structural-period/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](structural-period/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 同域平方根／单位、奇素数整除、完整纤维常数；真实非零相对范数收缩 | 全部基域嵌入的绝对整数范数收益；相对范数小不等于绝对范数小 |
| [全源正凸滤波](structural-period/ACTIVE_PROOF_MAP_ZH.md#source-filter) | 一般N全源指数逼近、全部嵌入收敛和最终非零；相邻短差与真实局部约消 | 同一实际分母率严格小于本族解析率 |
| [加法滤波与移动高度](structural-period/ACTIVE_PROOF_MAP_ZH.md#additive-height) | 非零代数整数与指定小量；权高度降为对数费用；半圆单位节点保留原周期 | 全部共轭范数预算，或未归一化非零小量与指定特殊化单射 |
| [Stieltjes／p进检测](structural-period/ACTIVE_PROOF_MAP_ZH.md#stieltjes-padic) | 完备正性证书、列明圆分塔局部单射、三次幂三阶检测 | 全方向搜索终止，或复周期关系强制标准截面的所需局部整性 |

[密集整数零点高矩族](routes/dense-zero-hankel-20261013/REPORT_ZH.md)保持原周期，已有完整粗整性、局部子式界及条件性无限非零子列；主嵌入的全局 majorant 仍缺。[平方参数障碍](routes/dense-budget-20261015/REPORT_READABLE_ZH.md)排除本族现有 mixed-minor／仿射 majorant 证书的全部合法平方参数。[半周期整体导数族](routes/arithmetic-frontier-20261018/REPORT_ZH.md)已补齐全处界及明确条件下的无限非零子列；其现有平方证书也对全部合法参数失败。直接半周期 Gram 消除一次周期后的容量限制已证，完整负预算仍缺。

Hankel、一般滤波参数的二维 Mellin、合流矩、投影、primitive、量子及几何路线继续可复用，见[方法总览](methods-overview.md)。本轮没有更换 MAIN 的构造。

原 source 的[完整返回](routes/full-source-return-20261006/REPORT_READABLE_ZH.md)和[实际完整配对公式](routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md#full-pairing)已补齐，不再列为未知形式。三维齐次 Taylor 扇区的规范 B 行已评价为 $(1,2\zeta(3),4\zeta(5))$，不能用于未处理的对数、负幂或 Euler 分量。[数值评价](routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md#scope)只覆盖 raw 单源和权 $+1,-1$ 的 $1/3,2/3$ 对；N12 的其他源对未算，没有一般非零定理。原 $d$ 的 Euler 核、Taylor 阵列和全部算术费用继续保留。

原 source 的局部耦合已由[相位回代](routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)覆盖 $M=2^e11^a17^b$、$2^e11^a19^b$ 的全部 $e,a,b\ge1$；$(11,13)$ 仍未覆盖。完整反射返回的非零有理微分修复已被[原点限制](routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)排除，原 $a_q$ 上的固定微分操作及显式有限零判据是另一接口。$d=8$ 到 $d=2$ 的指定半整数像交织保持本输入的配对规范，不更换原方向的算术参数。

[双绕行探针](routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)给145阶递推和支撑斜率上界；实际 seed、顶边非零及整数消去词未解决。旧结构证据为43项旧版本，原稿47项所指v2未附；旧1024／4096-bit结果仍为 `INCOMPLETE_TRANSPORT`。新完整稿另报告92／93维各299段完成及canonical正区间，但未交付最终JSON／checkpoint／缓存，因此当前只有来源报告，不能用旧partial认证新结论。版本与试跑范围见[整理记录](../history/docs/local-research-organization-2026-10-18.md#evidence-boundary)。

## 后续贡献的交付位置

在[推进接口](../docs/research-main-direction-action.md)选择固定对象。原 Rodrigues 接入完整子列估计；Mellin 接入同一 m=0 商的真实分母门槛；饱和新商接入本商约消及解析界；新 Schur／Jacobi 接入方向专属共同理想；共同周期／Hankel 接入原关系专属全局解析优势；transport 接入原 source 的实际配对、word 和全费用。已补齐的非零性与 source closure 不再列为待证。

## 证据与限制

本批完成13包CRC、正式源文件SHA、84份完整阅读版及无ZIP恢复，并在外部副本通过5项经逐行审查的精确验证。[本批接入与核验](../history/docs/ten-route-intake-2026-10-20.md)列明执行范围；其余科学程序未重跑。此前52原件／41条绑定的状态仍属于原整理日期。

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
