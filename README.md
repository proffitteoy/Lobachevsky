# Milnor 猜想：Lobachevsky 函数有理点值

**主猜想尚未证明。** 本仓库研究全部有理角值的有理线性关系；分母是固定目标数族的参数，逼近阶数是辅助参数。

整理日期：2026-10-02；R36 阶段材料已整理，并同步其后 35 个远端研究提交，最新材料基线为 `b479de5`（2026-10-02）。本次整理复用既有推导与审读记录，没有新增数学结论。

## 从这里阅读

| 要了解什么 | 阅读入口 |
|---|---|
| 猜想的定义、系数域和出处 | [问题说明](docs/problem.md) |
| 一篇连续的条件性证明 | [主证明 MAIN](proof/MAIN.md) → [唯一原主线缺口 BLOCKER](proof/BLOCKER.md) |
| 现在究竟完成了什么 | [当前状态](research/status.md) |
| 各种方法的关系与取舍 | [方法总览](research/methods-overview.md) |
| 接下来需要证明的具体命题 | [推进接口](docs/research-main-direction-action.md) |
| 最新结构方法的固定对象、结论及限制 | [当前证明地图](research/structural-period/ACTIVE_PROOF_MAP_ZH.md) |

## 已同步的后续研究

[新有理增广 Padé／跨阶转移](research/structural-period/affine-transfer/AFFINE_N_TRANSFER_AND_RECESSIVE_TEST_ZH.md)、[星形 RH 接口及补证](research/structural-period/rh-interface/STAR_RH_NORMALITY_INDEPENDENT_REVIEW_ZH.md)、[原目标缺口图](research/structural-period/ray-sheet-research/ORIGINAL_TARGET_GAP_MAP_ZH.md)保留远端最新对象和审读边界。新有理族仍缺实际衰减子空间、连接泛函与完整范数预算。

原 Rodrigues 的[实际有界行内容](research/structural-period/bounded-row-content/README.md)、[上半素数区间平均定理](research/structural-period/moving-tail-zero-counts/README.md)及[第二素数区间全分支平均定理](research/structural-period/second-prime-band/README.md)已同步。后两项处理其明确参数范围的实际分母差额；正常化分子约消、较低素数区间和完整净预算仍开放。

全部后续材料已纳入[结构主题目录](research/structural-period/README.md)，原稿、审读及证书保持远端版本。本次同步未重新审定这些新增数学结论。

## R36 阶段构造的保留接口

原 Rodrigues 证明链已经接到非零整数范数，仍缺同一完整辅助数的无限阶分母理想估计。当前结构研究另外形成三组接口：

- **角平分线与 dense 辅助族：** 已有同周期小量、完整五状态和实际 Frobenius 层；保持周期系数为一的局部整行有强制分母成本，移动极点行的全域高度仍未闭合。
- **Euler 下降：** 已把完整原点条件分离到有理行和剩余周期行，并排除若干明确词族；新的有效固定闭路与全地方预算仍缺。
- **Brown 双变量矩阵：** 已有周期闭合、完整 Schur 余项和真实共同模的局部计算；移动 minors 的单位性与同阶全素数预算仍缺。

这些是不同构造的研究接口。若某条替代路线完成，须独立接通目标周期、非零性、全部嵌入和整数矛盾，才可替换主证明。

## 查证据与历史

[结构研究目录](research/structural-period/README.md)按方法列出全部正文、审读、程序与证书；[实验入口](experiments/README.md)列出冻结实验及复算边界；[文献目录](literature/README.md)记录出处与实际审读范围。

旧轮次与当时的开放问题集中在[历史导航](archive/README.md)和[阶段记录](history/README.md)。用户原稿保存在[猜想命题](猜想命题.md)，维护规则见 [AGENT.md](AGENT.md)。
