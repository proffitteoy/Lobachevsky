# Milnor 猜想：Lobachevsky 函数有理点值

**主猜想尚未证明。** 本仓库研究全部有理角值的预期有理线性关系。分母固定目标数族，逼近阶数控制辅助构造；当前进度按方法组织。

整理日期：2026-10-18；本地研究基线 `659c368`。source、自然矩阵／密集零点与体积路线的新增成果已统一整理；沿用已有本地运行结果，本次未复跑科学程序。主猜想仍未证明。从下表选择当前对象和完整正文。

## 从这里阅读

| 要了解什么 | 阅读入口 |
|---|---|
| 猜想的定义、系数域和出处 | [问题说明](docs/problem.md) |
| 一篇连续的条件性证明 | [主证明 MAIN](proof/MAIN.md) → [原主线缺口 BLOCKER](proof/BLOCKER.md) |
| 现在完成了什么、还差什么 | [当前状态](research/status.md) |
| 各种方法的关系与取舍 | [方法总览](research/methods-overview.md) |
| 接下来需要证明的具体命题 | [推进接口](docs/research-main-direction-action.md) |
| 各方法的对象、已证输入与限制 | [当前证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |
| 新增本地成果与完整正文 | [按对象阅读](research/structural-period/README.md#local-results-20261018) · [整理记录与证据边界](history/docs/local-research-organization-2026-10-18.md) |

新增材料按 source、自然矩阵／密集零点和体积分路阅读：N12 的真实分母下界推进到 $48/13$，逐项逐点绝对值方法仍有至少 $1/39$ 的净正费用；体积子族已整化，完整全共轭估计仍缺。[此前 source 返回与完整 B 配对](history/docs/source-three-intake-2026-10-06.md)等输入继续有效，各方法使用自己的数学对象和费用。

## 当前推进对象

| 对象 | 已补齐的输入 | 真正剩余的任务 |
|---|---|---|
| [原 Rodrigues 完整和](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 实际初值与最终非零、首活跃带稀疏限制；N=12 获胜子列的带内一重／二重约消质量门槛 | 同一无限子列的选择性平方约消与全部分母成本；有限六阶不排除无限子列 |
| [原域 Bézout–Mellin 商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同商强 Schur 界；固定原商 cutoff 外全部新素数的真实成本及局部边界耦合判据 | 全阶真实 scalar 分母与充分共同理想约消，保留全部新素数 |
| [饱和有理内部新商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 同商双变量界、质量必要条件、整数条带与行替换；饱和核边界理想、块递推及固定 n=1 完整账本 | 同一无限子列充分约消；两质量通道须合计支付明确二次门槛，固定净证书仍大于1 |
| [全局 transport 与 source](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整返回与 B 有限部公式；相位回代扩展两家族，原点修复限制、145阶探针递推和指定半整数交织 | 一般原方向的配对与认证、微分分离、合法整数 word 与 CDT 全费用；92维运输未完成 |
| [完整 Schur／Jacobi 算术](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 新族完整分母上界、真实共同因子、统一理想与 tensor 原商无截断精算 | 同一可能关系方向的充分约消；当前完整上界仍未达到各自解析门槛 |
| [共同周期与 moving 辅助数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | Apéry 共同源、Wronskian／trace 独立性、低 type logs、真实非零 x-Hankel | 真正依赖原关系的全局单值覆盖及解析收益，连同全部算术与能量费用 |
| [N12 周期对齐行列式](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 任意阶局部块非零；真实分母下界 $48/13$；整个逐项绝对值核方法的限制 | 须利用实际相位抵消或改变辅助构造，并证明同一对象的完整负预算 |
| [一般自然周期矩阵](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 首活跃指标、完整局部环 Schur 更新与核逃逸；持续一维核平方定律、真实二重约消及二次必要门槛 | 一般分母的同一无限子列完整费用；核维数条件和有限检查不提供渐近频率 |
| [密集零点／半周期整体导数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#dense-zero-hankel) | 同一原周期身份、全处局部界及明确参数下无限非零子列；两类现有平方证书均有障碍 | 本族更强解析界或真实局部内容；不把既有证书限制外推为所有构造失败 |
| [Legendre 子空间压缩与穿孔插值](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 共同核与完整谱；有限圆分乘积、增长阶滤波统一非零、二次幂采样整化；精确正矩 | 已整化非零辅助数的真实全共轭净估计；现有高度证书未获胜 |

这些方法共享目标，各有自己的代数对象、适用范围和验收量。dense、Euler、Brown、Hankel、量子及其他方法继续保留在[方法总览](research/methods-overview.md)；尚无替代构造接通完整整数矛盾。MAIN 继续保持有理约化 → 原 Rodrigues 完整和 → 整数范数的条件链。

## 查证据与历史

[结构研究目录](research/structural-period/README.md)按方法列出正文、审读、程序和证书；[本地新增整理](history/docs/local-research-organization-2026-10-18.md)列明52份原件、9份完整阅读版及结果版本边界；[2026-10-09 两轮接入](history/docs/schur-hankel-two-intake-2026-10-09.md)说明26项覆盖、全文和从零重建；[此前三轮接入](history/docs/general-three-intake-2026-10-07.md)说明29项覆盖、复算、来源、无 ZIP 恢复及重复输入退役；[source 三轮接入](history/docs/source-three-intake-2026-10-06.md)说明前置依赖、719项精确检查、数值范围与重复容器退役；[核格与块递推接入](history/docs/kernel-lattice-intake-2026-10-05.md)、[条带与 CRT 接入](history/docs/strip-reduction-intake-2026-10-05.md)、[核心算术接入](history/docs/core-arithmetic-intake-2026-10-05.md)、[精算接入记录](history/docs/continuation-intake-2026-10-05.md)与[此前五路线接入](history/docs/five-routes-intake-2026-10-05.md)说明原件、依赖、复算布局及重复容器退役；[五包接入记录](history/docs/auxiliary-period-intake-2026-10-04.md)、[方法融合核验记录](history/docs/method-fusion-intake-2026-10-04.md)和[source 与耦合接入记录](history/docs/source-coupling-intake-2026-10-04.md)说明各批证据范围；[实验入口](experiments/README.md)说明复算布局及范围；[文献目录](literature/README.md)记录出处与实际审读范围。

逐轮过程与过期接口见[历史导航](archive/README.md)和[阶段记录](history/README.md)。用户原稿保存在[猜想命题](猜想命题.md)，维护规则见 [AGENT.md](AGENT.md)。
