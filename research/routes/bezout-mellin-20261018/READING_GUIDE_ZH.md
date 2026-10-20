# 线路② 原域 Bézout–Mellin：已拉取 PR 与后续交流稿

整理：2026-10-20。**一般 Milnor 猜想 B 仍未证明。** 本页按数学对象维护当前停点；完整推导、旧版本与验证归属分别保留。入库和有限复算不替代全阶数学审定。

从 [当前完整正文](reading/REPORT_ZH.md) 开始阅读；[本批接入与验证边界](../../../history/docs/ten-route-intake-2026-10-20.md) 说明原件、已拉取 PR 和恢复方法。

## 当前结果与适用边界

本地已合入 PR #4：研究头 `5d6382a74a9175235d7e4a66c98a08a9bb779a6b`，合并头 `86d2fc33c525822b4025ced485549a29455ae64e`。原 18 份研究文件沿用，不再重复收录压缩包内相同报告。原工作树经过 CRLF 转换，收据分别绑定当前 SHA 和 Git blob；不改写原清单去掩盖差异。

同一固定 $m=0$ 商已有全阶上界 $\log b_n\le-C_*n^2+(4-8/M)n\log n+O_{M,q}(n)$，其中 $C_*=4\log2+16G_{\rm Cat}/\pi$。真实分母取决于整个局部边界求和的赋值；位移秩 $2n-2$ 与 $4n-2$ 个共享矩不直接提供 scalar 分母上界。

`SECOND_ROUND_NOTES.md` 的 Cauchy 正匹配、三初值压缩、约 $14.010390n^2$ 清整费用及 $n=5380$ 局部数值没有附新的证明／代码，单列为交流记录。其费用是显示上界，不能改称真实最小分母下界。

## 尚未完成的命题

未证的是同一无界子列上的 $\log N\mathfrak d_K(b_{n_j})\le C_*n_j^2-(4-8/M+\varepsilon)n_j\log n_j$，其中 $\varepsilon>0$。

## 完整正文与发展关系

| 文档 | 完整阅读 | 原件 |
|---|---|---|
| ANALYTIC_ZH.md | [全文](ANALYTIC_ZH.md) | [原始字节](ANALYTIC_ZH.md) |
| ARITHMETIC_ZH.md | [全文](ARITHMETIC_ZH.md) | [原始字节](ARITHMETIC_ZH.md) |
| DISPLACEMENT_ZH.md | [全文](reading/DISPLACEMENT_ZH.md) | [原始字节](DISPLACEMENT_ZH.md) |
| REPORT_ZH.md | [全文](reading/REPORT_ZH.md) | [原始字节](REPORT_ZH.md) |
| REVIEW.md | [全文](reading/REVIEW.md) | [原始字节](REVIEW.md) |
| SECOND_ROUND_NOTES.md | [全文](SECOND_ROUND_NOTES.md) | [原始字节](SECOND_ROUND_NOTES.md) |
| SOURCES.md | [全文](reading/SOURCES.md) | [原始字节](SOURCES.md) |
| audit/REVIEW_ANALYTIC_VERIFIER.md | [全文](audit/REVIEW_ANALYTIC_VERIFIER.md) | [原始字节](audit/REVIEW_ANALYTIC_VERIFIER.md) |
| audit/REVIEW_ARITHMETIC_ANALYTIC.md | [全文](audit/REVIEW_ARITHMETIC_ANALYTIC.md) | [原始字节](audit/REVIEW_ARITHMETIC_ANALYTIC.md) |
| audit/REVIEW_ARITHMETIC_AND_DISPLACEMENT_BY_ANALYTIC.md | [全文](audit/REVIEW_ARITHMETIC_AND_DISPLACEMENT_BY_ANALYTIC.md) | [原始字节](audit/REVIEW_ARITHMETIC_AND_DISPLACEMENT_BY_ANALYTIC.md) |
| audit/REVIEW_INTEGRATED.md | [全文](audit/REVIEW_INTEGRATED.md) | [原始字节](audit/REVIEW_INTEGRATED.md) |
| intake/README_ORIGINAL.md | [全文](intake/README_ORIGINAL.md) | [原始字节](intake/README_ORIGINAL.md) |
| intake/REPORT_ORIGINAL_ZH.md | [全文](intake/REPORT_ORIGINAL_ZH.md) | [原始字节](intake/REPORT_ORIGINAL_ZH.md) |

<a id="missing-attachments"></a>

## 证据可用性

首轮证明和冻结证据可用；后续交流／候选的缺附件范围已在上文标明。后续数值不登记为本次复现结果。

本次重新执行 `check_analytic.py`、`check_arithmetic.py`、`check_displacement.py`，全部通过。原 PR 的三份结果与审读记录仍保持原字节。

[统一来源及恢复收据](../../../history/docs/ten-route-intake-2026-10-20.json) 定位全部程序、最终结果、历史快照和重复来源；[只读校验／恢复工具](../../../history/docs/verify_ten_route_intake_20261020.py) 不执行任何研究附件。
