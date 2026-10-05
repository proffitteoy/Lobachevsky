# Milnor 猜想：Lobachevsky 函数有理点值

**主猜想尚未证明。** 本仓库研究全部有理角值的预期有理线性关系。分母固定目标数族，逼近阶数控制辅助构造；当前进度按方法组织。

整理日期：2026-10-05；接入前项目基线 `57073ba`。饱和商的公共行核格、整基边界理想和原内部块递推已接入并复算；固定实例的大素数分母保持，质量必要条件、完整费用及双变量解析界继续有效。尚无足够分母上界，主线及其他方法按原对象维护。

## 从这里阅读

| 要了解什么 | 阅读入口 |
|---|---|
| 猜想的定义、系数域和出处 | [问题说明](docs/problem.md) |
| 一篇连续的条件性证明 | [主证明 MAIN](proof/MAIN.md) → [原主线缺口 BLOCKER](proof/BLOCKER.md) |
| 现在完成了什么、还差什么 | [当前状态](research/status.md) |
| 各种方法的关系与取舍 | [方法总览](research/methods-overview.md) |
| 接下来需要证明的具体命题 | [推进接口](docs/research-main-direction-action.md) |
| 各方法的对象、已证输入与限制 | [当前证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |
| 本轮完整推导、证书与限制 | [核格与块递推阅读版](research/routes/kernel-lattice-20261005/REPORT_READABLE_ZH.md)；[条带与 CRT 阅读版](research/routes/strip-reduction-20261005/REPORT_READABLE_ZH.md)；[核心算术](research/routes/core-arithmetic-20261005/REPORT_READABLE_ZH.md)；[双变量与精算](research/routes/continuation-20261005/REPORT_READABLE_ZH.md) |

## 当前推进对象

| 对象 | 已补齐的输入 | 真正剩余的任务 |
|---|---|---|
| [原 Rodrigues 完整和](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 实际初值与最终非零、首活跃带稀疏限制；N=12 获胜子列的带内一重／二重约消质量门槛 | 同一无限子列的选择性平方约消与全部分母成本；有限六阶不排除无限子列 |
| [原域 Bézout–Mellin 商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同商强 Schur 界；固定原商 cutoff 外全部新素数的真实成本及局部边界耦合判据 | 全阶真实 scalar 分母与充分共同理想约消，保留全部新素数 |
| [饱和有理内部新商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 同商双变量界、质量必要条件、整数条带与行替换；饱和核边界理想、块递推及固定 n=1 完整账本 | 同一无限子列充分约消；两质量通道须合计支付明确二次门槛，固定净证书仍大于1 |
| [全局 transport 与 source](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | source 重构与周期敏感投影；事件分离新增三组全指数局部单射家族 | 原周期行的实际配对、分量算术 Taylor、合法整数 word 与 CDT 全费用 |
| [完整 Schur／Jacobi 算术](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 新族完整分母上界、真实共同因子、统一理想与 tensor 原商无截断精算 | 同一可能关系方向的充分约消；当前完整上界仍未达到各自解析门槛 |
| [共同周期与 moving 辅助数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | Apéry 共同源、Wronskian／trace 独立性、低 type logs、真实非零 x-Hankel | 真正依赖原关系的全局单值覆盖及解析收益，连同全部算术与能量费用 |

这些方法共享目标，各有自己的代数对象、适用范围和验收量。dense、Euler、Brown、Hankel、量子及其他方法继续保留在[方法总览](research/methods-overview.md)；尚无替代构造接通完整整数矛盾。MAIN 继续保持有理约化 → 原 Rodrigues 完整和 → 整数范数的条件链。

## 查证据与历史

[结构研究目录](research/structural-period/README.md)按方法列出正文、审读、程序和证书；[核格与块递推接入](history/docs/kernel-lattice-intake-2026-10-05.md)、[条带与 CRT 接入](history/docs/strip-reduction-intake-2026-10-05.md)、[核心算术接入](history/docs/core-arithmetic-intake-2026-10-05.md)、[精算接入记录](history/docs/continuation-intake-2026-10-05.md)与[此前五路线接入](history/docs/five-routes-intake-2026-10-05.md)说明原件、依赖、复算布局及重复容器退役；[五包接入记录](history/docs/auxiliary-period-intake-2026-10-04.md)、[方法融合核验记录](history/docs/method-fusion-intake-2026-10-04.md)和[source 与耦合接入记录](history/docs/source-coupling-intake-2026-10-04.md)说明各批证据范围；[实验入口](experiments/README.md)说明复算布局及范围；[文献目录](literature/README.md)记录出处与实际审读范围。

逐轮过程与过期接口见[历史导航](archive/README.md)和[阶段记录](history/README.md)。用户原稿保存在[猜想命题](猜想命题.md)，维护规则见 [AGENT.md](AGENT.md)。
