# 实验与有限证书

实际材料继续存于 `experiments/results/`。完整清单、复算命令、环境差异及历史核验范围见[实验索引](../../experiments/README.md)。

与当前主线最直接相关的材料为 [Rodrigues 完整和包](../../experiments/results/2026-09-26-rodrigues/README.md)；[两路线续稿包](../../experiments/results/2026-09-26-two-routes/README.md)支持研究区的解析与超几何讨论；[$M=8$ 局部包](../../experiments/results/2026-09-26-m8-local/README.md)仅针对旧核。

本次文档整理未改动这些包，也未重新运行其验证器。部分验证器会回写结果，复算须遵守原实验索引中的隔离副本要求。有限计算与清单通过不证明 [BLOCKER](../../proof/BLOCKER.md) 的无限阶命题。

2026-09-27 的[移动素数平方约消包](../../experiments/results/2026-09-27-prime-square-attack/README.md)保存报告、三个验证器和结果。它给出一般偶分母的必要权重门槛，$M=8$ 的门槛为 48.0139614580%；有限复算及其适用条件见[实验索引](../../experiments/README.md)，研究解释见[Rodrigues 局部算术](../../research/routes/rodrigues-arithmetic.md)。

后续两轮[截断匹配](../../experiments/results/2026-09-27-cutoff-matched/README_ZH.md)与[幂次及投影](../../experiments/results/2026-09-28-powers-projection/RESULTS_ZH.md)另造候选权重。局部整性、全截断分母证书和有限秩非零性不能替代旧主证明的误差与净范数收尾；共同的可读解释见[路线页](../../research/routes/cutoff-projection.md)。

新一轮[群谱与整基联合投影](../../experiments/results/2026-09-28-joint-projection/lobachevsky_README_20260928.md)用旧 Rodrigues 有限和作输入、另造独立分母的代数逼近；原报告及有限复算留在实验区，[排版阅读版](../../history/submissions/2026-09-28/LOBACHEVSKY_JOINT_PROJECTION_READABLE.md)只调整数学分隔符。新族净范数收尾仍未证明，方法定位见[主猜想总览](../../research/methods-overview.md)。
