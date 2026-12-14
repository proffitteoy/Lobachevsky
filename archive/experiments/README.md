# 实验与有限证书

实际材料继续存于 `experiments/results/`。完整清单、复算命令、环境差异及历史核验范围见[实验索引](../../experiments/README.md)。

原算术路线使用 [Rodrigues 完整和包](../../experiments/results/2026-09-26-rodrigues/README.md)；[两路线续稿包](../../experiments/results/2026-09-26-two-routes/README.md)支持研究区的解析与超几何讨论；[$M=8$ 局部包](../../experiments/results/2026-09-26-m8-local/README.md)仅针对旧核。

部分验证器会回写结果，复算须遵守原实验索引中的隔离副本要求。有限计算与清单通过不证明[原算术缺口](../rodrigues/BLOCKER.md) 的无限阶命题。

2026-09-27 的[移动素数平方约消包](../../experiments/results/2026-09-27-prime-square-attack/README.md)保存报告、三个验证器和结果。它给出一般偶分母的必要权重门槛，$M=8$ 的门槛为 48.0139614580%；有限复算及其适用条件见[实验索引](../../experiments/README.md)，研究解释见[Rodrigues 局部算术](../routes/rodrigues-arithmetic.md)。

后续两轮[截断匹配](../../experiments/results/2026-09-27-cutoff-matched/README_ZH.md)与[幂次及投影](../../experiments/results/2026-09-28-powers-projection/RESULTS_ZH.md)另造候选权重。局部整性、全截断分母证书和有限秩非零性不能替代旧主证明的误差与净范数收尾；共同的可读解释见[路线页](../routes/cutoff-projection.md)。

新一轮[群谱与整基联合投影](../../experiments/results/2026-09-28-joint-projection/lobachevsky_README_20260928.md)用旧 Rodrigues 有限和作输入、另造独立分母的代数逼近；原报告及有限复算留在实验区，[排版阅读版](../../history/submissions/2026-09-28/LOBACHEVSKY_JOINT_PROJECTION_READABLE.md)只调整数学分隔符。新族净范数收尾仍未证明，方法定位见[主猜想总览](../methods-overview.md)。

<a id="ten-route"></a>

## 复核 2026-10-20 的十路线收据

[原核验器](../../history/docs/verify_ten_route_intake_20261020.py)按[当日收据](../../history/docs/ten-route-intake-2026-10-20.json)检查来源、阅读文件和受保护文件。它也检查当时的首页、主稿与缺口页。因此直接在今天的工作区运行会碰到版本差异。

2026-12-14 的核验使用隔离副本，按以下范围还原。

1. 依照 `members` 与 `pulled_pr.files` 中的 `project_path`，从本仓库原址读取 331 条来源记录，涉及 307 个不同文件。两项已注明省略的排版资产不在其内。
2. 对 `reading_files` 的 107 项和 `protected_files` 的 3 项，从提交 `4f508c7e6297425e38cabff08f7eb63b35c062b8` 读取对应 Git 对象。原文件混用 LF 与 CRLF。先核对原始字节，仅在 Git 归一化过换行时恢复 CRLF，并要求长度及 SHA-256 与原收据相符。
3. 在副本中保留原路径，使用原收据运行 `py -3.12 -B history/docs/verify_ten_route_intake_20261020.py`。上述材料均通过检查。未回写旧收据，也未重跑这一批的数学实验。
