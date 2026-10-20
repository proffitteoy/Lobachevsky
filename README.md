# Milnor 猜想：Lobachevsky 函数有理点值

**主猜想尚未证明。** 本仓库研究全部有理角值的预期有理线性关系。分母固定目标数族，逼近阶数控制辅助构造；当前进度按方法组织。

整理：2026-10-20；接入基线 `86d2fc3`（本地已合入 PR #4）。本次整合十条路线的13个压缩包、8份单独报告及已拉取PR；完成来源／恢复核验和5项经代码审查的精确复算。主猜想仍未证明。从下表选择当前对象和完整正文。

## 从这里阅读

| 要了解什么 | 阅读入口 |
|---|---|
| 猜想的定义、系数域和出处 | [问题说明](docs/problem.md) |
| 一篇连续的条件性证明 | [主证明 MAIN](proof/MAIN.md) → [原主线缺口 BLOCKER](proof/BLOCKER.md) |
| 现在完成了什么、还差什么 | [当前状态](research/status.md) |
| 各种方法的关系与取舍 | [方法总览](research/methods-overview.md) |
| 接下来需要证明的具体命题 | [推进接口](docs/research-main-direction-action.md) |
| 各方法的对象、已证输入与限制 | [当前证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |
| 新增本地成果与完整正文 | [按对象阅读](research/structural-period/README.md#ten-routes-current) · [本批接入与证据边界](history/docs/ten-route-intake-2026-10-20.md) |

本批同时接入已拉取 PR #4、Rodrigues 每阶基、饱和负 Smith、自然矩阵非零／相位、体积相对范数、Source 完整新稿、一重 LCM moving Hankel、全源正凸滤波、加法高度与 p 进检测。[本批接入与核验](history/docs/ten-route-intake-2026-10-20.md)区分完整证据、交流稿及线路⑥未提供的最终认证附件。

## 当前推进对象

| 对象 | 已补齐的输入 | 真正剩余的任务 |
|---|---|---|
| [原 Rodrigues 完整和](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 每阶原完整和的有理基、最小域稳定、首活跃指标限制；首带联合约消账本 | 同一无限稀疏子列的完整分母净量；有限扫描不排除该子列 |
| [原域 Bézout–Mellin 商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | PR #4：同商全阶 Schur 余项、临界 $n\log n$ 门槛、全有限处边界求和及位移秩 | 同一原商真实分母的临界子列上界；后续正匹配交流稿缺新附件 |
| [饱和有理内部新商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 全阶负 Smith 主项、完整二次账本、实际边界共同理想；N12必要抵扣约6274.166462 | 同商充分约消；新半周期候选缺九份程序／日志，不当作已复现定理 |
| [全局 transport 与 source](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整新稿给双探针、整数返回、21行独立性与两列LCM；数值完成仅有稿件报告 | 补齐最终认证附件，取得全局好纤维和同一映射严格 CDT 预算 |
| [完整 Schur／Jacobi 算术](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 新族完整分母上界、真实共同因子、统一理想与 tensor 原商无截断精算 | 同一可能关系方向的充分约消；当前完整上界仍未达到各自解析门槛 |
| [共同周期与 moving 辅助数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | 一重LCM实际首Hankel的无限非零、完整Padé极点包相消、无二次移动权重费用 | 同一首Hankel的严格负全共轭率；trace零与统一绝对值容量不足 |
| [N12 周期对齐行列式](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 真实分母下界48/13及绝对值方法限制；新增原首块相位分解与全阶围道上界 | 同一有符号对象的相位收益和完整负预算，不能拼接不同测试方向 |
| [一般自然周期矩阵](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 一般N、每个固定非零有理方向的充分大阶非零；完整局部更新与相位输入 | 同一无限子列的真实全处费用与相位衰减；有限区间不提供渐近率 |
| [密集零点／半周期整体导数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel) | 同一原周期身份、全处局部界及明确参数下无限非零子列；两类现有平方证书均有障碍 | 本族更强解析界或真实局部内容；不把既有证书限制外推为所有构造失败 |
| [Legendre 子空间压缩与穿孔插值](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 同域平方根／单位、奇素数整除、完整纤维常数；真实非零相对范数收缩 | 全部基域嵌入的绝对整数范数收益；相对范数小不等于绝对范数小 |
| [全源正凸滤波](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#source-filter) | 一般N全源指数逼近、全部嵌入收敛和最终非零；相邻短差与真实局部约消 | 同一实际分母率严格小于本族解析率 |
| [加法滤波与移动高度](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#additive-height) | 非零代数整数与指定小量；权高度降为对数费用；半圆单位节点保留原周期 | 全部共轭范数预算，或未归一化非零小量与指定特殊化单射 |
| [Stieltjes／p进检测](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#stieltjes-padic) | 完备正性证书、列明圆分塔局部单射、三次幂三阶检测 | 全方向搜索终止，或复周期关系强制标准截面的所需局部整性 |

这些方法共享目标，各有自己的代数对象、适用范围和验收量。dense、Euler、Brown、Hankel、量子及其他方法继续保留在[方法总览](research/methods-overview.md)；尚无替代构造接通完整整数矛盾。MAIN 继续保持有理约化 → 原 Rodrigues 完整和 → 整数范数的条件链。

## 查证据与历史

[本批接入与核验](history/docs/ten-route-intake-2026-10-20.md)覆盖13包、8份单独输入、已拉取PR和首轮Smith固定提交；正文、来源与84份完整阅读版由11个对象导引定位。

[结构研究目录](research/structural-period/README.md)按方法列出正文、审读、程序和证书；[本地新增整理](history/docs/local-research-organization-2026-10-18.md)列明52份原件、9份完整阅读版及结果版本边界；[2026-10-09 两轮接入](history/docs/schur-hankel-two-intake-2026-10-09.md)说明26项覆盖、全文和从零重建；[此前三轮接入](history/docs/general-three-intake-2026-10-07.md)说明29项覆盖、复算、来源、无 ZIP 恢复及重复输入退役；[source 三轮接入](history/docs/source-three-intake-2026-10-06.md)说明前置依赖、719项精确检查、数值范围与重复容器退役；[核格与块递推接入](history/docs/kernel-lattice-intake-2026-10-05.md)、[条带与 CRT 接入](history/docs/strip-reduction-intake-2026-10-05.md)、[核心算术接入](history/docs/core-arithmetic-intake-2026-10-05.md)、[精算接入记录](history/docs/continuation-intake-2026-10-05.md)与[此前五路线接入](history/docs/five-routes-intake-2026-10-05.md)说明原件、依赖、复算布局及重复容器退役；[五包接入记录](history/docs/auxiliary-period-intake-2026-10-04.md)、[方法融合核验记录](history/docs/method-fusion-intake-2026-10-04.md)和[source 与耦合接入记录](history/docs/source-coupling-intake-2026-10-04.md)说明各批证据范围；[实验入口](experiments/README.md)说明复算布局及范围；[文献目录](literature/README.md)记录出处与实际审读范围。

逐轮过程与过期接口见[历史导航](archive/README.md)和[阶段记录](history/README.md)。用户原稿保存在[猜想命题](猜想命题.md)，维护规则见 [AGENT.md](AGENT.md)。
