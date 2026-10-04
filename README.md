# Milnor 猜想：Lobachevsky 函数有理点值

**主猜想尚未证明。** 本仓库研究全部有理角值的预期有理线性关系。分母固定目标数族，逼近阶数控制辅助构造；当前进度按方法组织。

整理日期：2026-10-04；已同步远端，材料基线 `041f9e4` 加本地完整耦合稿。source 重构、完整分布耦合、精确 tensor 分母及既有方法已按对象接入阅读层；已证输入、受限结论和待交付命题分别维护。

## 从这里阅读

| 要了解什么 | 阅读入口 |
|---|---|
| 猜想的定义、系数域和出处 | [问题说明](docs/problem.md) |
| 一篇连续的条件性证明 | [主证明 MAIN](proof/MAIN.md) → [原主线缺口 BLOCKER](proof/BLOCKER.md) |
| 现在完成了什么、还差什么 | [当前状态](research/status.md) |
| 各种方法的关系与取舍 | [方法总览](research/methods-overview.md) |
| 接下来需要证明的具体命题 | [推进接口](docs/research-main-direction-action.md) |
| 各方法的对象、已证输入与限制 | [当前证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |

## 当前推进对象

| 对象 | 已补齐的输入 | 真正剩余的任务 |
|---|---|---|
| [原 Rodrigues 完整和](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 实际尾和初值、Newton 外插最终非零；首活跃带限制与同一系数对归一化不变量 | 指定移动素数带的选择性约消及同一无限子列的完整分母预算；获胜阶必须稀疏，仍未排除无限子列 |
| [原域 Bézout–Mellin 商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同一商的有理 Schur 证书及强二次衰减；其余嵌入只付线性解析高度 | 真实 scalar 分母低于本族二次门槛，保留归一化块分子产生的全部新素数 |
| [饱和有理内部新商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 报告给出保留原周期的内部扩张、继承 Schur 界与本商完整二次分母上界；有限接口已复算 | 本商更强的真实约消或解析界；原 Mellin 商的分母任务仍开放 |
| [全局 transport 与 source](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 完整 source 闭合、统一源重构与周期敏感投影；耦合判据范围内原局部系数单射 | 投影分量的算术 Taylor 控制、实际周期行配对、同时整数 word 和 CDT 全费用 |
| [完整 Schur／Jacobi 算术](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 新族完整分母上界、真实共同因子、统一理想与 tensor 原商无截断精算 | 同一可能关系方向的充分约消；当前完整上界仍未达到各自解析门槛 |
| [共同周期与 moving 辅助数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | Apéry 共同源、Wronskian／trace 独立性、低 type logs、真实非零 x-Hankel | 真正依赖原关系的全局单值覆盖及解析收益，连同全部算术与能量费用 |

这些方法共享目标，各有自己的代数对象、适用范围和验收量。dense、Euler、Brown、Hankel、量子及其他方法继续保留在[方法总览](research/methods-overview.md)；尚无替代构造接通完整整数矛盾。MAIN 继续保持有理约化 → 原 Rodrigues 完整和 → 整数范数的条件链。

## 查证据与历史

[结构研究目录](research/structural-period/README.md)按方法列出正文、审读、程序和证书；[五包接入记录](history/docs/auxiliary-period-intake-2026-10-04.md)、[方法融合核验记录](history/docs/method-fusion-intake-2026-10-04.md)和[source 与耦合接入记录](history/docs/source-coupling-intake-2026-10-04.md)说明各批证据范围；[实验入口](experiments/README.md)说明复算布局及范围；[文献目录](literature/README.md)记录出处与实际审读范围。

逐轮过程与过期接口见[历史导航](archive/README.md)和[阶段记录](history/README.md)。用户原稿保存在[猜想命题](猜想命题.md)，维护规则见 [AGENT.md](AGENT.md)。
