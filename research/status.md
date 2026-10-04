# 当前研究状态

整理：2026-10-04；材料基线 `8a5ce1e` 加本地方法融合稿（2026-10-04），源重构推导基于 `dafa42d`、接入基线 `df5a77f`。**一般主猜想未证。** 本页只记录当前结论；逐轮过程见[历史记录](../history/README.md)。

## 目标与原主证明

目标是全部有理角 Lobachevsky 值的预期有理线性关系，定义见[问题说明](../docs/problem.md)。固定目标数族、系数域和非零有理方向，只在指定实嵌入假定原周期为零。

[MAIN](../proof/MAIN.md)保持有理约化 → 原 Rodrigues 完整和 → 完整误差及最终非零 → 整数范数这一条条件链。[BLOCKER](../proof/BLOCKER.md)仍缺同一完整和的真实分母净量沿无限子列趋零；最新限制没有改变这一量词。

## 已建立的输入与确切停点

| 同一对象 | 当前可用的输出 | 尚未完成 |
|---|---|---|
| [原 Rodrigues](structural-period/ACTIVE_PROOF_MAP_ZH.md#rodrigues) | 每阶真实分母算法、指定素数幂局部等式；首活跃带使原预算的获胜阶计数为次线性；同对归一化不改善预算；实际初值及 Newton 外插最终非零已补齐 | 指定素数带内的选择性 radical／gcd、原分子与归一化的渐近约消、同一无限子列全费用；无限稀疏子列仍开放 |
| [原域 Mellin 商，固定 m=0](structural-period/ACTIVE_PROOF_MAP_ZH.md#mellin) | 同一商非零、有理 Schur 证书；已核实强常数约 7.437563 的二次衰减适用，其余嵌入只付线性高度；实际上半带两层递归 | 完整 scalar 分母的二次上界仍缺；新增 prime-mass 必要二择要求小素数正 Smith 与 cutoff 外共同理想合计付出相应三次质量，不能删掉任一项 |
| [饱和有理内部新商](structural-period/ACTIVE_PROOF_MAP_ZH.md#saturated-fusion) | 本地组合稿给出原周期、关系下非零、继承 Schur 界与本商完整二次分母上界；有限接口重放通过 | 充分的真实共同理想约消或更强解析界；构造级推导尚无外部独立审定，不补原商分母缺口 |
| [全局 source transport](structural-period/ACTIVE_PROOF_MAP_ZH.md#transport) | 全 source 闭合与 saddle ordinary 已补齐；实际齐次运输及一个认证的非零齐次配对；局部 leading coefficient 的范围扩展；[统一有理群代数源重构及周期敏感投影](structural-period/source-retraction-20261004/README.md)，保留参数导数、常数边界与 Euler 核 | 原规范投影分量的实际周期行、source 配对、合法同时整数 word、共同可用叶与全部 CDT 条件；群代数系数清分母不是最终辅助数分母预算 |
| [辅助矩形与修正余切](routes/exact-continuation-20261004/README.md) | 矩形系统任意模数的完整核及有理基；m=105 核恰九维；实际 K21 无正定自伴内积的精确证书，K105 可逆 | 矩形自由分量与原方向的完整 corrected coupling；全模数实际系数单射性。辅助核不等于实际余切核，不排除非对称方法 |
| [完整 Schur／Jacobi 算术](structural-period/ACTIVE_PROOF_MAP_ZH.md#complete-schur) | 连续内部新商、Newton 最优统一理想、整数和 tensor 的真实共同因子与全素数二次上界；一般半周期源集构造；[同一 N12 tensor scalar 的完整分母精算](routes/exact-continuation-20261004/README.md)，保留归一化全部新素数 | 同一固定关系方向的额外共同理想约消；现有上界仍超各族门槛，部分结论只覆盖原稿指定源族。两个方向 k=2,…,8 的精算不提供无限阶估计 |
| [共同周期／moving 辅助数](structural-period/ACTIVE_PROOF_MAP_ZH.md#period-coupling) | 共同 Apéry 周期、多源 PV／Wronskian 独立性；trace 与低 type logs；精确 transport 费用；实际 x-Hankel 非零与完整整数化 | 原关系带来的全局解析优势、合法单值 maps 和能量；原十五行及明确稀疏单 period 族受同 rank 基线支配 |
| [角平分线／dense](structural-period/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 同周期小量、完整五状态、基本解矩阵及实际 Frobenius 层 | 有净收益的周期分离行、移动极点与全域高度 |
| [Euler](structural-period/ACTIVE_PROOF_MAP_ZH.md#euler) | 完整原点条件、剩余周期行、受限词族排除和真实系数域门槛 | 新实际可填闭路及全地方曲面／能量费用 |
| [Brown 双线性矩阵](structural-period/ACTIVE_PROOF_MAP_ZH.md#brown) | 周期闭合、真实共同模、对角及条件近素数层 | 同阶 moving minors 的单位条件、共同模全素数费用和本族预算 |

Hankel、一般滤波参数的二维 Mellin、合流矩、投影、primitive、量子及几何路线继续可复用，见[方法总览](methods-overview.md)。本轮没有更换 MAIN 的构造。

## 后续贡献的交付位置

在[推进接口](../docs/research-main-direction-action.md)选择固定对象。原 Rodrigues 接入完整子列估计；Mellin 接入同一 m=0 商的真实分母门槛；饱和新商接入本商约消及解析界；新 Schur／Jacobi 接入方向专属共同理想；共同周期／Hankel 接入原关系专属全局解析优势；transport 接入原 source 的实际配对、word 和全费用。已补齐的非零性与 source closure 不再列为待证。

新 source 重构给出原规范状态的 h_q=Pi_0 v_a(q)、s_q=Pi_s v_a(q)。Pi_0 保留原齐次周期模态，Pi_s 保持规范源商。原关系只能给两条实际周期行相消，不能把任一分量的周期单独设零。后续应控制这个保留原规范的周期敏感量；完整边界和 Euler 方向继续包含在普通核中。

## 证据与限制

方法融合稿及两个程序、冻结 JSON 已解包并逐字节保留；本次完整重放饱和 Schur 的因子化接口和有界 Rodrigues／Apéry 混合，两个完整 JSON 均与冻结结果一致，范围见[融合核验记录](../history/docs/method-fusion-intake-2026-10-04.md)。此前十五行费用、tensor 算例、发布清单及路径重组的检查保留在[五包核验记录](../history/docs/auxiliary-period-intake-2026-10-04.md)，没有本轮重跑。来源与复算命令见[结构目录](structural-period/README.md)和[实验入口](../experiments/README.md)；有限复算不独立审定全阶证明。

[完整分母与矩形核续研](routes/exact-continuation-20261004/README.md)固定基线 `8a5ce1e`，实际通过 530 个直接多项式积分对照、30 个行列式对照、1,440 个 Smith 指数对照、180 个矩形精确秩及十个余切矩阵的双路径检验，并重放十四个完整辅助数哈希。全阶局部结论依赖正文证明，有限检查只核实现；未进行外部独立人类审稿，未重审全部继承的解析定理，未新增外部文献定理。

[统一 source 重构](structural-period/source-retraction-20261004/PROOF_ZH.md)给全模数推导，实际通过九组符号与精确代数核验，没有增加逼近阶数或扫描范围。d=2,…,5 直接恢复 raw value/参数导数源；任意原固定 d≥2 通过精确右因子交织恢复同一源商，不替换原目标。共同群代数系数分母仅含2M的素因子；N12可取2^330·3^110。完整换叶算术、实际鞍点配对和CDT预算未完成。[系数域复核](structural-period/source-retraction-20261004/SCOPE_AUDIT_ZH.md)明确这些分量尚无各自的算术 Taylor 结论；外部局部输入的[审读记录](../literature/reviews/source-retraction-20261004.md)保留共振边界；无外部独立数学审稿。

- 有限核验、固定精度自动性、矩阵非退化和等价改写均不证明点值无关。
- 指定实周期关系不能作 Galois 共轭，也不能免费运输成有限处零关系。
- 原 Rodrigues 的稀疏获胜阶限制不排除无限稀疏子列；整个整数的高度收费未解决选带费用。
- Mellin 的压缩满秩只限制参考 Jacobi 边界修正的直接移植；Brown cofactor module 的费用仍不能冒充该商的 scalar 分母。
- 全字词的齐次盲区与固定有限探针目录的有理盲区有不同量词；均不是主猜想反例。两奇素数 rectangular 唯一性仍须保留 corrected distribution coupling。
- 新 Pi_s 仍杀掉齐次周期方向；Pi_0 保留它。群代数重构不等于单一合法 continuation word，系数范数不等于解析或能量界。

## 原追加节的历史位置

<a id="n12-的整数-tensor-jacobi-候选2026-10-04"></a>

- [历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md#n12-的整数-tensor-jacobi-候选2026-10-04)

<a id="2026-10-04-已发布的完整辅助数研究"></a>

- [历史登记](../history/docs/auxiliary-period-intake-2026-10-04.md#2026-10-04-已发布的完整辅助数研究)
