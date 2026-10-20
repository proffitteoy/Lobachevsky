# 线路⑧ 全源滤波：全局指数逼近与真实分母

整理：2026-10-20。**一般 Milnor 猜想 B 仍未证明。** 本页按数学对象维护当前停点；完整推导、旧版本与验证归属分别保留。入库和有限复算不替代全阶数学审定。

从 [当前完整正文](continuation/reading/REPORT_ROUTE8_CONTINUATION_ZH.md) 开始阅读；[本批接入与验证边界](../../../history/docs/ten-route-intake-2026-10-20.md) 说明原件、已拉取 PR 和恢复方法。

## 当前结果与适用边界

`initial/` 保存第一阶段，`continuation/` 是当前正凸修复构造。新稿完成原数域上的源重选、一般 $N$ 的有理正凸外点修复、全部嵌入收敛和充分大阶同时非零；关系假设下 $0<|\beta_n(q)|\le e^{-\gamma(\varepsilon)n+o(n)}$，其他嵌入有界。

算术侧保留全阶二进制约消、大奇素数两层、相邻短差、外点归一化整数／余式行列式及最终普通积分 LCM。现有显示证书有全参数费用障碍，但它不是实际分母下界。$m=2,M=1,N=12$ 的精确例子给 $25\beta(q)\equiv\sqrt3(q_1-q_5)\pmod5$，只排除普通积分第二层自动消失，不能外推渐近失败。

旧 endpoint-filter 扫描不是新相邻正凸构造的扫描。本次在外部恢复副本重新核对了 $\mathbb Q[m,M,j]$ 的两个全参数多项式恒等式及上述单个局部反例；未复跑大阶扫描和全部历史浮点诊断。

## 尚未完成的命题

仍须对同一无限子列证明 $\limsup n^{-1}\log N\mathfrak d(\beta_n(q))<\gamma(\varepsilon)$，或给足以替代它的同对象全范数定理。

## 完整正文与发展关系

| 文档 | 完整阅读 | 原件 |
|---|---|---|
| continuation/READ_FIRST_ZH.md | [全文](continuation/reading/READ_FIRST_ZH.md) | [原始字节](continuation/READ_FIRST_ZH.md) |
| continuation/REPORT_ROUTE8_CONTINUATION_ZH.md | [全文](continuation/reading/REPORT_ROUTE8_CONTINUATION_ZH.md) | [原始字节](continuation/REPORT_ROUTE8_CONTINUATION_ZH.md) |
| continuation/notes-contiguous-arithmetic.md | [全文](continuation/reading/notes-contiguous-arithmetic.md) | [原始字节](continuation/notes-contiguous-arithmetic.md) |
| continuation/notes-even-arithmetic.md | [全文](continuation/reading/notes-even-arithmetic.md) | [原始字节](continuation/notes-even-arithmetic.md) |
| continuation/notes-even-band.md | [全文](continuation/reading/notes-even-band.md) | [原始字节](continuation/notes-even-band.md) |
| continuation/notes-filter-analysis.md | [全文](continuation/reading/notes-filter-analysis.md) | [原始字节](continuation/notes-filter-analysis.md) |
| continuation/notes-filter-arithmetic.md | [全文](continuation/reading/notes-filter-arithmetic.md) | [原始字节](continuation/notes-filter-arithmetic.md) |
| continuation/notes-filter-budget.md | [全文](continuation/reading/notes-filter-budget.md) | [原始字节](continuation/notes-filter-budget.md) |
| continuation/notes-filter-integrality.md | [全文](continuation/reading/notes-filter-integrality.md) | [原始字节](continuation/notes-filter-integrality.md) |
| continuation/notes-general-filter.md | [全文](continuation/reading/notes-general-filter.md) | [原始字节](continuation/notes-general-filter.md) |
| continuation/notes-moving-analysis.md | [全文](continuation/reading/notes-moving-analysis.md) | [原始字节](continuation/notes-moving-analysis.md) |
| continuation/notes-moving-arithmetic.md | [全文](continuation/reading/notes-moving-arithmetic.md) | [原始字节](continuation/notes-moving-arithmetic.md) |
| continuation/notes-signed-kernel.md | [全文](continuation/reading/notes-signed-kernel.md) | [原始字节](continuation/notes-signed-kernel.md) |
| continuation/notes-source-reduction.md | [全文](continuation/reading/notes-source-reduction.md) | [原始字节](continuation/notes-source-reduction.md) |
| continuation/notes-trace-fusion.md | [全文](continuation/reading/notes-trace-fusion.md) | [原始字节](continuation/notes-trace-fusion.md) |
| initial/REPORT_ROUTE8_ZH.md | [全文](initial/reading/REPORT_ROUTE8_ZH.md) | [原始字节](initial/REPORT_ROUTE8_ZH.md) |
| initial/norm_budget_route8.md | [全文](initial/reading/norm_budget_route8.md) | [原始字节](initial/norm_budget_route8.md) |
| initial/notes-arithmetic.md | [全文](initial/reading/notes-arithmetic.md) | [原始字节](initial/notes-arithmetic.md) |
| initial/notes-endpoint.md | [全文](initial/notes-endpoint.md) | [原始字节](initial/notes-endpoint.md) |
| initial/notes-structural.md | [全文](initial/notes-structural.md) | [原始字节](initial/notes-structural.md) |
| initial/notes-volume.md | [全文](initial/reading/notes-volume.md) | [原始字节](initial/notes-volume.md) |

<a id="missing-attachments"></a>

## 证据可用性

必要证明、冻结代码、结果和来源清单均已保存或按相同 SHA 复用；原有“通过／独立复核”陈述保留原归属。除下列本次范围外，其余科学程序未重跑。

本次重新执行 `audit_route8_contiguous_symbolic.py`、`audit_route8_final_exact.py`，全部通过；前者是精确多项式环恒等式检查，后者只是一个局部反例。

[统一来源及恢复收据](../../../history/docs/ten-route-intake-2026-10-20.json) 定位全部程序、最终结果、历史快照和重复来源；[只读校验／恢复工具](../../../history/docs/verify_ten_route_intake_20261020.py) 不执行任何研究附件。
