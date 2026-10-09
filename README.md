# Milnor 猜想：Lobachevsky 函数有理点值

**主猜想尚未证明。** 本仓库研究全部有理角值的预期有理线性关系。分母固定目标数族，逼近阶数控制辅助构造；当前进度按方法组织。

整理日期：2026-10-09；接入前项目基线 `de37a18`。自然周期矩阵的完整 Schur 补、秩一递推、二重约消实例和二次必要门槛，以及具体 Hankel 压缩与穿孔域插值限制已接入并复算。此前 N12 非零子列、体积／regulator、source 和算术输入保持；主猜想仍未证明。

## 从这里阅读

| 要了解什么 | 阅读入口 |
|---|---|
| 猜想的定义、系数域和出处 | [问题说明](docs/problem.md) |
| 一篇连续的条件性证明 | [主证明 MAIN](proof/MAIN.md) → [原主线缺口 BLOCKER](proof/BLOCKER.md) |
| 现在完成了什么、还差什么 | [当前状态](research/status.md) |
| 各种方法的关系与取舍 | [方法总览](research/methods-overview.md) |
| 接下来需要证明的具体命题 | [推进接口](docs/research-main-direction-action.md) |
| 各方法的对象、已证输入与限制 | [当前证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |
| 本轮完整推导、程序与限制 | [五条移植路线的检验](research/routes/five-routes-20261009/REPORT_READABLE_ZH.md) → [Schur、Hankel 与穿孔插值](research/routes/schur-hankel-20261009/REPORT_READABLE_ZH.md) |

新两轮把自然矩阵的首层秩推进到完整局部 Schur 补及二次约消门槛；228个压缩族证书均未获胜，穿孔域插值仍缺全局算术构造。[此前 source 返回与完整 B 配对](history/docs/source-three-intake-2026-10-06.md)等输入继续有效，各方法使用自己的数学对象和费用。

## 当前推进对象

| 对象 | 已补齐的输入 | 真正剩余的任务 |
|---|---|---|
| [原 Rodrigues 完整和](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 实际初值与最终非零、首活跃带稀疏限制；N=12 获胜子列的带内一重／二重约消质量门槛 | 同一无限子列的选择性平方约消与全部分母成本；有限六阶不排除无限子列 |
| [原域 Bézout–Mellin 商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同商强 Schur 界；固定原商 cutoff 外全部新素数的真实成本及局部边界耦合判据 | 全阶真实 scalar 分母与充分共同理想约消，保留全部新素数 |
| [饱和有理内部新商](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 同商双变量界、质量必要条件、整数条带与行替换；饱和核边界理想、块递推及固定 n=1 完整账本 | 同一无限子列充分约消；两质量通道须合计支付明确二次门槛，固定净证书仍大于1 |
| [全局 transport 与 source](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 原 source 完整返回、反射相邻关系、无损共振滤波与完整 B 有限部公式；单反射对的非区间评价 | 一般原方向的完整配对及认证、分量算术 Taylor、合法整数 word 与 CDT 全费用 |
| [完整 Schur／Jacobi 算术](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 新族完整分母上界、真实共同因子、统一理想与 tensor 原商无截断精算 | 同一可能关系方向的充分约消；当前完整上界仍未达到各自解析门槛 |
| [共同周期与 moving 辅助数](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | Apéry 共同源、Wronskian／trace 独立性、低 type logs、真实非零 x-Hankel | 真正依赖原关系的全局单值覆盖及解析收益，连同全部算术与能量费用 |
| [N12 周期对齐行列式](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#catalan-determinant) | 十二基块全部有理方向非零、有限例外外无限素数子列非零；同族实处与全有限处上界 | 同一子列的真实理想成本／解析净负预算，当前二次上界约22.780372仍为正 |
| [一般自然周期矩阵](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#natural-schur) | 全部固定方向首活跃指标、完整 Schur 恒等式、秩一／位移递推；真实二重约消及二次必要门槛 | 当前 Gram 证书下的无限子列线性阶约消与全部素数费用；有限实例不提供渐近频率 |
| [Legendre 子空间压缩与穿孔插值](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#hankel-punctured) | 原周期保持、换基不变量、Smith 完整费用；有限覆盖限制及有效路径界 | 新族无限子列非零与完整净量，或具有全插值／高度账本的新解析构造 |
| [一般体积／regulator](research/structural-period/ACTIVE_PROOF_MAP_ZH.md#volume-regulator) | 曲率非零、共同核、五项补偿、完整谱与全向量下界；整数符号／趋近构造 | 有理系数专属的指定体积坐标非零机制；变号、补偿与保零滤波限制保留 |

这些方法共享目标，各有自己的代数对象、适用范围和验收量。dense、Euler、Brown、Hankel、量子及其他方法继续保留在[方法总览](research/methods-overview.md)；尚无替代构造接通完整整数矛盾。MAIN 继续保持有理约化 → 原 Rodrigues 完整和 → 整数范数的条件链。

## 查证据与历史

[结构研究目录](research/structural-period/README.md)按方法列出正文、审读、程序和证书；[新两轮接入](history/docs/schur-hankel-two-intake-2026-10-09.md)说明26项覆盖、全文和从零重建；[此前三轮接入](history/docs/general-three-intake-2026-10-07.md)说明29项覆盖、复算、来源、无 ZIP 恢复及重复输入退役；[source 三轮接入](history/docs/source-three-intake-2026-10-06.md)说明前置依赖、719项精确检查、数值范围与重复容器退役；[核格与块递推接入](history/docs/kernel-lattice-intake-2026-10-05.md)、[条带与 CRT 接入](history/docs/strip-reduction-intake-2026-10-05.md)、[核心算术接入](history/docs/core-arithmetic-intake-2026-10-05.md)、[精算接入记录](history/docs/continuation-intake-2026-10-05.md)与[此前五路线接入](history/docs/five-routes-intake-2026-10-05.md)说明原件、依赖、复算布局及重复容器退役；[五包接入记录](history/docs/auxiliary-period-intake-2026-10-04.md)、[方法融合核验记录](history/docs/method-fusion-intake-2026-10-04.md)和[source 与耦合接入记录](history/docs/source-coupling-intake-2026-10-04.md)说明各批证据范围；[实验入口](experiments/README.md)说明复算布局及范围；[文献目录](literature/README.md)记录出处与实际审读范围。

逐轮过程与过期接口见[历史导航](archive/README.md)和[阶段记录](history/README.md)。用户原稿保存在[猜想命题](猜想命题.md)，维护规则见 [AGENT.md](AGENT.md)。
