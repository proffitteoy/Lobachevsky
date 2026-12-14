# 结构研究的原稿、审读与可复算证据

2026-12-14 起，一般分母沿[圆分路径主稿](../../proof/MAIN.md)推进。可对照[证明地图](ACTIVE_PROOF_MAP_ZH.md)与[审读要求](../../proof/BLOCKER.md)查阅。主稿引用的[完整谱公式](../routes/general-regulator-20261007/REPORT_READABLE_ZH.md#full-spectrum)用于验证完整矩阵可逆，[早期 Hodge 分裂推导](HODGE_BRIDGE_ZH.md)提供历史背景。

下表按对象索引各批证据。原始程序、报告和来源清单保留原路径。旧证明的依赖和限制见[归档地图](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md)和[各构造的待证命题](../../archive/research-main-direction-action.md)。[阶段记录](../../history/docs/structural-period-development-2026-10-01.md)保留逐轮判断。

下列审读链接指向既有报告。各报告的数学结论、可复算范围和所用原稿版本，见对应条目。

[后续原稿与研究包](#后续原稿与研究包)列出已同步的新增材料及所有子目录。

## 原 Rodrigues 完整和

[跨阶转移与候选阶计数](../routes/rodrigues-spacing-20261212/README.md) · [首活跃带](third-prime-band-20261003/FIRST_ACTIVE_BAND_DENSITY_OBSTRUCTION_ZH.md) · [程序、数据和核验范围](../../experiments/README.md#rodrigues-spacing)

## 格点和与有理行列式

[一般分母与十二分角的推导](../routes/gaussian-lattice-20261212/README.md) · [反对角和补块](../routes/gaussian-lattice-20261212/hankel.md) · [双侧逼近与分母下界](../routes/gaussian-lattice-20261212/smooth.md) · [混合权与同时闭路](../routes/gaussian-lattice-20261212/cycles.md) · [程序、数据和核验范围](../../experiments/README.md#gaussian-lattice)

<a id="ten-routes-current"></a>

## 十条路线的当前完整阅读

2026-10-20 接入的材料包括 13 个压缩包、8 份单独报告及已合入的 PR #4，基线为 `86d2fc3`。该批核对了来源与恢复过程，完成 5 项经代码审查的精确复算。相同 SHA 的原件复用，84 份阅读版保留全文。[本批接入与核验](../../history/docs/ten-route-intake-2026-10-20.md)

| 对象 | 当前正文、旧版本与证据 |
|---|---|
| 线路① 原 Rodrigues：每阶基与真实分母 | [完整阅读与证据边界](../routes/rodrigues-basis-20261018/READING_GUIDE_ZH.md) |
| 线路② 原域 Bézout–Mellin：已拉取 PR 与后续交流稿 | [完整阅读与证据边界](../routes/bezout-mellin-20261018/READING_GUIDE_ZH.md) |
| 线路③ 饱和内部：全阶负 Smith 与边界共同理想 | [完整阅读与证据边界](../routes/saturated-carry-20261018/READING_GUIDE_ZH.md) |
| 线路④ 自然矩阵：围道、相位与完整范数 | [完整阅读与证据边界](../routes/natural-contour-archimedean-20261018/READING_GUIDE_ZH.md) |
| 线路④ 自然矩阵：一般充分大阶非零 | [完整阅读与证据边界](../routes/natural-global-nonvanishing-20261018/READING_GUIDE_ZH.md) |
| 线路⑤ 体积乘积：同域平方根与相对范数 | [完整阅读与证据边界](../routes/volume-conjugates-20261018/READING_GUIDE_ZH.md) |
| 线路⑥ Source／Holonomy：完整新稿与证据缺口 | [完整阅读与证据边界](../routes/source-holonomy-20261018/READING_GUIDE_ZH.md) |
| 线路⑦ 共同源：一重 LCM 的实际 moving Hankel | [完整阅读与证据边界](../routes/common-source-moving-20261018/READING_GUIDE_ZH.md) |
| 线路⑧ 全源滤波：全局指数逼近与真实分母 | [完整阅读与证据边界](../routes/source-filter-20261018/READING_GUIDE_ZH.md) |
| 线路⑨ 加法滤波与移动高度 | [完整阅读与证据边界](../routes/additive-height-20261018/READING_GUIDE_ZH.md) |
| 线路⑩ Stieltjes 正性与 p 进检测 | [完整阅读与证据边界](../routes/stieltjes-padic-20261018/READING_GUIDE_ZH.md) |

线路⑥的新完整稿已替代旧ZIP的理论停点，但最终运输附件未提供；原稿声称完成与本次独立复验分开标明。线路②／③的后续交流数值也没有升级为可复现定理。

<a id="local-results-20261018"></a>

<a id="本地新增成果的阅读顺序"></a>

## 前批本地成果与本批输入的前置关系

2026-10-18前批10个目录、52份原件（21稿／复核、13程序、18结果JSON）均保留原路径和字节。已有本地运行记录直接复用；本次只作内容归类、阅读排版、哈希／链接静态校验。9份阅读版保留完整数学正文；未另造一轮计算或外部审稿身份。

| 阅读主题 | 建议顺序 | 当前边界 |
|---|---|---|
| 原 source 与探针 | [局部相位回代](../routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md) → [原点修复与原芽接口](../routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md) → [双绕行探针](../routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md) → [92维运输说明](../routes/source-origin-repair-20261013/UNIFORM_ORBIT_COMPUTATION_ZH.md) | 局部单射不等于周期无关；旧partial未完成、43／47项版本差异已标注；新完整稿报告完成而最终附件缺件 |
| 自然矩阵与 N12 | [完整局部更新](../routes/natural-schur-local-20261013/REPORT_ZH.md) → [早期全素数及解析核](../routes/n12-full-certificate-20261013/REPORT_ZH.md) → [四阶块](../routes/arithmetic-frontier-20261018/FOURTH_BLOCK_ZH.md) → [任意阶块](../routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md) → [四色核](../routes/natural-rational-kernel-20261018/REPORT_READABLE_ZH.md) → [方法限制与共轭补充](../routes/natural-rational-kernel-20261018/METHOD_LIMIT_REVIEW_READABLE_ZH.md) | $92/39\to35/13\to48/13$ 是分母下界的发展；逐项绝对值方法仍有至少 $1/39$ 净正费用 |
| 密集零点与半周期导数 | [全周期高矩](../routes/dense-zero-hankel-20261013/REPORT_ZH.md) → [平方预算与半周期变化](../routes/dense-budget-20261015/REPORT_READABLE_ZH.md) → [后续全处界和非零子列](../routes/arithmetic-frontier-20261018/REPORT_ZH.md) | 已补齐的半周期输入不再列为未知；现有平方证书障碍不排除全部辅助构造 |
| 体积的两种表达 | [乘积、增长阶滤波与正矩全文](../routes/volume-transforms-20261013/REPORT_ZH.md) → [增长阶结果](../routes/volume-transforms-20261013/growth-results.json) | 同一子族已整化且非零；仍须全共轭乘积充分收缩，正矩仍有两个常数通道 |

全部21份数学稿、复核以及程序／结果的主题索引继续在下方；[整理记录](../../history/docs/local-research-organization-2026-10-18.md)列明关系、版本与未完成运输，[52项静态清单](../../history/docs/local-research-organization-2026-10-18.json)绑定原件与阅读版。该前批当时没有根ZIP或根报告需要退役；本次新输入的退役范围另见统一接入记录。

<a id="schur-hankel-index"></a>

## 一般自然矩阵、Hankel 压缩与插值证据

| 对象 | 全文、程序与冻结证据 |
|---|---|
| 首活跃指标、完整 Schur 补与五条移植检验 | [阅读稿](../routes/five-routes-20261009/REPORT_READABLE_ZH.md)、[原稿](../routes/five-routes-20261009/REPORT_ZH.md)、[精确程序](../routes/five-routes-20261009/checks.py)、[完整结果](../routes/five-routes-20261009/results.json)、[来源](../routes/five-routes-20261009/SOURCES.json)、[清单](../routes/five-routes-20261009/SHA256.json) |
| Schur 递推、二重约消与二次门槛 | [阅读稿](../routes/schur-hankel-20261009/REPORT_READABLE_ZH.md)、[原稿](../routes/schur-hankel-20261009/REPORT_ZH.md)、[连续扫描](../routes/schur-hankel-20261009/schur_scan.py)、[2194分支](../routes/schur-hankel-20261009/schur_scan.json)、[二重提升](../routes/schur-hankel-20261009/double_lift.py)、[独立整数det证据](../routes/schur-hankel-20261009/double_lift.json) |
| 完整局部 Schur 更新、核逃逸与持续支路平方定律 | [本地推导](../routes/natural-schur-local-20261013/REPORT_ZH.md)、[精确程序](../routes/natural-schur-local-20261013/check.py)、[36次更新与5个原始有理矩阵重建](../routes/natural-schur-local-20261013/result.json) |
| 密集整数零点高矩与平方参数障碍 | [高矩推导](../routes/dense-zero-hankel-20261013/REPORT_ZH.md)、[有限验收](../routes/dense-zero-hankel-20261013/result.json)、[平方预算与半周期变化](../routes/dense-budget-20261015/REPORT_READABLE_ZH.md)、[参数证据](../routes/dense-budget-20261015/result.json) |
| 半周期整体导数的全处界、无限非零及平方证书障碍 | [推导](../routes/arithmetic-frontier-20261018/REPORT_ZH.md)、[程序](../routes/arithmetic-frontier-20261018/check.py)、[结果](../routes/arithmetic-frontier-20261018/result.json)、[内部审读](../routes/arithmetic-frontier-20261018/REVIEW_20261018_READABLE.md) |
| 完整归一化压缩与穿孔域限制 | [生成程序](../routes/schur-hankel-20261009/explore.py)、[混合方向扫描](../routes/schur-hankel-20261009/extended_scan.py)、[完整78例](../routes/schur-hankel-20261009/extended_scan.json)、[原验收器](../routes/schur-hankel-20261009/verify.py)、[冻结验收](../routes/schur-hankel-20261009/verification.json)、[补充符号验收](../routes/schur-hankel-20261009/verify_intake.py)、[复算说明](../routes/schur-hankel-20261009/README.md) |

其余五份30例扫描、原局部实现和环境继续保留在第二目录；[清单](../routes/schur-hankel-20261009/SHA256.json)及[2026-10-09 收据](../routes/schur-hankel-20261009/INTAKE_REPLAY.json)仅覆盖当日26项原件，新增本地材料另列本批静态清单。[本机接入记录](../../history/docs/schur-hankel-two-intake-2026-10-09.md)区分完整重建、精确字段、展示浮点及来源范围；读取原稿过程不继承为维护者独立审稿身份。

<a id="general-three-index"></a>

## N12 行列式与一般体积／regulator 证据

| 对象 | 全文、程序与证书 |
|---|---|
| N12 周期对齐行列式 | [阅读稿](../routes/catalan-determinant-20261007/REPORT_READABLE_ZH.md)、[原稿](../routes/catalan-determinant-20261007/REPORT_ZH.md)、[程序](../routes/catalan-determinant-20261007/transplant.py)、[十二块](../routes/catalan-determinant-20261007/results/BASE_BLOCK_CERTIFICATE.md)、[完整结果](../routes/catalan-determinant-20261007/results/verification.json)、[清单](../routes/catalan-determinant-20261007/CHECKSUMS.json) |
| N12 全素数下界及解析证书限制 | [全阶证明](../routes/n12-full-certificate-20261013/REPORT_ZH.md)、[解析核](../routes/n12-full-certificate-20261013/ANALYTIC_KERNEL_ZH.md)、[内部审读](../routes/n12-full-certificate-20261013/REVIEW_20261015.md)、[程序](../routes/n12-full-certificate-20261013/check.py)、[精确结果](../routes/n12-full-certificate-20261013/result.json) |
| N12 四阶与任意阶局部块 | [四阶精确证明](../routes/arithmetic-frontier-20261018/FOURTH_BLOCK_ZH.md)、[四阶证书](../routes/arithmetic-frontier-20261018/fourth_blocks.json)、[任意阶证明及48/13下界](../routes/natural-rational-kernel-20261018/GENERAL_BLOCKS_READABLE_ZH.md)、[有理常数证书](../routes/natural-rational-kernel-20261018/general_blocks_result.json)、[内部审读](../routes/arithmetic-frontier-20261018/GENERAL_BLOCKS_REVIEW_ZH.md) |
| N12 真实四色 Cauchy 核 | [推导](../routes/natural-rational-kernel-20261018/REPORT_READABLE_ZH.md)、[程序](../routes/natural-rational-kernel-20261018/check.py)、[239/100证书](../routes/natural-rational-kernel-20261018/result.json)、[内部审读](../routes/natural-rational-kernel-20261018/REVIEW_20261018_READABLE.md) |
| 整个逐项绝对值核方法的限制 | [显式测度与 Jensen 证明](../routes/natural-rational-kernel-20261018/METHOD_LIMIT_READABLE_ZH.md)、[有理验收程序](../routes/natural-rational-kernel-20261018/check_method_limit.py)、[净正费用证书](../routes/natural-rational-kernel-20261018/method_limit_result.json)、[内部审查与共轭实际双边界](../routes/natural-rational-kernel-20261018/METHOD_LIMIT_REVIEW_READABLE_ZH.md) |
| 一般径向体积与 Bloch 补偿 | [阅读稿](../routes/general-volume-20261007/REPORT_READABLE_ZH.md)、[原稿](../routes/general-volume-20261007/REPORT_ZH.md)、[生成程序](../routes/general-volume-20261007/volume_general.py)、[验收器](../routes/general-volume-20261007/verify_evidence.py)、[五项程序](../routes/general-volume-20261007/five_term_closure.py)、[秩证书](../routes/general-volume-20261007/rank_certificates.json)、[核与符号](../routes/general-volume-20261007/kernel_certificates.json)、[补偿证书](../routes/general-volume-20261007/five_term_closure_certificate.json)、[清单](../routes/general-volume-20261007/MANIFEST_SHA256.json) |
| 完整 regulator 谱与接口限制 | [阅读稿](../routes/general-regulator-20261007/REPORT_READABLE_ZH.md)、[原稿](../routes/general-regulator-20261007/REPORT_ZH.md)、[生成程序](../routes/general-regulator-20261007/regulator_experiments.py)、[区间实现](../routes/general-regulator-20261007/rigorous_clausen.py)、[整数方向验收](../routes/general-regulator-20261007/verify_evidence.py)、[完整区间证书](../routes/general-regulator-20261007/regulator_direction_certificates.json)、[非区间谱诊断](../routes/general-regulator-20261007/spectral_diagnostics.json)、[原环境](../routes/general-regulator-20261007/RUN.json)、[清单](../routes/general-regulator-20261007/MANIFEST_SHA256.json) |
| 体积的有限圆分乘积、增长阶非零、二次幂整化与统一正矩 | [全参数推导与全共轭缺口](../routes/volume-transforms-20261013/REPORT_ZH.md)、[验证程序](../routes/volume-transforms-20261013/verify.py)、[初始结果](../routes/volume-transforms-20261013/results.json)、[中点算术](../routes/volume-transforms-20261013/arithmetic-results.json)、[位移滤波](../routes/volume-transforms-20261013/filter-results.json)、[增长阶符号与整化](../routes/volume-transforms-20261013/growth-results.json)；本地内部核对，主猜想未证 |

[2026-10-07 收据](../routes/general-regulator-20261007/INTAKE_REPLAY.json)仅覆盖当日29成员及26项清单，后续本地稿见本批静态清单；[本机审读／复算](../../history/docs/general-three-intake-2026-10-07.md)说明字段比较、一手来源范围和无 ZIP 恢复。其他诊断、README和执行元数据留在上述正式目录，没有重复复制到 experiments。维护者内部审读及有限验收不称外部独立审稿。

当前结论分别进入[新 N12 行列式](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant)和[一般体积／regulator](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#volume-regulator)；原稿中的提交过程不替代现行对象说明。

<a id="auxiliary-package-index"></a>

## 完整辅助数算术与共同周期研究包

这五包保留发布原路径、程序、JSON 和清单；范围与当前接口在[证明地图](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#complete-schur)及[推进接口](../../archive/research-main-direction-action.md#period-coupling-interface)维护。原稿中的特定源族与导子说明是定理条件，当前目标仍是一般主猜想。

| 对象 | 完整正文、依赖与证据 |
|---|---|
| 原 Bézout 商 prime-mass 必要二择 | [正文入口](../routes/normalized-prime-mass-20261004/README.md)、[发布清单](../routes/normalized-prime-mass-20261004/PUBLICATION_MANIFEST.json) |
| 连续内部、q-free 向量与统一理想 | [正文入口](../routes/parity-denominator-20261004/README_ZH.md)、[发布清单](../routes/parity-denominator-20261004/PUBLICATION_MANIFEST.json) |
| signed Schur、stripe、terminal、整数与 native trial | [基础与依赖](../routes/signed-schur-20261004/README.md)、[完整后续索引](../routes/signed-schur-20261004/TERMINAL_AND_TRIAL_STATUS.md)、[基础清单](../routes/signed-schur-20261004/STAGE1_MANIFEST.json)、[后续清单](../routes/signed-schur-20261004/TERMINAL_TRIAL_RELEASE_MANIFEST.json) |
| tensor Jacobi 与真实逐行因子 | [正文入口](../routes/tensor-jacobi-20261004/README.md)、[发布清单](../routes/tensor-jacobi-20261004/MANIFEST.json) |
| 共同 Apéry、Wronskian、trace、低 type 与 moving Hankel | [完整方法链](../routes/period-coupling-20261004/README.md)、[完整发布清单](../routes/period-coupling-20261004/PERIOD_COUPLING_RELEASE_MANIFEST.json) |

[本次接入记录](../../history/docs/auxiliary-period-intake-2026-10-04.md)分别记载发布字节校验、路径分片重组和三个选定固定程序的复算；不是全部科学证明的新审定。

## 构造级方法融合：原稿与可本地复算材料

[方法融合包](../routes/method-fusion-20261004/README.md)保存饱和有理内部的本地组合推导，以及同周期成品融合的有界实验。完整[原稿](../routes/method-fusion-20261004/INTEGRATION_REPORT_ZH.md)、[整数混合程序](../routes/method-fusion-20261004/fusion_check.py)、[结构核验程序](../routes/method-fusion-20261004/saturated_schur_check.py)、[来源清单](../routes/method-fusion-20261004/SOURCE_MANIFEST.json)、[冻结混合结果](../routes/method-fusion-20261004/fusion_results.json)、[冻结结构结果](../routes/method-fusion-20261004/saturated_schur_results.json)和[本机重放记录](../routes/method-fusion-20261004/REPLAY_REPORT.json)均为可追踪文件。当前构造链见[Mellin 阅读页](../../archive/routes/mellin-constructions.md#saturated-interior)，开放任务见[专用接口](../../archive/research-main-direction-action.md#saturated-fusion-interface)。

两个程序完整重放，JSON 全字段一致；原稿未获外部独立审定，该旧程序不求完整商；后续已完成固定 n=1 的完整饱和商精算，见下方新证据。无限获胜子列仍未求得。来源容器与重复根报告经覆盖核对后退役，记录见[历史页](../../history/docs/method-fusion-intake-2026-10-04.md)。

## Source 重构、完整耦合与精确续研

| 方法与证明范围 | 原稿、程序和证据 |
|---|---|
| 统一规范 source 重构及周期敏感投影 | [完整证明](source-retraction-20261004/PROOF_ZH.md)、[作用空间与算术范围](source-retraction-20261004/SCOPE_AUDIT_ZH.md)、[包入口](source-retraction-20261004/README.md)、[来源](source-retraction-20261004/SOURCE_PROVENANCE.json)、[九组程序](source-retraction-20261004/verify_source_retraction.py)、[冻结结果](source-retraction-20261004/verification.json) |
| 完整反射返回的原点差分重构与原 Taylor 芽微分分离 | [本地证明工作稿](../routes/source-origin-repair-20261013/PROOF_READABLE_ZH.md)；完整返回的原点单值输出必零；§§6.1–6.3 给原 $a_q$ 的算术控制与全反射像 Frobenius 输入，$L_{16}\varphi_B\ne0$ 尚未判定 |
| 原点双绕行探针的145阶递推与 Fourier 支撑增长 | [完整阅读稿](../routes/source-probe-growth-20261013/PROOF_READABLE_ZH.md)、[当前核验程序](../routes/source-probe-growth-20261013/verify_structure.py)、[现存43项冻结结果](../routes/source-probe-growth-20261013/structure_checks_20261018.json)；原稿47项所指v2未附，版本区别见整理记录；实际连接数据及非零性未证 |
| 完整双素数分布稳定性及原局部单射 | [完整证明](../routes/coupled-stability-20261004/THEOREM_ZH.md)、[包入口](../routes/coupled-stability-20261004/README.md)、[34项程序](../routes/coupled-stability-20261004/check_symbolic_identities.py)、[冻结证书](../routes/coupled-stability-20261004/symbolic_certificate.json)、[来源](../routes/coupled-stability-20261004/SOURCE_PROVENANCE.json) |
| 好／坏节点相位回代：新增 $(11,17),(11,19)$ 全指数局部单射 | [本地证明工作稿](../routes/coupled-feedback-20261013/PROOF_DRAFT_ZH.md)、[精确核验程序](../routes/coupled-feedback-20261013/verify_feedback.py)、[完整周期及有理余量证书](../routes/coupled-feedback-20261013/exact_certificate.json)；$(11,13)$ 保留未覆盖，未推出原周期无关性 |
| 辅助矩形全核、实际余切与原 tensor 完整分母 | [全对象证明与复算](../routes/exact-continuation-20261004/README.md)、[确定性证据](../routes/exact-continuation-20261004/recorded_results.json)、[来源](../routes/exact-continuation-20261004/SOURCE_PROVENANCE.json)、[十四个原商重放](../routes/exact-continuation-20261004/verify_recorded_results.py) |

当前推导和余下任务见[证明地图](../../archive/routes/ACTIVE_PROOF_MAP_ZH.md#transport)及[推进接口](../../archive/research-main-direction-action.md#source-retraction-interface)。[本批接入记录](../../history/docs/source-coupling-intake-2026-10-04.md)区分原作者的有限检查、本机选定重放、全参数推导和外部局部文献审读；源稿尚无外部独立数学审稿。

## 五路线续推：同对象解析界与适用边界

[完整阅读版](../routes/five-routes-20261005/REPORT_READABLE_ZH.md)按五个对象保留证明、常数、证书和限制；[原稿](../routes/five-routes-20261005/REPORT_ZH.md)、[原包说明](../routes/five-routes-20261005/README.md)、[程序](../routes/five-routes-20261005/checks.py)、[依赖](../routes/five-routes-20261005/requirements.txt)、[冻结结果](../routes/five-routes-20261005/results.json)及[来源](../routes/five-routes-20261005/PROVENANCE.json)保持原字节。

两项正向结构改进是完整耦合新增三组全指数家族、饱和内部本商的直接解析界与有理证书；其余为原 Mellin 新素数实例、Rodrigues 平方约消必要质量、六组原阶数下全整数方向／全整数混合系数的证书限制。当前方法段已经更新，不将其列成完成五条证明。

六组程序检查在外部隔离副本通过，除 Python 版本外结果全字段一致；[本机记录](../routes/five-routes-20261005/INTAKE_REPLAY.json)与[接入历史](../../history/docs/five-routes-intake-2026-10-05.md)区分原作者推导、有限复算和未审范围。主猜想及 N=12 完整无关性仍未证明。

## 双变量解析界、完整饱和商与有理融合证据

[本轮完整阅读版](../routes/continuation-20261005/REPORT_READABLE_ZH.md)保留任意固定偶分母的解析定理、固定旧模型精算、全有理融合及 source 接法的证明和边界。[原稿](../routes/continuation-20261005/REPORT_ZH.md)、[原包说明](../routes/continuation-20261005/README.md)、[来源](../routes/continuation-20261005/PROVENANCE.json)及[覆盖／重放收据](../routes/continuation-20261005/INTAKE_REPLAY.json)保持可追踪。十五份新原件保留原字节，七个ZIP成员按哈希复用前包已有输入，不保留永久重复副本。

[矩阵生成器](../routes/continuation-20261005/build_saturated.py)、[两分块验证器](../routes/continuation-20261005/verify_saturated.py)、[符号与有理检查](../routes/continuation-20261005/checks_continuation.py)、[完整精算结果](../routes/continuation-20261005/saturated_exact_results.json)和[续推结果](../routes/continuation-20261005/continuation_checks.json)已隔离重放；两个矩阵的全部整数条目相同，1102个整数残差全零，精确输出一致。运行布局按[接入／复算记录](../../history/docs/continuation-intake-2026-10-05.md)恢复；根报告、ZIP及临时重复稿在覆盖和核验后退役。固定阶净证书仍大于1，未重跑 C++／CRT，未作外部独立数学审定。

## 原 source 返回与完整 B 配对证据

| 对象 | 完整可读正文 | 必要原件与复核 |
|---|---|---|
| 前置三维 B 行、参数返回和 Fourier 两矩 | [前置证明](../routes/source-global-connection-20261006/REPORT_READABLE_ZH.md) | [原稿](../routes/source-global-connection-20261006/REPORT_ZH.md)、[Pearson](../routes/source-global-connection-20261006/pearson_direct.py)、[验证器](../routes/source-global-connection-20261006/checks.py)、[冻结结果](../routes/source-global-connection-20261006/results.json) |
| 全部 source 返回、共振剩余项、规范 Euler 提升 | [返回证明](../routes/full-source-return-20261006/REPORT_READABLE_ZH.md) | [返回公式程序](../routes/full-source-return-20261006/return_formula.py)、[重放入口](../routes/full-source-return-20261006/reproduce.py)、[精确结果](../routes/full-source-return-20261006/exact_checks.json)、[9项诊断](../routes/full-source-return-20261006/numerical_checks.json) |
| 原反射、无损滤波和完整有限部公式 | [配对证明](../routes/source-lift-b-pairing-20261006/REPORT_READABLE_ZH.md) | [滤波重建](../routes/source-lift-b-pairing-20261006/derive_filtered.py)、[验证器](../routes/source-lift-b-pairing-20261006/checks.py)、[核导出](../routes/source-lift-b-pairing-20261006/export_pairing_kernel.py)、[冻结结果](../routes/source-lift-b-pairing-20261006/checks.json) |
| 两个限定输入的参考归一化和数值评价 | [评价正文](../routes/b-pairing-evaluation-20261006/REPORT_READABLE_ZH.md) | [快速验收](../routes/b-pairing-evaluation-20261006/verify_results.py)、[ODE导出](../routes/b-pairing-evaluation-20261006/export_ode.py)、[运输源码](../routes/b-pairing-evaluation-20261006/transport.cpp)、[冻结数值](../routes/b-pairing-evaluation-20261006/numerical_results.json)、[统一收据](../routes/b-pairing-evaluation-20261006/INTAKE_REPLAY.json) |

135个 ZIP 文件成员对应68个字节身份，保存64份新原件，4个身份复用旧路径；嵌套前轮和相同 recomputation 结果按哈希复用。四份运输输出及检查点日志保留，供审查本机未重放的路径计算。运行原包命令须先按[外部恢复布局](../../history/docs/source-three-intake-2026-10-06.md#replay-layout)组装，冻结证据目录不直接执行会写结果的脚本。719项精确检查、模型重建与冻结输出分析通过；完整运输、区间尾界和一般方向结论仍未完成。

## 饱和商的核心算术与截断缺陷证据

[完整阅读版](../routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md)、[原稿](../routes/core-arithmetic-20261005/REPORT_ZH.md)、[原包说明](../routes/core-arithmetic-20261005/README.md)、[来源](../routes/core-arithmetic-20261005/PROVENANCE.json)和[接入收据](../routes/core-arithmetic-20261005/INTAKE_REPLAY.json)保存全阶质量必要条件、真正共同理想、全部有限处账本及压缩乘法缺陷。29份新原件保持字节，21项旧输入按哈希复用前包；[复算布局](../../history/docs/core-arithmetic-intake-2026-10-05.md#replay-layout)说明如何恢复运行目录。

[核心验证器](../routes/core-arithmetic-20261005/core_checks.py)、[上半带两层](../routes/core-arithmetic-20261005/local_mass_check.py)、[小素数层程序](../routes/core-arithmetic-20261005/small_prime_audit.py)、[整数乘积核验](../routes/core-arithmetic-20261005/verify_ledger.py)、[Python 全量行列式验证器](../routes/core-arithmetic-20261005/verify_determinants.py)、[核心结果](../routes/core-arithmetic-20261005/core_results.json)及[完整账本](../routes/core-arithmetic-20261005/mass_ledger.json)均可追踪。当前结论按[Mellin 方法页](../../archive/routes/mellin-constructions.md#saturated-arithmetic-mass)维护，过程、编译环境限制及复算边界见[接入历史](../../history/docs/core-arithmetic-intake-2026-10-05.md)。未获得全阶充分分母上界，未作外部独立数学审稿。

## 同一饱和商的整数条带与 CRT 证据

[完整阅读版](../routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)、[原稿](../routes/strip-reduction-20261005/REPORT_ZH.md)、[原包说明](../routes/strip-reduction-20261005/README.md)、[来源](../routes/strip-reduction-20261005/PROVENANCE.json)和[收据](../routes/strip-reduction-20261005/INTAKE_REPLAY.json)连接17份新原件与50项继承输入。完整证明保留；[条带程序](../routes/strip-reduction-20261005/strip_compression.py)、[CRT 程序](../routes/strip-reduction-20261005/crt_structure.py)、[精确条带结果](../routes/strip-reduction-20261005/strip_results.json)与[CRT 结果](../routes/strip-reduction-20261005/crt_results.json)已在项目外重放。

八份实际矩阵／解保留原字节：两块的条带文件、共享前缀行基、末行替换矩阵和条带解。程序重建的全部整数一致，Windows 换行造成的输出哈希差异单独记录。1102个条带／重构整数等式及另1102个原矩阵等式通过，原辅助数、真实分母与全部 cutoff 外费用保持。[恢复布局](../../history/docs/strip-reduction-intake-2026-10-05.md#replay-layout)无需原 ZIP；全阶单射性和行替换公式依提交正文，CRT 的全部 $S$ 方程和32个角落约束保留。没有新充分分母上界或外部独立数学审稿。

## 公共行核格与原内部块递推证据

[完整阅读版](../routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)、[原稿](../routes/kernel-lattice-20261005/REPORT_ZH.md)、[来源](../routes/kernel-lattice-20261005/PROVENANCE.json)及[接入收据](../routes/kernel-lattice-20261005/INTAKE_REPLAY.json)覆盖38项输入，保存27份新原件并复用11项精确相同的旧证据。[核格程序](../routes/kernel-lattice-20261005/kernel_lattice.py)、[整基验收](../routes/kernel-lattice-20261005/verify_ok.py)、[约化验收](../routes/kernel-lattice-20261005/verify_reduction.py)与[递推核验](../routes/kernel-lattice-20261005/transfer_check.py)已经默认重放；两份 `*.reduced_verified.json` 保存实际1×1、2×2边界矩阵及完整整基，`*.kernel.json` 保存饱和子式和完整 Gram 证书。

[无 ZIP 恢复布局](../../history/docs/kernel-lattice-intake-2026-10-05.md#replay-layout)已从正式证据路径恢复并重放。默认路径完整验收交付基，没有本机从零重建；提交者额外 `--rebuild` 在对称基约化阶段中止，原记录保留。四个模分支不替代 K 上末端矩阵重建或全阶充分分母估计，固定实例的全部大素数费用保持。

## 主题导航

- [研究包：原 Rodrigues、Mellin、全局 source 及其他方法](#按方法查研究包)
- [角平分线与 dense](#bisector-index)
- [Euler 与下降](#euler-index)
- [Brown 矩阵与算术](#brown-index)
- [原 primitive](#primitive-index)
- [量子、Nahm 与模双](#quantum-index)
- [N12 新行列式与一般体积／regulator](#general-three-index)
- [几何与残余矩阵](#geometry-index)
- [跨实现与其他方法](#other-index)
- [代码、证书及来源](#code-evidence)

<a id="bisector-index"></a>

## 角平分线、Beta、Hankel 与 dense

| 正文或专题 | 对应审读 |
|---|---|
| [实际双状态的可观测性：所有原方向都有移动 single-p 增量 pivot](BISECTOR_ACTUAL_INCREMENT_OBSERVABILITY_ZH.md) | [审读](BISECTOR_ACTUAL_INCREMENT_OBSERVABILITY_REVIEW_ZH.md) |
| [原circle/Beta state的完整分母渐近及固定长度actual increment blocks](BISECTOR_ACTUAL_STATE_DENOMINATOR_ZH.md) | [审读](BISECTOR_ACTUAL_STATE_DENOMINATOR_REVIEW_ZH.md) |
| [同一移动素数消去族的交错尾：精确 Beta 表示及真实指数增长](BISECTOR_ALTERNATING_BINOMIAL_TAIL_ZH.md) | [审读](BISECTOR_ALTERNATING_BINOMIAL_TAIL_REVIEW_ZH.md) |
| [原angular primitive P_n的完整coefficient分母：2h n预算确实sharp](BISECTOR_ANGULAR_PRIMITIVE_DENOMINATOR_ZH.md) | [审读](BISECTOR_ANGULAR_PRIMITIVE_DENOMINATOR_REVIEW_ZH.md) |
| [同一 bisector 增量的精确 Beta 行与 Hankel 固定素数公共 content](BISECTOR_BETA_INCREMENT_CONTENT_ZH.md) | [审读](BISECTOR_BETA_INCREMENT_CONTENT_REVIEW_ZH.md) |
| [无 Hankel 逆的实际 Beta 两状态与整系数滤波接口](BISECTOR_BETA_STATE_INTEGRAL_FILTER_ZH.md) | [审读](BISECTOR_BETA_STATE_INTEGRAL_FILTER_REVIEW_ZH.md) |
| [一个实际整系数增长滤波：完整移动双层消去，但正尾版本指数增长](BISECTOR_BINOMIAL_TAIL_CANCELLATION_ZH.md) | [审读](BISECTOR_BINOMIAL_TAIL_CANCELLATION_REVIEW_ZH.md) |
| [临界 dense-pole 族的全导数非零 state minor](BISECTOR_DENSE_CRITICAL_BLOCK_INDEPENDENCE_ZH.md) | [审读](BISECTOR_DENSE_CRITICAL_BLOCK_INDEPENDENCE_REVIEW_ZH.md) |
| [临界 dense-pole 的合法 well-poised quadratic identity](BISECTOR_DENSE_CRITICAL_QUADRATIC_IDENTITY_ZH.md) | [审读](BISECTOR_DENSE_CRITICAL_QUADRATIC_IDENTITY_REVIEW_ZH.md) |
| [临界 dense-pole 族：有边界证书的五阶递推与完整实 period gauge](BISECTOR_DENSE_CRITICAL_TELESCOPER_ZH.md) | [审读](BISECTOR_DENSE_CRITICAL_TELESCOPER_REVIEW_ZH.md) |
| [五个实际 dense auxiliaries：完整原 period 与大新素数排除](BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_ZH.md) | [审读](BISECTOR_DENSE_FIVE_AUXILIARY_ARITHMETIC_REVIEW_ZH.md) |
| [完整 dense Fourier states 的显式五维 transfer 与 factorial determinant](BISECTOR_DENSE_FIVE_STATE_TRANSFER_ZH.md) | [审读](BISECTOR_DENSE_FIVE_STATE_TRANSFER_REVIEW_ZH.md) |
| [实际 dense remainder 的 Frobenius top layer 与原 q 分母定理](BISECTOR_DENSE_FROBENIUS_REMAINDER_ZH.md) | [审读](BISECTOR_DENSE_FROBENIUS_REMAINDER_REVIEW_ZH.md) |
| [完整五状态 fundamental matrix、所有素数的 Plücker content 界与 scalar norm 检查](BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_ZH.md) | [审读](BISECTOR_DENSE_FULL_FUNDAMENTAL_CONTENT_REVIEW_ZH.md) |
| [Dense integer poles：reciprocal period、固定阶整shift filter和实际prime非零](BISECTOR_DENSE_POLE_SCALAR_FILTER_ZH.md) | [审读](BISECTOR_DENSE_POLE_SCALAR_FILTER_REVIEW_ZH.md) |
| [从 N=0 启动的实际实 transfer：完整二阶 minor ideal 的大素数 unit 定理](BISECTOR_DENSE_ZERO_START_PLUCKER_ZH.md) | [审读](BISECTOR_DENSE_ZERO_START_PLUCKER_REVIEW_ZH.md) |
| [全period双极点族：每个原方向的实际双层prime与内生非零子列](BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_ZH.md) | [审读](BISECTOR_DOUBLE_POLE_INTRINSIC_NONZERO_REVIEW_ZH.md) |
| [首个p≤2n窗口的实际Frobenius层：pS_n primitive与新的double-p increments](BISECTOR_FROBENIUS_ANGULAR_PRIMITIVE_ZH.md) | [审读](BISECTOR_FROBENIUS_ANGULAR_PRIMITIVE_REVIEW_ZH.md) |
| [全period pole grid：双极点辅助族、完整系数整性和全M误差](BISECTOR_FULL_PERIOD_DOUBLE_POLE_ZH.md) | [审读](BISECTOR_FULL_PERIOD_DOUBLE_POLE_REVIEW_ZH.md) |
| [增长阶保 period 平方滤波：精确解析上限与现有整格证书的无限障碍](BISECTOR_GROWING_SQUARE_FILTER_BOUND_ZH.md) | [审读](BISECTOR_GROWING_SQUARE_FILTER_BOUND_REVIEW_ZH.md) |
| [bisector degree-2 族的真实 Hankel 桥：紧支撑分布、原子 correction 与无限非零](BISECTOR_HANKEL_ANALYTIC_ZH.md) | [审读](BISECTOR_HANKEL_ANALYTIC_REVIEW_ZH.md) |
| [实际 signed Hankel 的精确 Jacobi outlier 指数](BISECTOR_HANKEL_EXACT_JACOBI_OUTLIER_ZH.md) | [审读](BISECTOR_HANKEL_EXACT_JACOBI_OUTLIER_REVIEW_ZH.md) |
| [实际移位 Hankel 的正定、一次 cofactor 与线性 outlier 收益](BISECTOR_HANKEL_SHIFTED_COFACTOR_OUTLIER_ZH.md) | [审读](BISECTOR_HANKEL_SHIFTED_COFACTOR_OUTLIER_REVIEW_ZH.md) |
| [Higher zero multiplicity 的先行可行性检查](BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_ZH.md) | [审读](BISECTOR_HIGHER_MULTIPLICITY_FEASIBILITY_REVIEW_ZH.md) |
| [独立径向指数：同一period的两参数族和真正Jacobi/Beta增量](BISECTOR_INDEPENDENT_RADIAL_BETA_ZH.md) | [审读](BISECTOR_INDEPENDENT_RADIAL_BETA_REVIEW_ZH.md) |
| [新bisector原余项的moving-prime双层：完整ideal及Hankel rank1首层](BISECTOR_MOVING_PRIME_DOUBLE_LAYER_ZH.md) | [审读](BISECTOR_MOVING_PRIME_DOUBLE_LAYER_REVIEW_ZH.md) |
| [原 shifted cofactor 新素理想的严格存活判据](BISECTOR_NEW_PRIME_TRANSVERSAL_CRITERION_ZH.md) | [审读](BISECTOR_NEW_PRIME_TRANSVERSAL_CRITERION_REVIEW_ZH.md) |
| [多零点、固定pole cutoff的Abel正则化族：完整算术和原方向内生非零](BISECTOR_POLYNOMIAL_PART_ARITHMETIC_ZH.md) | [审读](BISECTOR_POLYNOMIAL_PART_ARITHMETIC_REVIEW_ZH.md) |
| [Abel polynomial part：真实conductor清分母、交叉格改进及精确contour](BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_ZH.md) | [审读](BISECTOR_POLYNOMIAL_PART_CONDUCTOR_CONTOUR_REVIEW_ZH.md) |
| [Polynomial-part族的大conductor真实signed双saddle](BISECTOR_POLYNOMIAL_PART_LARGE_CONDUCTOR_GROWTH_ZH.md) | [审读](BISECTOR_POLYNOMIAL_PART_LARGE_CONDUCTOR_GROWTH_REVIEW_ZH.md) |
| [实际 single-p pivots 的同时 CRT：整段双层全部去掉，系数高度明确为 exp(r)](BISECTOR_PROGRESSION_CRT_SINGLE_LAYER_ZH.md) | [审读](BISECTOR_PROGRESSION_CRT_SINGLE_LAYER_REVIEW_ZH.md) |
| [低高度 quadratic tails：原 period、真正小量及整段移动双层取消同时成立](BISECTOR_QUADRATIC_TAIL_FILTER_ZH.md) | [审读](BISECTOR_QUADRATIC_TAIL_FILTER_REVIEW_ZH.md) |
| [Rodrigues径向族的真实signed小κ渐近](BISECTOR_RADIAL_RODRIGUES_ASYMPTOTIC_ZH.md) | [审读](BISECTOR_RADIAL_RODRIGUES_ASYMPTOTIC_REVIEW_ZH.md) |
| [独立径向 Rodrigues filter：整系数、完整 moving-prime 消去和全M小量](BISECTOR_RADIAL_RODRIGUES_FILTER_ZH.md) | [审读](BISECTOR_RADIAL_RODRIGUES_FILTER_REVIEW_ZH.md) |
| [角平分线上的固定 degree-2 Hermite 族：全M原period、小量、原域格与Beta接口](PRIMITIVE_BISECTOR_HERMITE_ZH.md) | [审读](PRIMITIVE_BISECTOR_HERMITE_REVIEW_ZH.md) |

<a id="euler-index"></a>

## Euler、Eisenstein 与 tensor 下降

| 正文或专题 | 对应审读 |
|---|---|
| [低分母辅助函数：真实秩、整数 Taylor 基与共同解析域](EISENSTEIN_AUXILIARY_RANK_ZH.md) | 见正文的来源与范围 |
| [有限dyadic zero-cusp集合：period-neutral评估矩阵的全参数满射](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_ZH.md) | [审读](EISENSTEIN_DYADIC_NEUTRAL_SURJECTIVITY_REVIEW_ZH.md) |
| [Dyadic family 的统一真实曲面与全共轭成本账本](EISENSTEIN_DYADIC_SURFACE_LEDGER_ZH.md) | [审读](EISENSTEIN_DYADIC_SURFACE_LEDGER_REVIEW_ZH.md) |
| [整数辅助行的能量基线：正预算不等于完整反证](EISENSTEIN_ENERGY_BASELINE_ZH.md) | [审读](EISENSTEIN_ENERGY_BASELINE_REVIEW_ZH.md) |
| [原 forcing 的 blind family：有限 Euclidean 递推与全参数零判定](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_ZH.md) | [审读](EISENSTEIN_EUCLIDEAN_BLIND_REDUCTION_REVIEW_ZH.md) |
| [Γ(4M) 上的实际 Eisenstein cocycle：单一 dilogarithm coboundary 与有限代数和](EISENSTEIN_EXPLICIT_COCYCLE_ZH.md) | [审读](EISENSTEIN_EXPLICIT_COCYCLE_REVIEW_ZH.md) |
| [T 形树补集的显式合法模板](EISENSTEIN_EXPLICIT_TREE_TEMPLATE_ZH.md) | 见正文的来源与范围 |
| [任意 zero-cusp 的精确可填条件：不引入新的 period 关系](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_ZH.md) | [审读](EISENSTEIN_GENERAL_ZERO_CUSP_CRITERION_REVIEW_ZH.md) |
| [全分母Eisenstein连接与CDT算术holonomy接口](EISENSTEIN_HOLONOMY_ZH.md) | [审读](EISENSTEIN_HOLONOMY_REVIEW_ZH.md) |
| [真实积分链与 CDT 的 τ♯：全参数闭式核查](EISENSTEIN_INTEGRATED_PROFILE_ZH.md) | 见正文的来源与范围 |
| [对数幂的 n⁻¹ 抽取：τ♯ 精确值及全参数成本比较](EISENSTEIN_LOG_INTEGRATION_COMPARISON_ZH.md) | 见正文的来源与范围 |
| [低分母辅助函数：实际独立行、共同模板与新增奇点成本](EISENSTEIN_LOW_DENOMINATOR_AUXILIARIES_ZH.md) | 见正文的来源与范围 |
| [全参数二列 rank witness：非稀疏的 period-neutral 混合与真实 scalar escape](EISENSTEIN_MIXED_NEUTRAL_RANK_ZH.md) | [审读](EISENSTEIN_MIXED_NEUTRAL_RANK_REVIEW_ZH.md) |
| [Mixed forcing 的实际多生成元群与填点曲面](EISENSTEIN_MIXED_STABILIZER_SURFACE_ZH.md) | [审读](EISENSTEIN_MIXED_STABILIZER_SURFACE_REVIEW_ZH.md) |
| [全 M 圆分 Bloch–Wigner 的权三 Eisenstein 输入与真实 cusp 取消](EISENSTEIN_MODULAR_INPUT_ZH.md) | 见正文的来源与范围 |
| [全M多叶模板的实际构造与cusp/分母预算](EISENSTEIN_MULTILEAF_TEMPLATE_ZH.md) | 见正文的来源与范围 |
| [逐素数分母、对数幂的真实分层及非单调 τ♭♭](EISENSTEIN_PRIME_DENOMINATOR_PROFILE_ZH.md) | 见正文的来源与范围 |
| [更强下降：原 rational 方向的全 cocycle 实际在 Qπ²](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_ZH.md) | [审读](EISENSTEIN_RATIONAL_COCYCLE_DESCENT_REVIEW_ZH.md) |
| [只填合法 cusp 的薄 stabilizer 模板](EISENSTEIN_THIN_STABILIZER_TEMPLATE_ZH.md) | 见正文的来源与范围 |
| [有限局部迹投影：确实去分歧，但原 cusp 的代数 Taylor 标架不保持](EISENSTEIN_TRACE_PROJECTION_ZH.md) | 见正文的来源与范围 |
| [同时保留 mixed γ 核并填入最近两个 zero cusps](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_ZH.md) | [审读](EISENSTEIN_ZERO_CUSP_NEUTRAL_REPAIR_REVIEW_ZH.md) |
| [正规闭包的实际算术connection：有限Q-gauge、rank6 seed与完整四坐标测试](EULER_ARITHMETIC_NORMAL_CLOSURE_ZH.md) | 见正文的来源与范围 |
| [同period二倍oldform平均：一条实际新增target闭路与完整成本](EULER_AVERAGED_NEW_TARGET_CUSP_ZH.md) | [审读](EULER_AVERAGED_NEW_TARGET_CUSP_REVIEW_ZH.md) |
| [Axis 与 affine forcing 的全 word 正交：neutral 不能修复原非零 forcing 行](EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_ZH.md) | [审读](EULER_AXIS_AFFINE_FORCING_NONCANCELLATION_REVIEW_ZH.md) |
| [有限dyadic neutral 混合的infinity机制保留原奇导子](EULER_DYADIC_INFINITY_ODD_CONDUCTOR_BOUNDARY_ZH.md) | [审读](EULER_DYADIC_INFINITY_ODD_CONDUCTOR_BOUNDARY_REVIEW_ZH.md) |
| [dyadic neutral 输入的偶 level 完整 origin 行：保留真正的 infinity +1 通道](EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md) | [审读](EULER_EVEN_DYADIC_COMPLETE_ORIGIN_ROW_CRITERION_REVIEW_ZH.md) |
| [偶 level 的实际 +1 通道：同一 η 的非1相位 infinity 固定环](EULER_EVEN_NEUTRAL_NONTRIVIAL_PHASE_LOOP_ZH.md) | [审读](EULER_EVEN_NEUTRAL_NONTRIVIAL_PHASE_LOOP_REVIEW_ZH.md) |
| [winding −2 的exchange lift：完整Euler残差与实际第一障碍行](EULER_EXCHANGE_LIFT_COMPLETE_EULER_RESIDUAL_ZH.md) | [审读](EULER_EXCHANGE_LIFT_COMPLETE_EULER_RESIDUAL_REVIEW_ZH.md) |
| [exchange lift的结构性非零最高参数项：squarefree level排除高次数参数](EULER_EXCHANGE_LIFT_SQUAREFREE_PARAMETER_DEGREE_OBSTRUCTION_ZH.md) | [审读](EULER_EXCHANGE_LIFT_SQUAREFREE_PARAMETER_DEGREE_OBSTRUCTION_REVIEW_ZH.md) |
| [p² neutral修正的真实像：不是任意ambient短轨道kernel](EULER_EXCHANGE_P_SQUARE_NEUTRAL_TRACE_IMAGE_ZH.md) | [审读](EULER_EXCHANGE_P_SQUARE_NEUTRAL_TRACE_IMAGE_REVIEW_ZH.md) |
| [p² trace exchange 障碍补充：p=3,5 同样排除](EULER_EXCHANGE_P_SQUARE_SMALL_PRIME_EXTENSION_ZH.md) | [审读](EULER_EXCHANGE_P_SQUARE_SMALL_PRIME_EXTENSION_REVIEW_ZH.md) |
| [p² trace 输入的全参数 exchange 障碍：局部 Hecke 投影与轴支撑](EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_ZH.md) | [审读](EULER_EXCHANGE_P_SQUARE_TRACE_ALL_PARAMETER_OBSTRUCTION_REVIEW_ZH.md) |
| [完整双 Euler monodromy 与实际返回 zero-cusp 的全参数障碍](EULER_FULL_MONODROMY_ZH.md) | [审读](EULER_FULL_MONODROMY_REVIEW_ZH.md) |
| [去掉doubling不变假设：唯一两尺度neutral投影及其真实额外有理行](EULER_GENERAL_DYADIC_NEUTRAL_HALF_MODE_ROW_ZH.md) | [审读](EULER_GENERAL_DYADIC_NEUTRAL_HALF_MODE_ROW_REVIEW_ZH.md) |
| [互补双 Euler / Hadamard 卷积：保留单一 η 的完整 cusp 判据与新四阶模块](EULER_HADAMARD_CONVOLUTION_ZH.md) | [审读](EULER_HADAMARD_CONVOLUTION_REVIEW_ZH.md) |
| [双 full convolution 的实际 rank4 quotient：全互补参数校准](EULER_HOMOGENEOUS_CALIBRATION_ZH.md) | 见正文的来源与范围 |
| [两个独立 Euler 参数下 B A^r B 的全参数 forcing 障碍](EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_ZH.md) | [审读](EULER_INDEPENDENT_EULER_ONE_ORIGIN_BLOCK_OBSTRUCTION_REVIEW_ZH.md) |
| [Kubert已知零period修正：任意原方向的真实偶level非1相位环](EULER_KUBERT_NEUTRAL_EVEN_PHASE_ALL_DIRECTIONS_ZH.md) | [审读](EULER_KUBERT_NEUTRAL_EVEN_PHASE_ALL_DIRECTIONS_REVIEW_ZH.md) |
| [Non-complementary Euler：真实 complex rows 与 forcing repair 的字段门槛](EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_ZH.md) | [审读](EULER_NONCOMPLEMENTARY_PARAMETER_FIELD_REPAIR_GATE_REVIEW_ZH.md) |
| [非共振 Euler 的真实 infinity 固定环：同一η关系下的新合法生成元](EULER_NONRESONANT_INFINITY_FIXED_LOOP_ZH.md) | [审读](EULER_NONRESONANT_INFINITY_FIXED_LOOP_REVIEW_ZH.md) |
| [target^M正规闭包的rank2 residue / rank6接口（已审接口）](EULER_NORMAL_CLOSURE_RESIDUE_INTERFACE_ZH.md) | 见正文的来源与范围 |
| [奇 level 任意互补 Euler 参数的三段词完整分类](EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_ZH.md) | [审读](EULER_ODD_LEVEL_ALL_PARAMETER_THREE_BLOCK_CLASSIFICATION_REVIEW_ZH.md) |
| [奇 level 任意 word 的完整 origin 可填准则：消去全部未知 Euler finite parts](EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_ZH.md) | [审读](EULER_ODD_LEVEL_COMPLETE_ORIGIN_ROW_CRITERION_REVIEW_ZH.md) |
| [inverse-residue mixed返回的全部例外排除：使用原有限forcing，不给卷积假加正定性](EULER_POLARIZED_EXCEPTION_EXCLUSION_ZH.md) | [审读](EULER_POLARIZED_EXCEPTION_EXCLUSION_REVIEW_ZH.md) |
| [Prime conductor 的 affine Bernoulli neutral kernel：两条合法性行与确切维数](EULER_PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL_ZH.md) | [审读](EULER_PRIME_AFFINE_BERNOULLI_NEUTRAL_KERNEL_REVIEW_ZH.md) |
| [Prime affine neutral 的 transported low-log 行：显式 η 系数与原单关系检验](EULER_PRIME_AFFINE_TRANSPORTED_LOW_LOG_INTERFACE_ZH.md) | [审读](EULER_PRIME_AFFINE_TRANSPORTED_LOW_LOG_INTERFACE_REVIEW_ZH.md) |
| [原 weight-3 forcing 的忠实 primitive-torsion 模型与有理下降](EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_ZH.md) | [审读](EULER_PRIMITIVE_TORSION_FAITHFUL_FORCING_BASIS_REVIEW_ZH.md) |
| [改变 neutral 像：偶 quadratic twist 与 winding −N−3 的 mixed word](EULER_QUADRATIC_TWIST_NEUTRAL_IMAGE_AND_DIAGONAL_WORD_ZH.md) | [审读](EULER_QUADRATIC_TWIST_NEUTRAL_IMAGE_AND_DIAGONAL_WORD_REVIEW_ZH.md) |
| [有理微分 neutral 修改的全阶障碍：保留 p² 率，或退化为代数 forcing](EULER_RATIONAL_DIFFERENTIAL_GOOD_PRIME_OBSTRUCTION_ZH.md) | [审读](EULER_RATIONAL_DIFFERENTIAL_GOOD_PRIME_OBSTRUCTION_REVIEW_ZH.md) |
| [同 conductor 的 even quadratic neutral orientation：保留原 η 的半秩选择](EULER_SAME_CONDUCTOR_EVEN_QUADRATIC_NEUTRAL_SELECTION_ZH.md) | [审读](EULER_SAME_CONDUCTOR_EVEN_QUADRATIC_NEUTRAL_SELECTION_REVIEW_ZH.md) |
| [p=5 shared-field diagonal 候选的结构性 forcing 障碍](EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_ZH.md) | [审读](EULER_SHARED_FIVE_DIAGONAL_FORCING_OBSTRUCTION_REVIEW_ZH.md) |
| [最短正向双 origin 词 BABAB：奇 canonical level 全参数排除](EULER_SHORTEST_TWO_ORIGIN_ALL_PARAMETER_EXCLUSION_ZH.md) | [审读](EULER_SHORTEST_TWO_ORIGIN_ALL_PARAMETER_EXCLUSION_REVIEW_ZH.md) |
| [单 Euler 替代的实际 bad-prime 半径：排除原系数的指数抵消](EULER_SINGLE_EULER_EXACT_BAD_PRIME_COST_ZH.md) | [审读](EULER_SINGLE_EULER_EXACT_BAD_PRIME_COST_REVIEW_ZH.md) |
| [单次 Euler 的非共振替代：实际固定环与严格限定的核算术降价](EULER_SINGLE_EULER_NONRESONANT_ALTERNATIVE_ZH.md) | [审读](EULER_SINGLE_EULER_NONRESONANT_ALTERNATIVE_REVIEW_ZH.md) |
| [单 Euler 的已证 phase-1 协议仍无正预算](EULER_SINGLE_EULER_PHASE_ONE_BUDGET_BOUND_ZH.md) | [审读](EULER_SINGLE_EULER_PHASE_ONE_BUDGET_BOUND_REVIEW_ZH.md) |
| [六分之一剩余 period 的有限 forcing 归约：一阶 Euler 常数像问题](EULER_SIXTH_FIRST_EULER_CONSTANT_OBSTRUCTION_ZH.md) | [审读](EULER_SIXTH_FIRST_EULER_CONSTANT_OBSTRUCTION_REVIEW_ZH.md) |
| [奇 level 六分之一最高核的完整排除：剩余 single-log 不能消失](EULER_SIXTH_PARAMETER_FULL_ORIGIN_EXCLUSION_ZH.md) | [审读](EULER_SIXTH_PARAMETER_FULL_ORIGIN_EXCLUSION_REVIEW_ZH.md) |
| [六分之一候选的完整剩余 origin 行：两条显式有理障碍与一阶 Euler 有限部分](EULER_SIXTH_PARAMETER_REMAINING_PERIOD_ROWS_ZH.md) | [审读](EULER_SIXTH_PARAMETER_REMAINING_PERIOD_ROWS_REVIEW_ZH.md) |
| [Target-normalized section：全部 rational 障碍之后只剩一条 transported η row](EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_ZH.md) | [审读](EULER_TARGET_GAUGE_SINGLE_REMAINING_PERIOD_ROW_REVIEW_ZH.md) |
| [universal residue扩张的实际6×6 monodromy与完整origin正则平面](EULER_UNIVERSAL_RESIDUE_SIX_ZH.md) | 见正文的来源与范围 |
| [高次数实际残余的精确 period 核](TENSOR_ACTUAL_PERIOD_KERNEL_ZH.md) | [审读](TENSOR_ACTUAL_PERIOD_KERNEL_REVIEW_ZH.md) |
| [全次数的形式单关系下降：微分多项式若只靠原关系填点，则输出代数](TENSOR_FORMAL_SINGLE_RELATION_ZH.md) | [审读](TENSOR_FORMAL_SINGLE_RELATION_REVIEW_ZH.md) |
| [共轭乘积的有理 Taylor 下降与最高 period 通道的微分模块障碍](TENSOR_NORM_DESCENT_ZH.md) | [审读](TENSOR_NORM_DESCENT_REVIEW_ZH.md) |
| [真正去掉最高齐次通道之后：对称幂算子的全 M 实测定理](TENSOR_SYMMETRIC_POWER_TEST_ZH.md) | [审读](TENSOR_SYMMETRIC_POWER_TEST_REVIEW_ZH.md) |
| [显式 T 树模板：独立审稿](EISENSTEIN_EXPLICIT_TREE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [对数幂抽取一次积分成本：独立审稿](EISENSTEIN_LOG_INTEGRATION_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [低分母辅助行的独立严审](EISENSTEIN_LOW_AUXILIARIES_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [精确分母 profile、积分链与实际模板：独立审稿](EISENSTEIN_PROFILE_TEMPLATE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [Homogeneous 双 Euler 校准的独立数学审查](EULER_HOMOGENEOUS_CALIBRATION_INDEPENDENT_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [实际 residue、忠实六维商与正规闭包算术连接：独立审查](EULER_RESIDUE_NORMAL_CLOSURE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |

<a id="brown-index"></a>

## Brown：单变量、双变量与实际算术

| 正文或专题 | 对应审读 |
|---|---|
| [原 full-grid 最高层的实际 Hankel 单位块与二维秩](BROWN_ACTUAL_TOP_RANK_HANKEL_ZH.md) | [审读](BROWN_ACTUAL_TOP_RANK_HANKEL_REVIEW_ZH.md) |
| [增长维数 actual A₁ 的异常 Pearson–Cauchy 模型](BROWN_ANOMALOUS_PEARSON_CAUCHY_ZH.md) | 见正文的来源与范围 |
| [Balanced-pole 新 family 的实际全 rank 双层窗口与 localization 成本](BROWN_BALANCED_POLE_ACTUAL_ARITHMETIC_ZH.md) | [审读](BROWN_BALANCED_POLE_ACTUAL_ARITHMETIC_REVIEW_ZH.md) |
| [新的 balanced-pole 辅助 Gram：完整显式 period determinant](BROWN_BALANCED_POLE_AUXILIARY_FAMILY_ZH.md) | [审读](BROWN_BALANCED_POLE_AUXILIARY_FAMILY_REVIEW_ZH.md) |
| [Balanced entries 的直接分母与实际 Γ 上界](BROWN_BALANCED_POLE_DIRECT_DENOMINATORS_ZH.md) | [审读](BROWN_BALANCED_POLE_DIRECT_DENOMINATORS_REVIEW_ZH.md) |
| [端点消失阶单独不能降低主阶积分分母](BROWN_BALANCED_POLE_ENDPOINT_DENOMINATOR_OBSTRUCTION_ZH.md) | 见正文的来源与范围 |
| [Balanced-pole：整数 Toeplitz 分解与全部嵌入的独立 determinant 上界](BROWN_BALANCED_POLE_INTEGRAL_FACTOR_AND_NORM_ZH.md) | [审读](BROWN_BALANCED_POLE_INTEGRAL_FACTOR_AND_NORM_REVIEW_ZH.md) |
| [K₀=0 balanced-pole family 的全部嵌入 mixed bound](BROWN_BALANCED_POLE_K0_ZERO_NORM_ZH.md) | 见正文的来源与范围 |
| [某些实际 q 的大 κ 真正乘积下界](BROWN_BALANCED_POLE_LARGE_KAPPA_ACTUAL_OBSTRUCTION_ZH.md) | [审读](BROWN_BALANCED_POLE_LARGE_KAPPA_ACTUAL_OBSTRUCTION_REVIEW_ZH.md) |
| [直接 LCM 上界证书的全参数正预算](BROWN_BALANCED_POLE_LCM_CERTIFICATE_LIMIT_ZH.md) | 见正文的来源与范围 |
| [Balanced-pole 可取 K₀=0：原角上 W 的精确最大值](BROWN_BALANCED_POLE_ZERO_RADIAL_LOCALIZATION_ZH.md) | 见正文的来源与范围 |
| [Ordinary-Hilbert bilinear auxiliary 的不可删除 harmonic denominator 层](BROWN_BILINEAR_UNAVOIDABLE_HARMONIC_LAYER_ZH.md) | [审读](BROWN_BILINEAR_UNAVOIDABLE_HARMONIC_LAYER_REVIEW_ZH.md) |
| [Full cyclotomic radical 的 bilinear tensor-Hilbert block](BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_ZH.md) | [审读](BROWN_BIVARIATE_BILINEAR_HILBERT_BLOCK_REVIEW_ZH.md) |
| [Combined cofactor module：精确 quotient map 与实际 Frobenius 障碍](BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_ZH.md) | [审读](BROWN_BIVARIATE_COMBINED_MODULE_FROBENIUS_REVIEW_ZH.md) |
| [Full Φ(xy)方向的有限period forms与明确closed growing complement](BROWN_BIVARIATE_EXACT_PERIOD_FORMS_ZH.md) | [审读](BROWN_BIVARIATE_EXACT_PERIOD_FORMS_REVIEW_ZH.md) |
| [M-step双积分空间的完整Schur determinant rate（含corner与全部嵌入）](BROWN_BIVARIATE_FULL_SCHUR_RATE_ZH.md) | [审读](BROWN_BIVARIATE_FULL_SCHUR_RATE_REVIEW_ZH.md) |
| [p<D<3p/2 的实际 weighted carry recursion](BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_ZH.md) | [审读](BROWN_BIVARIATE_NEAR_PRIME_CARRY_RECURSION_REVIEW_ZH.md) |
| [双积分辅助：低rank整period、饱和radical与真实corner障碍](BROWN_BIVARIATE_PERIOD_UNIT_SPACE_ZH.md) | [审读](BROWN_BIVARIATE_PERIOD_UNIT_SPACE_REVIEW_ZH.md) |
| [实际整数 period 矩阵 B：完整小阶 Smith 障碍与可证明的大单位块](BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_ZH.md) | [审读](BROWN_B_EXACT_DETERMINANT_OBSTRUCTION_REVIEW_ZH.md) |
| [零块方法在整个 t<p 窗口的完整积分](BROWN_CARRY_ZERO_BLOCK_COMPLETION_ZH.md) | [审读](BROWN_CARRY_ZERO_BLOCK_COMPLETION_REVIEW_ZH.md) |
| [Full-grid Gram 的真实零块与最高 Smith 层节省](BROWN_CARRY_ZERO_BLOCK_SMITH_ZH.md) | [审读](BROWN_CARRY_ZERO_BLOCK_SMITH_REVIEW_ZH.md) |
| [实际第一 Schur 层的中心 Cartier 化简与本原角范围核查](BROWN_CENTERED_CARTIER_PRIMITIVE_ANGLES_ZH.md) | 见正文的来源与范围 |
| [CT 联合像的平衡 Laurent minor：任意圆半径的严格容量下界](BROWN_CT_BALANCED_MINOR_CAPACITY_ZH.md) | [审读](BROWN_CT_BALANCED_MINOR_CAPACITY_REVIEW_ZH.md) |
| [圆轮廓的真实 CT 容量：统一 Gram 夹逼、全 κ minor 与精确凸优化](BROWN_CT_CIRCLE_EXACT_OPTIMIZATION_ZH.md) | [审读](BROWN_CT_CIRCLE_EXACT_OPTIMIZATION_REVIEW_ZH.md) |
| [CT fiber-grid 的精确 determinant 与定位强度的真实线性容量成本](BROWN_CT_FIBER_GRID_LOCALIZATION_ZH.md) | [审读](BROWN_CT_FIBER_GRID_LOCALIZATION_REVIEW_ZH.md) |
| [CT 联合域、最大 coefficient lattice 与真正全 norm 阈值](BROWN_CT_FULL_NORM_AND_CONTENT_ZH.md) | [审读](BROWN_CT_FULL_NORM_AND_CONTENT_REVIEW_ZH.md) |
| [非圆 CT 轮廓：cross-minor 与精确平衡 Laurent 畸变代价](BROWN_CT_NONCIRCULAR_DISTORTION_ZH.md) | [审读](BROWN_CT_NONCIRCULAR_DISTORTION_REVIEW_ZH.md) |
| [CT 续稿 §§5–7：row-clearing 与粗证书的独立审查](BROWN_CT_ROW_CLEARING_AUDIT_ZH.md) | 见正文的来源与范围 |
| [Ordinary-Hilbert bilinear auxiliary：精确 period rows、uniform nonzero 与固定尺寸 inverse](BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_ZH.md) | [审读](BROWN_CYCLOTOMIC_BILINEAR_HILBERT_AUXILIARY_REVIEW_ZH.md) |
| [固定 degree 的 sign correction：J=0、全部嵌入正性、原 period 不变](BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_ZH.md) | [审读](BROWN_CYCLOTOMIC_FIXED_SIGN_CORRECTION_REVIEW_ZH.md) |
| [Cyclotomic-ideal univariate auxiliary：原 period、exterior error 与精确 cofactor ideal](BROWN_CYCLOTOMIC_IDEAL_RANK_ONE_AUXILIARY_ZH.md) | [审读](BROWN_CYCLOTOMIC_IDEAL_RANK_ONE_AUXILIARY_REVIEW_ZH.md) |
| [Rational resolvent at 1/4：原 q 的无例外 algebraic nonvanishing](BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_ZH.md) | [审读](BROWN_CYCLOTOMIC_RESOLVENT_NONZERO_REVIEW_ZH.md) |
| [齐次化 actual 第一 Schur 层：完整 Jacobi derivative 与 Cartier 项](BROWN_HOMOGENIZED_ACTUAL_FIRST_SCHUR_ZH.md) | [审读](BROWN_HOMOGENIZED_ACTUAL_FIRST_SCHUR_REVIEW_ZH.md) |
| [同一 homogenized 空间：把未解析 prime band 降至 p≤4D](BROWN_HOMOGENIZED_FOUR_D_CUTOFF_ZH.md) | [审读](BROWN_HOMOGENIZED_FOUR_D_CUTOFF_REVIEW_ZH.md) |
| [完整 prime-budget 充分上界的明确限制](BROWN_HOMOGENIZED_FULL_BUDGET_LIMIT_ZH.md) | [审读](BROWN_HOMOGENIZED_FULL_BUDGET_LIMIT_REVIEW_ZH.md) |
| [齐次化 family 的全部大素数顶层恒等式与完整 Γ 预算](BROWN_HOMOGENIZED_FULL_PRIME_BUDGET_ZH.md) | [审读](BROWN_HOMOGENIZED_FULL_PRIME_BUDGET_REVIEW_ZH.md) |
| [齐次化 T=2D 的 formal Jacobi 分解与新矩阵全部嵌入界](BROWN_HOMOGENIZED_JACOBI_INVERSE_AND_NORM_ZH.md) | [审读](BROWN_HOMOGENIZED_JACOBI_INVERSE_AND_NORM_REVIEW_ZH.md) |
| [齐次化 pole-budget 空间：精确 tensor period、移动素数 Smith 与实际负层](BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_ZH.md) | [审读](BROWN_HOMOGENIZED_POLE_TENSOR_SMITH_REVIEW_ZH.md) |
| [齐次化 tensor 空间的显式 integral radical lift](BROWN_HOMOGENIZED_RADICAL_LIFT_ZH.md) | [审读](BROWN_HOMOGENIZED_RADICAL_LIFT_REVIEW_ZH.md) |
| [Reduced-cutoff 的完整平衡：relation-conditioned 最大 Schur 节省仍不足](BROWN_HOMOGENIZED_REDUCED_CUTOFF_BALANCE_ZH.md) | [审读](BROWN_HOMOGENIZED_REDUCED_CUTOFF_BALANCE_REVIEW_ZH.md) |
| [Actual A₁ 的精确 boundary 求和与 pivot-coefficient 回归](BROWN_HOMOGENIZED_SCHUR_JACOBI_CANCELLATION_ZH.md) | [审读](BROWN_HOMOGENIZED_SCHUR_JACOBI_CANCELLATION_REVIEW_ZH.md) |
| [Schur corank 能节省多少：完整上界证书的最优大素数障碍](BROWN_HOMOGENIZED_SCHUR_SAVING_LIMIT_ZH.md) | [审读](BROWN_HOMOGENIZED_SCHUR_SAVING_LIMIT_REVIEW_ZH.md) |
| [全几何联合域的大定位强度主项与整数 column 证书的必要改进](BROWN_JOINT_LOCALIZATION_COST_ZH.md) | [审读](BROWN_JOINT_LOCALIZATION_COST_REVIEW_ZH.md) |
| [Brown 型 determinant 方法的原数域单关系准则](BROWN_NUMBER_FIELD_CRITERION_ZH.md) | [审读](BROWN_NUMBER_FIELD_CRITERION_REVIEW_ZH.md) |
| [Full-grid Gram 的外侧 carry 零窗与逐行 D³ 节省](BROWN_OUTER_CARRY_STACK_WINDOW_ZH.md) | [审读](BROWN_OUTER_CARRY_STACK_WINDOW_REVIEW_ZH.md) |
| [整数 B 的实际有限域秩与完整 stack 的剩余正内容](BROWN_PERIOD_STACK_CONTENT_ZH.md) | [审读](BROWN_PERIOD_STACK_CONTENT_REVIEW_ZH.md) |
| [实际 B 的 radical lift：一层猜想的精确反例与两个全参数切片](BROWN_RADICAL_LIFT_ZH.md) | [审读](BROWN_RADICAL_LIFT_REVIEW_ZH.md) |
| [原 period relation 对 first nonzero residue 的支持敏感限制](BROWN_RELATION_CONDITIONED_FIRST_RESIDUE_ZH.md) | [审读](BROWN_RELATION_CONDITIONED_FIRST_RESIDUE_REVIEW_ZH.md) |
| [Brown 多参数入口：保同一 q 的 signed Gram 矩阵与原 K 分母格](BROWN_SIGNED_TARGET_MATRIX_ZH.md) | 见正文的来源与范围 |
| [Ordinary tensor-Hilbert 的 saturated carry lattice 与实际 next layer](BROWN_TENSOR_HILBERT_CARRY_LATTICE_ZH.md) | [审读](BROWN_TENSOR_HILBERT_CARRY_LATTICE_REVIEW_ZH.md) |
| [原 A、B 的两个固定次数 bulk Pearson 算子](BROWN_TWO_BULK_PEARSON_OPERATORS_ZH.md) | [审读](BROWN_TWO_BULK_PEARSON_OPERATORS_REVIEW_ZH.md) |
| [经独立核验的原 Pearson、carry 与 actual A₁ 前置命题](BROWN_VERIFIED_PEARSON_A1_PREREQUISITES_ZH.md) | 见正文的来源与范围 |
| [实际 weighted minors：Jacobi/Cartier identification 与 unconditional bounded look-ahead](BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_ZH.md) | [审读](BROWN_WEIGHTED_MINORS_CARTIER_AND_LOOKAHEAD_REVIEW_ZH.md) |
| [实际 M=8、p=41 的 A₁ 余秩一证书：独立审读](BROWN_ACTUAL_A1_CORANK_INDEPENDENT_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [异常 Pearson–Cauchy 与中心 Cartier 的独立审读](BROWN_ANOMALOUS_CENTERED_INDEPENDENT_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [两项明确分母证书限制的独立复核](BROWN_BALANCED_POLE_DENOMINATOR_LIMITS_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [K₀=0 新族精确角最大值与全嵌入预算复核](BROWN_BALANCED_POLE_K0_ZERO_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [SIGNED_TARGET_MATRIX §§5–6 的独立算术审读](BROWN_SIGNED_TARGET_MATRIX_ARITHMETIC_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [同一 q 的 signed Gram：几何与全参数非退化独立审读](BROWN_SIGNED_TARGET_MATRIX_GEOMETRY_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |

<a id="primitive-index"></a>

## 原 primitive：模块、真实率与有限处

| 正文或专题 | 对应审读 |
|---|---|
| [真实除 p 的系数 Bockstein：Frobenius 高位导数与两态降参](PRIMITIVE_ACTUAL_P_BOCKSTEIN_ZH.md) | [审读](PRIMITIVE_ACTUAL_P_BOCKSTEIN_REVIEW_ZH.md) |
| [本原 Hermite 权重的 Angelesco 实接口与真实指数率](PRIMITIVE_ANGELESCO_ANALYSIS_ZH.md) | [审读](PRIMITIVE_ANGELESCO_ANALYSIS_REVIEW_ZH.md) |
| [p-整 angular primitive 权重的完整双 p 首层](PRIMITIVE_ANGULAR_TOP_ZH.md) | [审读](PRIMITIVE_ANGULAR_TOP_REVIEW_ZH.md) |
| [降 degree 的实侧代价：峰高分裂与最终变号](PRIMITIVE_CHEBYSHEV_TRADEOFF_ZH.md) | [审读](PRIMITIVE_CHEBYSHEV_TRADEOFF_REVIEW_ZH.md) |
| [全部2幂导子的弦多项式：dyadic不可复合与固定lobe moment忠实性](PRIMITIVE_CHORD_MONODROMY_ZH.md) | [审读](PRIMITIVE_CHORD_MONODROMY_REVIEW_ZH.md) |
| [从良好有限域到原圈差分模：固定 mixed tensor 与 Mellin Serre 商](PRIMITIVE_CIRCLE_CHAR0_MELLIN_BRIDGE_ZH.md) | 见正文的来源与范围 |
| [圈偶模的有限域convolution群：Kummer twist后的Katz入口](PRIMITIVE_CIRCLE_FINITE_FIELD_KATZ_ZH.md) | [审读](PRIMITIVE_CIRCLE_FINITE_FIELD_KATZ_REVIEW_ZH.md) |
| [同一 primitive 核的 circle Frobenius：精确桥、强制退化与相对边界](PRIMITIVE_CIRCLE_RELATIVE_FROBENIUS_ZH.md) | [审读](PRIMITIVE_CIRCLE_RELATIVE_FROBENIUS_REVIEW_ZH.md) |
| [本原 P_n 系数分母理想：所有好素数的精确阶](PRIMITIVE_COEFFICIENT_IDEAL_ZH.md) | [审读](PRIMITIVE_COEFFICIENT_IDEAL_REVIEW_ZH.md) |
| [本原简单极点族：所有假定关系方向的最终非零](PRIMITIVE_CONDITIONAL_NONVANISHING_ZH.md) | [审读](PRIMITIVE_CONDITIONAL_NONVANISHING_REVIEW_ZH.md) |
| [全部角峰高的精确 resultant 乘积](PRIMITIVE_CRITICAL_RESULTANT_ZH.md) | [审读](PRIMITIVE_CRITICAL_RESULTANT_REVIEW_ZH.md) |
| [原 moment determinant 的 Dixon–Anderson 闭式与无指数损失的 Ore 接口](PRIMITIVE_DIXON_ANDERSON_ZH.md) | [审读](PRIMITIVE_DIXON_ANDERSON_REVIEW_ZH.md) |
| [完整 primitive endpoint homotopy 中的真实 Fermat quotient](PRIMITIVE_ENDPOINT_HOMOTOPY_FERMAT_ZH.md) | [审读](PRIMITIVE_ENDPOINT_HOMOTOPY_FERMAT_REVIEW_ZH.md) |
| [圈 moment 的有理传递矩阵与对角 residue 的全参数结构](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_ZH.md) | [审读](PRIMITIVE_EXACT_TRANSFER_AND_RESIDUE_REVIEW_ZH.md) |
| [当前有限处预算下，全部固定 Ore 谱滤波的无限范围边界](PRIMITIVE_FILTER_BUDGET_BOUND_ZH.md) | [审读](PRIMITIVE_FILTER_BUDGET_BOUND_REVIEW_ZH.md) |
| [同一 primitive 圈传递的 generic p 步谱与实际共振](PRIMITIVE_GENERIC_P_STEP_ZH.md) | [审读](PRIMITIVE_GENERIC_P_STEP_REVIEW_ZH.md) |
| [完整根单位网格消除粗判别式成本](PRIMITIVE_GRID_DENOMINATOR_ZH.md) | [审读](PRIMITIVE_GRID_DENOMINATOR_REVIEW_ZH.md) |
| [本原 Hermite 权重的全参数分母、共轭高度与正化成本](PRIMITIVE_HERMITE_ARITHMETIC_ZH.md) | [审读](PRIMITIVE_HERMITE_ARITHMETIC_REVIEW_ZH.md) |
| [全部2幂导子的平方弦：完整wreath群、Ind不可约与ordinary Mellin不可约](PRIMITIVE_INDUCED_IRREDUCIBILITY_ZH.md) | [审读](PRIMITIVE_INDUCED_IRREDUCIBILITY_REVIEW_ZH.md) |
| [原 trace cocycle 的非分裂：整数轨道的实际 principal part](PRIMITIVE_INTEGER_ORBIT_EXT_ZH.md) | [审读](PRIMITIVE_INTEGER_ORBIT_EXT_REVIEW_ZH.md) |
| [同一本原族的 kernel 扇区：有限小余式与完整 Cartier 降度](PRIMITIVE_KERNEL_SECTOR_CARTIER_ZH.md) | [审读](PRIMITIVE_KERNEL_SECTOR_CARTIER_REVIEW_ZH.md) |
| [kernel 小余式的识别：整步 P_a 与半步交替符号](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_ZH.md) | [审读](PRIMITIVE_KERNEL_SECTOR_CLASSIFICATION_REVIEW_ZH.md) |
| [同一本原族 kernel 子集的第二份分母密度](PRIMITIVE_KERNEL_SECTOR_DENSITY_ZH.md) | [审读](PRIMITIVE_KERNEL_SECTOR_DENSITY_REVIEW_ZH.md) |
| [同一本原 Hermite 权重的完整大素数双层与单层入口](PRIMITIVE_LARGE_PRIME_PROFILE_ZH.md) | [审读](PRIMITIVE_LARGE_PRIME_PROFILE_REVIEW_ZH.md) |
| [M=8 的 projective 排除：两维无穷谱与全联合群 normalizer](PRIMITIVE_M8_PROJECTIVE_EXCLUSION_ZH.md) | [审读](PRIMITIVE_M8_PROJECTIVE_EXCLUSION_REVIEW_ZH.md) |
| [全多角与完整 rate 群：条件性 joint tensor / trace Ext 接口](PRIMITIVE_MULTIANGLE_TENSOR_EXT_ZH.md) | [审读](PRIMITIVE_MULTIANGLE_TENSOR_EXT_REVIEW_ZH.md) |
| [ordinary平方弦的良好有限域纤维：初等spread与Katz GL(R)](PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_ZH.md) | [审读](PRIMITIVE_ORDINARY_FINITE_FIELD_KATZ_REVIEW_ZH.md) |
| [普通弦与物理圈的 constituent 障碍：中央单峰准则及全部 2 幂导子](PRIMITIVE_ORDINARY_MODULE_ZH.md) | [审读](PRIMITIVE_ORDINARY_MODULE_REVIEW_ZH.md) |
| [坏谱精确消去能否保留 period：最小局部方程的有限判定](PRIMITIVE_ORE_SEPARABILITY_ZH.md) | [审读](PRIMITIVE_ORE_SEPARABILITY_REVIEW_ZH.md) |
| [原 primitive 外侧素数窗口：完整第一层的一维有限域和](PRIMITIVE_OUTER_FIRST_LAYER_ZH.md) | [审读](PRIMITIVE_OUTER_FIRST_LAYER_REVIEW_ZH.md) |
| [规范Mellin插值与−1处的最高pole取消](PRIMITIVE_POLAR_WITNESS_ZH.md) | [审读](PRIMITIVE_POLAR_WITNESS_REVIEW_ZH.md) |
| [同一 primitive 的增量直接成为原域多项式弦积分](PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_ZH.md) | [审读](PRIMITIVE_POLYNOMIAL_CHORD_INCREMENT_REVIEW_ZH.md) |
| [全部2幂导子的多角 projective 分离：determinant、有限覆盖与低阶根矩](PRIMITIVE_PROJECTIVE_SEPARATION_ZH.md) | [审读](PRIMITIVE_PROJECTIVE_SEPARATION_REVIEW_ZH.md) |
| [relative 弦系统的两个复 pole：全 M 目标 constituent 排除](PRIMITIVE_Q_POLE_TARGET_EXCLUSION_ZH.md) | [审读](PRIMITIVE_Q_POLE_TARGET_EXCLUSION_REVIEW_ZH.md) |
| [完整 Raw 与 polynomial increment 的相对链同伦及第三层抵消](PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_ZH.md) | [审读](PRIMITIVE_RAW_INCREMENT_CHAIN_HOMOTOPY_REVIEW_ZH.md) |
| [原 triangle forcing 的固定维 Cartier frame 与必须保留的边界](PRIMITIVE_RELATIVE_CARTIER_FRAME_ZH.md) | [审读](PRIMITIVE_RELATIVE_CARTIER_FRAME_REVIEW_ZH.md) |
| [本原三角形 relative extension 的精确偶块：同对象分解与弦 forcing](PRIMITIVE_RELATIVE_EVEN_ZH.md) | [审读](PRIMITIVE_RELATIVE_EVEN_REVIEW_ZH.md) |
| [同一 primitive 系数的首个 carry：固定初态与两极点逆传递](PRIMITIVE_RESONANT_INITIAL_TRANSPORT_ZH.md) | [审读](PRIMITIVE_RESONANT_INITIAL_TRANSPORT_REVIEW_ZH.md) |
| [一维共振、整格 Bockstein 与 ε-adic 正规形：独立代数核验](PRIMITIVE_RESONANT_SMITH_INDEPENDENT_ZH.md) | 见正文的来源与范围 |
| [第二次共振的真实 lift 项与固定初态的原域算法](PRIMITIVE_SECOND_RESONANCE_LIFT_ZH.md) | [审读](PRIMITIVE_SECOND_RESONANCE_LIFT_REVIEW_ZH.md) |
| [全有理方向的有限真实率旗标（已审定的线性代数推论）](PRIMITIVE_SIGNED_DIRECTION_FLAGS_ZH.md) | [审读](PRIMITIVE_SIGNED_DIRECTION_FLAGS_REVIEW_ZH.md) |
| [本原 Hermite 三角形的真实 signed 指数：有限退化与全阶消失判定](PRIMITIVE_SIGNED_SADDLES_ZH.md) | 见正文的来源与范围 |
| [单角完整 signed rate 群：Cramer 解列与同一 trace extension](PRIMITIVE_SINGLE_ANGLE_RATE_GROUP_ZH.md) | [审读](PRIMITIVE_SINGLE_ANGLE_RATE_GROUP_REVIEW_ZH.md) |
| [单角实际周期列的 tensor 忠实性与非分裂 trace extension](PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_ZH.md) | [审读](PRIMITIVE_SINGLE_ANGLE_TENSOR_EXT_REVIEW_ZH.md) |
| [直接截断 log：本原 Hermite 权重的统一整数格](PRIMITIVE_TRUNCATED_LOG_DENOMINATOR_ZH.md) | 见正文的来源与范围 |
| [period 系数的全 R 通用不可约超几何模块](PRIMITIVE_UNIVERSAL_TARGET_MODULE_ZH.md) | [审读](PRIMITIVE_UNIVERSAL_TARGET_MODULE_REVIEW_ZH.md) |
| [特征零卷积群比较桥：第1–3节独立审读](PRIMITIVE_CIRCLE_CHAR0_SPECIALIZATION_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [CHAR0_MELLIN_BRIDGE §§4–6 独立审读](PRIMITIVE_CIRCLE_MELLIN_BRIDGE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [整格共振 Smith 与 Bockstein：第二次逐式审定](PRIMITIVE_RESONANT_SMITH_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [有效 holonomic 消去与有限 jet 判零独立复核](PRIMITIVE_SIGNED_EFFECTIVE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [signed 原周期相位与局部 density 的独立审稿](PRIMITIVE_SIGNED_PHASE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [直接截断 log 整数格及完整积分理想的独立严审](PRIMITIVE_TRUNCATED_LOG_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |

<a id="quantum-index"></a>

## 量子积分、Nahm、模双与 theta

| 正文或专题 | 对应审读 |
|---|---|
| [等参数一变量 Nahm 系统：真实级数、有限作用量端点和正规化源](BALANCED_NAHM_BOUNDARY_ZH.md) | 见正文的来源与范围 |
| [等参数 Nahm 边界的独立审定与带权整格](BALANCED_NAHM_LATTICE_ZH.md) | 见正文的来源与范围 |
| [平衡 Faddeev 状态积分：精确端部与非齐次边界恒等式](BALANCED_STATE_INTEGRALS_ZH.md) | 见正文的来源与范围 |
| [Descendant 算术投影：精确 q-差分与鞍点连接的文献核查](DESCENDANT_PROJECTOR_LITERATURE_ZH.md) | 见正文的来源与范围 |
| [P=2非零过滤量子乘积的精确Kummer类](FILTERED_KUMMER_CLASS_ZH.md) | 见正文的来源与范围 |
| [匹配原目标的过滤量子循环：精确分解与素数列非零定理](FILTERED_QUANTUM_CYCLES_ZH.md) | 见正文的来源与范围 |
| [Radchenko–Wheeler有限刚性机制：对本项目的独立核查](FINITE_QUANTUM_RIGIDITY_ZH.md) | 见正文的来源与范围 |
| [有限配对的每个块确满足完整双系统](FINITE_QUANTUM_THETA_DUAL_SYSTEM_ZH.md) | 见正文的来源与范围 |
| [有限theta连接的极点、显式插值及固定T系数格核查](FINITE_QUANTUM_THETA_INTERPOLATION_ZH.md) | 见正文的来源与范围 |
| [显式有限 theta 配对：从真实 Jackson 平均到有限 q×T 表示](FINITE_QUANTUM_THETA_PAIRING_ZH.md) | 见正文的来源与范围 |
| [共同零参数基准：精确实现与剩余谱归一化](MODULAR_DOUBLE_COMMON_BASE_ZH.md) | 见正文的来源与范围 |
| [模双与连接矩阵能否控制量子归一化：核心核查](MODULAR_DOUBLE_NORMALIZATION_ZH.md) | 见正文的来源与范围 |
| [自对偶完成续推：真实主导、固定descendant比较与精确Kummer次数](MODULAR_DOUBLE_SYMMETRIC_COMPLETION_ZH.md) | 见正文的来源与范围 |
| [“有理二重对数主作用量 ⇒ 模性”的明确反例及边界](NAHM_COUNTEREXAMPLE_SCOPE_ZH.md) | 见正文的来源与范围 |
| [指定复杂分支的主值表达式、sector匹配与全阶投影（在研）](NAHM_SECTOR_SELECTION_ZH.md) | 见正文的来源与范围 |
| [任意圆分关系方向的正定 Nahm 实现与收敛整系数和](POSITIVE_NAHM_REALIZATION_ZH.md) | 见正文的来源与范围 |
| [约后模块的双边收敛解与连接接口（续稿）](QUANTUM_BILATERAL_JACKSON_ZH.md) | [审读](QUANTUM_BILATERAL_JACKSON_REVIEW_ZH.md) |
| [有限 determinant 评价之后：实际外幂连接及未消去的 rank-one 周期](QUANTUM_CONNECTION_MINORS_ZH.md) | [审读](QUANTUM_CONNECTION_MINORS_REVIEW_ZH.md) |
| [完整双 descendant 行列式：实际 hyperbolic rank-zero 评价](QUANTUM_DETERMINANT_SELBERG_ZH.md) | [审读](QUANTUM_DETERMINANT_SELBERG_REVIEW_ZH.md) |
| [整 μ 双解的椭圆丛唯一性与局部谱网格的解析插值障碍](QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_ZH.md) | [审读](QUANTUM_ENTIRE_DOUBLE_INTERPOLATION_REVIEW_ZH.md) |
| [多斜率一变量 Faddeev 积分：可和性与整数轮廓定理适用性核查](QUANTUM_INTEGRAL_LITERATURE_ZH.md) | 见正文的来源与范围 |
| [真实积分沿 μ→μ+Nτ 的非零不规则 C 扇区](QUANTUM_IRREGULAR_SECTOR_ZH.md) | [审读](QUANTUM_IRREGULAR_SECTOR_REVIEW_ZH.md) |
| [根单位CRT不能全局有理提升；固定平凡化中的局部全阶谱投影](QUANTUM_LOCAL_PROJECTORS_ZH.md) | [审读](QUANTUM_LOCAL_PROJECTORS_REVIEW_ZH.md) |
| [Mittag–Leffler 修正、完整双递推与实际边界标定](QUANTUM_MITTAG_LEFFLER_CONNECTION_ZH.md) | 见正文的来源与范围 |
| [同一量子积分的 q 级数块接口：收敛单侧块与实际残数障碍](QUANTUM_QSERIES_BLOCKS_ZH.md) | 见正文的来源与范围 |
| [固定有理关系的全局后果：真实径向极限与无界 Kummer 次数](QUANTUM_RADIAL_BRIDGE_ZH.md) | 见正文的来源与范围 |
| [实际积分与正规化的降一阶双 Ore 系统](QUANTUM_REDUCED_ORE_SYSTEM_ZH.md) | 见正文的来源与范围 |
| [满秩负 r 基准与目标 CRT 周期的根点 parity 连接](QUANTUM_ROOT_PARITY_CONNECTION_ZH.md) | [审读](QUANTUM_ROOT_PARITY_CONNECTION_REVIEW_ZH.md) |
| [负 r 满秩基准、descendant 的完整 Smith 因子与 regular 连接旗标](QUANTUM_ROOT_SMITH_FLAGS_ZH.md) | [审读](QUANTUM_ROOT_SMITH_FLAGS_REVIEW_ZH.md) |
| [有限模双配对的联合根单位边界：相容性、循环常数与Kummer界限](QUANTUM_ROOT_UNITY_PAIRING_ZH.md) | [审读](QUANTUM_ROOT_UNITY_PAIRING_REVIEW_ZH.md) |
| [原倾斜积分的边界标定与 theta 正规化连接缺口](QUANTUM_THETA_CONNECTION_ZH.md) | [审读](QUANTUM_THETA_CONNECTION_REVIEW_ZH.md) |
| [有理 b² 的准周期评价、倾斜轮廓修复及固定残数过滤](RATIONAL_INTEGRAL_EVALUATION_ZH.md) | 见正文的来源与范围 |
| [约化 descendant 模块：不可约性与局部斜率](REDUCED_QUANTUM_MODULE_ZH.md) | [审读](REDUCED_QUANTUM_MODULE_REVIEW_ZH.md) |
| [一次可验证的 theta / q-Borel 修复：得到收敛块，尚未得到原积分连接](THETA_REGULARIZATION_ZH.md) | [审读](THETA_REGULARIZATION_REVIEW_ZH.md) |
| [泛曲率与过滤周期 Kummer 类：独立审定](CURVATURE_KUMMER_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [单根过滤循环及素数赋值定理：独立审定](FILTERED_CYCLE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [有限 theta 配对的收敛、系数格与解析范围：独立审稿](FINITE_QUANTUM_THETA_ARITHMETIC_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [有限 theta 配对逐项双系统的独立审稿](FINITE_QUANTUM_THETA_DUAL_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [实际积分双递推与归一化报告：独立审定](MODULAR_DOUBLE_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [GSWZ v2 Corollary 1.10 的独立核验](NAHM_REALIZATION_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [两个一变量量子积分的独立审定](QUANTUM_INTEGRAL_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [Mittag–Leffler、连续双递推与降阶系统：独立审稿](QUANTUM_MITTAG_LEFFLER_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |

<a id="geometry-index"></a>

## 几何、残余矩阵与 Selberg

| 正文或专题 | 对应审读 |
|---|---|
| [半周期接口：保留原 period、系数矩阵满秩与同步 Selberg 主项](ANTIPERIODIC_RESIDUAL_INTERFACE_ZH.md) | 见正文的来源与范围 |
| [高极点的专用 binomial 归一化格：允许新增层而不提高全部 Lcm 次数](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_ZH.md) | [审读](GEOMETRIC_BINOMIAL_SPECIFIC_NORMALIZATION_REVIEW_ZH.md) |
| [完整单分母层的 exact-differential 消去与有限 Cartier 系数](GEOMETRIC_CARTIER_NEXT_REDUCTION_ZH.md) | 见正文的来源与范围 |
| [正几何族完整代数和的移动素数层、Frobenius 首系数与导子 kernel](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_ZH.md) | [审读](GEOMETRIC_COMPLETE_SUM_ARITHMETIC_REVIEW_ZH.md) |
| [正几何实现的共轭支配障碍](GEOMETRIC_DOMINATION_ZH.md) | 见正文的来源与范围 |
| [M4 首层端点的完整有限和及文献适用边界](GEOMETRIC_FIRST_LAYER_ENDPOINT_ZH.md) | [审读](GEOMETRIC_FIRST_LAYER_ENDPOINT_REVIEW_ZH.md) |
| [simple-pole 第一份分母：全 M 的确切 n-递推及一个完整单层窗口](GEOMETRIC_FIRST_LAYER_INCREMENT_ZH.md) | [审读](GEOMETRIC_FIRST_LAYER_INCREMENT_REVIEW_ZH.md) |
| [高极点归一化的统一 weight-two 格：无限移动素数反例](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_ZH.md) | [审读](GEOMETRIC_HIGH_POLE_WEIGHT_TWO_OBSTRUCTION_REVIEW_ZH.md) |
| [未归一化完整辅助数的大素数双层 profile 与 simple-pole Dwork 降阶](GEOMETRIC_LARGE_PRIME_PROFILE_ZH.md) | [审读](GEOMETRIC_LARGE_PRIME_PROFILE_REVIEW_ZH.md) |
| [全高极点族的统一分母改进：删除多余 L_t 与真实单层窗口](GEOMETRIC_PRIME_WINDOW_BOUND_ZH.md) | [审读](GEOMETRIC_PRIME_WINDOW_BOUND_REVIEW_ZH.md) |
| [简单极点 raw 辅助数：真实第二份素理想分母的极限](GEOMETRIC_SECOND_LAYER_DENSITY_ZH.md) | [审读](GEOMETRIC_SECOND_LAYER_DENSITY_REVIEW_ZH.md) |
| [简单极点族按真实共同 period 系数归一化的全素数 gcd](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_ZH.md) | [审读](GEOMETRIC_SIMPLE_POLE_NORMALIZATION_REVIEW_ZH.md) |
| [同一 p 的全部层：weighted p-ordering 精确模型与该修改的边界](RESIDUAL_ALL_LEVEL_GCD_ZH.md) | [审读](RESIDUAL_ALL_LEVEL_GCD_REVIEW_ZH.md) |
| [同一 2-adic Euler 极限的规范识别与非零极限](RESIDUAL_G2_IDENTIFICATION_ZH.md) | [审读](RESIDUAL_G2_IDENTIFICATION_REVIEW_ZH.md) |
| [完整 2-adic 矩阵条件数：Krawtchouk–Cauchy 因子与最终 determinant 赋值](RESIDUAL_MATRIX_DYADIC_SMITH_ZH.md) | [审读](RESIDUAL_MATRIX_DYADIC_SMITH_REVIEW_ZH.md) |
| [残余余子式的真实积分、Legendre 消去与 Selberg 主项](RESIDUAL_MINOR_SELBERG_ZH.md) | [审读](RESIDUAL_MINOR_SELBERG_REVIEW_ZH.md) |
| [同一固定 minor 的全奇素数预算：严格正下界](RESIDUAL_ODD_BUDGET_ZH.md) | [审读](RESIDUAL_ODD_BUDGET_REVIEW_ZH.md) |
| [Odd 第二层的一个全素数边缘 unit 子族](RESIDUAL_ODD_EDGE_UNIT_ZH.md) | [审读](RESIDUAL_ODD_EDGE_UNIT_REVIEW_ZH.md) |
| [Odd 第二层的超几何接口、精确退化因子与适用边界](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_ZH.md) | [审读](RESIDUAL_ODD_HYPERGEOMETRIC_BOUNDARY_REVIEW_ZH.md) |
| [奇素数的真实leading矩阵：Lucas首层与干净第二层的有限Gram模型](RESIDUAL_ODD_PRIME_BLOCK_MODEL_ZH.md) | [审读](RESIDUAL_ODD_PRIME_BLOCK_MODEL_REVIEW_ZH.md) |
| [真正求和后的 dyadic 内容与一个独立的 2-adic period](RESIDUAL_SUM_DYADIC_ZH.md) | [审读](RESIDUAL_SUM_DYADIC_REVIEW_ZH.md) |
| [真实 Catalan tail 的比例大素数赋值：额外内容的位置限制](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_ZH.md) | [审读](RESIDUAL_TRUE_TAIL_LARGE_PRIMES_REVIEW_ZH.md) |
| [真实 termwise gcd 的全素数上界：好前缀块避零与剩余求和消去](RESIDUAL_TRUE_TERMWISE_GCD_ZH.md) | [审读](RESIDUAL_TRUE_TERMWISE_GCD_REVIEW_ZH.md) |
| [真半周期 residual 与同步 Selberg 主项的独立严审](ANTIPERIODIC_RESIDUAL_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [单分母 Cartier 降阶的独立审稿](GEOMETRIC_CARTIER_NEXT_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |

<a id="other-index"></a>

## 跨实现、文献及其他方法

| 正文或专题 | 对应审读 |
|---|---|
| [该反对称量子乘积的模性异常：单个周期关系不能消去全部异常](ANTISYMMETRIC_MODULAR_ANOMALY_ZH.md) | 见正文的来源与范围 |
| [量子积分的算术曲率：实际计算、全环面结论与运输缺口](ARITHMETIC_CURVATURE_ZH.md) | 见正文的来源与范围 |
| [Burgos–Goswami 高阶算术交积：针对单嵌入桥梁的核查](ARITHMETIC_INTERSECTION_SCOPE_ZH.md) | 见正文的来源与范围 |
| [Hurwitz 导数与 Barnes 乘法刚性：全分母精确审查](BARNES_PERIOD_RIGIDITY_ZH.md) | 见正文的来源与范围 |
| [CM Bloch单符号与二次转移：文献核查及实际范数计算](CM_BLOCH_TRANSFER_ZH.md) | 见正文的来源与范围 |
| [允许低阶 log 依赖的二对数独立性：Viola–Zudilin 机制测试](CM_DILOGARITHM_EXTENSION_ZH.md) | [审读](CM_DILOGARITHM_EXTENSION_REVIEW_ZH.md) |
| [连续性为什么不能直接补成全局单位等变性](CONTINUITY_BOUNDARY_ZH.md) | 见正文的来源与范围 |
| [圆分方向的一变量收敛 Faddeev 积分：独立核验](CONVERGENT_STATE_INTEGRAL_ZH.md) | 见正文的来源与范围 |
| [最新 Catalan 机制审计与全圆分几何线性形式](CYCLOTOMIC_GEOMETRIC_FORMS_ZH.md) | 见正文的来源与范围 |
| [全参数非零性、最小角频率与本原边界投影](CYCLOTOMIC_GEOMETRY_NONVANISHING_PRIMITIVE_ZH.md) | 见正文的来源与范围 |
| [本原边界权重可以正化，但正化成本必须留在净量中](CYCLOTOMIC_GEOMETRY_POSITIVIZATION_ZH.md) | 见正文的来源与范围 |
| [无穷分母直极限：关系核、单位闭包与新素数极限的精确边界](DIRECT_LIMIT_ZH.md) | 见正文的来源与范围 |
| [2026 理想鼓形多面体：五项归约、全分母形变障碍与体积刚性边界](DRUM_DEFORMATION_ZH.md) | 见正文的来源与范围 |
| [单点关系、1-period 算法与 E-函数无穷远连接系数](E_OPERATOR_SCOPE_ZH.md) | 见正文的来源与范围 |
| [一手文献与实际阅读范围](E_OPERATOR_SOURCES.md) | 见正文的来源与范围 |
| [下一入口：有限 Mahler 差分系统的全分母障碍](FINITE_MAHLER_OBSTRUCTION_ZH.md) | 见正文的来源与范围 |
| [Gangl–Kontsevich 的 Morita 矩阵有限调节子：全文核查与直接推导](FINITE_REGULATOR_MORITA_ZH.md) | 见正文的来源与范围 |
| [单个有理角关系的函数方程与单值化传播：准确边界](FUNCTIONAL_PROPAGATION_ZH.md) | 见正文的来源与范围 |
| [固定圆分period的G函数连接：精确缩放反检与尚缺的算术不等式](GFUNCTION_PERIOD_CONNECTION_ZH.md) | [审读](GFUNCTION_PERIOD_CONNECTION_REVIEW_ZH.md) |
| [圆分完备化与量子径向下降：适用性审查](HABIRO_COMPLETION_SCOPE_ZH.md) | 见正文的来源与范围 |
| [实关系真正新增了什么：权重二 Hodge 分裂与有限处之间的缺失箭头](HODGE_BRIDGE_ZH.md) | 见正文的来源与范围 |
| [圆分路径的二维扩张与固定直线判据](../../proof/MAIN.md) | [预印本依赖与核读范围](../../proof/MAIN.md#sources)，待审 |
| [Mahler 零量刚性路线：全分母精确编码及正周期约束](MAHLER_RIGIDITY_ZH.md) | 见正文的来源与范围 |
| [多log Hermite–Padé商系统：函数满秩与共同单位处联合独立](MULTILOG_HERMITE_PADE_ZH.md) | [审读](MULTILOG_HERMITE_PADE_REVIEW_ZH.md) |
| [单个圆分纤维的分裂不能直接套用 normal-function / Ax–Schanuel 刚性](NORMAL_FUNCTION_LIMITS_ZH.md) | 见正文的来源与范围 |
| [多点多对数判据与圆分方向的收缩测试](POLYLOGARITHM_CONTRACTION_ZH.md) | [审读](POLYLOGARITHM_CONTRACTION_REVIEW_ZH.md) |
| [2024 年剪拼结构定理没有给出周期单射性](SCISSORS_2024_SCOPE_ZH.md) | 见正文的来源与范围 |
| [Barnes 特殊值报告独立审定](BARNES_INDEPENDENT_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [CM二次转移与Morita有限调节子：独立审定](CM_MORITA_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [全圆分三角形线性形式与最新 Catalan 机制的独立审稿](CYCLOTOMIC_GEOMETRY_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |
| [独立数学审稿：E / rapid-decay、有限 Mahler 与鼓形路线](NEW_ROUTES_REVIEW_ZH.md) | 补充或综合审读；范围依原文 |

<a id="code-evidence"></a>

## 可运行代码、证书及来源

程序与 JSON 只支持其记录的有限核验范围，不替代正文的全阶证明。依赖和运行版本见相应来源记录；会写结果的程序应在隔离副本运行。

R35 完整五状态脚本互有同目录依赖。仓库根目录可用本机约定的 Python 启动：

```powershell
py -3.12 -B research/structural-period/check_dense_five_state_transfer.py
py -3.12 -B research/structural-period/check_dense_zero_start_transfer.py
py -3.12 -B research/structural-period/check_dense_full_fundamental.py
```

上述有限 exact checks 的既有版本、输出及 SHA-256 见 [R35_SOURCE_PROVENANCE.json](R35_SOURCE_PROVENANCE.json)。本次整理复用该记录。

| 文件 | 角色 |
|---|---|
| [BROWN_ACTUAL_A1_CORANK_CERTIFICATE.json](BROWN_ACTUAL_A1_CORANK_CERTIFICATE.json) | 冻结证书或 QA 结果；证据边界依对应来源 |
| [BROWN_INDEPENDENT_M8_P41_A1_CERTIFICATE.py](BROWN_INDEPENDENT_M8_P41_A1_CERTIFICATE.py) | 有限精确核验程序；参数与依赖依对应正文／审读 |
| [certify_large_conductor_saddle.py](certify_large_conductor_saddle.py) | 有限精确核验程序；参数与依赖依对应正文／审读 |
| [check_dense_five_state_transfer.py](check_dense_five_state_transfer.py) | 有限精确核验程序；参数与依赖依对应正文／审读 |
| [check_dense_full_fundamental.py](check_dense_full_fundamental.py) | 有限精确核验程序；参数与依赖依对应正文／审读 |
| [check_dense_telescoper_rank.py](check_dense_telescoper_rank.py) | 有限精确核验程序；参数与依赖依对应正文／审读 |
| [check_dense_zero_start_transfer.py](check_dense_zero_start_transfer.py) | 有限精确核验程序；参数与依赖依对应正文／审读 |
| [MANIFEST.sha256](MANIFEST.sha256) | 辅助证据；用途依来源记录 |
| [R26_SOURCE_PROVENANCE.json](R26_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R27_SOURCE_PROVENANCE.json](R27_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R28_SOURCE_PROVENANCE.json](R28_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R29_SOURCE_PROVENANCE.json](R29_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R30_SOURCE_PROVENANCE.json](R30_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R31_SOURCE_PROVENANCE.json](R31_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R32_SOURCE_PROVENANCE.json](R32_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R33_SOURCE_PROVENANCE.json](R33_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R34_SOURCE_PROVENANCE.json](R34_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R35_SOURCE_PROVENANCE.json](R35_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |
| [R36_SOURCE_PROVENANCE.json](R36_SOURCE_PROVENANCE.json) | 审定源、阅读版或程序的来源指纹；范围依清单 |

## 后续原稿与研究包

下列新增材料保留远端原路径、正文、审读和证书；本次同步没有重写其字节或重新审定数学。包内早期 checkpoint、有限核验与完整证明以各包的阅读说明区分。

| 后续根目录材料 | 入口 |
|---|---|
| H 的实际卷积分母：素数幂、合法整数证书与四行方案的停点 | [ACTUAL_CONVOLUTION_PRIME_PROFILE_ZH.md](ACTUAL_CONVOLUTION_PRIME_PROFILE_ZH.md) |
| 固定 Rodrigues 边界核与局部消去的独立复核 | [BOUNDARY_CANCELLATION_IDENTITY_AUDIT_ZH.md](BOUNDARY_CANCELLATION_IDENTITY_AUDIT_ZH.md) |
| BOUNDARY_KERNEL_PROVENANCE.json | [BOUNDARY_KERNEL_PROVENANCE.json](BOUNDARY_KERNEL_PROVENANCE.json) |
| CDT §13 / Appendix A.5：Q 算术性与分支消去的首个下降检验 | [CDT_Q_BRANCH_DESCENT_CHECK_ZH.md](CDT_Q_BRANCH_DESCENT_CHECK_ZH.md) |
| check_completion_examples.py | [check_completion_examples.py](check_completion_examples.py) |
| check_completion_examples.txt | [check_completion_examples.txt](check_completion_examples.txt) |
| 原四行系统的单 p 分母：精确 Bernoulli 与有限周期表达 | [FINITE_BERNOULLI_FIRST_LAYER_ZH.md](FINITE_BERNOULLI_FIRST_LAYER_ZH.md) |
| 原题与当前 auxiliary route 的逻辑审计 | [FOUNDATIONAL_ROUTE_AUDIT_ZH.md](FOUNDATIONAL_ROUTE_AUDIT_ZH.md) |
| Kawashima v1：形式判据的原式核对与可直接使用的更正版 | [KAWASHIMA_FORMAL_SOURCE_CHECK_ZH.md](KAWASHIMA_FORMAL_SOURCE_CHECK_ZH.md) |
| 正性实现路线检验：双曲流形与 Mahler measure | [POSITIVE_REALIZATION_ROUTE_TESTS_ZH.md](POSITIVE_REALIZATION_ROUTE_TESTS_ZH.md) |
| 同时逼近向量的 projective content：首个形式检验 | [PROJECTIVE_CONTENT_FIRST_TEST_ZH.md](PROJECTIVE_CONTENT_FIRST_TEST_ZH.md) |
| 有理 germ 与实际卷积分母的独立复核 | [RATIONAL_GERM_ARITHMETIC_INDEPENDENT_REVIEW_ZH.md](RATIONAL_GERM_ARITHMETIC_INDEPENDENT_REVIEW_ZH.md) |
| 把根单位放在目标点：一个真正 Q-germ 的分支检验 | [RATIONAL_GERM_CYCLOTOMIC_LOG_TEST_ZH.md](RATIONAL_GERM_CYCLOTOMIC_LOG_TEST_ZH.md) |
| 有理插值与单素数分母层的独立复核 | [RATIONAL_INTERPOLATION_BERNOULLI_REVIEW_ZH.md](RATIONAL_INTERPOLATION_BERNOULLI_REVIEW_ZH.md) |
| 圆分点有理插值：分支可修复，次数下降不保留四行预算 | [RATIONAL_INTERPOLATION_FIRST_TEST_ZH.md](RATIONAL_INTERPOLATION_FIRST_TEST_ZH.md) |
| 固定 Rodrigues 族的真实边界核：单点留数消去与未消失的端点单值化差 | [RODRIGUES_BOUNDARY_KERNEL_AND_CANCELLATION_ZH.md](RODRIGUES_BOUNDARY_KERNEL_AND_CANCELLATION_ZH.md) |
| 有理 Rodrigues 完成族的独立数学复核 | [RODRIGUES_COMPLETION_INDEPENDENT_REVIEW_ZH.md](RODRIGUES_COMPLETION_INDEPENDENT_REVIEW_ZH.md) |
| RODRIGUES_RATIONAL_COMPLETION_PROVENANCE.json | [RODRIGUES_RATIONAL_COMPLETION_PROVENANCE.json](RODRIGUES_RATIONAL_COMPLETION_PROVENANCE.json) |
| 原 Q-germ 的 Rodrigues 转移：有理有限增广、真实 minor 证书与完整费用 | [RODRIGUES_RATIONAL_COMPLETION_TEST_ZH.md](RODRIGUES_RATIONAL_COMPLETION_TEST_ZH.md) |

### 按方法查研究包

每个目录入口继续指向原正文、审读、来源及复算命令。以下覆盖全部研究包；日期标识只用于来源定位。

#### 原 Rodrigues、实际内容与素数带

| 研究包 | 阅读与证据入口 |
|---|---|
| `actual-projection-dynamics`（17 文件） | [实际 Rodrigues 投影动力学](actual-projection-dynamics/README.md)；[PROVENANCE.json](actual-projection-dynamics/PROVENANCE.json)；[SOURCE_MANIFEST.json](actual-projection-dynamics/SOURCE_MANIFEST.json)；[SHA256SUMS](actual-projection-dynamics/SHA256SUMS) |
| `adaptive-two-row`（13 文件） | [原两行自适应内容研究](adaptive-two-row/README.md)；[PROVENANCE.json](adaptive-two-row/PROVENANCE.json)；[SHA256SUMS](adaptive-two-row/SHA256SUMS) |
| `bounded-row-content`（21 文件） | [原有界行的实际移动素数内容](bounded-row-content/README.md)；[PROVENANCE.json](bounded-row-content/PROVENANCE.json)；[SHA256SUMS](bounded-row-content/SHA256SUMS) |
| `jacobi-tail-arithmetic`（10 文件） | [Moving Jacobi-tail research package](jacobi-tail-arithmetic/README.md)；[PROVENANCE.json](jacobi-tail-arithmetic/PROVENANCE.json)；[SHA256SUMS](jacobi-tail-arithmetic/SHA256SUMS) |
| `moving-tail-zero-counts`（17 文件） | [A proved average bound for actual upper-half Jacobi tails](moving-tail-zero-counts/README.md)；[PROVENANCE.json](moving-tail-zero-counts/PROVENANCE.json)；[SHA256SUMS](moving-tail-zero-counts/SHA256SUMS) |
| `scalar-content-recurrence`（7 文件） | [原 Rodrigues 标量内容与 Casoratian](scalar-content-recurrence/README.md)；[PROVENANCE.json](scalar-content-recurrence/PROVENANCE.json)；[SHA256SUMS](scalar-content-recurrence/SHA256SUMS) |
| `second-prime-band`（20 文件） | [Actual second-prime-band denominator differences](second-prime-band/README.md)；[PROVENANCE.json](second-prime-band/PROVENANCE.json)；[SHA256SUMS](second-prime-band/SHA256SUMS) |
| `third-prime-band-20261003` | [正文、审读与复算](third-prime-band-20261003/README.md)；[SOURCE_PROVENANCE.json](third-prime-band-20261003/SOURCE_PROVENANCE.json) |
| `normalizer-cancellation-20261003` | [正文、审读与复算](normalizer-cancellation-20261003/README.md) |
| `normalization-invariant-20261003` | [正文、审读与复算](normalization-invariant-20261003/README.md) |
| `actual-seed-height-20261003` | [正文、审读与复算](actual-seed-height-20261003/README.md) |
| `diagonal-prime-coupling-20261003` | [正文、审读与复算](diagonal-prime-coupling-20261003/README.md) |
| `seed-newton-nonvanishing-20261003` | [正文、审读与复算](seed-newton-nonvanishing-20261003/README.md) |

#### 原域 Mellin 与正矩阵

| 研究包 | 阅读与证据入口 |
|---|---|
| `bezout-mellin-schur-20261003` | [正文、审读与复算](bezout-mellin-schur-20261003/README.md) |
| `bezout-mellin-20261018` | [同商全阶余项、临界分母接口、全处耦合及精确核验](../routes/bezout-mellin-20261018/REPORT_ZH.md) |
| `mellin-upper-half-recursion-20261003` | [正文、审读与复算](mellin-upper-half-recursion-20261003/README.md) |
| `mellin-compression-boundary-20261003` | [正文、审读与复算](mellin-compression-boundary-20261003/README.md) |
| `positive-schur-phase-front`（13 文件） | [实际 relative-Gram 相变与保正的 Schur 多尺度归约](positive-schur-phase-front/ACTUAL_PHASE_FRONT_AND_POSITIVE_SCHUR_MULTISCALE_ZH.md)；[PROVENANCE.json](positive-schur-phase-front/PROVENANCE.json)；[AUDIT_PROVENANCE.json](positive-schur-phase-front/AUDIT_PROVENANCE.json)；[SHA256SUMS](positive-schur-phase-front/SHA256SUMS) |
| `vector-determinant`（10 文件） | [移动单极点 Hankel 的统一不定性，以及 Bezout 正矩回到同一 τ 的显式输入](vector-determinant/MOVING_POLE_HANKEL_AND_BEZOUT_RETURN_ZH.md)；[PROVENANCE.json](vector-determinant/PROVENANCE.json)；[AUDIT_PROVENANCE.json](vector-determinant/AUDIT_PROVENANCE.json) |
| `hankel-transfer`（5 文件） | [Fauzan 正矩与全素数泛函的固定方向迁移检验](hankel-transfer/FAUZAN_HANKEL_TRANSFER_TEST_ZH.md)；[SOURCE_MANIFEST.json](hankel-transfer/SOURCE_MANIFEST.json) |

#### 全局运输、source 与局部 leading coefficient

| 研究包 | 阅读与证据入口 |
|---|---|
| `global-transport-20261002` | [正文、审读与复算](global-transport-20261002/README.md)；[SOURCE_PROVENANCE.json](global-transport-20261002/SOURCE_PROVENANCE.json) |
| `source-orbit-20261003` | [正文、审读与复算](source-orbit-20261003/README.md)；[SOURCE_PROVENANCE.json](source-orbit-20261003/SOURCE_PROVENANCE.json) |
| `target-observability-20261003` | [正文、审读与复算](target-observability-20261003/README.md)；[SOURCE_PROVENANCE.json](target-observability-20261003/SOURCE_PROVENANCE.json) |
| `leading-coefficient-cotangent-20261002` | [正文、审读与复算](leading-coefficient-cotangent-20261002/README.md)；[SOURCE_PROVENANCE.json](leading-coefficient-cotangent-20261002/SOURCE_PROVENANCE.json) |
| `even-single-odd-prime-20261002` | [正文、审读与复算](even-single-odd-prime-20261002/README.md)；[SOURCE_PROVENANCE.json](even-single-odd-prime-20261002/SOURCE_PROVENANCE.json) |
| `two-prime-rectangular-20261002` | [正文、审读与复算](two-prime-rectangular-20261002/README.md)；[SOURCE_PROVENANCE.json](two-prime-rectangular-20261002/SOURCE_PROVENANCE.json) |
| `local-regularity-20261002` | [完整源块的二次覆盖局部正则性及审读范围](local-regularity-20261002/README.md)；[发布来源](local-regularity-20261002/PUBLICATION_PROVENANCE.json) |
| `pearson-fixed-system`（13 文件） | [原实际有理族的 Pearson 残数与固定维参数转移](pearson-fixed-system/ACTUAL_PEARSON_SOURCES_AND_FIXED_PARAMETER_SYSTEM_ZH.md)；[PROVENANCE.json](pearson-fixed-system/PROVENANCE.json)；[AUDIT_PROVENANCE.json](pearson-fixed-system/AUDIT_PROVENANCE.json)；[SHA256SUMS](pearson-fixed-system/SHA256SUMS) |
| `periodic-functional`（5 文件） | [周期向量泛函：精确 translation 修复、全素数标签与最终单变量返回](periodic-functional/PERIODIC_VECTOR_FUNCTIONAL_AND_RETURN_LEMMA_ZH.md)；[PROVENANCE.json](periodic-functional/PROVENANCE.json) |
| `periodic-square-seed`（13 文件） | [原周期系数的平方阶乘种子与实际有理泛函的精确差分返回](periodic-square-seed/PERIODIC_SQUARE_FACTORIAL_SEED_AND_EXACT_SHIFT_REDUCTION_ZH.md)；[PROVENANCE.json](periodic-square-seed/PROVENANCE.json)；[AUDIT_PROVENANCE.json](periodic-square-seed/AUDIT_PROVENANCE.json)；[SHA256SUMS](periodic-square-seed/SHA256SUMS) |

#### 新有理完成族、signed 核与投影

| 研究包 | 阅读与证据入口 |
|---|---|
| `affine-transfer`（3 文件） | [同一 Rodrigues 余项的全阶 n 连接：一次后向矩阵、单链幂零因子与 recessive 判据](affine-transfer/AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md)；[PROVENANCE.json](affine-transfer/PROVENANCE.json) |
| `rh-interface`（2 文件） | [固定完成族的星形轮廓 Riemann–Hilbert 首测](rh-interface/STAR_RH_NORMALITY_DRAFT_ZH.md) |
| `ray-sheet-research`（30 文件） | [Ray germs, pullback tests and sheet access: research status](ray-sheet-research/README.md) |
| `all-embedding-rate-bound`（13 文件） | [全嵌入的实际上率与当前 total-variation 证书的严格边界](all-embedding-rate-bound/ALL_EMBEDDING_UPPER_RATE_AND_TV_CERTIFICATE_OBSTRUCTION_ZH.md)；[PROVENANCE.json](all-embedding-rate-bound/PROVENANCE.json)；[AUDIT_PROVENANCE.json](all-embedding-rate-bound/AUDIT_PROVENANCE.json)；[SHA256SUMS](all-embedding-rate-bound/SHA256SUMS) |
| `signed-dominance-recurrence`（16 文件） | [Actual signed 节点主导区与精确 displacement 递推](signed-dominance-recurrence/SIGNED_NODE_DOMINANCE_AND_EXACT_DISPLACEMENT_RECURRENCE_ZH.md)；[PROVENANCE.json](signed-dominance-recurrence/PROVENANCE.json)；[AUDIT_PROVENANCE.json](signed-dominance-recurrence/AUDIT_PROVENANCE.json)；[SHA256SUMS](signed-dominance-recurrence/SHA256SUMS) |
| `signed-loewner-structure`（13 文件） | [实际 signed determinant 的 Loewner 结构与半秩相消账目](signed-loewner-structure/ACTUAL_SIGNED_LOEWNER_AND_HALF_RANK_CANCELLATION_ZH.md)；[PROVENANCE.json](signed-loewner-structure/PROVENANCE.json)；[AUDIT_PROVENANCE.json](signed-loewner-structure/AUDIT_PROVENANCE.json)；[SHA256SUMS](signed-loewner-structure/SHA256SUMS) |
| `inner-node-scattering`（13 文件） | [Bezout scattering 核与付费的内部负节点归约](inner-node-scattering/BEZOUT_SCATTERING_AND_PAID_INNER_NODE_REDUCTION_ZH.md)；[PROVENANCE.json](inner-node-scattering/PROVENANCE.json)；[AUDIT_PROVENANCE.json](inner-node-scattering/AUDIT_PROVENANCE.json)；[SHA256SUMS](inner-node-scattering/SHA256SUMS) |
| `unit-directional-projection`（9 文件） | [固定有理方向的单位各向异性投影](unit-directional-projection/UNIT_ANISOTROPIC_DIRECTIONAL_PROJECTION_ZH.md)；[AUDIT_PROVENANCE.json](unit-directional-projection/AUDIT_PROVENANCE.json) |

#### Hermite、导子与旧路线迁移

| 研究包 | 阅读与证据入口 |
|---|---|
| `good-prime-actual-content`（9 文件） | [实际常数矩阵的平方节点内容与完整全局预算](good-prime-actual-content/ACTUAL_SQUARE_BASIS_CONTENT_AND_GLOBAL_BUDGET_ZH.md)；[PROVENANCE.json](good-prime-actual-content/PROVENANCE.json)；[AUDIT_PROVENANCE.json](good-prime-actual-content/AUDIT_PROVENANCE.json) |
| `hermite-padic`（8 文件） | [Hermite L₂ 矩的有限处：兼容分布、一阶损失、统一坏素数 clearing 与真实 pole 边界](hermite-padic/PADIC_HERMITE_MOMENTS_CONTENT_AND_POLE_BOUNDARY_ZH.md)；[PROVENANCE.json](hermite-padic/PROVENANCE.json)；[AUDIT_PROVENANCE.json](hermite-padic/AUDIT_PROVENANCE.json) |
| `hermite-weighted-poles`（5 文件） | [奇周期 L₂ 的 Hermite-compatible 平方极点泛函与付费增长次数正定化](hermite-weighted-poles/HERMITE_COMPATIBLE_POLES_AND_PAID_GRAM_POSITIVITY_ZH.md)；[PROVENANCE.json](hermite-weighted-poles/PROVENANCE.json) |
| `mixed-conductor-pole-core`（10 文件） | [Mixed conductor 的精确 support 与实际常数矩阵的局部归约](mixed-conductor-pole-core/MIXED_CONDUCTOR_SUPPORT_AND_ACTUAL_CONSTANT_CORE_ZH.md)；[PROVENANCE.json](mixed-conductor-pole-core/PROVENANCE.json)；[AUDIT_PROVENANCE.json](mixed-conductor-pole-core/AUDIT_PROVENANCE.json) |
| `pure-conductor-pole-bridge`（10 文件） | [Pure conductor 的可去 pole assignment 与实际常数矩阵的局部 clearing](pure-conductor-pole-bridge/PURE_CONDUCTOR_POLE_ASSIGNMENT_AND_CONSTANT_CLEARING_ZH.md)；[PROVENANCE.json](pure-conductor-pole-bridge/PROVENANCE.json)；[AUDIT_PROVENANCE.json](pure-conductor-pole-bridge/AUDIT_PROVENANCE.json) |
| `old-route-retests`（9 文件） | [回到原单关系之后：旧 Legendre、分母理想与算术 holonomy 的实际重测](old-route-retests/OLD_ROUTE_RETESTS_MINIMAL_RELATION_ZH.md)；[PROVENANCE.json](old-route-retests/PROVENANCE.json)；[AUDIT_PROVENANCE.json](old-route-retests/AUDIT_PROVENANCE.json) |

#### 复核程序与常数证书

| 研究包 | 阅读与证据入口 |
|---|---|
| `checks`（7 文件） | [balanced_finite_part.py](checks/balanced_finite_part.py)；[balanced_finite_part_output.txt](checks/balanced_finite_part_output.txt) |
| `cyclotomic-geometry-qa`（8 文件） | [一手来源版本](cyclotomic-geometry-qa/SOURCES.md) |
| `eisenstein-cocycle-qa`（4 文件） | [blind_M5_r3_certificates.json](eisenstein-cocycle-qa/blind_M5_r3_certificates.json)；[blind_M5_r3_validation.json](eisenstein-cocycle-qa/blind_M5_r3_validation.json)；[euclidean_bernoulli.py](eisenstein-cocycle-qa/euclidean_bernoulli.py)；[symbolic_blind.py](eisenstein-cocycle-qa/symbolic_blind.py) |
| `primitive-weight-qa`（5 文件） | [check_coefficients.py](primitive-weight-qa/check_coefficients.py)；[check_truncated_log.py](primitive-weight-qa/check_truncated_log.py)；[coefficient_checks.json](primitive-weight-qa/coefficient_checks.json)；[grid_checks.json](primitive-weight-qa/grid_checks.json)；[truncated_log_checks.json](primitive-weight-qa/truncated_log_checks.json) |
| `residual-minor-constants`（10 文件） | [budget_constant_certificate.json](residual-minor-constants/budget_constant_certificate.json)；[constant_certificates.json](residual-minor-constants/constant_certificates.json)；[fixed_constants.json](residual-minor-constants/fixed_constants.json)；[matrix_dyadic_constant_certificate.json](residual-minor-constants/matrix_dyadic_constant_certificate.json)；[true_gcd_constant_certificate.json](residual-minor-constants/true_gcd_constant_certificate.json)；[verify_budget_constant.py](residual-minor-constants/verify_budget_constant.py)；[verify_constants.py](residual-minor-constants/verify_constants.py)；[verify_fixed_constants.py](residual-minor-constants/verify_fixed_constants.py)；[verify_matrix_dyadic_constant.py](residual-minor-constants/verify_matrix_dyadic_constant.py)；[verify_true_gcd_constant.py](residual-minor-constants/verify_true_gcd_constant.py) |

## 阶段说明的历史定位

目录曾追加的阶段说明已移至[历史页](../../history/docs/structural-period-stage-notes-2026-10-03.md)。旧链接保留如下；其中开放状态以当前地图为准。

<a id="原完整分母规范化约消与目标可观测性"></a>

- [历史：原完整分母、规范化约消与目标可观测性](../../history/docs/structural-period-stage-notes-2026-10-03.md#原完整分母规范化约消与目标可观测性)

<a id="同一-rodrigues-系数对的归一化不变量2026-10-03"></a>

- [历史：同一 Rodrigues 系数对的归一化不变量（2026-10-03）](../../history/docs/structural-period-stage-notes-2026-10-03.md#同一-rodrigues-系数对的归一化不变量2026-10-03)

<a id="原尾和的实际初值两层同余与指数高度2026-10-03"></a>

- [历史：原尾和的实际初值、两层同余与指数高度（2026-10-03）](../../history/docs/structural-period-stage-notes-2026-10-03.md#原尾和的实际初值两层同余与指数高度2026-10-03)

<a id="原斜线共同整数与已补齐的外插非零性2026-10-03"></a>

- [历史：原斜线共同整数与已补齐的外插非零性（2026-10-03）](../../history/docs/structural-period-stage-notes-2026-10-03.md#原斜线共同整数与已补齐的外插非零性2026-10-03)

<a id="原域-bézoutmellin-的边界-schur-证书2026-10-03"></a>

- [历史：原域 Bézout–Mellin 的边界 Schur 证书（2026-10-03）](../../history/docs/structural-period-stage-notes-2026-10-03.md#原域-bézoutmellin-的边界-schur-证书2026-10-03)

<a id="上述-mellin-解析率的既有强结果与本批定位补充"></a>

- [历史：上述 Mellin 解析率的既有强结果与本批定位补充](../../history/docs/structural-period-stage-notes-2026-10-03.md#上述-mellin-解析率的既有强结果与本批定位补充)

<a id="原-mellin-上半素数带的真实两层递归2026-10-03"></a>

- [历史：原 Mellin 上半素数带的真实两层递归（2026-10-03）](../../history/docs/structural-period-stage-notes-2026-10-03.md#原-mellin-上半素数带的真实两层递归2026-10-03)

<a id="原-m-step-权的平方压缩边界与参考逆分母2026-10-03"></a>

- [历史：原 M-step 权的平方压缩边界与参考逆分母（2026-10-03）](../../history/docs/structural-period-stage-notes-2026-10-03.md#原-m-step-权的平方压缩边界与参考逆分母2026-10-03)
