# 当前研究状态

整理：2026-10-02；R36 阶段材料与后续 35 个远端提交已同步，最新材料基线 `b479de5`（2026-10-02）。**一般主猜想未证，没有完整范数负预算的证明。** 本页只记录当前结论；逐轮过程见[历史接口记录](../history/docs/structural-period-proof-map-2026-10-01.md)。

## 目标与原主证明

目标是 Lobachevsky 函数全部有理角值的预期有理线性关系，等价表述见[问题说明](../docs/problem.md)。始终固定目标数族、系数域和非零有理方向，只在指定实嵌入假定其周期为零。

[MAIN](../proof/MAIN.md)保持有理约化 → 固定 Rodrigues 完整和 → 完整误差及最终非零 → 整数范数这一条条件链。[BLOCKER](../proof/BLOCKER.md)仍缺同一完整和的分母理想净量沿无限子列趋零。固定证书的准确首项、每阶 Smith 及素数幂局部等式已接入引理；没有全素数成本估计。

## 后续同步材料的当前边界

[原目标缺口图](structural-period/ray-sheet-research/ORIGINAL_TARGET_GAP_MAP_ZH.md)继续区分实际代数数范数接口与 CDT 接口。[新有理族与跨阶转移](structural-period/affine-transfer/AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md)尚缺实际衰减子空间及连接；ray／sheet 的集中审查不等于全文通过。

原 Rodrigues 的实际行内容、Jacobi 移动截断尾和及两个素数区间平均定理已接入[主题目录](structural-period/README.md)。最新[第二区间定理](structural-period/second-prime-band/ACTUAL_SECOND_BAND_THEOREM.md)控制固定对象下全部素理想分支的截断分母差额平均，保留原参数范围；实际正常化分子约消、较低素数区间和绝对解析／共轭成本仍未闭合，平均估计也未排除例外获胜子列。

本次推送同步原稿和审读记录，没有重新运行这些新增包的数学核验。

## R36 方法的保留状态

| 方法与同一对象 | 当前可复用的输出 | 尚未完成 |
|---|---|---|
| [角平分线与 dense 五状态](structural-period/ACTIVE_PROOF_MAP_ZH.md#bisector-dense) | 原周期的小量；完整函数递推；全素数粗 content 界；原方向的 Frobenius 余项层 | 具有收益的周期分离行，以及该行的移动极点、完整分母与全嵌入高度 |
| [Euler／holonomic](structural-period/ACTIVE_PROOF_MAP_ZH.md#euler) | 原函数 gauge 后的完整有理条件和剩余周期行；若干全参数词族排除；真实系数域门槛 | 保留原单一关系的新固定闭路及其独立行、曲面、分母与能量 |
| [Brown 双变量](structural-period/ACTIVE_PROOF_MAP_ZH.md#brown) | 完整周期 forms；双线性 Hilbert 补空间；实际共同模的 quotient；对角及条件近素数层 | 同一固定阶的移动单位 minors、全部素数层和最终范数预算 |
| [原 primitive 与量子周期](structural-period/ACTIVE_PROOF_MAP_ZH.md#retained) | 指定范围的真实率、目标模块；量子周期的实际连接与 Kummer 次数 | 原族完整理想预算，或真正的算术次数下降；不能套用新族成本 |

原 Hankel、合流矩、二维 Mellin、联合投影等构造继续可用，准确接口在[方法总览](methods-overview.md)和[推进接口](../docs/research-main-direction-action.md)。

## 后续贡献应落在哪一处

1. 沿原 Rodrigues：证明 [BLOCKER](../proof/BLOCKER.md) 中完整无限估计。
2. 沿 dense：控制同一原方向的周期分离行及其真实全域成本；局部整行的强制余项层须保留。
3. 沿 Euler：给出实际可填的新闭路，并支付原归一化系数域的全部费用。
4. 沿 Brown：在同一固定阶上处理真实 weighted minors 与共同模的全地方费用，使用该矩阵自己的解析界。

详细定义、量词和可验收输出只在[推进接口](../docs/research-main-direction-action.md)维护；本页不按轮次追加。

## 不能越过的边界

- 有限核验、辅助矩阵非退化、固定精度自动性和等价改写均不证明点值无关；一般自动性桥接已有显式反例。
- 实周期的指定嵌入关系不能作 Galois 共轭，也不能免费运输为有限处的零关系。
- 显示分母上界不是实际分母下界；限定词族或证书失败不排除整个方法。
- Brown 的对角局部结论及有条件 carry 递归不是同一固定阶的完整预算；移动 minors 的坏素数也未证属于固定有限集。

[当前证明地图](structural-period/ACTIVE_PROOF_MAP_ZH.md)给出各项来源与范围。本次整理检查文档、链接和来源字节，复用已有审读；没有重新审定全部历史数学证明。
